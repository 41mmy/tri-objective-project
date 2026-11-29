#!/usr/bin/env python3
"""
PILOT of the valve-point (non-convex) variant: IEEE 30-bus only ('30vpe'),
penetration 30/50/70%, Deterministic only, 4 algorithms, runs 0-9 = 120 runs.

Same algorithms, evaluation budget, archive policy (v2) and seed formula as the
main study (scripts/run_unified.py), so run r here is paired with run r of
results/fronts_30_unified_v2.json. Valve-point coefficients are SYNTHETIC
(simulation/valve_point_data.py). This is a pilot, not a full experiment.

Output: results/valve_point_pilot_30.json (resumable; saved after each configuration)
        per run: archive objectives, constraint violation, seed, time, evaluations
Usage:  python scripts/run_valve_point_pilot.py [n_workers] [n_runs=10]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
import time
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs  # noqa: E402
from run_unified import ORDER, SCENARIOS, seed_for  # noqa: E402

SYSTEM = '30vpe'
MODE, ROBUST = 'Deterministic', False
OUT_FILE = os.path.join(ROOT, 'results', 'valve_point_pilot_30.json')


def run_one(args):
    alg, scenario, run_id = args
    pen = SCENARIOS[scenario]
    seed = seed_for(run_id, pen, ROBUST)
    r = algs.run(SYSTEM, alg, pen, ROBUST, seed, archive_policy='v2')
    return run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(),
                    'time': r['time'], 'nfe': r['nfe'], 'n_gen': r['n_gen']}


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    n_runs = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    data = {}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as f:
            data = json.load(f)
    t_start = time.time()
    with Pool(n_workers) as pool:
        for alg in ORDER:
            for scenario in SCENARIOS:
                key = f"{scenario}|{MODE}|{alg}"
                if key in data and len(data[key]) == n_runs:
                    print(f"[skip] {key}", flush=True)
                    continue
                t0 = time.time()
                res = pool.map(run_one, [(alg, scenario, r) for r in range(n_runs)])
                data[key] = [x for _, x in sorted(res, key=lambda y: y[0])]
                tmp = OUT_FILE + '.tmp'
                with open(tmp, 'w') as f:
                    json.dump(data, f)
                os.replace(tmp, OUT_FILE)
                n_feas = sum(len(r['front']) > 0 for r in data[key])
                print(f"[done] {key}: {time.time() - t0:.0f}s, runs with a feasible solution "
                      f"{n_feas}/{n_runs} (total {(time.time() - t_start) / 60:.1f} min)", flush=True)
    print(f"Saved {OUT_FILE}")


if __name__ == '__main__':
    main()
