# Decision analysis: main study against the price-encoding and valve-point extensions

Written after the 30-seed price-encoding study. Every number below was re-read from the result files, not from earlier summaries.

## 1. Fact check

An independent script recomputed the key numbers from the raw fronts and compared them with the main study's own files.

| Check | Result |
|---|---|
| Runs in the 30-seed files | 2,160, as expected |
| Runs with an infeasible, dominated or duplicate archive point | 0 |
| Runs below the exact optimum on any objective | 0 |
| Seeds paired with the main study | all match |
| Evaluation budget against the main study, run by run | identical |
| "Original encoding" medians in the extension tables against the main study's comparison file | identical (difference 0) |
| Price-encoding cost-gap medians recomputed from raw fronts | identical to the analysis files |
| Three runs repeated from their seeds (one per system/mode sample) | bit-identical |
| Valve-point: price-encoding runs below the lower bound | 0 of 120 |

Two earlier statements needed correcting:

- **Random search in the price encoding.** With 10 seeds I reported that at 30% on the IEEE 30-bus system it beat all four algorithms in the original encoding. With 30 seeds that holds in Robust mode (8.26% against 8.48-10.10%) but not in deterministic mode, where MOEA/D in the original encoding is slightly better (8.40% against 8.54%). The safe statement is "comparable to the algorithms in the original encoding at 30%, worse at 50% and 70%".
- **HADE-NS against MOEA/D on NREL-118.** With 10 seeds the Robust comparisons were ties. With 30 seeds HADE-NS is significantly better in 34 of 36 pairwise tests on that system; the two exceptions are cost gap and HV against MOEA/D at 30% Robust.

## 2. The three result sets side by side

| | Main study (conference paper) | Price encoding | Price encoding, valve-point cost |
|---|---|---|---|
| Decision variables | 144 (IEEE 30-bus), 1,296 (NREL-118) | 25 on both systems | 25 |
| Systems and modes | both, both | both, both | IEEE 30-bus, deterministic |
| Seeds | 30 | 30 | 10 |
| Reference | exact optimum | exact optimum | lower bound and a local search; no exact optimum |
| Data | published | published | synthetic valve-point coefficients |
| Budget | 16,080 / 25,100 evaluations | same | same |

### Median cost gap to the exact optimum, range over the six groups of each system

| Algorithm | IEEE 30-bus, original | IEEE 30-bus, price | NREL-118, original | NREL-118, price |
|---|---|---|---|---|
| HADE-NS | 7.10-8.97% | 1.63-1.71% | 2.91-6.49% | 0.01-0.30% |
| MOPSO | 7.24-9.04% | 2.20-3.32% | 1.85-5.61% | 2.37-3.89% |
| MOEA/D | 7.76-8.52% | 2.92-3.55% | 4.31-7.86% | 0.07-0.43% |
| NSGA-II | 7.93-10.10% | 4.77-6.73% | 4.56-8.24% | 0.85-1.60% |

### Who is best

| | Original encoding | Price encoding |
|---|---|---|
| HV, IEEE 30-bus | MOPSO first in 6 of 6 groups | HADE-NS first in 6 of 6; significantly better than each other algorithm in 54 of 54 tests (cost gap, HV, IGD+) |
| HV, NREL-118 | MOPSO first in 6 of 6 groups | HADE-NS first in 6 of 6; significantly better in 34 of 36 tests (cost gap, HV) |
| Last place | NSGA-II on both systems | NSGA-II on IEEE 30-bus, MOPSO on NREL-118 |

### Valve-point variant (cost above the best known solution, price / original)

| RE | HADE-NS | MOPSO | MOEA/D | NSGA-II |
|---|---|---|---|---|
| 30% | 6.55% / 12.76% | 7.35% / 12.26% | 7.98% / 12.66% | 9.85% / 13.96% |
| 50% | 4.82% / 13.03% | 6.56% / 12.18% | 6.63% / 11.92% | 11.50% / 12.68% |
| 70% | 5.60% / 12.53% | 8.04% / 10.51% | 9.31% / 11.41% | 11.25% / 11.66% |

No price-encoding run is below the local-search cost (0 of 120).

## 3. What improved

- **The gap to the exact optimum.** The main study's central finding was that all four algorithms stay 7-10% (IEEE 30-bus) and 2-8% (NREL-118) above the exact minimum cost, and that 16 times the budget still leaves 4.6-8.2% on the IEEE 30-bus system. With the price encoding, at the original budget, HADE-NS is at 1.6-1.7% and 0.01-0.30%. The encoding does more than a 16-fold budget increase.
- **Front quality on the IEEE 30-bus system.** IGD+ for HADE-NS falls from about 0.20 to 0.04-0.05, and HV rises from 0.59-0.69 to 0.77-0.91.
- **Curtailment.** HADE-NS and MOEA/D reach the curtailment floor in all 12 groups; in the original encoding HADE-NS missed it by 12-17 MWh (IEEE 30-bus) and 440-940 MWh (NREL-118). MOPSO reaches it in five of six IEEE 30-bus groups but in only one of six on NREL-118.
- **A fair route to a HADE-NS result.** Its first place comes from unchanged algorithms, the same seeds, the same budget and a decoder shared by all four, with an emission scale that uses no exact solution.
- **Robustness of the finding.** It holds on two systems, in two modes, at three RE levels, for a 16-fold range of the emission scale, and the ranking repeats under a non-convex cost.

## 4. What did not improve, or got worse

- **MOPSO.** It gains on the IEEE 30-bus cost gap but loses HV significantly at 50% and 70%, and on NREL-118 it is last on cost gap in all six groups and significantly worse than in the original encoding at 70% deterministic. On NREL-118 it also ends 840-1,900 MWh above the curtailment floor in five of six groups, against 35-110 MWh in the original encoding.
- **NSGA-II.** It stays far above the curtailment floor (58-127 MWh and 880-1,840 MWh) and loses HV significantly in five of six IEEE 30-bus groups.
- **The low-emission end.** The emission gap is significantly worse for MOPSO and MOEA/D in all six IEEE 30-bus groups.
- **A residual gap on the IEEE 30-bus system.** HADE-NS stops at about 1.7% in every group. Section 8 shows this is the limit of the search, not of the encoding.
- **The non-convex case.** The gain shrinks: 5-7% remains for the best algorithm, and a convex solve followed by a local search still beats every run.

## 5. Limitations that bound the claims

1. **The encoding carries problem knowledge.** It uses the cost and emission coefficients and the equal-incremental-cost rule. It is not black-box and applies to quadratic costs. Under the valve-point cost it is no longer the optimal rule.
2. **A model this encoding suits can be solved exactly.** For the convex model a QP solver gives the optimum in seconds. The result is about how encoding decides metaheuristic performance and ranking; it is not a case for using a metaheuristic on this model.
3. **No retuning.** Every algorithm kept the parameters chosen for 144 or 1,296 variables. NSGA-II's and MOPSO's weak results may be parameter effects.
4. **The ranking is encoding-specific.** MOPSO leads in one encoding and HADE-NS in the other. Neither is "the best algorithm" without naming the encoding.
5. **NREL-118 is effectively single-objective.** Its exact front is one point, so HV there measures convergence to that point, and there is no IGD+.
6. **The valve-point run** has synthetic coefficients, 10 seeds, one system and no exact reference.
7. **The submitted conference paper** reports only the original encoding. Its statements remain true for that encoding; the thesis must present the price encoding as a further step, not as a correction.

## 6. Decisions

| Item | Recommendation | Reason |
|---|---|---|
| Price encoding, 30 seeds, both systems and modes | Include as a main thesis chapter | Complete, fact-checked, same basis as the main study, large and consistent effect |
| Thesis claim | "The gap reported for the original encoding is largely a property of the encoding, and the ranking of the algorithms depends on it; with a price encoding HADE-NS is the best of the four on both systems" | Supported in all 12 groups; stated with its scope |
| Claims to avoid | "HADE-NS is the best algorithm"; "metaheuristics are needed for this problem"; any valve-point claim beyond a robustness note | Contradicted by the original-encoding results, by the exact solver, and by the local search |
| Valve-point with price encoding | Short robustness section or appendix, labelled synthetic | Shows the ranking is not a convexity artefact; cannot carry more |
| Storage and must-run flexibility | Include the exact-model results; one paragraph on the metaheuristics | The exact analysis is sound; the metaheuristics do not exploit storage in the original encoding |
| Gradient local search (HADE-NS-LS) | One paragraph as a tested idea that failed | Did not lower the cost gap in three settings |
| Emission scale | Coefficient-based value everywhere | Removes any use of the exact solution; sensitivity shows it does not matter |

## 7. Work that would close the open points

In order of value for the thesis:

1. **What the price encoding can represent.** Compute the best cost reachable in the 25-variable space for a few scenarios (a direct optimisation over the prices, or a long run). This says whether the 1.7% left on the IEEE 30-bus system is the encoding's limit or the algorithm's, and it is the first question an examiner will ask.
2. **A parameter check for NSGA-II and MOPSO in 25 variables** (a small, clearly labelled sensitivity run). Without it the statement about their weak results should stay cautious.
3. **Storage with the price encoding.** The storage variables were only tested in the original encoding, where the algorithms could not use them. Adding 24 storage variables to the 25 price variables is the natural combination of extensions 1 and 3.
4. **Merge and document.** The work sits on four unpushed branches; before writing, bring it into one branch with one README.

## 8. What the price encoding can represent (added after the decisions above)

Open point 1 of section 7 is now answered. Full table: `lambda_representable.md`; script: `scripts/lambda_representable.py`.

Two feasible points were computed in the 25 variables for each of the 12 groups, for cost and for emission: a construction (hourly prices set so that the decoded thermal total equals that of the exact optimum) and a single-objective differential-evolution search of about 0.6 million evaluations started from it. Their gap to the exact optimum is an upper bound on the best representable gap.

| System | Objective | Best representable gap (range over 6 groups) | HADE-NS median gap, 30 seeds | Ramp limits binding at the exact optimum |
|---|---|---|---|---|
| IEEE 30-bus | cost | 0.000% in all six | 1.63-1.71% | none |
| IEEE 30-bus | emission | 0.02-0.12% | 2.50-3.44% | 4 to 6 |
| NREL-118 | cost | 0.000-0.035% | 0.01-0.30% | 2 to 8 |
| NREL-118 | emission | 0.000-0.008% | 0.01-0.20% | 2 to 8 |

- **The encoding is not the limit.** On the IEEE 30-bus system the exact least-cost solution is exactly representable in all six groups: no ramp limit binds there, so the construction alone reproduces it. The low-emission end is representable to within 0.12%.
- **The remaining gaps belong to the algorithms.** HADE-NS's 1.7% cost gap and 2.5-3.4% emission gap on the IEEE 30-bus system are what the multi-objective search leaves at 16,080 evaluations. The low-emission end that MOPSO and MOEA/D lose is also reachable in the encoding.
- **On NREL-118 HADE-NS is at the limit at 70%** (0.01% against a representable 0.000%) and within 0.3% of it at 30% and 50%.
- **Where ramp limits bind, the construction is not enough.** On NREL-118 the construction leaves 0.01-0.15%; the search closes most of it by moving the prices so that the repair has less to correct.
- **A caution for the thesis.** A plain single-objective search with a large budget reaches the optimum in this encoding. This confirms that the encoding makes the problem easy; the comparison of the four algorithms is then about how much of that they exploit within the common budget.
