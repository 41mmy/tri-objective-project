#!/usr/bin/env python3
"""
Parameter check analysis: every MOPSO and NSGA-II setting, each algorithm's best setting (highest median HV) against
default HADE-NS and against its own default. Usage: python scripts/param_check_analyze.py
"""
import json
import os
import sys

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import cliffs_delta, holm, hv3d, magnitude
from param_check_run import CASES, DEFAULT, GRID, RUNS, saved_runs, tag

OUT = os.path.join(ROOT, 'results', 'param_check')
GROUP, REF, FEAS_TOL = 'Ultra-High (70%)|Deterministic', 1.1, 1e-2
METRICS = {'cost gap (%)': False, 'HV': True, 'curtailment above floor (MWh)': False}


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def frame(case):
    system, battery = CASES[case]
    g = load(f'compare_{system}_variants.json')['groups'][GROUP]
    ideal, nadir = np.array(g['ideal']), np.array(g['nadir'])
    if battery:
        ex = load('lambda_storage_pilot', 'fronts_lambda_storage_30_70_10seeds.json')['exact']
        ideal = np.array([ex['cost']['exact'], ex['emission']['exact'], 0.0])
    return ideal, np.where(nadir - ideal > 0, nadir - ideal, 1.0)


def values(runs, ideal, span):
    v = {m: [] for m in METRICS}
    v['infeasible'] = 0
    for r in runs:
        fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
        v['infeasible'] += int(np.sum(cv > FEAS_TOL)) + int(np.sum(cv <= FEAS_TOL) == 0)
        fr = fr[cv <= FEAS_TOL]
        v['cost gap (%)'].append(100 * (fr[:, 0].min() / ideal[0] - 1))
        v['HV'].append(hv3d((fr - ideal) / span, np.full(3, REF)))
        v['curtailment above floor (MWh)'].append(fr[:, 2].min() - ideal[2])
    return v


def test(x, y, higher):
    p = mannwhitneyu(x, y, alternative='two-sided')[1]
    d = cliffs_delta(x, y)
    return p, d, ('first' if (d > 0) == higher else 'second') if d != 0 else 'tie'


def main():
    data = load('param_check', 'fronts_param_check.json')
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m == 'HV' else f'{x:.2f}'
    out = {'checks': data.get('default_setting_reproduces_saved_runs'), 'cases': {}}
    lines = ['# Parameter check: MOPSO and NSGA-II with the price encoding (10 seeds, deterministic, 70% RE)', '',
             'Grids: MOPSO vmax_frac in {0.05, 0.1, 0.2} x mut_rate in {0.1, 0.3} (6 settings; default 0.2 / 0.1). '
             'NSGA-II eta_c in {5, 20} x eta_m in {5, 20} x pm in {1/D, 0.1} (8 settings; default 20 / 20 / 1/D). '
             'HADE-NS and MOEA/D at their defaults (runs of the earlier studies, same seeds).',
             'Best setting = highest median HV (ties: lower median cost gap). Choosing the best of 6 or 8 settings on the same 10 seeds '
             'favours MOPSO and NSGA-II, so the comparison with HADE-NS is conservative for HADE-NS.',
             'HV frame: as in the main study for the cases without battery; with the battery the ideal point is the exact optimum with '
             'the battery and the nadir is the IEEE 30-bus 70% one. Cost gap and curtailment against the optimum of the same case.',
             'Tests: two-sided Mann-Whitney U, n = 10; Holm over the two comparisons in each block.', '',
             f"Default setting reproduces the earlier runs bit-for-bit: {data.get('default_setting_reproduces_saved_runs')}", '']
    for case in CASES:
        ideal, span = frame(case)
        old = saved_runs(case)
        hade = values(old['HADE-NS'], ideal, span)
        moead = values(old['MOEA/D'], ideal, span)
        res = {'grid': {}, 'best': {}, 'tests_vs_hade': {}, 'tests_vs_default': {}}
        lines += [f'## {case}', '', f"Default HADE-NS: cost gap {med(hade['cost gap (%)']):.2f}%, HV {med(hade['HV']):.3f}, "
                  f"curtailment above floor {med(hade['curtailment above floor (MWh)']):.2f} MWh. Default MOEA/D: cost gap "
                  f"{med(moead['cost gap (%)']):.2f}%, HV {med(moead['HV']):.3f}.", '',
                  '| Algorithm | Setting | Cost gap | HV | Curtailment above floor (MWh) | Infeasible |', '|---|---|---|---|---|---|']
        vals = {}
        for alg in GRID:
            for p in GRID[alg]:
                r = data['runs'][f'{case}|{alg}|{tag(p)}']
                v = values([r[str(i)] for i in RUNS], ideal, span)
                vals[alg, tag(p)] = v
                res['grid'][f'{alg}|{tag(p)}'] = {m: med(v[m]) for m in METRICS}
                mark = ' (default)' if p == DEFAULT[alg] else ''
                lines.append(f"| {alg} | {tag(p)}{mark} | {med(v['cost gap (%)']):.2f}% | {med(v['HV']):.3f} | "
                             f"{med(v['curtailment above floor (MWh)']):.2f} | {v['infeasible']} |")
            best = max(GRID[alg], key=lambda p: (med(vals[alg, tag(p)]['HV']), -med(vals[alg, tag(p)]['cost gap (%)'])))
            res['best'][alg] = tag(best)
        lines += ['', f"Best settings: MOPSO {res['best']['MOPSO']}; NSGA-II {res['best']['NSGA-II']}.", '',
                  '| Comparison | Metric | Median first | Median second | p (Holm) | Significant | Cliff\'s delta | Better |', '|---|' + '---|' * 7]
        for m, higher in METRICS.items():
            for label, pairs in (('vs_hade', [(f'best {a} vs default HADE-NS', vals[a, res['best'][a]][m], hade[m]) for a in GRID]),
                                 ('vs_default', [(f'best {a} vs default {a}', vals[a, res['best'][a]][m], vals[a, tag(DEFAULT[a])][m]) for a in GRID])):
                raw = [test(x, y, higher) for _, x, y in pairs]
                adj = holm(np.array([r[0] for r in raw]))
                for (name, x, y), (p, d, b), pa in zip(pairs, raw, adj):
                    res['tests_' + label][f'{name}|{m}'] = {'p_holm': float(pa), 'sig': bool(pa < 0.05), 'delta': d, 'better': b,
                                                            'median_first': med(x), 'median_second': med(y)}
                    better = 'tie' if b == 'tie' else (name.split(' vs ')[0] if b == 'first' else name.split(' vs ')[1])
                    lines.append(f"| {name} | {m} | {fm(m, med(x))} | {fm(m, med(y))} | {pa:.4f} | {'yes' if pa < 0.05 else 'no'} | "
                                 f"{d:+.2f} ({magnitude(d)}) | {better} |")
        lines.append('')
        res['hade'] = {m: med(hade[m]) for m in METRICS}
        res['moead'] = {m: med(moead[m]) for m in METRICS}
        out['cases'][case] = res
    with open(os.path.join(OUT, 'param_check.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'param_check.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
