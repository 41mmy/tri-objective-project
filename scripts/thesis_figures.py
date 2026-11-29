#!/usr/bin/env python3
"""
Thesis figures from the saved 30-seed runs (no new runs). Writes results/thesis_figures/:
  fig_price_fronts_30.png     price against original encoding, IEEE 30-bus fronts with the exact front
  fig_price_fronts_118.png    price against original encoding, NREL-118 cost against curtailment
  fig_price_hv_box_30.png     HV of each run, both encodings, IEEE 30-bus
  fig_price_hv_box_118.png    HV of each run, both encodings, NREL-118
  fig_battery_fronts.png      70% RE, four configurations (with / without battery, both encodings), both systems
  fig_network_fronts.png      DC network, both encodings, with the exact network front
  fig_network_gap_box.png     DC network, cost gap of each run, both encodings
It also recomputes the medians shown in the figures and checks them against the reported tables.
Usage: python scripts/thesis_figures.py
"""
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from metrics import hv3d

OUT = os.path.join(ROOT, 'results', 'thesis_figures')
ALGS = ['HADE-NS', 'NSGA-II', 'MOPSO', 'MOEA/D']
DRAW = ['NSGA-II', 'MOPSO', 'MOEA/D', 'HADE-NS']          # HADE-NS drawn last (on top)
COLOR = {'HADE-NS': '#eb6834', 'NSGA-II': '#8e44ad', 'MOPSO': '#1baa7c', 'MOEA/D': '#2a78d6'}
SC = ['Low (30%)', 'High (50%)', 'Ultra-High (70%)']
REF, TOL, N = 1.1, 1e-2, 30
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 10})


def load(*p):
    with open(os.path.join(ROOT, 'results', *p)) as fh:
        return json.load(fh)


def feas(r):
    F = np.array(r['front']).reshape(-1, 3)
    if 'cv' not in r:
        return F
    return F[np.array(r['cv']) <= TOL]


def runs_of(d, label):
    """30 runs of one label, from a list (main study) or a dict keyed by run id."""
    v = d[label]
    rs = v[:N] if isinstance(v, list) else [v[str(i)] for i in range(N)]
    assert len(rs) == N, label
    return rs


def scatter(ax, rs, a, x, y, **kw):
    pts = np.vstack([feas(r) for r in rs])
    ax.scatter(x(pts), y(pts), s=3, alpha=0.22, color=COLOR[a], rasterized=True, **kw)


def legend_algs(ax, extra=()):
    h = [plt.Line2D([], [], ls='', marker='o', ms=5, color=COLOR[a], label=a) for a in ALGS]
    ax.legend(handles=h + list(extra), fontsize=7, loc='upper right')


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, name), dpi=200)
    plt.close(fig)
    print('wrote', name)


def check(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(f'  check {name}: recomputed {got:.4f}, reported {want:.4f} {"OK" if ok else "MISMATCH"}')
    if not ok:
        raise SystemExit(f'mismatch in {name}')


def price_fronts_30():
    saved = load('fronts_30_unified_v2.json')
    price = load('lambda_pilot', 'fronts_lambda_30_deterministic_30seeds.json')['runs']
    igd = load('igd_plus_30.json')['groups']
    fig, axes = plt.subplots(2, 3, figsize=(14, 8.4), sharex='col', sharey='col')
    for j, sc in enumerate(SC):
        g = f'{sc}|Deterministic'
        ex = np.array(igd[g]['exact_front'])
        for i, enc in enumerate(('price', 'original')):
            ax = axes[i, j]
            for a in DRAW:
                rs = runs_of(price, f'{g}|{a} (price encoding)') if enc == 'price' else runs_of(saved, f'{g}|{a}')
                scatter(ax, rs, a, lambda p: p[:, 0], lambda p: p[:, 1])
            rnd = runs_of(price, f'{g}|Random search ({"price encoding" if enc == "price" else "original space"})')
            pts = np.vstack([feas(r) for r in rnd])
            ax.scatter(pts[:, 0], pts[:, 1], s=9, marker='x', lw=0.6, color='#555555', alpha=0.6, rasterized=True)
            ax.plot(*ex[np.argsort(ex[:, 0])][:, :2].T, 'k-', lw=1.5)
            ax.set_title(f'{sc} RE: {enc} encoding')
            ax.grid(alpha=0.3)
            if i == 1:
                ax.set_xlabel('Cost ($/day)')
            if j == 0:
                ax.set_ylabel('CO$_2$ emission (t/day)')
    legend_algs(axes[0, 2], [plt.Line2D([], [], color='k', label='Exact front'),
                             plt.Line2D([], [], ls='', marker='x', color='#555555', label='Random search')])
    fig.suptitle('IEEE 30-bus, deterministic: all archive points of 30 runs per algorithm', fontsize=11)
    save(fig, 'fig_price_fronts_30.png')


def price_fronts_118():
    saved = load('fronts_118_unified_v2.json')
    price = load('lambda_pilot', 'fronts_lambda_118_deterministic_30seeds.json')['runs']
    cmp_ = load('compare_118_variants.json')['groups']
    fig, axes = plt.subplots(2, 3, figsize=(14, 8.0), sharex='col', sharey='col')
    for j, sc in enumerate(SC):
        g = f'{sc}|Deterministic'
        ideal = np.array(cmp_[g]['ideal'])
        for i, enc in enumerate(('price', 'original')):
            ax = axes[i, j]
            for a in DRAW:
                rs = runs_of(price, f'{g}|{a} (price encoding)') if enc == 'price' else runs_of(saved, f'{g}|{a}')
                scatter(ax, rs, a, lambda p: 100 * (p[:, 0] / ideal[0] - 1), lambda p: p[:, 2] - ideal[2])
            ax.scatter([0], [0], marker='*', s=150, color='k', zorder=5)
            ax.set_title(f'{sc} RE: {enc} encoding')
            ax.grid(alpha=0.3)
            if i == 1:
                ax.set_xlabel('Cost above the exact minimum (%)')
            if j == 0:
                ax.set_ylabel('Curtailment above the floor (MWh/day)')
    legend_algs(axes[0, 2], [plt.Line2D([], [], ls='', marker='*', ms=10, color='k', label='Exact optimum')])
    fig.suptitle('NREL-118, deterministic: all archive points of 30 runs per algorithm (cost against curtailment)', fontsize=11)
    save(fig, 'fig_price_fronts_118.png')


def price_hv_box(system):
    cmp_ = load(f'compare_{system}_variants.json')['groups']
    summ = {}
    fig, axes = plt.subplots(2, 3, figsize=(14, 7.6))
    for i, mode in enumerate(('Deterministic', 'Robust')):
        price = load('lambda_pilot', f'fronts_lambda_{system}_{mode.lower()}_30seeds.json')['runs']
        reported = load('lambda_pilot', f'lambda_{system}_{mode.lower()}_30seeds.json')['groups']
        for j, sc in enumerate(SC):
            g = f'{sc}|{mode}'
            G = cmp_[g]
            ideal, nadir = np.array(G['ideal']), np.array(G['nadir'])
            span = np.where(nadir - ideal > 0, nadir - ideal, 1.0)
            ax = axes[i, j]
            data, pos, cols = [], [], []
            for k, a in enumerate(ALGS):
                orig = G['variants']['unified']['algorithms'][a]['hv_runs'][:N]
                pr = [hv3d((feas(r) - ideal) / span, np.full(3, REF)) for r in runs_of(price, f'{g}|{a} (price encoding)')]
                summ[g, a] = float(np.median(pr))
                data += [orig, pr]
                pos += [3 * k + 0.6, 3 * k + 1.4]
                cols += [COLOR[a], COLOR[a]]
            bp = ax.boxplot(data, positions=pos, widths=0.65, patch_artist=True, showfliers=True,
                            medianprops={'color': 'k'}, flierprops={'markersize': 2})
            for n, (patch, c) in enumerate(zip(bp['boxes'], cols)):
                patch.set_facecolor(c)
                patch.set_alpha(0.35 if n % 2 == 0 else 0.9)
            ax.set_xticks([3 * k + 1 for k in range(4)], ALGS)
            ax.set_title(f'{sc} RE, {mode.lower()}')
            ax.set_ylabel('Hypervolume')
            ax.grid(alpha=0.3, axis='y')
            if i == 0 and j == 0:
                ax.legend(handles=[Patch(facecolor='#999999', alpha=0.35, label='original encoding'),
                                   Patch(facecolor='#999999', alpha=0.9, label='price encoding')], fontsize=7, loc='lower left')
            rep = reported[g]['medians']['HADE-NS|price']
            rep_hv = rep['HV'] if isinstance(rep, dict) else None
            if rep_hv is not None:
                check(f'{system} {g} HADE-NS price HV median', summ[g, 'HADE-NS'], rep_hv, 5e-4)
    name = 'IEEE 30-bus' if system == '30' else 'NREL-118'
    fig.suptitle(f'{name}: hypervolume of 30 runs, original (light) and price (dark) encoding; main-study frames, largest possible value 1.331',
                 fontsize=11)
    save(fig, f'fig_price_hv_box_{system}.png')


def battery_fronts():
    B = load('full_runs', 'fronts_B.json')['runs']
    ex = {'30': load('lambda_storage_pilot', 'fronts_lambda_storage_30_70_10seeds.json')['exact'],
          '118': load('final_checks', 'fronts_final_checks.json')['exact_118_battery']}
    g = 'Ultra-High (70%)|Deterministic'
    configs = ['original', 'original + battery', 'price', 'price + battery']
    fig, axes = plt.subplots(2, 4, figsize=(16, 7.6), sharey='row', sharex='row')
    for i, system in enumerate(('30', '118')):
        saved = load(f'fronts_{system}_unified_v2.json')
        price = load('lambda_pilot', f'fronts_lambda_{system}_deterministic_30seeds.json')['runs']
        plain = np.array(load(f'compare_{system}_variants.json')['groups'][g]['ideal'])
        e = ex[system]
        batt = np.array([e['cost']['exact'], max(e['curtailment']['exact'], 0.0)])
        scale = 1.0 if system == '30' else 1e-6
        for j, c in enumerate(configs):
            ax = axes[i, j]
            for a in DRAW:
                if c == 'original':
                    rs = runs_of(saved, f'{g}|{a}')
                elif c == 'price':
                    rs = runs_of(price, f'{g}|{a} (price encoding)')
                else:
                    rs = runs_of(B, f'{system}|{g}|{a}|{c}')
                scatter(ax, rs, a, lambda p: scale * p[:, 0], lambda p: p[:, 2])
            ax.scatter([scale * plain[0]], [plain[2]], marker='*', s=150, color='#888888', zorder=5)
            ax.scatter([scale * batt[0]], [batt[1]], marker='*', s=150, color='k', zorder=5)
            ax.set_title(f"{'IEEE 30-bus' if system == '30' else 'NREL-118'}: {c}")
            ax.grid(alpha=0.3)
            ax.set_xlabel('Cost ($/day)' if system == '30' else 'Cost (million $/day)')
            if j == 0:
                ax.set_ylabel('Curtailment (MWh/day)')
    legend_algs(axes[0, 0], [plt.Line2D([], [], ls='', marker='*', ms=10, color='#888888', label='Exact optimum, no battery'),
                             plt.Line2D([], [], ls='', marker='*', ms=10, color='k', label='Exact optimum, battery')])
    fig.suptitle('70% RE, deterministic: battery 10% / 4 h, all archive points of 30 runs per algorithm', fontsize=11)
    save(fig, 'fig_battery_fronts.png')


def network_runs():
    A = load('full_runs', 'fronts_A.json')['runs']
    return {(sc, a, enc): runs_of(A, f'30|{sc}|Deterministic|{a}|{enc}') for sc in SC for a in ALGS
            for enc in ('original', 'price')}


def network_fronts(R):
    ex = load('network_pilot', 'exact_network.json')['groups']
    fig, axes = plt.subplots(2, 3, figsize=(14, 8.4), sharex='col', sharey='col')
    for j, sc in enumerate(SC):
        front = np.array(ex[f'{sc}|Deterministic']['front'])
        for i, enc in enumerate(('price', 'original')):
            ax = axes[i, j]
            for a in DRAW:
                scatter(ax, R[sc, a, enc], a, lambda p: p[:, 0], lambda p: p[:, 1])
            ax.plot(*front[np.argsort(front[:, 0])][:, :2].T, 'k-', lw=1.5)
            ax.set_title(f'{sc} RE: {enc} encoding')
            ax.grid(alpha=0.3)
            if i == 1:
                ax.set_xlabel('Cost ($/day)')
            if j == 0:
                ax.set_ylabel('CO$_2$ emission (t/day)')
    legend_algs(axes[0, 2], [plt.Line2D([], [], color='k', label='Exact network front')])
    fig.suptitle('IEEE 30-bus with the DC network (losses, line limits, hub at bus 22): all archive points of 30 runs', fontsize=11)
    save(fig, 'fig_network_fronts.png')


def network_gap_box(R):
    ex = load('network_pilot', 'exact_network.json')['groups']
    rep = load('network_pilot', 'network_30seeds.json')['groups']
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2), sharey=True)
    for j, sc in enumerate(SC):
        cmin = ex[f'{sc}|Deterministic']['cost']['cost']
        ax = axes[j]
        data, pos, cols = [], [], []
        for k, a in enumerate(ALGS):
            for m, enc in enumerate(('original', 'price')):
                gaps = [100 * (feas(r)[:, 0].min() / cmin - 1) for r in R[sc, a, enc]]
                data.append(gaps)
                pos.append(3 * k + 0.6 + 0.8 * m)
                cols.append(COLOR[a])
                med = rep[f'{sc}|Deterministic']['medians'][f'{a}|{enc}']['cost gap (%)']
                check(f'network {sc} {a} {enc} cost gap median', float(np.median(gaps)), med, 5e-3)
        bp = ax.boxplot(data, positions=pos, widths=0.65, patch_artist=True, medianprops={'color': 'k'},
                        flierprops={'markersize': 2})
        for n, (patch, c) in enumerate(zip(bp['boxes'], cols)):
            patch.set_facecolor(c)
            patch.set_alpha(0.35 if n % 2 == 0 else 0.9)
        ax.set_xticks([3 * k + 1 for k in range(4)], ALGS)
        ax.set_title(f'{sc} RE')
        ax.grid(alpha=0.3, axis='y')
        if j == 0:
            ax.set_ylabel('Cost gap to the exact network optimum (%)')
            ax.legend(handles=[Patch(facecolor='#999999', alpha=0.35, label='original encoding'),
                               Patch(facecolor='#999999', alpha=0.9, label='price encoding')], fontsize=7, loc='upper right')
    fig.suptitle('IEEE 30-bus with the DC network: cost gap of 30 runs per algorithm', fontsize=11)
    save(fig, 'fig_network_gap_box.png')


def main():
    os.makedirs(OUT, exist_ok=True)
    price_fronts_30()
    price_fronts_118()
    price_hv_box('30')
    price_hv_box('118')
    battery_fronts()
    R = network_runs()
    network_fronts(R)
    network_gap_box(R)


if __name__ == '__main__':
    main()
