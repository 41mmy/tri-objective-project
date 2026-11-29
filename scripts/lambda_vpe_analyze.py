#!/usr/bin/env python3
"""
Price encoding on the valve-point variant against the valve-point pilot runs (original encoding), same seeds.
Usage: python scripts/lambda_vpe_analyze.py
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
from metrics import ALGORITHMS, cliffs_delta, compare, holm, hv3d, igd_plus, magnitude, rank

OUT = os.path.join(ROOT, 'results', 'lambda_vpe_pilot')
GROUPS = ['Low (30%)|Deterministic', 'High (50%)|Deterministic', 'Ultra-High (70%)|Deterministic']
REF, FEAS_TOL, N = 1.1, 1e-2, 10
METRICS = {'cost above lower bound (%)': False, 'cost above best known (%)': False, 'emission gap (%)': False,
           'curtailment above floor (MWh)': False, 'HV': True, 'IGD+': False}
COLOR = {'HADE-NS': '#eb6834', 'NSGA-II': '#8e44ad', 'MOPSO': '#1baa7c', 'MOEA/D': '#2a78d6'}


def load(*path):
    with open(os.path.join(ROOT, 'results', *path)) as fh:
        return json.load(fh)


def nondominated(F):
    dom = np.all(F[:, None, :] <= F[None, :, :], axis=2) & np.any(F[:, None, :] < F[None, :, :], axis=2)
    return F[~dom.any(axis=0)]


def feasible(r):
    fr, cv = np.array(r['front']).reshape(-1, 3), np.array(r['cv'])
    return fr[cv <= FEAS_TOL], int(np.sum(cv > FEAS_TOL))


def main():
    pilot, refs = load('valve_point_pilot_30.json'), load('valve_point_pilot', 'references_30.json')
    new = load('lambda_vpe_pilot', 'fronts_lambda_vpe_30_10seeds.json')
    med = lambda x: float(np.median(x))
    fm = lambda m, x: f'{x:.3f}' if m in ('HV', 'IGD+') else f'{x:.2f}'
    out = {'emission_scale_s': new['emission_scale_s'], 'groups': {}}
    lines = ['# Price encoding on the valve-point variant: IEEE 30-bus, deterministic, 10 seeds', '',
             'Valve-point coefficients are SYNTHETIC (simulation/valve_point_data.py). The decoder uses the quadratic cost and '
             'emission coefficients only; the valve-point term is added by evaluate(), so the decoder no longer gives the '
             'least-cost output of each hour.',
             'Compared with the valve-point pilot runs in the original encoding on the same seeds (results/valve_point_pilot_30.json).',
             f"Emission scale s = {new['emission_scale_s']:.1f} $/t, from the coefficients only.", '',
             'References: there is no exact optimum for this variant. Lower bound = convex QP optimum (the valve-point term is not '
             'negative). Best known cost = the lowest of the pilot\'s multistart local search and every run of either encoding.',
             'HV: frame of the valve-point pilot (ideal = lower bound, exact minimum emission, exact curtailment floor; nadir = worst '
             'point of the pilot runs; reference point 1.1), so the original-encoding values equal the pilot\'s.',
             'IGD+: against the best-known front = nondominated points of both sets of runs, the pilot\'s epsilon-constraint points '
             'and its local-search points. This front is larger than the pilot\'s, so IGD+ values differ from the pilot report.',
             'Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff\'s delta.', '']
    keep = {}
    for group in GROUPS:
        R = refs['groups'][group]
        orig_f = {a: [feasible(r) for r in pilot[f'{group}|{a}'][:N]] for a in ALGORITHMS}
        price_f = {}
        for a in ALGORITHMS:
            pr = new['runs'][f'{group}|{a}']
            assert [pr[str(i)]['seed'] for i in range(N)] == [r['seed'] for r in pilot[f'{group}|{a}'][:N]]
            price_f[a] = [feasible(pr[str(i)]) for i in range(N)]
        pilot_pts = np.vstack([f for a in ALGORITHMS for f, _ in orig_f[a] if len(f)])
        new_pts = np.vstack([f for a in ALGORITHMS for f, _ in price_f[a] if len(f)])
        lb = R['lower_bound_cost']
        ideal = np.array([lb, R['min_emission'], R['curtailment_floor']])
        span = np.where(pilot_pts.max(axis=0) - ideal > 0, pilot_pts.max(axis=0) - ideal, 1.0)
        best_known = min(R['upper_bound_local_search'], pilot_pts[:, 0].min(), new_pts[:, 0].min())
        ref_front = nondominated(np.vstack([pilot_pts, new_pts, np.array(R['eps_points_vpe']), np.array(R['local_points_vpe'])]))
        r_ideal = ref_front.min(axis=0)
        r_span = ref_front.max(axis=0) - r_ideal
        r_span[2] = R['re_energy']
        r_span = np.where(r_span > 0, r_span, 1.0)
        ref_n = (ref_front - r_ideal) / r_span

        def values(fronts, runs):
            v = {m: [] for m in METRICS}
            v.update({'archive': [len(f) for f, _ in fronts], 'infeasible points': sum(b for _, b in fronts),
                      'feasible runs': sum(len(f) > 0 for f, _ in fronts), 'evaluations': [r['nfe'] for r in runs],
                      'time': [r['time'] for r in runs], 'fronts': [f for f, _ in fronts]})
            for f, _ in fronts:
                v['cost above lower bound (%)'].append(100 * (f[:, 0].min() / lb - 1))
                v['cost above best known (%)'].append(100 * (f[:, 0].min() / best_known - 1))
                v['emission gap (%)'].append(100 * (f[:, 1].min() / ideal[1] - 1))
                v['curtailment above floor (MWh)'].append(f[:, 2].min() - ideal[2])
                v['HV'].append(hv3d((f - ideal) / span, np.full(3, REF)))
                v['IGD+'].append(igd_plus((f - r_ideal) / r_span, ref_n))
            return v

        price = {a: values(price_f[a], [new['runs'][f'{group}|{a}'][str(i)] for i in range(N)]) for a in ALGORITHMS}
        orig = {a: values(orig_f[a], pilot[f'{group}|{a}'][:N]) for a in ALGORITHMS}
        keep[group] = (R, price, orig, best_known)
        source = ('pilot local search' if best_known == R['upper_bound_local_search'] else
                  'a price-encoding run' if best_known == new_pts[:, 0].min() else 'an original-encoding run')
        go = {'lower_bound_cost': lb, 'local_search_cost': R['upper_bound_local_search'], 'best_known_cost': float(best_known),
              'best_known_source': source, 'lowest_cost_price_runs': float(new_pts[:, 0].min()),
              'lowest_cost_original_runs': float(pilot_pts[:, 0].min()),
              'price_runs_below_local_search': int(sum(f[:, 0].min() < R['upper_bound_local_search'] for a in ALGORITHMS for f, _ in price_f[a])),
              'medians': {}, 'ranking': {}, 'encoding_tests': {}, 'algorithm_tests_price': {}}
        lines += [f'## {group}', '',
                  f"Lower bound {lb:,.1f}; pilot local search {R['upper_bound_local_search']:,.1f}; lowest cost of any price-encoding run "
                  f"{new_pts[:, 0].min():,.1f}; lowest cost of any original-encoding run {pilot_pts[:, 0].min():,.1f}. "
                  f"Best known cost {best_known:,.1f} ({source}); bracket to the lower bound {100 * (best_known / lb - 1):.2f}%. "
                  f"Price-encoding runs below the local-search cost: {go['price_runs_below_local_search']} of 40.", '',
                  '### Medians over 10 seeds', '',
                  '| Algorithm | Encoding | ' + ' | '.join(METRICS) + ' | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |',
                  '|---|---|' + '---|' * (len(METRICS) + 5)]
        for a in ALGORITHMS:
            for enc, v in (('price', price[a]), ('original', orig[a])):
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

    with open(os.path.join(OUT, 'lambda_vpe_10seeds.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')
    with open(os.path.join(OUT, 'lambda_vpe_10seeds.json'), 'w') as fh:
        json.dump(out, fh, indent=1)

    fig, axes = plt.subplots(2, 3, figsize=(17, 9.5))
    for j, group in enumerate(GROUPS):
        R, price, orig, best_known = keep[group]
        eps = np.array(R['eps_points_vpe'])
        eps = eps[np.argsort(eps[:, 0])]
        loc = np.array(R['local_points_vpe'])
        for i, (src, title) in enumerate([(price, 'price encoding'), (orig, 'original encoding (valve-point pilot)')]):
            ax = axes[i, j]
            ax.plot(eps[:, 0], eps[:, 1], '-', color='#888888', lw=1.2, label='Convex-front points with valve-point cost')
            ax.scatter(loc[:, 0], loc[:, 1], marker='x', s=28, color='k', label='Pilot local search')
            for a in ALGORITHMS:
                for k, fr in enumerate(src[a]['fronts']):
                    ax.scatter(fr[:, 0], fr[:, 1], s=5, alpha=0.35, color=COLOR[a], label=a if k == 0 else None)
            ax.axvline(R['lower_bound_cost'], color='grey', ls=':', lw=1)
            ax.set_title(f"{group.split('|')[0]} RE, valve-point: {title}", fontsize=10)
            ax.set_xlabel('Cost ($/day)'), ax.set_ylabel('CO2 emission (t/day)')
            ax.grid(alpha=0.3), ax.legend(fontsize=7)
        lims = [axes[0, j].get_xlim(), axes[1, j].get_xlim()]
        for i in range(2):
            axes[i, j].set_xlim(min(l[0] for l in lims), max(l[1] for l in lims))
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'fronts_lambda_vpe.png'), dpi=180)

    for group in GROUPS:
        go = out['groups'][group]
        print(group, {k: (round(v, 1) if isinstance(v, float) else v) for k, v in go.items() if not isinstance(v, dict)})
        for k, v in go['medians'].items():
            print(f"  {k:20s} " + '  '.join(f"{m.split(' (')[0]} {v[m]:.3f}" for m in METRICS))
        for m in METRICS:
            print(f"  rank {m}: price {' > '.join(go['ranking'][m]['price'])} | original {' > '.join(go['ranking'][m]['original'])}")
            print("     encoding effect: " + ', '.join(f"{a} {t['better']}{'*' if t['sig_holm'] else ''}" for a, t in go['encoding_tests'][m].items()))
            print("     pairs: " + '; '.join(f"{p.replace(' vs ', '/')}: {t['favors']}{'*' if t['sig_holm'] else ''}" for p, t in go['algorithm_tests_price'][m].items()))


if __name__ == '__main__':
    main()
