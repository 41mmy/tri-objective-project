#!/usr/bin/env python3
"""
Storage disabled (default): re-run saved v2 runs and compare with results/fronts_*_unified_v2.json.
The saved files hold objective values only (no decision vectors), so each run is repeated from its seed.
Usage: python scripts/flex_baseline_check.py
"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
import moeld_algorithms as algs

CHECKS = [('30', 'HADE-NS', 'Ultra-High (70%)', 70, 0), ('30', 'MOPSO', 'High (50%)', 50, 1),
          ('118', 'MOPSO', 'Ultra-High (70%)', 70, 2)]

ok = True
for system, alg, scenario, pen, run_id in CHECKS:
    with open(os.path.join(ROOT, 'results', f'fronts_{system}_unified_v2.json')) as fh:
        saved = json.load(fh)[f'{scenario}|Deterministic|{alg}'][run_id]
    r = algs.run(system, alg, pen, False, saved['seed'])
    same = np.array_equal(np.array(saved['front']), r['F']) and saved['nfe'] == r['nfe']
    ok &= same
    print(f"{system}-bus {alg} {scenario} seed {saved['seed']}: {len(r['F'])} points, "
          f"{'identical to the saved run' if same else 'DIFFERENT from the saved run'}", flush=True)
sys.exit(0 if ok else 1)
