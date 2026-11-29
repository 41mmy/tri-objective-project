# Tri-Objective Dispatch with High Renewable Penetration (MOELD-RE)

Four multi-objective algorithms (HADE-NS, NSGA-II, MOPSO, MOEA/D) on a 24-hour economic load dispatch with high renewable penetration, on two test systems, measured against the exact optimum of the model. The repository holds the simulation code, the saved runs, the analysis scripts, the result tables and the figures.

## The problem

A 24-hour dispatch of thermal generators with three objectives: fuel cost ($/day), CO2 emission (t/day) and renewable curtailment (MWh/day), subject to generator limits, hourly power balance, ramp-rate limits and a 10% spinning reserve.

| | IEEE 30-bus | NREL-118 |
|---|---|---|
| Thermal units | 6 | 54 |
| Decision variables (original encoding) | 144 | 1,296 |
| Decision variables (price encoding) | 25 | 25 |
| Population / generations | 80 / 200 | 100 / 250 |
| Evaluations per run | 16,080 | 25,100 |

Scenarios: renewable capacity of 30%, 50% and 70% of peak demand (60% wind, 40% solar), each in a Deterministic mode and a Robust mode (the 6 highest-renewable hours derated by 15%). Main results use 30 seeds per configuration.

## Method

- **One implementation per algorithm**, used unchanged on both systems and in every experiment (`simulation/moeld_algorithms.py`), with the same repair operator, archive rule, seeds (`seed = run * 1000 + RE% * 10 + 1 if Robust`) and evaluation budget.
- **Exact reference**: the model is convex, so its optimum is solved by quadratic programming (cvxpy + Clarabel), the IEEE 30-bus Pareto front by the epsilon-constraint method, and the minimum curtailment in closed form.
- **Metrics**: gap to the exact optimum, curtailment above the exact floor, hypervolume in a fixed frame per scenario, IGD+ to the exact front (IEEE 30-bus), best-compromise solution; two-sided Mann-Whitney U with Holm correction and Cliff's delta.
- **Price encoding**: 24 hourly prices plus one cost-emission weight; each unit runs at its equal-incremental-cost output, then the shared repair is applied.

## Main results

| Study | Result |
|---|---|
| Original encoding (1,440 runs) | All four algorithms stay 7.1-10.1% (IEEE 30-bus) and 1.9-8.2% (NREL-118) above the optimum; MOPSO has the highest HV in all 12 groups; 16x the budget still leaves 4.6-8.2%. |
| Price encoding (2,160 runs) | HADE-NS within 1.63-1.71% (IEEE 30-bus) and 0.01-0.30% (NREL-118) at the same budget; first in all 12 groups. The exact optimum is representable in the encoding. |
| Tuned NSGA-II (360 runs) | Ties HADE-NS on cost and IGD+ on IEEE 30-bus and has a higher HV there; HADE-NS stays significantly better on NREL-118. |
| DC network, IEEE 30-bus (720 runs) | HADE-NS gap 8.2-9.8% -> 1.8-2.4% with the price encoding; congestion raises the curtailment floor at 70% from 64.6 to 469.7 MWh/day. |
| Battery 10% / 4 h, 70% RE | Exact: floor -100% (IEEE 30-bus) and -34% (NREL-118), cost -1.70% / -1.02%. With the price encoding HADE-NS captures 62% / 34% of that saving; the original encoding barely uses the battery for cost. |
| Must-run x 0.75 (exact) | Removes more curtailment than any battery tested; cost -3.18% / -4.91% at 70%. |
| Valve point (synthetic), local search | Price encoding still helps but 5-7% remains; the gradient local search did not improve HADE-NS. |

All 5,780 checked runs are feasible and none is below its exact optimum. `results/FINAL_ANALYSIS.md` summarises and fact-checks every result; `results/README.md` maps each table and figure to its file, script, data and commit.

## Repository layout

```
simulation/                    model and algorithms
  system_data_30.py, system_data_118.py   generator data, load / wind / solar profiles
  moeld_systems.py             both systems: evaluate(), repair(), price decoder, battery and network options
  moeld_algorithms.py          HADE-NS, NSGA-II, MOPSO, MOEA/D
  moeld_baselines.py           random search
  moeld_hybrid.py              HADE-NS with a gradient local search (tested, not used)
  network_data_30.py, network30.py   IEEE 30-bus lines (MATPOWER), PTDF, losses
  valve_point_data.py          synthetic valve-point coefficients
scripts/
  run_unified.py, gap_to_optimum.py, exact_front_igd_30.py, compare_variants.py,
  budget_test.py, make_results_figures.py           original-encoding study
  lambda_*.py                  price encoding (10 / 30 seeds, NREL-118, robust, emission scale, representability)
  lambda_vpe_*.py, run_valve_point_pilot.py, analyze_valve_point_pilot.py, valve_point_references.py   valve point
  flex_*.py, lambda_storage_*.py                     exact storage / must-run model and battery runs
  network_exact.py, network_run.py, network_analyze.py   DC network
  param_check_*.py, final_checks_*.py               parameter check and fresh-seed checks
  full_runs.py, full_runs_analyze.py                 final 30-seed runs (tuned NSGA-II, battery, network)
  hybrid_pilot.py, hybrid_analyze.py                 gradient local search
  bcs_runtime.py               best-compromise solutions and run times
  thesis_figures.py, make_conference_figures.py, generate_*.py   figures and method diagrams
  metrics.py                   hypervolume, IGD+, statistics
  make_results_index.py        writes results/README.md
results/
  README.md                    index of every table and figure
  FINAL_ANALYSIS.md            fact-checked summary of all results
  fronts_*.json, gap_to_optimum_*.json, igd_plus_30.json, compare_*_variants.json, budget_test.json
  final/                       original-encoding figures and tables
  thesis_figures/              30-seed figures of the extensions
  lambda_pilot/, network_pilot/, flexibility_pilot/, lambda_storage_pilot/, full_runs/,
  param_check/, final_checks/, bcs_runtime/, lambda_vpe_pilot/, valve_point_pilot/, hybrid_pilot/
data/                          NREL-118 generator data and fitted coefficients
figures/                       method block diagram and flowcharts
```

## Running

```bash
pip install -r requirements.txt
```

Original-encoding study (about 2 h for IEEE 30-bus and 4 h for NREL-118 on an 8-core machine; runs can be restarted):

```bash
python scripts/run_unified.py 30 7
python scripts/run_unified.py 118 7
python scripts/gap_to_optimum.py 30
python scripts/gap_to_optimum.py 118
python scripts/exact_front_igd_30.py
python scripts/compare_variants.py 30
python scripts/compare_variants.py 118
python scripts/make_results_figures.py
```

Extensions: each script named in `results/README.md` can be run on its own; for example `python scripts/lambda_run30.py 30 Deterministic` then `python scripts/lambda_analyze30.py 30 Deterministic`, and `python scripts/full_runs.py A` for the network runs. `python scripts/thesis_figures.py` redraws the extension figures from the saved runs.

The runs are deterministic: the same seed reproduces a saved run exactly on the same machine and library versions.
