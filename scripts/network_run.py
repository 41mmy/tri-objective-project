#!/usr/bin/env python3
"""
IEEE 30-bus with the DC network (losses, line limits, renewable hub at bus 22): four algorithms in the original and the
price encoding, deterministic, 30% / 50% / 70% RE, runs 0-9, main-study budget. Restartable.
Usage: python scripts/network_run.py [n_workers]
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
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs
import moeld_systems as ms
from lambda_run30 import coefficient_scale
from network_exact import RE_BUS

SCENARIO = {30: 'Low (30%)', 50: 'High (50%)', 70: 'Ultra-High (70%)'}
RUNS, ORDER = list(range(10)), ['MOEA/D', 'HADE-NS', 'NSGA-II', 'MOPSO']
OUT_DIR = os.path.join(ROOT, 'results', 'network_pilot')
OUT_FILE = os.path.join(OUT_DIR, 'fronts_network_10seeds.json')


def register(price):
    base = ms.SYSTEMS['30']
    key = '30net' + ('lambda' if price else '')
    ms.SYSTEMS[key] = ms.System(base.name + ' (DC network)', base._mod, base.pop_size, base.n_gen,
                                decoder={'s': coefficient_scale('30')} if price else None, network={'re_bus': RE_BUS})
    return key


def run_one(args):
    enc, alg, pen, run_id = args
    seed = run_id * 1000 + pen * 10
    r = algs.run(register(enc == 'price'), alg, pen, False, seed)
    return f'{SCENARIO[pen]}|Deterministic|{alg}|{enc}', run_id, {
        'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'], 'nfe': r['nfe']}


def checks():
    with open(os.path.join(ROOT, 'results', 'fronts_30_unified_v2.json')) as fh:
        saved = json.load(fh)['Low (30%)|Deterministic|HADE-NS'][0]
    r = algs.run('30', 'HADE-NS', 30, False, saved['seed'])
    convex = bool(np.array_equal(np.array(saved['front']), r['F']))
    with open(os.path.join(ROOT, 'results', 'lambda_pilot', 'fronts_lambda_30_deterministic_30seeds.json')) as fh:
        saved = json.load(fh)['runs']['Ultra-High (70%)|Deterministic|MOPSO (price encoding)']['0']
    base = ms.SYSTEMS['30']
    ms.SYSTEMS['30lambda'] = ms.System(base.name, base._mod, base.pop_size, base.n_gen, decoder={'s': coefficient_scale('30')})
    r = algs.run('30lambda', 'MOPSO', 70, False, saved['seed'])
    price = bool(np.array_equal(np.array(saved['front']), r['F']))
    return {'convex default path': convex, 'price encoding without network': price}


def main():
    n_workers = int(sys.argv[1]) if len(sys.argv) > 1 else max(1, (os.cpu_count() or 2) - 1)
    os.makedirs(OUT_DIR, exist_ok=True)
    c = checks()
    print('reproduction checks:', c, flush=True)
    if not all(c.values()):
        sys.exit(1)
    data = {'re_bus': [b + 1 for b in RE_BUS], 'emission_scale_s': coefficient_scale('30'), 'checks': c, 'runs': {}}
    if os.path.exists(OUT_FILE):
        with open(OUT_FILE) as fh:
            data = json.load(fh)
    tasks = [(e, a, pen, r) for a in ORDER for e in ('original', 'price') for pen in SCENARIO for r in RUNS]
    todo = [t for t in tasks if str(t[3]) not in data['runs'].get(f'{SCENARIO[t[2]]}|Deterministic|{t[1]}|{t[0]}', {})]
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
    with open(OUT_FILE, 'w') as fh:
        json.dump(data, fh)
    print(f'Saved {OUT_FILE}')


if __name__ == '__main__':
    main()
