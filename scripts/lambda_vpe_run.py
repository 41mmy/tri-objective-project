#!/usr/bin/env python3
"""
Price encoding on the valve-point (non-convex) variant: IEEE 30-bus, deterministic, 30% / 50% / 70% RE, 10 seeds,
four algorithms. Valve-point coefficients are SYNTHETIC (simulation/valve_point_data.py). The decoder uses the
quadratic coefficients only; the valve-point term enters through evaluate(). Restartable.
Usage: python scripts/lambda_vpe_run.py [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
import time
from multiprocessing import Pool

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
import moeld_algorithms as algs
import moeld_systems as ms
from valve_point_data import VALVE_POINT_30

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
RUNS = list(range(10))
FOUR = ['MOEA/D', 'HADE-NS', 'NSGA-II', 'MOPSO']
OUT_DIR = os.path.join(ROOT, 'results', 'lambda_vpe_pilot')
OUT_FILE = os.path.join(OUT_DIR, 'fronts_lambda_vpe_30_10seeds.json')


def coefficient_scale():
    S = ms.SYSTEMS['30']
    mid = 0.5 * (S.P_MIN + S.P_MAX)
    return float(np.mean(S.COST[1] + 2 * S.COST[2] * mid) / np.mean(S.EMIT[1] + 2 * S.EMIT[2] * mid))


def register(encoded):
    base = ms.SYSTEMS['30']
    key = '30vpe_lambda' if encoded else '30vpe'
    ms.SYSTEMS[key] = ms.System(base.name + ' (valve-point, synthetic coefficients)', base._mod, base.pop_size, base.n_gen,
                                decoder={'s': coefficient_scale()} if encoded else None, valve_point=VALVE_POINT_30)
    return key


def run_one(args):
    alg, pen, run_id = args
    seed = run_id * 1000 + pen * 10
    r = algs.run(register(True), alg, pen, False, seed)
    return f'{SCENARIO[pen]}|Deterministic|{alg}', run_id, {
        'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe'],
        'n_gen': r['n_gen']}


def checks():
    """The convex default path and the valve-point path in the original encoding must reproduce saved runs."""
    with open(os.path.join(ROOT, 'results', 'fronts_30_unified_v2.json')) as fh:
        saved = json.load(fh)['Low (30%)|Deterministic|HADE-NS'][0]
    r = algs.run('30', 'HADE-NS', 30, False, saved['seed'])
    convex = np.array_equal(np.array(saved['front']), r['F'])
    with open(os.path.join(ROOT, 'results', 'valve_point_pilot_30.json')) as fh:
        pilot = json.load(fh)
    vpe = True
    for alg in ('HADE-NS', 'MOPSO'):
        p = pilot[f'Low (30%)|Deterministic|{alg}'][0]
        r = algs.run(register(False), alg, 30, False, p['seed'])
        vpe &= np.array_equal(np.array(p['front']), r['F'])
    return convex, vpe


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    os.makedirs(OUT_DIR, exist_ok=True)
    convex, vpe = checks()
    print(f"convex default path reproduces the saved v2 run: {convex}; valve-point path (original encoding) reproduces "
          f"the saved pilot runs (HADE-NS, MOPSO): {vpe}", flush=True)
    if not (convex and vpe):
        sys.exit(1)
    data = {'emission_scale_s': coefficient_scale(), 'valve_point_synthetic': True, 'runs': {}}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as fh:
            data = json.load(fh)
    tasks = [(a, pen, r) for a in FOUR for pen in SCENARIO for r in RUNS]
    todo = [t for t in tasks if str(t[2]) not in data['runs'].get(f'{SCENARIO[t[1]]}|Deterministic|{t[0]}', {})]
    print(f's = {data["emission_scale_s"]:.2f}; {len(tasks) - len(todo)} runs already saved, {len(todo)} to do', flush=True)
    t0, last = time.time(), time.time()
    with Pool(n_workers) as pool:
        for n, (key, run_id, r) in enumerate(pool.imap_unordered(run_one, todo, chunksize=1), 1):
            data['runs'].setdefault(key, {})[str(run_id)] = r
            if time.time() - last > 60 or n == len(todo):
                with open(OUT_FILE + '.tmp', 'w') as fh:
                    json.dump(data, fh)
                os.replace(OUT_FILE + '.tmp', OUT_FILE)
                last = time.time()
                print(f'{n}/{len(todo)} runs done, {(time.time() - t0) / 60:.1f} min', flush=True)
    print(f'Saved {OUT_FILE}')


if __name__ == '__main__':
    main()
