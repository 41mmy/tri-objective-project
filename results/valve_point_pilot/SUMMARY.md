# Valve-point pilot - IEEE 30-bus, Deterministic, 10 seeds

**Pilot only.** Valve-point coefficients are **synthetic** (`simulation/valve_point_data.py`); all statistics are indicative (n = 10). The convex results of the main study are unchanged.

## 1. Coefficients

`cost += sum e_i |sin(f_i (Pmin_i - P_it))|`, cost objective only.

| Unit | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| e ($/h) | 37.5 | 15 | 8.75 | 6.25 | 5 | 7 |
| f (rad/MW) | 0.064 | 0.16 | 0.2743 | 0.384 | 0.48 | 0.3429 |

## 2. Cost references (no exact optimum exists)

| Scenario | Lower bound (convex QP) | QP solution + valve-point | Local search (20 starts) | Best pilot run | Best upper bound | Bracket (UB-LB)/LB | Valve-point share at QP optimum |
|---|---|---|---|---|---|---|---|
| 30% | 12,241.4 | 13,009.0 | 12,761.1 | 14,018.5 | 12,761.1 | 4.25% | 5.9% |
| 50% | 10,858.9 | 11,707.3 | 11,384.0 | 12,553.0 | 11,384.0 | 4.84% | 7.2% |
| 70% | 9,664.1 | 10,386.2 | 10,113.6 | 11,044.2 | 10,113.6 | 4.65% | 7.0% |

Valve-point share of the cost at each algorithm's lowest-cost solution (run 0):

| Scenario | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|
| 30% | 7.1% | 7.6% | 7.3% | 6.6% |
| 50% | 7.7% | 7.4% | 6.4% | 7.7% |
| 70% | 6.5% | 5.2% | 4.6% | 5.8% |

## 3. Results per scenario and algorithm (median of the runs)

| Scenario | Algorithm | Feasible runs | Lowest cost (median) | Cost gap vs LB % (median [IQR]) | Cost gap vs best UB % (median) | Emission gap % (median) | Curtailment above floor MWh (median) | HV (median [IQR]) | IGD+ vs approx. reference (median) | Archive size (median) | Run time s (median) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 30% | HADE-NS | 10/10 | 14,389.6 | 17.55 [16.99, 17.92] | 12.76 | 5.77 | 17.3 | 0.4384 [0.4150, 0.4533] | 0.2063 | 49 | 13 |
| 30% | NSGA-II | 10/10 | 14,542.8 | 18.80 [18.31, 19.10] | 13.96 | 8.76 | 6.9 | 0.4209 [0.4058, 0.4280] | 0.2200 | 81 | 12 |
| 30% | MOPSO | 10/10 | 14,326.0 | 17.03 [16.29, 18.44] | 12.26 | 2.27 | 2.8 | 0.5104 [0.4828, 0.5240] | 0.1894 | 62 | 10 |
| 30% | MOEA/D | 10/10 | 14,377.3 | 17.45 [16.87, 17.65] | 12.66 | 6.10 | 9.0 | 0.4813 [0.4664, 0.4900] | 0.1838 | 160 | 137 |
| 50% | HADE-NS | 10/10 | 12,867.4 | 18.50 [17.02, 18.93] | 13.03 | 4.83 | 17.2 | 0.3579 [0.3332, 0.3777] | 0.2251 | 42 | 11 |
| 50% | NSGA-II | 10/10 | 12,827.2 | 18.13 [17.67, 18.63] | 12.68 | 7.22 | 9.6 | 0.3502 [0.3407, 0.3585] | 0.2091 | 70 | 12 |
| 50% | MOPSO | 10/10 | 12,771.1 | 17.61 [17.00, 17.93] | 12.18 | 1.98 | 2.8 | 0.4796 [0.4760, 0.4888] | 0.1784 | 66 | 8 |
| 50% | MOEA/D | 10/10 | 12,740.8 | 17.33 [16.25, 18.35] | 11.92 | 5.37 | 8.3 | 0.4229 [0.4149, 0.4364] | 0.1702 | 136 | 112 |
| 70% | HADE-NS | 10/10 | 11,380.5 | 17.76 [17.42, 18.00] | 12.53 | 4.41 | 17.3 | 0.3209 [0.3171, 0.3260] | 0.3852 | 32 | 13 |
| 70% | NSGA-II | 10/10 | 11,293.3 | 16.86 [16.76, 17.01] | 11.66 | 5.66 | 12.6 | 0.3132 [0.3031, 0.3370] | 0.3434 | 40 | 10 |
| 70% | MOPSO | 10/10 | 11,176.6 | 15.65 [15.54, 15.81] | 10.51 | 2.00 | 1.3 | 0.5014 [0.4881, 0.5153] | 0.2766 | 59 | 7 |
| 70% | MOEA/D | 10/10 | 11,267.9 | 16.60 [16.14, 16.89] | 11.41 | 4.18 | 5.4 | 0.4110 [0.4039, 0.4178] | 0.3202 | 90 | 110 |

The reference front for IGD+ is approximate (nondominated union of all pilot archives, epsilon-constraint QP points re-evaluated with the valve-point cost, and local-search optima).

## 4. Rank change, convex -> valve-point (same seeds)

| Scenario | Metric | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|---|
| 30% | HV | 3 -> 3 | 4 -> 4 | 1 -> 1 | 2 -> 2 |
| 30% | Cost gap | 3 -> 3 | 4 -> 4 | 2 -> 1 | 1 -> 2 |
| 30% | IGD+ | 2 -> 3 | 4 -> 4 | 3 -> 2 | 1 -> 1 |
| 50% | HV | 3 -> 3 | 4 -> 4 | 1 -> 1 | 2 -> 2 |
| 50% | Cost gap | 1 -> 4 | 4 -> 3 | 3 -> 2 | 2 -> 1 |
| 50% | IGD+ | 3 -> 4 | 4 -> 3 | 2 -> 2 | 1 -> 1 |
| 70% | HV | 3 -> 3 | 4 -> 4 | 1 -> 1 | 2 -> 2 |
| 70% | Cost gap | 1 -> 4 | 4 -> 3 | 3 -> 1 | 2 -> 2 |
| 70% | IGD+ | 1 -> 4 | 4 -> 3 | 3 -> 1 | 2 -> 2 |

Cost gap of the convex runs on the same seeds, for comparison (median, % above the exact optimum): 30%: HADE-NS 9.0, NSGA-II 10.0, MOPSO 9.0, MOEA/D 8.1; 50%: HADE-NS 8.5, NSGA-II 9.1, MOPSO 8.6, MOEA/D 8.5; 70%: HADE-NS 7.0, NSGA-II 7.8, MOPSO 7.7, MOEA/D 7.4

## 5. Statistics (pilot, n = 10; indicative only)

Two-sided Mann-Whitney U with Holm correction within each scenario and metric; full table in `tests.md`. Pairs that are NOT significant:

- 30%, HV: HADE-NS vs NSGA-II, MOPSO vs MOEA/D
- 30%, Cost gap: HADE-NS vs MOPSO, HADE-NS vs MOEA/D, NSGA-II vs MOPSO, MOPSO vs MOEA/D
- 30%, IGD+: HADE-NS vs NSGA-II, HADE-NS vs MOPSO, HADE-NS vs MOEA/D, NSGA-II vs MOPSO, MOPSO vs MOEA/D
- 50%, HV: HADE-NS vs NSGA-II
- 50%, Cost gap: HADE-NS vs NSGA-II, HADE-NS vs MOPSO, HADE-NS vs MOEA/D, NSGA-II vs MOPSO, NSGA-II vs MOEA/D, MOPSO vs MOEA/D
- 50%, IGD+: HADE-NS vs NSGA-II, NSGA-II vs MOEA/D, MOPSO vs MOEA/D
- 70%, HV: HADE-NS vs NSGA-II
- 70%, Cost gap: NSGA-II vs MOEA/D
- 70%, IGD+: none

## 6. Feasibility and run time

- Runs with a feasible solution: 120/120.
- Sum of single-run times in the pilot: 72.8 min for 120 runs; scaled to a full IEEE 30-bus experiment (720 runs): 7.3 process-hours, i.e. about 1.2 h wall time on 6 workers.

Figures: `fronts.png`, `hv_box.png`, `rank_change.png`.

## 7. Go / no-go

All numbers below are from this pilot (IEEE 30-bus, Deterministic, 10 seeds, synthetic coefficients).

**1. Is the valve-point term significant? Yes.**
It is 5.9% / 7.2% / 7.0% of the cost at the convex QP optimum (30 / 50 / 70% penetration) and 4.6-7.7% of the
cost at the algorithms' own lowest-cost solutions. It changes the landscape a lot for the metaheuristics: their
median cost gap to the lower bound roughly doubles, from 7.0-10.0% in the convex runs (same seeds) to
15.7-18.8% here.

**2. Is the lower-upper bracket tight enough (< ~3%)? No.**
The bracket is 4.25% / 4.84% / 4.65%. The best upper bound always comes from the multistart local search, never
from a pilot run. If a reference with a known gap is required, an exact global method is needed for one or two
cases (for example a piecewise-linear MILP/MIQP of the |sin| term); the present bracket cannot say whether a
remaining gap is the algorithm's or the bound's.

**3. Do the rankings change? Hypervolume: no. Cost and IGD+: yes, against HADE-NS.**
- HV: identical order in all three scenarios, MOPSO > MOEA/D > HADE-NS > NSGA-II (convex and valve-point).
- Cost gap: HADE-NS falls from 1st to 4th at 50% and 70% (3rd -> 3rd at 30%); MOPSO rises (2 -> 1, 3 -> 2, 3 -> 1).
- IGD+: HADE-NS falls (2 -> 3, 3 -> 4, 1 -> 4); MOPSO rises at 30% and 70%.
- HADE-NS does not gain from the non-convex cost on any metric.
- With n = 10 most cost differences are not significant at 30% and 50% (see section 5); at 70% they mostly are.

**4. All runs feasible? Yes, 120/120.** No algorithm is broken by the change; evaluation counts equal the main
study (16,080; HADE-NS 16,132; MOEA/D 16,068). The convex code path is unchanged: three saved runs of
`fronts_30_unified_v2.json` re-ran bit-identically with the modified code.

**5. Wall time for a full run.**
The pilot took 14.4 min for 120 runs on 6 workers. A full IEEE 30-bus experiment (30 seeds, 3 scenarios, both
modes, 720 runs) is about 1.5 h on this machine. NREL-118 would take about as long as the convex NREL-118 run
(roughly 3 h here), but it has no valve-point coefficients: synthetic ones would be needed for 54 units.
The reference calculation (20 local searches per scenario) took about 25 min for the three scenarios.

**6. Recommendation: NO-GO for a full run as configured; ADJUST first if the non-convex case is wanted.**

Why not run it as it is:
- A full run would repeat at n = 30 what the pilot already shows: the same HV order, and no gain for HADE-NS.
- The metaheuristics are far from good solutions on this variant. Their best run in any scenario
  (14,018 / 12,553 / 11,044) is 9-10% above the local-search solution (12,761 / 11,384 / 10,114), and even the
  worst feasible local search from a random start (13,450 / 11,717 / 10,517) beats the best metaheuristic run
  in every scenario. So the
  non-convex cost does not make the metaheuristics competitive here; a QP solve followed by a local search does
  much better at a fraction of the evaluations. The experiment would not support "metaheuristics are needed for
  the non-convex case".
- The coefficients are synthetic, and the reference bracket (4.3-4.8%) is wider than the 3% target.

What to change before any full run (in this order):
1. Get a tight reference for at least one scenario with an exact global method (piecewise-linear MILP/MIQP),
   so that gaps can be stated against a known optimum.
2. Decide what the experiment is for. If it is to show that the ranking is stable under a non-convex cost, the
   pilot already shows that for HV; a short, clearly labelled robustness note (n = 10, synthetic coefficients)
   may be enough. If it is to show an advantage of metaheuristics, the evaluation budget is the obstacle
   (the convex budget test left 4.6-8.2% at 16x the budget), and this pilot does not suggest that advantage exists.
3. Use published coefficients if a data set matching the cost data can be found; none was found for the
   Alsac-Stott cost data used here (the published IEEE 30-bus valve-point case covers units 1-2 only and
   changes their quadratic coefficients).
