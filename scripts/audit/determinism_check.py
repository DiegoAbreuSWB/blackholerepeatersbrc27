"""Audit: run one A-level scenario in a fresh process and print a digest of its outcomes (determinism check).

Usage: python scripts/audit/determinism_check.py <level> <topo> <param> <n> <seed>
"""
import hashlib
import sys

from qra.experiments.replication import make_scenario, run_level

level, topo, param, n, seed = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
scn = make_scenario(topo, param, n, seed)
df = run_level(level, scn)
cols = [c for c in ("epoch", "rid", "outcome", "success") if c in df]
digest = hashlib.sha256(df[cols].to_csv(index=False).encode()).hexdigest()[:16]
print(level, topo, param, n, seed, "successes", int(df.success.sum()), "digest", digest)
