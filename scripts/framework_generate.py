"""Generate an IDS dataset campaign (docs/ids/07 Frente C) from a campaign YAML (qra.framework.spec).

Usage: python scripts/framework_generate.py configs/framework/smoke.yaml --out results/datasets/smoke --workers 4
       [--ids <scenario_id prefix> ...] [--limit N] [--wall-budget-s 3600] [--event-budget N] [--no-reuse]

The campaign is expanded (spec.expand_campaign) into resolved scenarios, each simulated and written by
qra.framework.runner.run_scenario under ``--out``. Each worker is an independent OS process that runs a disjoint
interleaved shard of the scenario list (index % workers == shard), as scripts/run_experiments.py: no shared queues,
no concurrent.futures (process pools deadlock on this Windows setup). Resumable: a scenario whose index sidecar
holds the current content key (qra.metrics.provenance) is skipped, so any shard can be restarted. Splits are
assigned over the campaign's seeds (runner.assign_split). Per-run summaries go to ``<out>/_runs/shard<k>.jsonl``;
the coordinator merges them into ``<out>/_runs/runs.csv`` (last run of each scenario) and writes ``schema.json``.

Shards are tied to their coordinator: each one watches the coordinator process (:func:`watch_parent`) and exits
as soon as it is gone (Ctrl-C, closed terminal, job kill), and a coordinator that stops on an exception
terminates its shards, so a restart never runs a scenario twice at once next to an orphan shard. A scenario cut
short this way leaves no valid cache entry (files are replaced atomically and checked against the index on
reuse) and is generated again by the next run. ``--event-budget`` censors by simulator events, which, unlike the
wall-time budget, censors the same scenarios on every machine (qra.framework.runner).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
import traceback
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402

from qra.framework import attacks, builder, runner, spec  # noqa: E402
from qra.metrics.provenance import cache_status, campaign_manifest_path, reuse_allowed, write_manifest  # noqa: E402

RUNS_DIR = "_runs"
ORPHAN_EXIT_CODE = 3


def watch_parent(pid: int, poll_s: float = 2.0) -> threading.Thread:
    """Exit this process (``os._exit(ORPHAN_EXIT_CODE)``) as soon as process ``pid`` has ended.

    A daemon thread polls every ``poll_s`` seconds whether ``pid`` still exists with the creation time it had when
    the watch started (so a later reuse of the pid cannot fool the check). On Windows this replaces an earlier
    blocking ``WaitForSingleObject`` call through ctypes: shards using it died twice with the CPython fatal error
    ``drop_gil: PyCOND_WAIT(gil->switch_cond) failed`` in that thread (docs/ids/08_mvp_results.md §4)."""
    import psutil
    try:
        created = psutil.Process(int(pid)).create_time()
    except psutil.Error:
        os._exit(ORPHAN_EXIT_CODE)                                      # already gone

    def wait() -> None:
        while True:
            time.sleep(poll_s)
            try:
                if psutil.Process(int(pid)).create_time() != created:
                    break
            except psutil.Error:
                break
        os._exit(ORPHAN_EXIT_CODE)
    thread = threading.Thread(target=wait, name="watch-parent", daemon=True)
    thread.start()
    return thread


def campaign_tasks(campaign: str, ids=None, limit: int | None = None) -> list[tuple[dict, str]]:
    """(resolved scenario, split) in expansion order, filtered by scenario-id prefixes and truncated to ``limit``."""
    resolved = spec.expand_campaign(campaign)
    seeds = sorted({int(r["seed"]) for r in resolved})
    tasks = [(r, runner.assign_split(r, seeds)) for r in resolved]
    if ids:
        tasks = [t for t in tasks if any(spec.scenario_id(t[0]).startswith(p) for p in ids)]
    return tasks[:limit] if limit is not None else tasks


def pending_first(tasks: list[tuple[dict, str]], out: Path) -> list[tuple[dict, str]]:
    """Tasks without a valid cached result first (then the others, which a shard skips in a fraction of a second),
    so that a resumed campaign spreads the remaining work over every shard instead of the shard that died."""
    def done(t) -> bool:
        resolved, split = t
        idx = builder.index_path(out, spec.scenario_id(resolved))
        return reuse_allowed(cache_status(idx, runner.scenario_key_spec(resolved, split)))
    flags = [done(t) for t in tasks]
    return [t for t, f in zip(tasks, flags) if not f] + [t for t, f in zip(tasks, flags) if f]


def run_shard(tasks: list[tuple[dict, str]], out: Path, shard: int, wall_budget_s: float | None,
              reuse: bool, max_sim_events: int | None = None) -> None:
    log_path = out / RUNS_DIR / f"shard{shard}.jsonl"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as log:
        for i, (resolved, split) in enumerate(tasks):
            t0 = time.perf_counter()
            try:
                res = runner.run_scenario(resolved, out, split=split, wall_budget_s=wall_budget_s, reuse=reuse,
                                          max_sim_events=max_sim_events)
            except Exception:
                res = {"scenario_id": spec.scenario_id(resolved), "status": "error", "censored": False,
                       "reason": traceback.format_exc()[-4000:], "wall_s": time.perf_counter() - t0}
            res["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            log.write(json.dumps(res, default=str) + "\n")
            log.flush()
            print(f"{time.strftime('%H:%M:%S')} shard {shard} {i + 1}/{len(tasks)} {res['scenario_id']} "
                  f"{res['status']:8s} {res.get('wall_s', 0.0):8.1f}s", flush=True)


def read_runs(out: Path) -> pd.DataFrame:
    """Every complete row of every shard log (a line cut by a killed shard is skipped)."""
    rows = []
    for f in sorted((out / RUNS_DIR).glob("shard*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return pd.DataFrame(rows)


def last_per_scenario(df: pd.DataFrame) -> pd.DataFrame:
    """One row per scenario: its last run, ``cached`` rows only when the scenario has no other row."""
    if not len(df):
        return df
    df = df.assign(_fresh=df["status"] != "cached")
    df = df.sort_values(["scenario_id", "_fresh", "finished_utc"], kind="stable")
    return df.drop_duplicates("scenario_id", keep="last").drop(columns="_fresh").reset_index(drop=True)


def merge_runs(out: Path) -> pd.DataFrame:
    """Every shard log, last run per scenario (:func:`last_per_scenario`), written to ``runs.csv``."""
    df = last_per_scenario(read_runs(out))
    if not len(df):
        return df
    for col in ("outcomes",):
        if col in df.columns:
            df[col] = df[col].map(lambda v: json.dumps(v, sort_keys=True) if isinstance(v, dict) else v)
    df.to_csv(out / RUNS_DIR / "runs.csv", index=False)
    return df


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("campaign")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--shard", type=int, default=None)
    ap.add_argument("--ids", nargs="*", default=None, help="scenario-id prefixes to run (default: all)")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--wall-budget-s", type=float, default=runner.WALL_BUDGET_S,
                    help="per-scenario wall-time budget; <= 0 disables it")
    ap.add_argument("--event-budget", type=int, default=0,
                    help="per-scenario budget of simulator events (reproducible censoring); <= 0 disables it")
    ap.add_argument("--no-reuse", action="store_true", help="recompute scenarios whose cache is valid")
    ap.add_argument("--parent-pid", type=int, default=None, help=argparse.SUPPRESS)
    ap.add_argument("--order-file", default=None, help=argparse.SUPPRESS)
    args = ap.parse_args()
    out = Path(args.out)
    budget = args.wall_budget_s if args.wall_budget_s > 0 else None
    events = args.event_budget if args.event_budget > 0 else None
    tasks = campaign_tasks(args.campaign, args.ids, args.limit)
    if args.shard is not None:
        if args.parent_pid is not None:
            watch_parent(args.parent_pid)
        if args.order_file:     # the coordinator's order (pending scenarios first), identical for every shard
            by_id = {spec.scenario_id(r): (r, s) for r, s in tasks}
            tasks = [by_id[sid] for sid in json.loads(Path(args.order_file).read_text(encoding="utf-8"))]
        run_shard(tasks[args.shard::args.workers], out, args.shard, budget, not args.no_reuse, events)
        return 0

    t0 = time.perf_counter()
    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    (out / RUNS_DIR).mkdir(parents=True, exist_ok=True)
    write_manifest(campaign_manifest_path(out / RUNS_DIR, Path(args.campaign).stem),
                   {"pid": os.getpid(), "campaign": str(args.campaign), "n_tasks": len(tasks),
                    "workers": args.workers, "wall_budget_s": budget, "max_sim_events": events,
                    "scenario_ids": [spec.scenario_id(r) for r, _ in tasks]})
    workers = max(1, min(args.workers, len(tasks)))
    if workers == 1:
        run_shard(tasks, out, 0, budget, not args.no_reuse, events)
    else:
        passthrough = ["--out", str(out), "--workers", str(workers), "--wall-budget-s", str(args.wall_budget_s),
                       "--event-budget", str(args.event_budget), "--parent-pid", str(os.getpid())]
        passthrough += (["--ids", *args.ids] if args.ids else []) + (["--limit", str(args.limit)] if args.limit else [])
        passthrough += ["--no-reuse"] if args.no_reuse else []
        if not args.no_reuse:
            ordered = pending_first(tasks, out)
            order_file = out / RUNS_DIR / f"order_{time.strftime('%Y%m%dT%H%M%S')}.json"
            order_file.write_text(json.dumps([spec.scenario_id(r) for r, _ in ordered]), encoding="utf-8")
            passthrough += ["--order-file", str(order_file)]
            n_pending = sum(1 for _ in ordered) - sum(
                1 for t in ordered if reuse_allowed(cache_status(builder.index_path(out, spec.scenario_id(t[0])),
                                                                 runner.scenario_key_spec(t[0], t[1]))))
            print(f"{n_pending} of {len(tasks)} scenarios pending", flush=True)
        procs = []
        try:
            for k in range(workers):
                log = open(out / RUNS_DIR / f"shard{k}.out", "a", encoding="utf-8")
                procs.append((subprocess.Popen([sys.executable, __file__, args.campaign, *passthrough,
                                                "--shard", str(k)], stdout=log, stderr=subprocess.STDOUT), log))
            (out / RUNS_DIR / "shard_pids.txt").write_text(" ".join(str(p.pid) for p, _ in procs), encoding="utf-8")
            for p, _ in procs:
                p.wait()
        finally:   # Ctrl-C or an error here: no shard outlives its coordinator (they also watch it)
            for p, log in procs:
                if p.poll() is None:
                    p.terminate()
                    p.wait()
                log.close()
    if builder.list_scenarios(out):
        builder.write_schema(out)
    merge_runs(out)
    runs = read_runs(out)   # this invocation's rows only (cached scenarios included), one per scenario
    mine = last_per_scenario(runs[(runs["finished_utc"] >= started_utc)
                                  & runs["scenario_id"].isin({spec.scenario_id(r) for r, _ in tasks})]
                             ) if len(runs) else runs
    counts = mine["status"].value_counts().to_dict() if len(mine) else {}
    print(f"{len(tasks)} scenarios in {time.perf_counter() - t0:.1f}s wall with {workers} worker(s): {counts}")
    for _, row in mine[mine["status"].isin(["error", "censored"])].iterrows() if len(mine) else []:
        print(f"  {row['scenario_id']} {row['status']}: {str(row.get('reason'))[-300:]}")
    if len(mine) and "n_attack_executed" in mine.columns:
        malicious = ~mine["condition"].isin(["none", *attacks.BENIGN_CONDITIONS])     # benign faults never attack
        idle = mine[malicious & mine["status"].isin(["ok", "cached"])
                    & mine["n_attack_executed"].fillna(-1).eq(0)]
        if len(idle):   # their attack labels mark an epoch in which nothing malicious happened
            print(f"  warning: {len(idle)} attacked scenario(s) executed no malicious action: "
                  f"{', '.join(idle['scenario_id'].astype(str).tolist()[:20])}")
    shard_rc = {} if workers == 1 else {k: p.returncode for k, (p, _) in enumerate(procs) if p.returncode}
    done = set(mine["scenario_id"].astype(str)) if len(mine) else set()
    missing = [sid for sid in (spec.scenario_id(r) for r, _ in tasks) if sid not in done]
    if shard_rc:   # e.g. an interpreter crash: the shard's remaining scenarios have no row at all
        print(f"  error: shard(s) exited abnormally {shard_rc} (see {RUNS_DIR}/shard<k>.out)")
    if missing:
        print(f"  error: {len(missing)} scenario(s) without a result (rerun to resume): {', '.join(missing[:20])}")
    return 1 if counts.get("error") or missing or shard_rc else 0


if __name__ == "__main__":
    sys.exit(main())
