#!/usr/bin/env python3
"""
Analysis of the valve-point PILOT (IEEE 30-bus, Deterministic, 10 seeds, synthetic
valve-point coefficients). Everything here is indicative only (n = 10).

Inputs : results/valve_point_pilot_30.json            (scripts/run_valve_point_pilot.py)
         results/valve_point_pilot/references_30.json (scripts/valve_point_references.py)
         results/compare_30_variants.json             (convex results, same seeds 0-9)
Outputs: results/valve_point_pilot/
           pilot_analysis.json, results_table.csv|.md, tests.md, SUMMARY.md,
           fronts.png, hv_box.png, rank_change.png, vpe_share_run0.json (cache)

References (no exact optimum exists for the non-convex cost):
  cost lower bound  = convex QP optimum (valve-point term >= 0);
  best upper bound  = min(QP solution with valve-point cost, multistart local search,
                          every pilot run);
  reference front   = nondominated union of all pilot archives, the epsilon-constraint QP
                      points re-evaluated with the valve-point cost, and the local-search
                      optima. It is an APPROXIMATE reference, not an exact Pareto front.
HV frame per scenario (as in the main study): ideal = (cost lower bound, exact minimum
emission, exact curtailment floor), nadir = worst point of the pilot runs, ref = 1.1.

Usage: python scripts/analyze_valve_point_pilot.py
"""
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'simulation'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import make_results_figures as mrf  # noqa: E402  (palette, style, helpers; selects the Agg backend)
import matplotlib.pyplot as plt  # noqa: E402
from hv_common_118 import compare, hv3d, rank  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

RES = os.path.join(ROOT, 'results')
OUT = os.path.join(RES, 'valve_point_pilot')
ALGORITHMS = ['HADE-NS', 'NSGA-II', 'MOPSO', 'MOEA/D']
SCENARIOS = {'Low (30%)': 30, 'High (50%)': 50, 'Ultra-High (70%)': 70}
MODE = 'Deterministic'
FEAS_TOL, REF = 1e-2, 1.1
N_FULL = 30 * 3 * 2 * 4        # runs of a full 30-bus experiment (30 seeds, 3 scenarios, 2 modes, 4 algorithms)


def load(*parts):
    with open(os.path.join(RES, *parts)) as f:
        return json.load(f)


def nondominated(F):
    dom = np.all(F[:, None, :] <= F[None, :, :], axis=2) & np.any(F[:, None, :] < F[None, :, :], axis=2)
    return F[~dom.any(axis=0)]


def igd_plus(approx, ref):
    d = np.maximum(approx[None, :, :] - ref[:, None, :], 0.0)
    return float(np.sqrt((d ** 2).sum(axis=2)).min(axis=1).mean())


def med_iqr(v):
    v = np.asarray(v, dtype=float)
    return float(np.median(v)), float(np.percentile(v, 25)), float(np.percentile(v, 75))


def share_job(args):
    """Re-run run 0 (same seed -> same run) to read the schedules and split the cost."""
    import moeld_algorithms as A
    from moeld_systems import SYSTEMS
    from run_unified import seed_for
    alg, scenario = args
    pen = SCENARIOS[scenario]
    r = A.run('30vpe', alg, pen, False, seed_for(0, pen, False), archive_policy='v2')
    V = SYSTEMS['30vpe']
    i = int(np.argmin(r['F'][:, 0]))
    vpe = float(V.valve_point_cost(r['X'][i].reshape(1, V.N_GEN, V.HOURS))[0])
    return alg, scenario, {'min_cost': float(r['F'][i, 0]), 'valve_point_part': vpe,
                           'share_pct': 100 * vpe / float(r['F'][i, 0]), 'front': r['F'].tolist()}


def vpe_shares(pilot):
    path = os.path.join(OUT, 'vpe_share_run0.json')
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    with Pool(min(6, os.cpu_count() or 2)) as pool:
        res = pool.map(share_job, [(a, s) for s in SCENARIOS for a in ALGORITHMS])
    out = {}
    for alg, scenario, d in res:
        saved = np.array(pilot[f"{scenario}|{MODE}|{alg}"][0]['front'])
        d['reproduces_pilot_run'] = bool(saved.shape == np.array(d['front']).shape and np.array_equal(saved, np.array(d.pop('front'))))
        out[f"{scenario}|{alg}"] = d
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    pilot = load('valve_point_pilot_30.json')
    refs = load('valve_point_pilot', 'references_30.json')
    convex = load('compare_30_variants.json')
    n_runs = len(next(iter(pilot.values())))
    shares = vpe_shares(pilot)
    A = {'n_runs': n_runs, 'coefficients': refs['coefficients'], 'valve_point': refs['valve_point'], 'groups': {}}
    summary_rows, test_rows, rank_rows = [], [], []
    plot = {}

    for scenario, pen in SCENARIOS.items():
        group = f"{scenario}|{MODE}"
        R = refs['groups'][group]
        runs = {a: pilot[f"{group}|{a}"] for a in ALGORITHMS}
        fronts = {a: [np.array(r['front']).reshape(-1, 3)[np.array(r['cv']) <= FEAS_TOL] for r in runs[a]] for a in ALGORITHMS}
        allpts = np.vstack([f for a in ALGORITHMS for f in fronts[a] if len(f)])
        lb, e_star, k_floor = R['lower_bound_cost'], R['min_emission'], R['curtailment_floor']
        ub_pilot = float(allpts[:, 0].min())
        ub_candidates = {'QP solution with valve-point cost': R['upper_bound_qp_vpe'],
                         'multistart local search': R['upper_bound_local_search'], 'best pilot run': ub_pilot}
        best_ub = min(v for v in ub_candidates.values() if v is not None)
        ref_front = nondominated(np.vstack([allpts, np.array(R['eps_points_vpe']), np.array(R['local_points_vpe'])]))
        r_ideal = ref_front.min(axis=0)
        r_span = ref_front.max(axis=0) - r_ideal
        r_span[2] = R['re_energy']                     # curtailment: same convention as exact_front_igd_30.py
        r_span = np.where(r_span > 0, r_span, 1.0)
        ref_n = (ref_front - r_ideal) / r_span
        ideal = np.array([lb, e_star, k_floor])
        span = np.where(allpts.max(axis=0) - ideal > 0, allpts.max(axis=0) - ideal, 1.0)

        g = {'lower_bound_cost': lb, 'upper_bounds': ub_candidates, 'best_upper_bound': best_ub,
             'bracket_pct': 100 * (best_ub - lb) / lb, 'vpe_share_at_qp_pct': R['vpe_share_at_qp_pct'],
             'min_emission_exact': e_star, 'curtailment_floor_exact': k_floor,
             'reference_front_points': int(len(ref_front)), 'algorithms': {}}
        per_run = {}
        for a in ALGORITHMS:
            F = fronts[a]
            feas = [len(f) > 0 for f in F]
            m = {'min_cost': [f[:, 0].min() for f in F],
                 'cost_gap_lb_pct': [100 * (f[:, 0].min() / lb - 1) for f in F],
                 'cost_gap_ub_pct': [100 * (f[:, 0].min() / best_ub - 1) for f in F],
                 'emission_gap_pct': [100 * (f[:, 1].min() / e_star - 1) for f in F],
                 'curtailment_excess': [f[:, 2].min() - k_floor for f in F],
                 'hv': [hv3d((f - ideal) / span, np.full(3, REF)) for f in F],
                 'igd_plus': [igd_plus((f - r_ideal) / r_span, ref_n) for f in F],
                 'archive_size': [len(np.unique(np.round(f, 6), axis=0)) for f in F],
                 'time': [r['time'] for r in runs[a]]}
            per_run[a] = m
            entry = {'feasible_runs': int(sum(feas)), 'evaluations': sorted({r['nfe'] for r in runs[a]}),
                     'vpe_share_at_best_solution_run0_pct': shares[f"{scenario}|{a}"]['share_pct']}
            for k, v in m.items():
                med, q1, q3 = med_iqr(v)
                entry[k] = {'median': med, 'q1': q1, 'q3': q3, 'runs': [float(x) for x in v]}
            g['algorithms'][a] = entry
            summary_rows.append([mrf.SHORT[scenario], a, f"{sum(feas)}/{n_runs}",
                                 f"{entry['min_cost']['median']:,.1f}",
                                 f"{entry['cost_gap_lb_pct']['median']:.2f} [{entry['cost_gap_lb_pct']['q1']:.2f}, {entry['cost_gap_lb_pct']['q3']:.2f}]",
                                 f"{entry['cost_gap_ub_pct']['median']:.2f}", f"{entry['emission_gap_pct']['median']:.2f}",
                                 f"{entry['curtailment_excess']['median']:.1f}",
                                 f"{entry['hv']['median']:.4f} [{entry['hv']['q1']:.4f}, {entry['hv']['q3']:.4f}]",
                                 f"{entry['igd_plus']['median']:.4f}", f"{entry['archive_size']['median']:.0f}",
                                 f"{entry['time']['median']:.0f}"])

        # ranks: valve-point pilot vs convex results on the same seeds 0..n_runs-1
        cv_alg = convex['groups'][group]['variants'][convex['headline']]['algorithms']
        metrics = [('HV', 'hv', 'hv_runs', True), ('Cost gap', 'cost_gap_lb_pct', 'cost_gap_pct_runs', False),
                   ('IGD+', 'igd_plus', 'igd_plus_runs', False)]
        g['ranks'] = {}
        for label, key, ckey, higher in metrics:
            r_vpe = rank({a: float(np.median(per_run[a][key])) for a in ALGORITHMS}, higher)
            r_cvx = rank({a: float(np.median(cv_alg[a][ckey][:n_runs])) for a in ALGORITHMS}, higher)
            g['ranks'][label] = {'convex': r_cvx, 'valve_point': r_vpe}
            for a in ALGORITHMS:
                rank_rows.append([mrf.SHORT[scenario], label, a, r_cvx.index(a) + 1, r_vpe.index(a) + 1,
                                  f"{r_cvx.index(a) - r_vpe.index(a):+d}"])
            st = compare({a: np.array(per_run[a][key]) for a in ALGORITHMS}, higher)
            g.setdefault('stats', {})[label] = st
            for pair, s in st.items():
                test_rows.append([mrf.SHORT[scenario], label, pair, f"{s['p_holm']:.3g}", 'yes' if s['sig_holm'] else 'no',
                                  f"{s['cliffs_delta']:+.2f}", s['magnitude'], s['favors']])
        g['convex_same_seeds'] = {a: {'cost_gap_pct_median': float(np.median(cv_alg[a]['cost_gap_pct_runs'][:n_runs])),
                                      'min_cost_median': float(np.median(cv_alg[a]['min_cost_runs'][:n_runs]))}
                                  for a in ALGORITHMS}
        A['groups'][group] = g
        plot[scenario] = (ref_front, fronts, per_run)

    total_time = sum(r['time'] for v in pilot.values() for r in v)
    A['timing'] = {'sum_of_run_times_s': total_time, 'pilot_runs': sum(len(v) for v in pilot.values())}
    with open(os.path.join(OUT, 'pilot_analysis.json'), 'w') as f:
        json.dump(A, f, indent=1)

    mrf.write_table(summary_rows, ['Scenario', 'Algorithm', 'Feasible runs', 'Lowest cost (median)',
                                   'Cost gap vs LB % (median [IQR])', 'Cost gap vs best UB % (median)',
                                   'Emission gap % (median)', 'Curtailment above floor MWh (median)',
                                   'HV (median [IQR])', 'IGD+ vs approx. reference (median)',
                                   'Archive size (median)', 'Run time s (median)'], os.path.join(OUT, 'results_table'))
    mrf.write_table(test_rows, ['Scenario', 'Metric', 'Comparison', 'p (Holm)', 'Significant', "Cliff's delta",
                                'Magnitude', 'Favours'], os.path.join(OUT, 'tests'))
    os.remove(os.path.join(OUT, 'tests.csv'))

    # ---------- figures ----------
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.9))
    for ax, (scenario, (ref_front, fronts, per_run)) in zip(axes, plot.items()):
        rf = ref_front[np.argsort(ref_front[:, 0])]
        ax.scatter(rf[:, 0], rf[:, 1], s=7, color=mrf.MUTED, zorder=1)
        for a in ALGORITHMS:
            run = int(np.argsort(per_run[a]['igd_plus'])[len(per_run[a]['igd_plus']) // 2])
            F = fronts[a][run]
            ax.scatter(F[:, 0], F[:, 1], s=24, marker=mrf.MARKER[a], color=mrf.COLOR[a],
                       edgecolors=mrf.SURFACE, linewidths=0.7, zorder=2)
        ax.set_title(f"{mrf.SHORT[scenario]} penetration")
        ax.grid(True, axis='both')
        ax.set_xlabel('Fuel cost with valve-point effect ($/day)')
    axes[0].set_ylabel('CO₂ emission (t/day)')
    handles = [Line2D([], [], marker='o', color=mrf.MUTED, linestyle='none', markersize=4,
                      label='Approximate reference front')] + mrf.legend_handles('marker')
    mrf.finish(fig, f"Valve-point pilot (n = {n_runs}, synthetic coefficients): median run (by IGD+) of each algorithm",
               handles, os.path.join(OUT, 'fronts.png'))

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.7))
    for ax, (scenario, (_, _, per_run)) in zip(axes, plot.items()):
        mrf.box_panel(ax, {a: per_run[a]['hv'] for a in ALGORITHMS})
        ax.set_title(f"{mrf.SHORT[scenario]} penetration")
    axes[0].set_ylabel('Hypervolume (normalised, ref. 1.1)')
    mrf.finish(fig, f"Valve-point pilot (n = {n_runs}): hypervolume per run (comparable within a panel only)",
               mrf.legend_handles(), os.path.join(OUT, 'hv_box.png'))

    labels = ['HV', 'Cost gap', 'IGD+']
    fig, axes = plt.subplots(len(labels), 3, figsize=(9.5, 7), sharex=True, sharey=True)
    for r, label in enumerate(labels):
        for c, scenario in enumerate(SCENARIOS):
            ax = axes[r, c]
            rk = A['groups'][f"{scenario}|{MODE}"]['ranks'][label]
            for a in ALGORITHMS:
                y = [rk['convex'].index(a) + 1, rk['valve_point'].index(a) + 1]
                ax.plot([0, 1], y, color=mrf.COLOR[a], linewidth=2, marker=mrf.MARKER[a], markersize=7,
                        markeredgecolor=mrf.SURFACE)
            ax.set_xlim(-0.25, 1.25)
            ax.set_ylim(4.4, 0.6)
            ax.set_yticks([1, 2, 3, 4])
            ax.set_xticks([0, 1], ['Convex', 'Valve-point'])
            ax.tick_params(length=0)
            if r == 0:
                ax.set_title(f"{mrf.SHORT[scenario]} penetration")
            if c == 0:
                ax.set_ylabel(f"{label} rank (1 = best)")
    mrf.finish(fig, f"Rank of each algorithm, convex vs valve-point cost (same seeds 0-{n_runs - 1}; pilot, n = {n_runs})",
               mrf.legend_handles('marker'), os.path.join(OUT, 'rank_change.png'))

    # ---------- SUMMARY.md ----------
    L = [f"# Valve-point pilot - IEEE 30-bus, Deterministic, {n_runs} seeds", '',
         "**Pilot only.** Valve-point coefficients are **synthetic** (`simulation/valve_point_data.py`); "
         f"all statistics are indicative (n = {n_runs}). The convex results of the main study are unchanged.", '',
         "## 1. Coefficients", '',
         "`cost += sum e_i |sin(f_i (Pmin_i - P_it))|`, cost objective only.", '',
         '| Unit | 1 | 2 | 3 | 4 | 5 | 6 |', '|---|---|---|---|---|---|---|',
         '| e ($/h) | ' + ' | '.join(f"{x:g}" for x in refs['valve_point']['e']) + ' |',
         '| f (rad/MW) | ' + ' | '.join(f"{x:.4g}" for x in refs['valve_point']['f']) + ' |', '',
         "## 2. Cost references (no exact optimum exists)", '',
         '| Scenario | Lower bound (convex QP) | QP solution + valve-point | Local search (20 starts) | Best pilot run | Best upper bound | Bracket (UB-LB)/LB | Valve-point share at QP optimum |',
         '|---|---|---|---|---|---|---|---|']
    for scenario in SCENARIOS:
        g = A['groups'][f"{scenario}|{MODE}"]
        u = g['upper_bounds']
        L.append(f"| {mrf.SHORT[scenario]} | {g['lower_bound_cost']:,.1f} | {u['QP solution with valve-point cost']:,.1f} | "
                 f"{u['multistart local search']:,.1f} | {u['best pilot run']:,.1f} | {g['best_upper_bound']:,.1f} | "
                 f"{g['bracket_pct']:.2f}% | {g['vpe_share_at_qp_pct']:.1f}% |")
    L += ['', "Valve-point share of the cost at each algorithm's lowest-cost solution (run 0):", '',
          '| Scenario | ' + ' | '.join(ALGORITHMS) + ' |', '|---|---|---|---|---|']
    for scenario in SCENARIOS:
        L.append(f"| {mrf.SHORT[scenario]} | " + ' | '.join(f"{shares[f'{scenario}|{a}']['share_pct']:.1f}%" for a in ALGORITHMS) + ' |')
    L += ['', "## 3. Results per scenario and algorithm (median of the runs)", '']
    with open(os.path.join(OUT, 'results_table.md'), encoding='utf-8') as f:
        L += f.read().splitlines()
    L += ['', "The reference front for IGD+ is approximate (nondominated union of all pilot archives, epsilon-constraint "
              "QP points re-evaluated with the valve-point cost, and local-search optima).", '',
          "## 4. Rank change, convex -> valve-point (same seeds)", '',
          '| Scenario | Metric | ' + ' | '.join(ALGORITHMS) + ' |', '|---|---|---|---|---|---|']
    for scenario in SCENARIOS:
        for label in labels:
            rk = A['groups'][f"{scenario}|{MODE}"]['ranks'][label]
            L.append(f"| {mrf.SHORT[scenario]} | {label} | " + ' | '.join(
                f"{rk['convex'].index(a) + 1} -> {rk['valve_point'].index(a) + 1}" for a in ALGORITHMS) + ' |')
    L += ['', "Cost gap of the convex runs on the same seeds, for comparison (median, % above the exact optimum): " +
          '; '.join(f"{mrf.SHORT[s]}: " + ', '.join(
              f"{a} {A['groups'][f'{s}|{MODE}']['convex_same_seeds'][a]['cost_gap_pct_median']:.1f}" for a in ALGORITHMS)
              for s in SCENARIOS), '',
          f"## 5. Statistics (pilot, n = {n_runs}; indicative only)", '',
          "Two-sided Mann-Whitney U with Holm correction within each scenario and metric; full table in `tests.md`. "
          "Pairs that are NOT significant:", '']
    for scenario in SCENARIOS:
        for label in labels:
            st = A['groups'][f"{scenario}|{MODE}"]['stats'][label]
            ns = [k for k, s in st.items() if not s['sig_holm']]
            L.append(f"- {mrf.SHORT[scenario]}, {label}: {', '.join(ns) if ns else 'none'}")
    feas_total = sum(A['groups'][f"{s}|{MODE}"]['algorithms'][a]['feasible_runs'] for s in SCENARIOS for a in ALGORITHMS)
    L += ['', "## 6. Feasibility and run time", '',
          f"- Runs with a feasible solution: {feas_total}/{A['timing']['pilot_runs']}.",
          f"- Sum of single-run times in the pilot: {total_time / 60:.1f} min for {A['timing']['pilot_runs']} runs; "
          f"scaled to a full IEEE 30-bus experiment ({N_FULL} runs): {total_time / A['timing']['pilot_runs'] * N_FULL / 3600:.1f} "
          f"process-hours, i.e. about {total_time / A['timing']['pilot_runs'] * N_FULL / 3600 / 6:.1f} h wall time on 6 workers.",
          '', "Figures: `fronts.png`, `hv_box.png`, `rank_change.png`.", '']
    verdict = os.path.join(OUT, 'GO_NO_GO.md')
    if os.path.exists(verdict):
        with open(verdict, encoding='utf-8') as f:
            L += f.read().splitlines()
    with open(os.path.join(OUT, 'SUMMARY.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
