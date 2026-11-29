#!/usr/bin/env python3
"""
Parameter check for MOPSO and NSGA-II with the price encoding, 10 seeds, deterministic:
IEEE 30-bus 70%, NREL-118 70%, and IEEE 30-bus 70% with the battery. Restartable.
Usage: python scripts/param_check_run.py [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import itertools
import json
import sys
import time
from multiprocessing import Pool

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs
import moeld_systems as ms
from lambda_run30 import coefficient_scale
from lambda_storage_run import storage

PEN, RUNS = 70, list(range(10))
CASES = {'IEEE 30-bus 70%': ('30', False), 'NREL-118 70%': ('118', False), 'IEEE 30-bus 70% + battery': ('30', True)}
GRID = {
    'MOPSO': [{'vmax_frac': v, 'mut_rate': m} for v, m in itertools.product((0.05, 0.1, 0.2), (0.1, 0.3))],
    'NSGA-II': [{'eta_c': ec, 'eta_m': em, 'pm': pm} for ec, em, pm in itertools.product((5, 20), (5, 20), ('1/D', 0.1))],
}
DEFAULT = {'MOPSO': {'vmax_frac': 0.2, 'mut_rate': 0.1}, 'NSGA-II': {'eta_c': 20, 'eta_m': 20, 'pm': '1/D'}}
OUT_DIR = os.path.join(ROOT, 'results', 'param_check')
OUT_FILE = os.path.join(OUT_DIR, 'fronts_param_check.json')


def tag(params):
    return ', '.join(f'{k}={v}' for k, v in params.items())


def problem(case):
    system, battery = CASES[case]
    base = ms.SYSTEMS[system]
    key = f'{system}lambda' + ('storage' if battery else '')
    ms.SYSTEMS[key] = ms.System(base.name, base._mod, base.pop_size, base.n_gen, decoder={'s': coefficient_scale(system)},
                                storage=storage() if battery else None)
    return algs.Problem(key, PEN, False)


def run_one(args):
    case, alg, params, run_id = args
    prob = problem(case)
    kw = dict(params)
    if kw.get('pm') == '1/D':
        kw['pm'] = None
    seed = run_id * 1000 + PEN * 10
    r = (algs.mopso if alg == 'MOPSO' else algs.nsga2)(prob, seed, **kw)
    return f'{case}|{alg}|{tag(params)}', run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(),
                                                   'time': r['time'], 'nfe': r['nfe']}


def saved_runs(case):
    """Default-setting runs of the earlier studies, used for the HADE-NS reference and the reproduction check."""
    system, battery = CASES[case]
    if battery:
        with open(os.path.join(ROOT, 'results', 'lambda_storage_pilot', 'fronts_lambda_storage_30_70_10seeds.json')) as fh:
            d = json.load(fh)['runs']
        return {a: [d[a][str(i)] for i in RUNS] for a in d}
    with open(os.path.join(ROOT, 'results', 'lambda_pilot', f'fronts_lambda_{system}_deterministic_30seeds.json')) as fh:
        d = json.load(fh)['runs']
    return {a: [d[f'Ultra-High (70%)|Deterministic|{a} (price encoding)'][str(i)] for i in RUNS]
            for a in ('HADE-NS', 'NSGA-II', 'MOPSO', 'MOEA/D')}


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    os.makedirs(OUT_DIR, exist_ok=True)
    data = {'grid': GRID, 'default': DEFAULT, 'runs': {}}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as fh:
            data = json.load(fh)
    tasks = [(c, a, p, r) for c in CASES for a in GRID for p in GRID[a] for r in RUNS]
    todo = [t for t in tasks if str(t[3]) not in data['runs'].get(f'{t[0]}|{t[1]}|{tag(t[2])}', {})]
    print(f'{len(tasks) - len(todo)} of {len(tasks)} saved, {len(todo)} to do', flush=True)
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
    checks = {}
    for c in CASES:
        old = saved_runs(c)
        for a in GRID:
            new = data['runs'][f'{c}|{a}|{tag(DEFAULT[a])}']
            checks[f'{c}|{a}'] = all(np.array_equal(np.array(old[a][i]['front']), np.array(new[str(i)]['front'])) for i in RUNS)
    data['default_setting_reproduces_saved_runs'] = checks
    with open(OUT_FILE, 'w') as fh:
        json.dump(data, fh)
    print('default setting reproduces the earlier runs:', checks)
    print(f'Saved {OUT_FILE}')


if __name__ == '__main__':
    main()
