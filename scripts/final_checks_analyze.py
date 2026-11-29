#!/usr/bin/env python3
"""
Analysis of the two closing checks: tuned NSGA-II on fresh seeds, and NREL-118 70% with the battery.
Usage: python scripts/final_checks_analyze.py
"""
import json
import os
import sys

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, magnitude, rank
from param_check_analyze import frame

OUT = os.path.join(ROOT, 'results', 'final_checks')
GROUP, REF, FEAS_TOL = 'Ultra-High (70%)|Deterministic', 1.1, 1e-2
M3 = {'cost gap (%)': False, 'HV': True, 'curtailment above floor (MWh)': False}


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def values(runs, ideal, span, extra=False):
    v = {m: [] for m in M3}
    v.update({'lowest cost ($)': [], 'lowest curtailment (MWh)': [], 'emission gap (%)': [], 'infeasible': 0})
    for r in runs:
        fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
        v['infeasible'] += int(np.sum(cv > FEAS_TOL)) + int(np.sum(cv <= FEAS_TOL) == 0)
        fr = fr[cv <= FEAS_TOL]
        v['cost gap (%)'].append(100 * (fr[:, 0].min() / ideal[0] - 1))
        v['HV'].append(hv3d((fr - ideal) / span, np.full(3, REF)))
        v['curtailment above floor (MWh)'].append(fr[:, 2].min() - ideal[2])
        v['lowest cost ($)'].append(fr[:, 0].min())
        v['lowest curtailment (MWh)'].append(fr[:, 2].min())
        v['emission gap (%)'].append(100 * (fr[:, 1].min() / ideal[1] - 1))
    return v


def mw(x, y, higher):
    p = mannwhitneyu(x, y, alternative='two-sided')[1]
    d = cliffs_delta(x, y)
    return p, d, ('tie' if d == 0 else ('first' if (d > 0) == higher else 'second'))


def main():
    data = load('final_checks', 'fronts_final_checks.json')
    pc = load('param_check', 'fronts_param_check.json')['runs']
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m.startswith('HV') else (f'{x:,.0f}' if '$' in m else f'{x:.2f}')
    out = {'check1': {}, 'check2': {}}
    L = ['# Closing checks', '',
         '## Check 1: tuned NSGA-II on fresh seeds', '',
         'The best NSGA-II setting of the parameter check was chosen on runs 0-9. Here it is run on runs 10-29 (20 fresh seeds) and '
         'compared with default HADE-NS on the same seeds. Price encoding, deterministic, 70% RE. HV frames as in the parameter check. '
         'Two-sided Mann-Whitney U, n = 20, Holm over the three cases for each metric.', '',
         '| Case | Tuned setting | Metric | Tuned NSGA-II, runs 0-9 | Tuned NSGA-II, runs 10-29 | Default HADE-NS, runs 10-29 | p (Holm) | Significant | Cliff\'s delta | Better |',
         '|---|---|---|---|---|---|---|---|---|---|']
    cases = list(data['best_nsga2'])
    lam = {s: load('lambda_pilot', f'fronts_lambda_{s}_deterministic_30seeds.json')['runs'] for s in ('30', '118')}
    rows = {}
    for case in cases:
        ideal, span = frame(case)
        tuned = values([data['runs'][f'1|{case}|NSGA-II tuned'][str(i)] for i in range(10, 30)], ideal, span)
        if 'battery' in case:
            hade = values([data['runs'][f'1|{case}|HADE-NS default'][str(i)] for i in range(10, 30)], ideal, span)
        else:
            s = '118' if 'NREL' in case else '30'
            hade = values([lam[s][f'{GROUP}|HADE-NS (price encoding)'][str(i)] for i in range(10, 30)], ideal, span)
        p = data['best_nsga2'][case]
        tag = f"eta_c={p['eta_c']}, eta_m={p['eta_m']}, pm={'1/D' if p['pm'] is None else p['pm']}"
        first = values([pc[f'{case}|NSGA-II|{tag}'][str(i)] for i in range(10)], ideal, span)
        rows[case] = (tag, tuned, hade, first)
    for m, higher in M3.items():
        raw = [mw(rows[c][1][m], rows[c][2][m], higher) for c in cases]
        adj = holm(np.array([r[0] for r in raw]))
        for c, (p, d, b), pa in zip(cases, raw, adj):
            tag, tuned, hade, first = rows[c]
            better = {'first': 'tuned NSGA-II', 'second': 'default HADE-NS', 'tie': 'tie'}[b]
            out['check1'][f'{c}|{m}'] = {'tuned_0_9': med(first[m]), 'tuned_10_29': med(tuned[m]), 'hade_10_29': med(hade[m]),
                                         'p_holm': float(pa), 'sig': bool(pa < 0.05), 'delta': d, 'better': better}
            L.append(f"| {c} | {tag} | {m} | {fm(m, med(first[m]))} | {fm(m, med(tuned[m]))} | {fm(m, med(hade[m]))} | {pa:.4f} | "
                     f"{'yes' if pa < 0.05 else 'no'} | {d:+.2f} ({magnitude(d)}) | {better} |")
    L.append(f"\nInfeasible archive points or runs: {sum(rows[c][1]['infeasible'] + rows[c][2]['infeasible'] for c in cases)}.")

    # check 2
    saved = load('fronts_118_unified_v2.json')
    ideal_plain = np.array(load('compare_118_variants.json')['groups'][GROUP]['ideal'])
    ex = data['exact_118_battery']
    ideal_batt = np.array([ex['cost']['exact'], ex['emission']['exact'], ex['curtailment']['exact']])
    configs = ['original', 'original + battery', 'price', 'price + battery']
    runs = {}
    for a in ALGORITHMS:
        runs['original', a] = saved[f'{GROUP}|{a}'][:10]
        runs['price', a] = [lam['118'][f'{GROUP}|{a} (price encoding)'][str(i)] for i in range(10)]
        for c in ('original + battery', 'price + battery'):
            runs[c, a] = [data['runs'][f'2|NREL-118 70%|{c}|{a}'][str(i)] for i in range(10)]
        assert len({tuple(r['seed'] for r in runs[c, a]) for c in configs}) == 1
    pts = np.vstack([np.array(r['front']).reshape(-1, 3)[np.array(r['cv']) <= FEAS_TOL] for v in runs.values() for r in v])
    ideal_c = np.minimum(ideal_plain, ideal_batt)
    span_c = pts.max(axis=0) - ideal_c
    vals = {}
    for (c, a), rs in runs.items():
        v = values(rs, ideal_batt if 'battery' in c else ideal_plain, span_c)
        v['HV'] = [hv3d((np.array(r['front']).reshape(-1, 3)[np.array(r['cv']) <= FEAS_TOL] - ideal_c) / span_c, np.full(3, REF)) for r in rs]
        vals[c, a] = v
    MET = {'cost gap (%)': False, 'lowest cost ($)': False, 'emission gap (%)': False, 'curtailment above floor (MWh)': False,
           'lowest curtailment (MWh)': False, 'HV': True}
    L += ['', '## Check 2: NREL-118 70% with the battery', '',
          f"Battery {data['storage_118']['p_s']:,.1f} MW / {data['storage_118']['e_max']:,.1f} MWh (10% of peak demand, 4 h), 90% round trip, "
          'as on the IEEE 30-bus system. Runs 0-9, deterministic, four algorithms at default settings. Gaps against the optimum of the same '
          'configuration; HV in one frame for all four configurations.', '',
          f"Exact optimum without the battery: cost {ideal_plain[0]:,.0f}, emission {ideal_plain[1]:,.1f}, curtailment floor {ideal_plain[2]:,.1f} MWh. "
          f"With the battery: cost {ideal_batt[0]:,.0f} ({100 * (1 - ideal_batt[0] / ideal_plain[0]):.2f}% lower), emission {ideal_batt[1]:,.1f}, "
          f"floor {ideal_batt[2]:,.1f} MWh.",
          f"Construction in the price + battery encoding (prices matched to the optimum's thermal totals, storage of the optimum): cost "
          f"{ex['cost']['construction']:,.0f} ({100 * (ex['cost']['construction'] / ex['cost']['exact'] - 1):.3f}% above), emission "
          f"{100 * (ex['emission']['construction'] / ex['emission']['exact'] - 1):.3f}% above, curtailment {ex['curtailment']['construction']:,.1f} MWh "
          f"(exact {ex['curtailment']['exact']:,.1f}).", '',
          f"Infeasible archive points or runs: {sum(vals[k]['infeasible'] for k in vals)}.", '',
          '### Medians over 10 seeds', '', '| Algorithm | Configuration | ' + ' | '.join(MET) + ' |', '|---|---|' + '---|' * len(MET)]
    for a in ALGORITHMS:
        for c in configs:
            out['check2'][f'{a}|{c}'] = {m: med(vals[c, a][m]) for m in MET}
            L.append(f'| {a} | {c} | ' + ' | '.join(fm(m, med(vals[c, a][m])) for m in MET) + ' |')
    for title, x, y in (('Battery effect under the price encoding', 'price + battery', 'price'),
                        ('Battery effect under the original encoding', 'original + battery', 'original'),
                        ('Encoding effect with the battery', 'price + battery', 'original + battery')):
        L += ['', f'### {title}: {x} against {y} (Holm over the 4 algorithms)', '',
              '| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Better |', '|---|' + '---|' * 6]
        for m, higher in MET.items():
            raw = [mw(vals[x, a][m], vals[y, a][m], higher) for a in ALGORITHMS]
            adj = holm(np.array([r[0] for r in raw]))
            for a, (p, d, b), pa in zip(ALGORITHMS, raw, adj):
                better = {'first': x, 'second': y, 'tie': 'tie'}[b]
                out['check2'][f'{title}|{a}|{m}'] = {'p_holm': float(pa), 'sig': bool(pa < 0.05), 'better': better}
                L.append(f"| {m} | {a} | {fm(m, med(vals[x, a][m]))} | {fm(m, med(vals[y, a][m]))} | {pa:.4f} | {'yes' if pa < 0.05 else 'no'} | {better} |")
    L += ['', '### Ranking (best first, by median)', '', '| Metric | ' + ' | '.join(configs) + ' |', '|---|' + '---|' * 4]
    for m, higher in MET.items():
        L.append(f'| {m} | ' + ' | '.join(' > '.join(rank({a: med(vals[c, a][m]) for a in ALGORITHMS}, higher)) for c in configs) + ' |')
    L += ['', '### Algorithm against algorithm, price + battery (Holm over the 6 pairs)', '',
          '| Metric | Pair | p (Holm) | Significant | Favours |', '|---|---|---|---|---|']
    for m in ('cost gap (%)', 'curtailment above floor (MWh)', 'HV'):
        for pair, r in compare({a: vals['price + battery', a][m] for a in ALGORITHMS}, MET[m]).items():
            L.append(f"| {m} | {pair} | {r['p_holm']:.4f} | {'yes' if r['sig_holm'] else 'no'} | {r['favors']} |")
    with open(os.path.join(OUT, 'final_checks.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    with open(os.path.join(OUT, 'final_checks.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
