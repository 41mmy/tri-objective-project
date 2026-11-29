#!/usr/bin/env python3
"""
Price encoding on NREL-118, 10 seeds, against the saved v2 runs (original encoding) on the same seeds.
Usage: python scripts/lambda_analyze118.py
"""
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, magnitude, rank

OUT = os.path.join(ROOT, 'results', 'lambda_pilot')
GROUPS = ['Low (30%)|Deterministic', 'High (50%)|Deterministic', 'Ultra-High (70%)|Deterministic']
REF, FEAS_TOL, N = 1.1, 1e-2, 10
METRICS = {'cost gap (%)': False, 'emission gap (%)': False, 'curtailment above floor (MWh)': False, 'HV': True}
COLOR = {'HADE-NS': '#eb6834', 'NSGA-II': '#8e44ad', 'MOPSO': '#1baa7c', 'MOEA/D': '#2a78d6'}
RANDOM = ['Random search (price encoding)', 'Random search (original space)']


def load(path):
    with open(os.path.join(ROOT, 'results', path)) as fh:
        return json.load(fh)


def main():
    saved, cmp_ = load('fronts_118_unified_v2.json'), load('compare_118_variants.json')
    new = load(os.path.join('lambda_pilot', 'fronts_lambda_118_10seeds.json'))
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m == 'HV' else f'{x:.2f}'
    out = {'emission_scale_s': new['emission_scale_s'], 'groups': {}}
    lines = ['# Price encoding on NREL-118, 10 seeds, deterministic', '',
             'Same seeds (runs 0-9) and budget as the saved v2 runs of the main study, which use the original 1,296-variable encoding.',
             f"Emission scale s = {new['emission_scale_s']:.2f} $/t, from the coefficients only (no exact solution).",
             'HV: frame of the main study (results/compare_118_variants.json, reference point 1.1). No IGD+: the exact NREL-118 front is essentially one point.',
             'Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff\'s delta.', '']
    keep = {}
    for group in GROUPS:
        g = cmp_['groups'][group]
        ideal, nadir = np.array(g['ideal']), np.array(g['nadir'])
        span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)

        def values(runs):
            v = {m: [] for m in METRICS}
            v.update({'archive': [], 'evaluations': [], 'time': [], 'infeasible points': 0, 'feasible runs': 0, 'fronts': []})
            for r in runs:
                fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
                v['infeasible points'] += int(np.sum(cv > FEAS_TOL))
                fr = fr[cv <= FEAS_TOL]
                v['fronts'].append(fr)
                v['archive'].append(len(fr)), v['evaluations'].append(r['nfe']), v['time'].append(r['time'])
                if not len(fr):
                    v['cost gap (%)'].append(np.inf), v['emission gap (%)'].append(np.inf)
                    v['curtailment above floor (MWh)'].append(np.inf), v['HV'].append(0.0)
                    continue
                v['feasible runs'] += 1
                v['cost gap (%)'].append(100 * (fr[:, 0].min() / ideal[0] - 1))
                v['emission gap (%)'].append(100 * (fr[:, 1].min() / ideal[1] - 1))
                v['curtailment above floor (MWh)'].append(fr[:, 2].min() - ideal[2])
                v['HV'].append(hv3d((fr - ideal) / span, np.full(3, REF)))
            return v

        price, orig, rnd = {}, {}, {}
        for a in ALGORITHMS:
            pr = new['runs'][f'{group}|{a} (price encoding)']
            sv = saved[f'{group}|{a}'][:N]
            assert [pr[str(i)]['seed'] for i in range(N)] == [r['seed'] for r in sv]
            price[a], orig[a] = values([pr[str(i)] for i in range(N)]), values(sv)
        for label in RANDOM:
            rr = new['runs'][f'{group}|{label}']
            rnd[label] = values([rr[str(i)] for i in range(N)])
        keep[group] = (ideal, price, orig)

        go = {'medians': {}, 'ranking': {}, 'encoding_tests': {}, 'algorithm_tests_price': {}}
        lines += [f'## {group}', '', f'Exact optimum: cost {ideal[0]:,.0f}, emission {ideal[1]:,.1f}, curtailment floor {ideal[2]:,.1f}.', '',
                  '### Medians over 10 seeds', '',
                  '| Algorithm | Encoding | ' + ' | '.join(METRICS) + ' | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |',
                  '|---|---|' + '---|' * (len(METRICS) + 5)]
        table = [(a, e, src[a]) for a in ALGORITHMS for e, src in (('price', price), ('original', orig))]
        table += [('Random search', 'price', rnd[RANDOM[0]]), ('Random search', 'original', rnd[RANDOM[1]])]
        for a, enc, v in table:
            go['medians'][f'{a}|{enc}'] = {m: med(v[m]) for m in METRICS}
            lines.append(f'| {a} | {enc} | ' + ' | '.join(fm(m, med(v[m])) for m in METRICS)
                         + f" | {med(v['archive']):.0f} | {med(v['evaluations']):.0f} | {med(v['time']):.0f} | "
                           f"{v['feasible runs']}/{N} | {v['infeasible points']} |")

        lines += ['', '### Ranking of the four algorithms (best first, by median)', '', '| Metric | Price encoding | Original encoding |', '|---|---|---|']
        for m, higher in METRICS.items():
            rp = rank({a: med(price[a][m]) for a in ALGORITHMS}, higher)
            ro = rank({a: med(orig[a][m]) for a in ALGORITHMS}, higher)
            go['ranking'][m] = {'price': rp, 'original': ro}
            lines.append(f"| {m} | {' > '.join(rp)} | {' > '.join(ro)} |")

        lines += ['', '### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)', '',
                  '| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff\'s delta | Better |', '|---|' + '---|' * 8]
        for m, higher in METRICS.items():
            raw = [mannwhitneyu(price[a][m], orig[a][m], alternative='two-sided')[1] for a in ALGORITHMS]
            adj = holm(np.array(raw))
            go['encoding_tests'][m] = {}
            for a, p, pa in zip(ALGORITHMS, raw, adj):
                d = cliffs_delta(price[a][m], orig[a][m])
                better = 'tie' if d == 0 else ('price' if (d > 0) == higher else 'original')
                go['encoding_tests'][m][a] = {'p': float(p), 'p_holm': float(pa), 'sig_holm': bool(pa < 0.05),
                                              'cliffs_delta': d, 'magnitude': magnitude(d), 'better': better}
                lines.append(f"| {m} | {a} | {fm(m, med(price[a][m]))} | {fm(m, med(orig[a][m]))} | {p:.4f} | {pa:.4f} | "
                             f"{'yes' if pa < 0.05 else 'no'} | {d:+.2f} ({magnitude(d)}) | {better} |")

        lines += ['', '### Algorithm against algorithm, price encoding (Holm over the 6 pairs)', '',
                  '| Metric | Pair | p | p (Holm) | Significant | Cliff\'s delta | Favours |', '|---|' + '---|' * 6]
        for m, higher in METRICS.items():
            t = compare({a: price[a][m] for a in ALGORITHMS}, higher)
            go['algorithm_tests_price'][m] = t
            for pair, r in t.items():
                lines.append(f"| {m} | {pair} | {r['p']:.4f} | {r['p_holm']:.4f} | {'yes' if r['sig_holm'] else 'no'} | "
                             f"{r['cliffs_delta']:+.2f} ({r['magnitude']}) | {r['favors']} |")
        lines.append('')
        out['groups'][group] = go

    with open(os.path.join(OUT, 'lambda_118_10seeds.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'lambda_118_10seeds.json'), 'w') as fh:
        json.dump(out, fh, indent=1)

    fig, axes = plt.subplots(2, 3, figsize=(17, 9))
    for j, group in enumerate(GROUPS):
        ideal, price, orig = keep[group]
        for i, (src, title) in enumerate([(price, 'price encoding'), (orig, 'original encoding (saved v2)')]):
            ax = axes[i, j]
            for a in ALGORITHMS:
                for k, fr in enumerate(src[a]['fronts']):
                    if len(fr):
                        ax.scatter(100 * (fr[:, 0] / ideal[0] - 1), fr[:, 2] - ideal[2], s=10, alpha=0.5, color=COLOR[a],
                                   label=a if k == 0 else None)
            ax.scatter([0], [0], marker='*', s=160, color='k', label='Exact optimum', zorder=5)
            ax.set_title(f"NREL-118, {group.split('|')[0]} RE: {title}", fontsize=10)
            ax.set_xlabel('Cost above the exact minimum (%)'), ax.set_ylabel('Curtailment above the floor (MWh)')
            ax.grid(alpha=0.3), ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'fronts_lambda_118_10seeds.png'), dpi=180)

    for group in GROUPS:
        go = out['groups'][group]
        print(group)
        for k, v in go['medians'].items():
            print(f"  {k:26s} " + '  '.join(f"{m.split(' (')[0]} {v[m]:.3f}" for m in METRICS))
        for m in METRICS:
            print(f"  rank {m}: price {' > '.join(go['ranking'][m]['price'])} | original {' > '.join(go['ranking'][m]['original'])}")
            print(f"     encoding effect: " + ', '.join(f"{a} {t['better']}{'*' if t['sig_holm'] else ''}" for a, t in go['encoding_tests'][m].items()))
            print(f"     pairs: " + '; '.join(f"{p.replace(' vs ', '/')}: {t['favors']}{'*' if t['sig_holm'] else ''}" for p, t in go['algorithm_tests_price'][m].items()))


if __name__ == '__main__':
    main()
