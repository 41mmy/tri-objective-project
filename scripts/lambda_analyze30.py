#!/usr/bin/env python3
"""
Price encoding, 30 seeds, against the saved v2 runs of the main study (original encoding) on the same seeds.
Usage: python scripts/lambda_analyze30.py <30|118> <Deterministic|Robust>
"""
import json
import os
import sys

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, igd_plus, magnitude, rank

OUT = os.path.join(ROOT, 'results', 'lambda_pilot')
SCENARIOS = ['Low (30%)', 'High (50%)', 'Ultra-High (70%)']
REF, FEAS_TOL, N = 1.1, 1e-2, 30
RANDOM = ['Random search (price encoding)', 'Random search (original space)']
NAME = {'30': 'IEEE 30-bus', '118': 'NREL-118'}


def load(path):
    with open(os.path.join(ROOT, 'results', path)) as fh:
        return json.load(fh)


def main():
    system, mode = sys.argv[1], sys.argv[2]
    GROUPS = [f'{sc}|{mode}' for sc in SCENARIOS]
    saved, cmp_ = load(f'fronts_{system}_unified_v2.json'), load(f'compare_{system}_variants.json')
    igd = load('igd_plus_30.json') if system == '30' else None
    new = load(os.path.join('lambda_pilot', f'fronts_lambda_{system}_{mode.lower()}_30seeds.json'))
    metrics = {'cost gap (%)': False, 'emission gap (%)': False, 'curtailment above floor (MWh)': False, 'HV': True}
    if igd:
        metrics['IGD+'] = False
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m in ('HV', 'IGD+') else f'{x:.2f}'
    out = {'system': system, 'mode': mode, 'n_seeds': N, 'emission_scale_s': new['emission_scale_s'], 'groups': {}}
    lines = [f'# Price encoding: {NAME[system]}, {mode} mode, 30 seeds', '',
             f'Same seeds (runs 0-29) and budget as the saved v2 {mode} runs of the main study (original encoding).',
             f"Emission scale s = {new['emission_scale_s']:.2f} $/t, from the coefficients only.",
             'HV: frame of the main study (reference point 1.1).' + (' IGD+: exact front of results/igd_plus_30.json.' if igd else ' No IGD+ for this system.'),
             'Tests: two-sided Mann-Whitney U, n = 30 per sample, Holm correction within each table block; Cliff\'s delta.', '']
    lowest = [np.inf, np.inf, np.inf]
    for group in GROUPS:
        g = cmp_['groups'][group]
        ideal, nadir = np.array(g['ideal']), np.array(g['nadir'])
        span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
        if igd:
            exact = np.array(igd['groups'][group]['exact_front'])
            e_ideal, e_span = exact.min(axis=0), np.array(igd['groups'][group]['normalisation_span'])
            exact_n = (exact - e_ideal) / e_span

        def values(runs, track=False):
            v = {m: [] for m in metrics}
            v.update({'archive': [], 'evaluations': [], 'time': [], 'infeasible points': 0, 'feasible runs': 0})
            for r in runs:
                fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
                v['infeasible points'] += int(np.sum(cv > FEAS_TOL))
                fr = fr[cv <= FEAS_TOL]
                v['archive'].append(len(fr)), v['evaluations'].append(r['nfe']), v['time'].append(r['time'])
                if not len(fr):
                    for m, higher in metrics.items():
                        v[m].append(0.0 if higher else np.inf)
                    continue
                v['feasible runs'] += 1
                gaps = [fr[:, 0].min() / ideal[0] - 1, fr[:, 1].min() / ideal[1] - 1, fr[:, 2].min() - ideal[2]]
                if track:
                    for i in range(3):
                        lowest[i] = min(lowest[i], gaps[i])
                v['cost gap (%)'].append(100 * gaps[0])
                v['emission gap (%)'].append(100 * gaps[1])
                v['curtailment above floor (MWh)'].append(gaps[2])
                v['HV'].append(hv3d((fr - ideal) / span, np.full(3, REF)))
                if igd:
                    v['IGD+'].append(igd_plus((fr - e_ideal) / e_span, exact_n))
            return v

        price, orig, rnd = {}, {}, {}
        for a in ALGORITHMS:
            pr = new['runs'][f'{group}|{a} (price encoding)']
            sv = saved[f'{group}|{a}'][:N]
            assert [pr[str(i)]['seed'] for i in range(N)] == [r['seed'] for r in sv]
            price[a], orig[a] = values([pr[str(i)] for i in range(N)], track=True), values(sv)
        for label in RANDOM:
            rr = new['runs'][f'{group}|{label}']
            rnd[label] = values([rr[str(i)] for i in range(N)], track=True)

        go = {'medians': {}, 'ranking': {}, 'encoding_tests': {}, 'algorithm_tests_price': {}, 'feasible': {}}
        lines += [f'## {group}', '', f'Exact optimum: cost {ideal[0]:,.2f}, emission {ideal[1]:,.3f}, curtailment floor {ideal[2]:,.2f}.', '',
                  '### Medians over 30 seeds', '',
                  '| Algorithm | Encoding | ' + ' | '.join(metrics) + ' | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |',
                  '|---|---|' + '---|' * (len(metrics) + 5)]
        table = [(a, e, src[a]) for a in ALGORITHMS for e, src in (('price', price), ('original', orig))]
        table += [('Random search', 'price', rnd[RANDOM[0]]), ('Random search', 'original', rnd[RANDOM[1]])]
        for a, enc, v in table:
            go['medians'][f'{a}|{enc}'] = {m: med(v[m]) for m in metrics}
            go['feasible'][f'{a}|{enc}'] = [v['feasible runs'], v['infeasible points']]
            lines.append(f'| {a} | {enc} | ' + ' | '.join(fm(m, med(v[m])) for m in metrics)
                         + f" | {med(v['archive']):.0f} | {med(v['evaluations']):.0f} | {med(v['time']):.0f} | "
                           f"{v['feasible runs']}/{N} | {v['infeasible points']} |")

        lines += ['', '### Ranking of the four algorithms (best first, by median)', '', '| Metric | Price encoding | Original encoding |', '|---|---|---|']
        for m, higher in metrics.items():
            rp = rank({a: med(price[a][m]) for a in ALGORITHMS}, higher)
            ro = rank({a: med(orig[a][m]) for a in ALGORITHMS}, higher)
            go['ranking'][m] = {'price': rp, 'original': ro}
            lines.append(f"| {m} | {' > '.join(rp)} | {' > '.join(ro)} |")

        lines += ['', '### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)', '',
                  '| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff\'s delta | Better |', '|---|' + '---|' * 8]
        for m, higher in metrics.items():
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
        for m, higher in metrics.items():
            t = compare({a: price[a][m] for a in ALGORITHMS}, higher)
            go['algorithm_tests_price'][m] = t
            for pair, r in t.items():
                lines.append(f"| {m} | {pair} | {r['p']:.4f} | {r['p_holm']:.4f} | {'yes' if r['sig_holm'] else 'no'} | "
                             f"{r['cliffs_delta']:+.2f} ({r['magnitude']}) | {r['favors']} |")
        lines.append('')
        out['groups'][group] = go

    out['closest_to_optimum'] = {'cost_gap_relative': float(lowest[0]), 'emission_gap_relative': float(lowest[1]),
                                 'curtailment_excess_mwh': float(lowest[2])}
    with open(os.path.join(OUT, f'lambda_{system}_{mode.lower()}_30seeds.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, f'lambda_{system}_{mode.lower()}_30seeds.json'), 'w') as fh:
        json.dump(out, fh, indent=1)

    print(NAME[system], mode, 'smallest gaps over all new runs (cost, emission relative; curtailment MWh):', lowest)
    for group in GROUPS:
        go = out['groups'][group]
        print(group)
        for k, v in go['medians'].items():
            print(f"  {k:26s} " + '  '.join(f"{m.split(' (')[0]} {v[m]:.3f}" for m in metrics) + f"   feasible/infeasible pts {go['feasible'][k]}")
        for m in metrics:
            print(f"  rank {m}: price {' > '.join(go['ranking'][m]['price'])} | original {' > '.join(go['ranking'][m]['original'])}")
            print("     encoding effect: " + ', '.join(f"{a} {t['better']}{'*' if t['sig_holm'] else ''}" for a, t in go['encoding_tests'][m].items()))
            print("     pairs: " + '; '.join(f"{p.replace(' vs ', '/')}: {t['favors']}{'*' if t['sig_holm'] else ''}" for p, t in go['algorithm_tests_price'][m].items()))


if __name__ == '__main__':
    main()
