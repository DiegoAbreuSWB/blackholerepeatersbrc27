# Data card — QBHA IDS benchmark, release `qbha-ids-bench-1.0`

Dataset of simulated quantum-network operation with and without a selective Quantum Black Hole Attack (QBHA) and magnitude-matched benign faults. It serves to evaluate detection, localization and attribution methods under explicit observability, latency and sampling-cost constraints.

The protocol is in [00_protocol.md](00_protocol.md), frozen at tag `bench-protocol-v1`. Results are in [04_results.md](04_results.md).

## 1. Release identification

| item | value |
|---|---|
| version | `qbha-ids-bench-1.0` |
| code | branch `ids-benchmark`; generator hash per scenario in `index.csv` (`generator_code_sha256`), content key in `content_key` |
| configs | `configs/benchmark/final/*.yaml` (copied to `results/benchmark/final/dataset/configs/`) |
| data | `results/datasets/bench_final_*/`: Parquet, partitioned by view, table and scenario; git-ignored |
| manifest | `results/benchmark/final/dataset/index.csv` (one row per scenario) and `files.csv` (one row per file, with SHA-256) |
| integrity | `CHECKSUMS.sha256` (paths relative to `results/datasets/`) |
| rebuild | `rebuild.md` and `regeneration_check.csv` (regenerated sample, byte comparison) |
| smoke subset | `results/benchmark/final/dataset/smoke/`: one scenario per condition, observable and ground truth separated, plus `example_load.py` |

## 2. Composition

- **Campaigns** (one root each):
  - main family: grid 3×4 and BA(12,2) × {ideal, NV deterministic, NV p_swap 0.9} × exposure arms;
  - `r1r2` ambiguity case;
  - out-of-distribution `ood_er` family, ER(12; 0.35), test only.

  Counts per campaign, split, profile and condition are in `class_distribution.csv`.
- **Scenario:** one run of 600 Poisson requests (2/s) with a single episode [t_on, t_off). The condition is one of `none`, `benign_avail`, `benign_integ`, `abort` or `operation_success`. Condition twins (same seed) share traffic, attacker position and target.
- **Views (observable):**
  - `G1` controller records: request issued, outcome known, node self-reports of swaps. Each record has `t_event_ps` and `t_available_ps`.
  - `G2` node view.
  - `G3` measurement records: one parity per measured pair, with basis, route and availability time. There is one table per observation level `d<delay>_l<loss>_b<budget>`, with budget ∈ {0, 0.05, 0.2, 1.0}.
  - `features` and window features.
- **Ground truth (never in an observable view):**
  - `G0` true events, requests, deliveries (true correlators) and node map;
  - `g0_episode` with kind, node, target, episode, first opportunity, first executed action and counts;
  - `labels`.
- **Splits:** by seed rank, cycle train/val/test/test, recorded per scenario (`split`). Twins are never split (`twin_group`). The OOD family is test only.

## 3. Collection process

- **Simulation:** SeQUeNCe 1.3.1, density-matrix formalism, Barrett–Kok heralding, RSVP reservations, hop-count routing or explicit source routing (`r1r2`, `diverse`). Signalling is causal.
- **Attack implementation:** inside the swapping protocol.
- **Benign faults:** at the same node and on the same schedule as the attacker, with probability matched to the attack's expected incidence. The match is computed from the design, never from results.
- **Seeds:** 2000+ (main, r1r2) and 3000+ (OOD); the pilots used 1000+ and are not part of the release.
- **Validation of the generator:**
  - legacy campaigns regenerate byte-identically (`results/benchmark/final/legacy_regression_mvp.txt`, `legacy_identity_repro_subset.log`);
  - a dry check builds every scenario before simulation (`dry_check.csv`);
  - the forward model is checked against the true delivered states (`results/benchmark/final/forward_check/`).

## 4. Intended uses

- Benchmarking anomaly detectors, localizers and attribution rules for selective repeater attacks under a common false-alarm budget, with causal (availability-time) evaluation.
- Studying the identifiability of repeater hypotheses from end-to-end data (R1/R2 case) and the cost of route diversity.
- Studying the sampling cost of measurement policies (the budget levels are subsamples of the same simulation).

## 5. Out-of-scope uses and cautions

- **Not a hardware dataset.** The NV profile is a phenomenological, NV-inspired model, not a demonstrated device. Conclusions about absolute rates depend on the model.
- **One attacker and one target per scenario, 12-node topologies, 600 requests.** Larger networks, colluding attackers, adaptive attackers and forged node reports beyond the modelled ones are not covered.
- **Few seeds per cell** (compute-bound): the test split has 6 seeds in the ideal main family, 4 (NV deterministic), 2 (NV p_swap 0.9), 4 (r1r2) and 3 (OOD). Report intervals over seeds, never treat windows of one scenario as independent, and keep twins together.
- **Label leakage traps:**
  - never read `G0`, `labels`, `g0_episode` or `_index` sidecars (which contain the spec) from a detector;
  - scenario factors (`family`, `profile`, `target_share`) are metadata. A metadata-only model is included as a control (results, T7).
  - With deterministic swapping (NV p_swap 1), any reported swap failure is anomalous. This is a physical signal of that regime, not leakage.
- **Operating regime:** reservation rejections are a property of the demand and differ between families (T11 of the report, saturation). Do not compare absolute rates across families.

## 6. Preprocessing

- **Observation levels:** replays of the same simulation with collection delay 10 ms, no loss, and measured fraction b of delivered pairs; a measured pair is consumed.
- **Window features:** computed from the observable views only (`src/qra/benchmark/detectors.py::window_features`).
- **Derived inputs:** the analysis inputs (score series, window features, per-budget counts) are in `results/benchmark/final/series/` and are recomputed by `scripts/benchmark/bench_series.py`.

## 7. Reading and rebuilding

```
# read one scenario's observable streams (no ground truth)
python results/benchmark/final/dataset/smoke/example_load.py

# regenerate a campaign (resumes; valid scenarios are skipped by content key)
python scripts/framework_generate.py configs/benchmark/final/<campaign>.yaml --out results/datasets/<campaign> --workers 7

# whole final campaign, then the analysis
python scripts/benchmark/run_final.py --workers 7
python scripts/benchmark/analyze_final.py
```

Integrity: `sha256sum -c CHECKSUMS.sha256`, run from `results/datasets/`.

## 8. Known issues

- **Shard crashes on this Windows host.** Generation shards occasionally die with a CPython fatal error (`take_gil`/`drop_gil: PyCOND_WAIT failed`) under memory pressure. A rerun resumes by content key; scenarios are deterministic, so the data do not depend on the crash.
- **Transient file locks.** Concurrent shards can collide on a Windows file lock while one checks a peer partition's schema (`PermissionError [WinError 32]`). The scenario fails and is regenerated by the retry. A fix (skip a locked peer) is deferred, because editing generator code would change the content key of the release.
- **Paused run.** The final run paused for ~15 h while the laptop slept, during the `r1r2` campaign.
  - Seven `r1r2` scenarios were in flight; their `wall_s` in `_runs` (≈54 500 s) includes the sleep.
  - They completed normally: 600 resolved requests each, not censored, event counts in the range of the other scenarios.
  - Wall times are an engineering record, not data, and are not used by any analysis.

## 9. Maintenance

Maintained with the repository. Changes to generator code (`src/` except `src/qra/benchmark/`) change the content key and define a new release version. A licence and a public archive (DOI) will be set at external publication, which is a later step.
