#!/usr/bin/env python3
"""
Does the emission scale s of the price encoding change the results? 10 seeds, IEEE 30-bus, 30% and 70% RE.
Usage: python scripts/lambda_s_analyze.py
"""
import json
import os
import sys

import numpy as np
from scipy.stats import kruskal, mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import ALGORITHMS, compare, holm, hv3d, igd_plus, rank

OUT = os.path.join(ROOT, 'results', 'lambda_pilot')
GROUPS = {'30': 'Low (30%)|Deterministic', '70': 'Ultra-High (70%)|Deterministic'}
TAGS = ['0.25x', '1x (exact optima)', '4x', 'coefficients']
REF, FEAS_TOL, N = 1.1, 1e-2, 10
METRICS = {'cost gap (%)': False, 'emission gap (%)': False, 'curtailment above floor (MWh)': False, 'HV': True,
           'IGD+': False}


def load(path):
    with open(os.path.join(ROOT, 'results', path)) as fh:
        return json.load(fh)


def main():
    saved, cmp_, igd = load('fronts_30_unified_v2.json'), load('compare_30_variants.json'), load('igd_plus_30.json')
    base, sens = load('lambda_pilot/fronts_lambda_10seeds.json'), load('lambda_pilot/fronts_lambda_s_sensitivity.json')
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m in ('HV', 'IGD+') else f'{x:.2f}'
    out = {'scales': sens['scales'], 'groups': {}}
    lines = ['# Price encoding: sensitivity to the emission scale s (IEEE 30-bus, deterministic, 10 seeds)', '',
             'Four values of s per RE level: the value taken from the exact optima (1x, the 10-seed run), a quarter of it, four '
             'times it, and a value computed from the coefficients alone (mean marginal cost / mean marginal emission at '
             'mid-range output), which needs no exact solution.', '',
             '| RE | 0.25x | 1x (exact optima) | 4x | coefficients |', '|---|---|---|---|---|']
    for pen in GROUPS:
        lines.append(f'| {pen}% | ' + ' | '.join(f"{sens['scales'][pen][t]:,.1f}" for t in TAGS) + ' |')
    lines += ['', 'Tests: Kruskal-Wallis across the four s values (n = 10 each), Holm over the 4 algorithms; algorithm against '
              'algorithm and price against original encoding: two-sided Mann-Whitney U with Holm, as in the 10-seed run.', '']

    for pen, group in GROUPS.items():
        g = cmp_['groups'][group]
        ideal, nadir = np.array(g['ideal']), np.array(g['nadir'])
        span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
        exact = np.array(igd['groups'][group]['exact_front'])
        e_ideal, e_span = exact.min(axis=0), np.array(igd['groups'][group]['normalisation_span'])
        exact_n = (exact - e_ideal) / e_span

        def values(runs):
            v = {m: [] for m in METRICS}
            v['infeasible'] = 0
            for r in runs:
                fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
                v['infeasible'] += int(np.sum(cv > FEAS_TOL)) + int(np.sum(cv <= FEAS_TOL) == 0)
                fr = fr[cv <= FEAS_TOL]
                v['cost gap (%)'].append(100 * (fr[:, 0].min() / ideal[0] - 1))
                v['emission gap (%)'].append(100 * (fr[:, 1].min() / ideal[1] - 1))
                v['curtailment above floor (MWh)'].append(fr[:, 2].min() - ideal[2])
                v['HV'].append(hv3d((fr - ideal) / span, np.full(3, REF)))
                v['IGD+'].append(igd_plus((fr - e_ideal) / e_span, exact_n))
            return v

        vals = {}
        for a in ALGORITHMS:
            for t in TAGS:
                src = (base['runs'][f'{group}|{a} (price encoding)'] if t.startswith('1x')
                       else sens['runs'][f'{group}|{a}|{t}'])
                runs = [src[str(i)] for i in range(N)]
                assert [r['seed'] for r in runs] == [r['seed'] for r in saved[f'{group}|{a}'][:N]]
                vals[a, t] = values(runs)
            vals[a, 'original'] = values(saved[f'{group}|{a}'][:N])

        go = {'medians': {}, 'kruskal': {}, 'ranking': {}, 'hade_ns_best': {}, 'price_vs_original': {}}
        lines += [f'## {group}', '', '### Medians over 10 seeds', '',
                  '| Algorithm | Metric | ' + ' | '.join(f's = {t}' for t in TAGS) + ' | Original encoding | Kruskal-Wallis p (Holm) | s matters |',
                  '|---|---|' + '---|' * (len(TAGS) + 3)]
        for m in METRICS:
            raw = [kruskal(*[vals[a, t][m] for t in TAGS])[1] if np.ptp(np.concatenate([vals[a, t][m] for t in TAGS])) > 0 else 1.0
                   for a in ALGORITHMS]
            adj = holm(np.array(raw))
            for a, p, pa in zip(ALGORITHMS, raw, adj):
                go['medians'][f'{a}|{m}'] = {t: med(vals[a, t][m]) for t in TAGS + ['original']}
                go['kruskal'][f'{a}|{m}'] = {'p': float(p), 'p_holm': float(pa), 'sig_holm': bool(pa < 0.05)}
                lines.append(f'| {a} | {m} | ' + ' | '.join(fm(m, med(vals[a, t][m])) for t in TAGS)
                             + f" | {fm(m, med(vals[a, 'original'][m]))} | {pa:.4f} | {'yes' if pa < 0.05 else 'no'} |")

        lines += ['', '### Does the conclusion depend on s?', '',
                  '| s | Ranking by HV | Ranking by cost gap | Ranking by IGD+ | HADE-NS significantly better than each other algorithm (cost gap / HV / IGD+) | '
                  'Cost gap significantly lower than original encoding | HV against original (HADE-NS / NSGA-II / MOPSO / MOEA/D) |',
                  '|---|---|---|---|---|---|---|']
        for t in TAGS:
            rk, best = {}, {}
            for m in ('HV', 'cost gap (%)', 'IGD+'):
                rk[m] = rank({a: med(vals[a, t][m]) for a in ALGORITHMS}, METRICS[m])
                tests = compare({a: vals[a, t][m] for a in ALGORITHMS}, METRICS[m])
                best[m] = sum(r['sig_holm'] and r['favors'] == 'HADE-NS' for p, r in tests.items() if 'HADE-NS' in p)
            raw = [mannwhitneyu(vals[a, t]['cost gap (%)'], vals[a, 'original']['cost gap (%)'], alternative='two-sided')[1]
                   for a in ALGORITHMS]
            n_cost = int(sum((holm(np.array(raw)) < 0.05)
                             & np.array([med(vals[a, t]['cost gap (%)']) < med(vals[a, 'original']['cost gap (%)']) for a in ALGORITHMS])))
            raw = [mannwhitneyu(vals[a, t]['HV'], vals[a, 'original']['HV'], alternative='two-sided')[1] for a in ALGORITHMS]
            adj = holm(np.array(raw))
            hv_dir = [('higher' if med(vals[a, t]['HV']) > med(vals[a, 'original']['HV']) else 'lower') + ('*' if pa < 0.05 else '')
                      for a, pa in zip(ALGORITHMS, adj)]
            go['ranking'][t] = rk
            go['hade_ns_best'][t] = best
            go['price_vs_original'][t] = {'cost_gap_significantly_lower': n_cost, 'hv': dict(zip(ALGORITHMS, hv_dir))}
            lines.append(f"| {t} | {' > '.join(rk['HV'])} | {' > '.join(rk['cost gap (%)'])} | {' > '.join(rk['IGD+'])} | "
                         f"{best['cost gap (%)']}/3, {best['HV']}/3, {best['IGD+']}/3 | {n_cost}/4 | {' / '.join(hv_dir)} |")
        lines += ['', '* = significant after Holm correction.', '']
        go['infeasible'] = int(sum(vals[a, t]['infeasible'] for a in ALGORITHMS for t in TAGS))
        out['groups'][group] = go

    with open(os.path.join(OUT, 'lambda_s_sensitivity.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'lambda_s_sensitivity.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('\n'.join(lines))
    print('infeasible runs or archive points:', {g: v['infeasible'] for g, v in out['groups'].items()})


if __name__ == '__main__':
    main()
