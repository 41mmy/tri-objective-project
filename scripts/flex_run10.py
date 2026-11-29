#!/usr/bin/env python3
"""
10 seeds, four algorithms, one case with storage, compared with the same seeds without storage.
Usage: python scripts/flex_run10.py <30|118> <penetration> [power fraction] [hours] [n_workers]
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')

import json
import sys
from multiprocessing import Pool

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import moeld_algorithms as algs
import moeld_systems as ms
import flex_exact as fx
from flex_pilot import SCENARIO, register
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, magnitude, rank

RUNS, REF = list(range(10)), 1.1
METRICS = {'cost gap (%)': False, 'curtailment above floor (MWh)': False, 'HV (own frame)': True}


def run_one(args):
    system, frac, hours, alg, pen, run_id = args
    key, _ = register(system, frac, hours)
    seed = run_id * 1000 + pen * 10
    r = algs.run(key, alg, pen, False, seed)
    return alg, run_id, {'seed': seed, 'front': r['F'].tolist(), 'cv': r['cv'].tolist(), 'time': r['time'],
                         'nfe': r['nfe'], 'n_gen': r['n_gen']}


def feasible(r):
    fr = np.array(r['front']).reshape(-1, 3)
    return fr[np.array(r['cv']) <= ms.FEAS_TOL] if len(fr) else fr


def summarise(fronts, optimum):
    """Per-run values of each metric; HV in this configuration's own frame (ideal = exact optimum, nadir = worst point of these runs)."""
    ideal = np.array(optimum)
    nadir = np.vstack([fr for a in ALGORITHMS for fr in fronts[a] if len(fr)]).max(axis=0)
    span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
    vals = {m: {} for m in METRICS}
    for a in ALGORITHMS:
        lows = np.array([fr.min(axis=0) for fr in fronts[a]])
        vals['cost gap (%)'][a] = (100 * (lows[:, 0] / ideal[0] - 1)).tolist()
        vals['curtailment above floor (MWh)'][a] = (lows[:, 2] - ideal[2]).tolist()
        vals['HV (own frame)'][a] = [hv3d((fr - ideal) / span, np.full(3, REF)) for fr in fronts[a]]
    return vals, ideal, nadir


def main():
    system, pen = sys.argv[1], int(sys.argv[2])
    frac = float(sys.argv[3]) if len(sys.argv) > 3 else 0.10
    hours = float(sys.argv[4]) if len(sys.argv) > 4 else 4
    n_workers = int(sys.argv[5]) if len(sys.argv) > 5 else max(1, (os.cpu_count() or 2) - 1)
    key, storage = register(system, frac, hours)
    base = ms.SYSTEMS[system]
    out_dir = os.path.join(ROOT, 'results', 'flexibility_pilot')
    stem = f'storage_{system}_{pen}_10seeds'
    group = f'{SCENARIO[pen]}|Deterministic'

    fronts_file = os.path.join(out_dir, f'fronts_{stem}.json')
    if os.path.exists(fronts_file):
        with open(fronts_file) as fh:
            data = json.load(fh)
    else:
        with Pool(n_workers) as pool:
            res = pool.map(run_one, [(system, frac, hours, a, pen, r) for a in ALGORITHMS for r in RUNS])
        data = {a: [x for b, _, x in sorted(res, key=lambda y: y[1]) if b == a] for a in ALGORITHMS}
        with open(fronts_file, 'w') as fh:
            json.dump(data, fh)

    st = (storage['p_s'], storage['e_max'])
    new_opt = [fx.solve_one(base, pen, st, 1.0, t)[t] for t in ('cost', 'emission', 'curtailment')]
    with open(os.path.join(ROOT, 'results', f'gap_to_optimum_{system}.json')) as fh:
        o = json.load(fh)['groups'][group]['optimum']
    old_opt = [o['min_cost']['cost'], o['min_emission']['emission'], o['min_curtailment']['curtailment']]
    with open(os.path.join(ROOT, 'results', f'fronts_{system}_unified_v2.json')) as fh:
        saved = json.load(fh)

    with_s = {a: [feasible(r) for r in data[a]] for a in ALGORITHMS}
    without = {a: [feasible(r) for r in saved[f'{group}|{a}'][:len(RUNS)]] for a in ALGORITHMS}
    for a in ALGORITHMS:
        assert [r['seed'] for r in data[a]] == [r['seed'] for r in saved[f'{group}|{a}'][:len(RUNS)]]
        assert all(len(fr) for fr in with_s[a]) and all(len(fr) for fr in without[a])
    v_with, ideal_w, nadir_w = summarise(with_s, new_opt)
    v_without, ideal_o, nadir_o = summarise(without, old_opt)

    # common frame, so that hypervolume with and without storage can be compared directly
    ideal_c = np.minimum(ideal_w, ideal_o)
    nadir_c = np.maximum(nadir_w, nadir_o)
    span_c = nadir_c - ideal_c
    hv_c = {tag: {a: [hv3d((fr - ideal_c) / span_c, np.full(3, REF)) for fr in fronts[a]] for a in ALGORITHMS}
            for tag, fronts in (('with', with_s), ('without', without))}

    out = {'system': system, 'penetration': pen, 'storage': storage, 'seeds': [r['seed'] for r in data['HADE-NS']],
           'exact_optimum': {'with_storage': new_opt, 'without_storage': old_opt},
           'hv_frames': {'with_storage': {'ideal': ideal_w.tolist(), 'nadir': nadir_w.tolist()},
                         'without_storage': {'ideal': ideal_o.tolist(), 'nadir': nadir_o.tolist()},
                         'common': {'ideal': ideal_c.tolist(), 'nadir': nadir_c.tolist()}, 'reference_point': REF},
           'per_run': {'with_storage': v_with, 'without_storage': v_without, 'hv_common_frame': hv_c},
           'algorithm_tests': {}, 'storage_effect_tests': {},
           'runtime_median': {a: float(np.median([r['time'] for r in data[a]])) for a in ALGORITHMS},
           'archive_median': {a: float(np.median([len(fr) for fr in with_s[a]])) for a in ALGORITHMS},
           'evaluations': {a: data[a][0]['nfe'] for a in ALGORITHMS}}

    lines = [f'# Storage, 10 seeds: {base.name}, {pen}% RE, deterministic, battery {frac * 100:.0f}% of peak / {hours:g} h', '',
             f'Seeds {out["seeds"][0]} to {out["seeds"][-1]} (runs 0-9), main-study budget, storage-off code path unchanged.', '',
             f'Exact optimum with storage: cost {new_opt[0]:,.2f}, emission {new_opt[1]:.4f}, curtailment floor {new_opt[2]:.3f}. '
             f'Without storage: cost {old_opt[0]:,.2f}, emission {old_opt[1]:.4f}, floor {old_opt[2]:.3f}.', '',
             'Each gap is measured against the optimum of its own configuration. "HV (own frame)" uses that configuration\'s '
             'exact optimum as ideal point and the worst point of its own 40 runs as nadir, so it ranks algorithms within a '
             'configuration only. "HV (common frame)" uses one frame for both configurations and can be compared across them.', '',
             '## Medians over 10 seeds', '',
             '| Algorithm | Cost gap, storage | Cost gap, none | Curtailment above floor, storage | none | HV own frame, storage | none | HV common frame, storage | none |',
             '|---|---|---|---|---|---|---|---|---|']
    med = lambda x: float(np.median(x))
    for a in ALGORITHMS:
        lines.append(f"| {a} | {med(v_with['cost gap (%)'][a]):.2f}% | {med(v_without['cost gap (%)'][a]):.2f}% | "
                     f"{med(v_with['curtailment above floor (MWh)'][a]):.2f} | {med(v_without['curtailment above floor (MWh)'][a]):.2f} | "
                     f"{med(v_with['HV (own frame)'][a]):.4f} | {med(v_without['HV (own frame)'][a]):.4f} | "
                     f"{med(hv_c['with'][a]):.4f} | {med(hv_c['without'][a]):.4f} |")

    lines += ['', '## Ranking of the algorithms (best first, by median)', '', '| Metric | With storage | Without storage |', '|---|---|---|']
    for m, higher in METRICS.items():
        lines.append(f"| {m} | {' > '.join(rank({a: med(v_with[m][a]) for a in ALGORITHMS}, higher))} | "
                     f"{' > '.join(rank({a: med(v_without[m][a]) for a in ALGORITHMS}, higher))} |")

    lines += ['', '## Algorithm against algorithm, with storage (two-sided Mann-Whitney U, Holm over the 6 pairs, n = 10 each)', '',
              '| Metric | Pair | p | p (Holm) | Significant | Cliff\'s delta | Favours |', '|---|---|---|---|---|---|---|']
    for m, higher in METRICS.items():
        t = compare(v_with[m], higher)
        out['algorithm_tests'][m] = t
        for pair, r in t.items():
            lines.append(f"| {m} | {pair} | {r['p']:.4f} | {r['p_holm']:.4f} | {'yes' if r['sig_holm'] else 'no'} | "
                         f"{r['cliffs_delta']:+.2f} ({r['magnitude']}) | {r['favors']} |")

    lines += ['', '## With storage against without, same algorithm and seeds (two-sided Mann-Whitney U, Holm over the 4 algorithms)', '',
              '| Metric | Algorithm | Median with | Median without | p | p (Holm) | Significant | Cliff\'s delta | Better |', '|---|---|---|---|---|---|---|---|---|']
    effect = {'cost gap (%)': (v_with['cost gap (%)'], v_without['cost gap (%)'], False),
              'curtailment above floor (MWh)': (v_with['curtailment above floor (MWh)'],
                                                v_without['curtailment above floor (MWh)'], False),
              'HV (common frame)': (hv_c['with'], hv_c['without'], True)}
    for m, (w, wo, higher) in effect.items():
        raw = [mannwhitneyu(w[a], wo[a], alternative='two-sided')[1] for a in ALGORITHMS]
        adj = holm(np.array(raw))
        out['storage_effect_tests'][m] = {}
        for a, p, pa in zip(ALGORITHMS, raw, adj):
            d = cliffs_delta(w[a], wo[a])
            better = 'tie' if d == 0 else ('with storage' if (d > 0) == higher else 'without storage')
            out['storage_effect_tests'][m][a] = {'p': float(p), 'p_holm': float(pa), 'sig_holm': bool(pa < 0.05),
                                                 'cliffs_delta': d, 'magnitude': magnitude(d), 'better': better}
            lines.append(f"| {m} | {a} | {med(w[a]):.4f} | {med(wo[a]):.4f} | {p:.4f} | {pa:.4f} | "
                         f"{'yes' if pa < 0.05 else 'no'} | {d:+.2f} ({magnitude(d)}) | {better} |")

    lines += ['', '## Run facts', '', '| Algorithm | Feasible runs | Median archive size | Evaluations | Median time (s) |', '|---|---|---|---|---|']
    for a in ALGORITHMS:
        lines.append(f"| {a} | {sum(len(fr) > 0 for fr in with_s[a])}/10 | {out['archive_median'][a]:.0f} | "
                     f"{out['evaluations'][a]} | {out['runtime_median'][a]:.1f} |")

    with open(os.path.join(out_dir, f'{stem}.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    with open(os.path.join(out_dir, f'{stem}.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
