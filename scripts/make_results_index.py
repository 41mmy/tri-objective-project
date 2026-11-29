#!/usr/bin/env python3
"""
Write results/README.md: every thesis table and figure mapped to its file, the script that makes it, the data it reads,
and the commit that last changed the file. Run after any change to the results.
Usage: python scripts/make_results_index.py
"""
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (id, content, output file, script that writes it (with arguments), data files it reads)
CHAPTERS = [
    ('Baseline: conference study, original encoding (30 seeds, both systems, both modes)', [
        ('T-B1', 'Summary table, IEEE 30-bus (HV, gaps, IGD+)', 'results/final/tables/summary_30.md', 'scripts/make_results_figures.py',
         'results/compare_30_variants.json'),
        ('T-B2', 'Summary table, NREL-118', 'results/final/tables/summary_118.md', 'scripts/make_results_figures.py', 'results/compare_118_variants.json'),
        ('T-B3', 'Statistical tests, IEEE 30-bus', 'results/final/tables/tests_30.md', 'scripts/make_results_figures.py', 'results/compare_30_variants.json'),
        ('T-B4', 'Statistical tests, NREL-118', 'results/final/tables/tests_118.md', 'scripts/make_results_figures.py', 'results/compare_118_variants.json'),
        ('T-B5', 'Budget test (x1, x4, x16 evaluations)', 'results/final/tables/budget_test.md', 'scripts/budget_test.py; scripts/make_results_figures.py',
         'results/budget_test.json'),
        ('T-B6', 'Exact optimum and gap to it, both systems', 'results/gap_to_optimum_30.json, results/gap_to_optimum_118.json',
         'scripts/gap_to_optimum.py 30 / 118', 'results/fronts_<system>_unified_v2.json'),
        ('T-B7', 'Exact IEEE 30-bus front and IGD+', 'results/igd_plus_30.json', 'scripts/exact_front_igd_30.py', 'results/fronts_30_unified_v2.json'),
        ('F-B1', 'Fronts against the exact front, IEEE 30-bus', 'results/final/figures/fronts_30.png', 'scripts/make_results_figures.py', 'results/fronts_30_unified_v2.json'),
        ('F-B2', 'Fronts by algorithm (deterministic / robust)', 'results/final/figures/fronts_30_by_algorithm_deterministic.png, results/final/figures/fronts_30_by_algorithm_robust.png',
         'scripts/make_results_figures.py', 'results/fronts_30_unified_v2.json'),
        ('F-B3', 'HV box plots', 'results/final/figures/hv_box_30.png, results/final/figures/hv_box_118.png', 'scripts/make_results_figures.py', 'results/compare_<system>_variants.json'),
        ('F-B4', 'Gap to the optimum', 'results/final/figures/gap_30.png, results/final/figures/gap_118.png', 'scripts/make_results_figures.py', 'results/gap_to_optimum_<system>.json'),
        ('F-B5', 'IGD+ box plot', 'results/final/figures/igd_box_30.png', 'scripts/make_results_figures.py', 'results/igd_plus_30.json'),
        ('F-B6', 'Budget test', 'results/final/figures/budget_test.png', 'scripts/make_results_figures.py', 'results/budget_test.json'),
        ('F-B7', 'Single-column versions of the baseline figures', 'results/final/figures/conf_fronts_30.png, results/final/figures/conf_hv_box.png, results/final/figures/conf_floor.png, results/final/figures/conf_budget.png',
         'scripts/make_conference_figures.py', 'as F-B1 to F-B6'),
        ('F-B8', 'Method block diagram and flowcharts', 'figures/fig_block_diagram.png, figures/fig_flowchart.png, figures/fig_flowchart_hade_ns.png',
         'scripts/generate_block_diagram.py; scripts/generate_flowchart.py; scripts/generate_flowchart_hade_ns.py', '-'),
    ]),
    ('Main contribution: price encoding (30 seeds, both systems, both modes)', [
        ('T-P1', 'Overview of the 30-seed study (cost gap and HV, both encodings)', 'results/lambda_pilot/SUMMARY_30SEEDS.md', 'written from T-P2', 'T-P2'),
        ('T-P2', 'Per-case tables and all tests (4 files)', 'results/lambda_pilot/lambda_30_deterministic_30seeds.md, results/lambda_pilot/lambda_30_robust_30seeds.md, results/lambda_pilot/lambda_118_deterministic_30seeds.md, results/lambda_pilot/lambda_118_robust_30seeds.md',
         'scripts/lambda_run30.py <system> <mode>; scripts/lambda_analyze30.py <system> <mode>', 'results/lambda_pilot/fronts_lambda_<system>_<mode>_30seeds.json'),
        ('T-P3', 'What the encoding can represent (construction and long search)', 'results/lambda_pilot/lambda_representable.md', 'scripts/lambda_representable.py',
         'results/lambda_pilot/lambda_<system>_<mode>_30seeds.json'),
        ('T-P4', 'Sensitivity to the emission scale s', 'results/lambda_pilot/lambda_s_sensitivity.md', 'scripts/lambda_s_sensitivity.py; scripts/lambda_s_analyze.py',
         'results/lambda_pilot/fronts_lambda_s_sensitivity.json, results/lambda_pilot/fronts_lambda_10seeds.json'),
        ('T-P5', 'Parameter check of MOPSO and NSGA-II (10 seeds, three cases)', 'results/param_check/param_check.md', 'scripts/param_check_run.py; scripts/param_check_analyze.py',
         'results/param_check/fronts_param_check.json'),
        ('T-P6', 'Tuned NSGA-II on fresh seeds (check 1)', 'results/final_checks/final_checks.md', 'scripts/final_checks_run.py; scripts/final_checks_analyze.py',
         'results/final_checks/fronts_final_checks.json'),
        ('T-P7', 'Tuned NSGA-II as a full baseline, 30 seeds, all 12 groups (part C)', 'results/full_runs/full_runs_CB.md', 'scripts/full_runs.py C; scripts/full_runs_analyze.py',
         'results/full_runs/fronts_C.json'),
        ('T-P8', 'Random-search baselines (in T-P2)', 'results/lambda_pilot/lambda_<system>_<mode>_30seeds.md', 'scripts/lambda_run30.py', 'results/lambda_pilot/fronts_lambda_<system>_<mode>_30seeds.json'),
        ('F-P1', 'Fronts, price against original encoding, IEEE 30-bus (30 seeds; replaces the 10-seed pilot figure)', 'results/thesis_figures/fig_price_fronts_30.png', 'scripts/thesis_figures.py',
         'results/lambda_pilot/fronts_lambda_30_deterministic_30seeds.json, results/fronts_30_unified_v2.json'),
        ('F-P2', 'Cost against curtailment, NREL-118 (30 seeds; replaces the 10-seed pilot figure)', 'results/thesis_figures/fig_price_fronts_118.png', 'scripts/thesis_figures.py',
         'results/lambda_pilot/fronts_lambda_118_deterministic_30seeds.json, results/fronts_118_unified_v2.json'),
        ('F-P3', 'HV box plots, price against original encoding, both systems and modes (30 seeds)', 'results/thesis_figures/fig_price_hv_box_30.png, results/thesis_figures/fig_price_hv_box_118.png', 'scripts/thesis_figures.py',
         'results/lambda_pilot/fronts_lambda_<system>_<mode>_30seeds.json, results/compare_<system>_variants.json'),
    ]),
    ('Network extension: DC losses and line limits, IEEE 30-bus (30 seeds, deterministic)', [
        ('T-N1', 'Exact network reference (least cost, emission, curtailment floor, 50-point fronts)', 'results/network_pilot/exact_network.json', 'scripts/network_exact.py',
         'simulation/network_data_30.py (MATPOWER case_ieee30 / case30)'),
        ('T-N2', 'Both encodings against the exact network reference, all tests', 'results/network_pilot/network_30seeds.md', 'scripts/full_runs.py A; scripts/network_analyze.py 30',
         'results/full_runs/fronts_A.json, results/network_pilot/exact_network.json'),
        ('T-N3', 'Report of the network extension', 'results/network_pilot/REPORT.md', '-', 'T-N1, T-N2'),
        ('F-N1', 'Network fronts, both encodings, against the exact network front (30 seeds)', 'results/thesis_figures/fig_network_fronts.png', 'scripts/thesis_figures.py',
         'results/full_runs/fronts_A.json, results/network_pilot/exact_network.json'),
        ('F-N2', 'Network cost gap box plots, both encodings (30 seeds)', 'results/thesis_figures/fig_network_gap_box.png', 'scripts/thesis_figures.py',
         'results/full_runs/fronts_A.json, results/network_pilot/exact_network.json'),
    ]),
    ('Flexibility: storage and must-run', [
        ('T-F1', 'Exact model with storage and must-run sensitivity, both systems', 'results/flexibility_pilot/exact_table.md', 'scripts/flex_exact.py', '-'),
        ('T-F2', 'Marginal value of storage energy', 'results/flexibility_pilot/marginal_value.md', 'scripts/flex_exact.py', '-'),
        ('F-F1', 'Floor reduction and cost saving against storage energy', 'results/flexibility_pilot/flex_curve.png', 'scripts/flex_exact.py', '-'),
        ('T-F3', 'Battery at 70% RE, both systems, both encodings, 30 seeds (part B)', 'results/full_runs/full_runs_CB.md', 'scripts/full_runs.py B; scripts/full_runs_analyze.py',
         'results/full_runs/fronts_B.json'),
        ('F-F2', 'Cost against curtailment of the four battery configurations, both systems (30 seeds; replaces the 10-seed pilot figure)', 'results/thesis_figures/fig_battery_fronts.png', 'scripts/thesis_figures.py',
         'results/full_runs/fronts_B.json, main-study and 30-seed price-encoding fronts'),
    ]),
    ('Appendix', [
        ('T-A1', 'Best-compromise solutions and run times (30 seeds)', 'results/bcs_runtime/bcs_runtime.md', 'scripts/bcs_runtime.py', 'saved 30-seed runs of both encodings'),
        ('T-A2', 'Valve-point pilot, original encoding (synthetic coefficients)', 'results/valve_point_pilot/SUMMARY.md', 'scripts/run_valve_point_pilot.py; scripts/analyze_valve_point_pilot.py',
         'results/valve_point_pilot_30.json, results/valve_point_pilot/references_30.json'),
        ('T-A3', 'Valve point with the price encoding (10 seeds)', 'results/lambda_vpe_pilot/lambda_vpe_10seeds.md', 'scripts/lambda_vpe_run.py; scripts/lambda_vpe_analyze.py',
         'results/lambda_vpe_pilot/fronts_lambda_vpe_30_10seeds.json'),
        ('F-A1', 'Valve-point fronts, both encodings', 'results/lambda_vpe_pilot/fronts_lambda_vpe.png', 'scripts/lambda_vpe_analyze.py', 'as T-A3'),
        ('T-A4', 'Gradient local search HADE-NS-LS (3 seeds, failed)', 'results/hybrid_pilot/smoke_table.md', 'scripts/hybrid_pilot.py; scripts/hybrid_analyze.py', 'results/hybrid_pilot/runs_A.json, runs_B.json, runs_C.json'),
        ('F-A2', 'HADE-NS-LS fronts', 'results/hybrid_pilot/fronts_smoke.png', 'scripts/hybrid_analyze.py', 'as T-A4'),
    ]),
    ('Analyses and decisions (text, not thesis tables)', [
        ('D-1', 'Final fact-checked analysis of all results', 'results/FINAL_ANALYSIS.md', '-', 'all of the above'),
        ('D-2', 'Running analysis log with corrections', 'results/lambda_pilot/FULL_ANALYSIS.md', '-', '-'),
        ('D-3', 'Pilot reports', 'results/lambda_pilot/SMOKE_REPORT.md, results/flexibility_pilot/SMOKE_REPORT.md, results/hybrid_pilot/SMOKE_REPORT.md, results/lambda_vpe_pilot/REPORT.md, results/lambda_storage_pilot/REPORT.md, results/param_check/REPORT.md, results/final_checks/REPORT.md',
         '-', '-'),
    ]),
]


def commit_of(path):
    out = subprocess.run(['git', 'log', '-1', '--format=%h', '--', path], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or 'not committed'


def main():
    missing = []
    L = ['# Results index', '',
         'Every thesis table (T) and figure (F) mapped to its file, the script that writes it, the data it reads, and the commit that last '
         'changed the file. All paths are relative to the repository root. Regenerate this file with '
         '`python scripts/make_results_index.py` after any change.', '',
         '- **Reproducibility:** every run is deterministic for a given seed (seed = run x 1000 + RE% x 10, +1 in Robust mode). Each extension '
         'was checked to reproduce saved runs bit-for-bit before it was run, and all code paths were rechecked on the merged `thesis` branch.',
         '- **Environment:** Python 3.12, numpy, scipy, cvxpy (Clarabel, HiGHS, SCIP), matplotlib; see `requirements.txt`.', '']
    for title, rows in CHAPTERS:
        L += [f'## {title}', '', '| ID | Content | File | Script | Data | Commit |', '|---|---|---|---|---|---|']
        for rid, content, files, script, data in rows:
            paths = [p.strip() for p in files.split(',')]
            commits = []
            for p in paths:
                if '<' in p:
                    commits.append('see files')
                    continue
                if not os.path.exists(os.path.join(ROOT, p)):
                    missing.append(p)
                commits.append(commit_of(p))
            fl = '<br>'.join(f'`{p}`' for p in paths)
            sc = '<br>'.join(f'`{s.strip()}`' if s.strip() not in ('-',) and not s.startswith(('written', 'as ')) else s.strip()
                             for s in script.split(';'))
            L.append(f"| {rid} | {content} | {fl} | {sc} | {data} | {', '.join(dict.fromkeys(commits))} |")
        L.append('')
    with open(os.path.join(ROOT, 'results', 'README.md'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(L) + '\n')
    print('missing files:', missing or 'none')


if __name__ == '__main__':
    main()
