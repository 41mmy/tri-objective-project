#!/usr/bin/env python3
"""
Price encoding, 30 seeds: four algorithms and random search, 30% / 50% / 70% RE, one system and one mode per call.
Emission scale s from the coefficients only. Runs already saved by the 10-seed studies with the same settings are reused.
Restartable. Usage: python scripts/lambda_run30.py <30|118> <Deterministic|Robust> [n_workers]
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
import moeld_baselines  # noqa: F401  (registers 'Random search')
import moeld_systems as ms

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
RUNS = list(range(30))
ORDER = ['HADE-NS', 'NSGA-II', 'MOPSO', 'MOEA/D']
OUT = os.path.join(ROOT, 'results', 'lambda_pilot')


def coefficient_scale(system):
    S = ms.SYSTEMS[system]
    mid = 0.5 * (S.P_MIN + S.P_MAX)
    return float(np.mean(S.COST[1] + 2 * S.COST[2] * mid) / np.mean(S.EMIT[1] + 2 * S.EMIT[2] * mid))


def run_one(args):
    system, mode, label, alg, encoded, pen, run_id = args
    robust = mode == 'Robust'
    key = system
    if encoded:
        base, key = ms.SYSTEMS[system], f'{system}lambda'
        ms.SYSTEMS[key] = ms.System(base.name + ' (price encoding)', base._mod, base.pop_size, base.n_gen,
                                    decoder={'s': coefficient_scale(system)})
    seed = run_id * 1000 + pen * 10 + (1 if robust else 0)
    r = algs.run(key, alg, pen, robust, seed)
    return f'{SCENARIO[pen]}|{mode}|{label}', run_id, {
        'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe'],
        'n_gen': r['n_gen']}


def reuse(system, mode, data):
    """Copy runs of the 10-seed studies that used exactly these settings (coefficient-based s)."""
    def load(name):
        path = os.path.join(OUT, name)
        if not os.path.exists(path):
            return {}
        with open(path) as fh:
            return json.load(fh)['runs']

    n = 0
    if (system, mode) == ('30', 'Deterministic'):
        for key, runs in load('fronts_lambda_s_sensitivity.json').items():
            if key.endswith('|coefficients'):
                group, alg = key.rsplit('|', 2)[0], key.split('|')[2]
                for i, r in runs.items():
                    n += data['runs'].setdefault(f'{group}|{alg} (price encoding)', {}).setdefault(i, r) is r
        for key, runs in load('fronts_lambda_10seeds.json').items():
            if key.endswith('Random search (original space)'):
                for i, r in runs.items():
                    n += data['runs'].setdefault(key, {}).setdefault(i, r) is r
    else:
        name = {('30', 'Robust'): 'fronts_lambda_30_robust_10seeds.json', ('118', 'Deterministic'): 'fronts_lambda_118_10seeds.json',
                ('118', 'Robust'): 'fronts_lambda_118_robust_10seeds.json'}[system, mode]
        for key, runs in load(name).items():
            for i, r in runs.items():
                n += data['runs'].setdefault(key, {}).setdefault(i, r) is r
    return n


def main():
    system, mode = sys.argv[1], sys.argv[2]
    n_workers = int(sys.argv[3]) if len(sys.argv) > 3 else max(1, (os.cpu_count() or 2) - 1)
    out_file = os.path.join(OUT, f'fronts_lambda_{system}_{mode.lower()}_30seeds.json')
    data = {'system': system, 'mode': mode, 'emission_scale_s': coefficient_scale(system), 'runs': {}}
    if os.path.exists(out_file):
        with open(out_file) as fh:
            data = json.load(fh)
    n_reused = reuse(system, mode, data)
    tasks = [(system, mode, 'Random search (price encoding)', 'Random search', True, pen, r) for pen in SCENARIO for r in RUNS]
    tasks += [(system, mode, 'Random search (original space)', 'Random search', False, pen, r) for pen in SCENARIO for r in RUNS]
    tasks += [(system, mode, f'{a} (price encoding)', a, True, pen, r) for a in ORDER for pen in SCENARIO for r in RUNS]
    todo = [t for t in tasks if str(t[6]) not in data['runs'].get(f'{SCENARIO[t[5]]}|{mode}|{t[2]}', {})]
    print(f'system {system} {mode}, s = {data["emission_scale_s"]:.3f}; reused {n_reused} runs from the 10-seed studies; '
          f'{len(tasks) - len(todo)} of {len(tasks)} saved, {len(todo)} to do', flush=True)
    t0, last = time.time(), time.time()
    with Pool(n_workers) as pool:
        for n, (key, run_id, r) in enumerate(pool.imap_unordered(run_one, todo, chunksize=1), 1):
            data['runs'].setdefault(key, {})[str(run_id)] = r
            if time.time() - last > 60 or n == len(todo):
                with open(out_file + '.tmp', 'w') as fh:
                    json.dump(data, fh)
                os.replace(out_file + '.tmp', out_file)
                last = time.time()
                print(f'{n}/{len(todo)} runs done, {(time.time() - t0) / 60:.1f} min', flush=True)
    if not todo:
        with open(out_file, 'w') as fh:
            json.dump(data, fh)
    print(f'Saved {out_file}')


if __name__ == '__main__':
    main()
