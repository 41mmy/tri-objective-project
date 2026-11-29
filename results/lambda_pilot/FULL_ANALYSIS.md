# Full analysis: main study and all extensions, fact-checked

Every number below was re-read from the result files on 2026-10-14 by one script (main study: `results/compare_*_variants.json`, `results/final/tables/budget_test.csv`; extensions: the files named in each section). Branches: `flexibility-pilot`, `hybrid-pilot`, `lambda-pilot`, `lambda-vpe-pilot` (all local, unpushed).

## 1. Fact check

| Check | Result |
|---|---|
| Main-study cost gaps quoted earlier (7.1-10.1% IEEE 30-bus, 1.8-8.2% NREL-118) | Confirmed: 7.10-10.10% and 1.85-8.24% |
| Main-study HV ranking | Confirmed in all 12 groups: MOPSO > MOEA/D > HADE-NS > NSGA-II (IEEE 30-bus), MOPSO > HADE-NS > MOEA/D > NSGA-II (NREL-118) |
| Budget test (16x evaluations) | Confirmed: 4.61-8.20% remains; IEEE 30-bus only, 30% and 70% deterministic, 5 seeds |
| Price encoding, 30 seeds: run count, feasibility, seeds, budgets | 2,160 runs; 0 infeasible, dominated or duplicate points; seeds and evaluation counts identical to the main study |
| Price encoding: "original" columns against the main study's own file | Identical |
| Price encoding: medians recomputed independently from raw fronts | Identical |
| Reproducibility | Three price-encoding runs repeated from their seeds: bit-identical |
| Runs below the exact optimum | 0 (price encoding); 0 below the lower bound (valve-point) |
| Storage exact model: floor formula (eq. 9) with scaled Pmin | Matches to 2.3e-4 MWh |

Corrections found during fact checking (already fixed in the files):

1. Random search in the price encoding is *comparable* to the four algorithms in the original encoding at 30% on the IEEE 30-bus system, not better than all four (MOEA/D: 8.40% against 8.54% in deterministic mode).
2. MOPSO does *not* reach the curtailment floor on NREL-118 with the price encoding (840-1,900 MWh above it in five of six groups).
3. HADE-NS against MOEA/D on NREL-118: significant in 34 of 36 tests with 30 seeds (the 10-seed Robust runs were ties).
4. The 30-bus emission scale reported for 50% RE in an early draft was wrong (2,590.0 $/t, corrected).

## 2. The baseline: main study (conference paper)

Original encoding (144 / 1,296 variables), 30 seeds, both systems and modes, budget 16,080 / 25,100 evaluations.

| Algorithm | IEEE 30-bus cost gap | IEEE 30-bus HV | NREL-118 cost gap | NREL-118 HV |
|---|---|---|---|---|
| HADE-NS | 7.10-8.97% | 0.59-0.69 | 2.91-6.49% | 0.13-0.16 |
| MOPSO | 7.24-9.04% | 0.74-0.78 | 1.85-5.61% | 0.30-0.56 |
| MOEA/D | 7.76-8.52% | 0.65-0.75 | 4.31-7.86% | 0.10-0.12 |
| NSGA-II | 7.93-10.10% | 0.53-0.64 | 4.56-8.24% | 0.03-0.09 |

Message of the paper: all four algorithms stay well above the exact optimum; MOPSO leads on HV; more budget does not close the gap (4.6-8.2% left at 16x).

## 3. The extensions, one by one

### 3.1 Storage and must-run flexibility (`flexibility-pilot`)

Question: what reduces curtailment, and do the algorithms exploit a battery?

| Case | IEEE 30-bus 70% | NREL-118 50% | NREL-118 70% |
|---|---|---|---|
| Curtailment floor, no storage | 64.6 MWh | 4,068 MWh | 9,588 MWh |
| Battery 10% / 4 h | 0 (-100%) | 1,057 (-74%) | 6,305 (-34%) |
| Must-run x 0.75 | 0 (-100%) | 0 (-100%) | 868 (-91%) |
| Least-cost saving, battery / must-run x 0.75 | 1.70% / 3.18% | 0.96% / 3.16% | 1.02% / 4.91% |

Metaheuristics with the battery (IEEE 30-bus 70%, 10 seeds, original encoding): cost gap worse for all four (HADE-NS 7.05% -> 10.30%, MOPSO 7.69% -> 10.73%, MOEA/D 7.40% -> 9.26%, NSGA-II 7.85% -> 11.18%; all significant); HV ranking unchanged.

Verdict: the exact-model results are new and sound (battery cuts the floor 12-100%, lower must-run cuts it more, cost saving at most 1.9% for the battery). The algorithms do not exploit storage in the original encoding.

### 3.2 Gradient local search, HADE-NS-LS (`hybrid-pilot`)

Question: does a black-box gradient local search at equal budget lower HADE-NS's cost gap by 3 points?

| RE | HADE-NS-LS (three settings) | HADE-NS | MOPSO |
|---|---|---|---|
| 30%: cost gap | 9.33-10.06% | 8.97% | 8.69% |
| 30%: HV | 0.787-0.807 | 0.703 | 0.773 |
| 70%: cost gap | 7.63-8.01% | 7.10% | 7.81% |
| 70%: HV | 0.730-0.734 | 0.605 | 0.745 |

Verdict: no. The cost gap got slightly worse in every setting; HV rose, mainly by reaching the curtailment floor. Closed as no-go (3 seeds).

### 3.3 Price encoding (`lambda-pilot`), 30 seeds, both systems and modes

Question: does an equal-incremental-cost encoding (24 hourly prices plus one weight, 25 variables) change the gap and the ranking? Same seeds, budget, references and HV frame as the main study; emission scale from the coefficients only.

| Algorithm | IEEE 30-bus cost gap: original -> price | IEEE 30-bus HV: original -> price | NREL-118 cost gap: original -> price | NREL-118 HV: original -> price |
|---|---|---|---|---|
| HADE-NS | 7.10-8.97% -> 1.63-1.71% | 0.59-0.69 -> 0.77-0.91 | 2.91-6.49% -> 0.01-0.30% | 0.13-0.16 -> 1.26-1.33 |
| MOPSO | 7.24-9.04% -> 2.20-3.32% | 0.74-0.78 -> 0.54-0.84 | 1.85-5.61% -> 2.37-3.89% | 0.30-0.56 -> 0.12-0.49 |
| MOEA/D | 7.76-8.52% -> 2.92-3.55% | 0.65-0.75 -> 0.58-0.81 | 4.31-7.86% -> 0.07-0.43% | 0.10-0.12 -> 1.23-1.30 |
| NSGA-II | 7.93-10.10% -> 4.77-6.73% | 0.53-0.64 -> 0.10-0.57 | 4.56-8.24% -> 0.85-1.60% | 0.03-0.09 -> 0.27-0.66 |

(Largest possible HV: 1.331.)

- HADE-NS is first on cost gap and HV in all 12 groups; significantly better than each other algorithm in 54 of 54 tests (IEEE 30-bus: cost gap, HV, IGD+) and 34 of 36 (NREL-118: cost gap, HV).
- MOPSO, first in the original encoding, loses HV at higher RE on the IEEE 30-bus system and is last on cost gap on NREL-118.
- Emission scale: a 16-fold change has a significant effect in 4 of 40 cases (all MOPSO); the conclusions hold for every value.
- What the encoding can represent: the exact least-cost solution is representable on the IEEE 30-bus system (0.000% in all six groups); NREL-118 within 0.035%. The remaining gaps are the algorithms', not the encoding's.
- Random search in the original space: 15-39% (IEEE 30-bus) and 13-27% (NREL-118) cost gap, HV 0. The algorithms do real work in both encodings.

Verdict: the strongest result of the project. Complete, fact-checked, on the same basis as the main study.

### 3.4 Price encoding with a valve-point cost (`lambda-vpe-pilot`), 10 seeds

Question: does the result survive a non-convex cost? Synthetic coefficients; no exact optimum.

| RE | HADE-NS cost above best known: original -> price | Price runs below the local-search cost | Ranking with the price encoding |
|---|---|---|---|
| 30% | 12.76% -> 6.55% | 0 of 40 | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| 50% | 13.03% -> 4.82% | 0 of 40 | same |
| 70% | 12.53% -> 5.60% | 0 of 40 | same |

Verdict: the ranking is not an artefact of convexity, but the gain shrinks (5-7% remains) and a convex solve plus local search still beats every run.

## 4. Previous against new, side by side

| Question | Main study answer | Answer after the extensions |
|---|---|---|
| How far are the metaheuristics from the optimum? | 7-10% (IEEE 30-bus), 2-8% (NREL-118) | Same in the original encoding; 1.6-1.7% and 0.01-0.30% for HADE-NS with the price encoding |
| Is the gap a budget problem? | Largely not (4.6-8.2% at 16x) | Confirmed; it is mainly an encoding problem (the encoding at 1x beats the original at 16x) |
| Is the gap the encoding's limit? | Not asked | No: the optimum is representable; the residual is the search |
| Which algorithm is best? | MOPSO on HV, in all 12 groups | Depends on the encoding: MOPSO (original), HADE-NS (price), in all 12 groups each |
| What reduces curtailment? | The floor exists and the algorithms do not reach it | Exact answer: lower must-run, then storage; quantified per MWh |
| Does extra machinery help HADE-NS (local search, storage variables)? | Not asked | No |
| Non-convex cost | Not covered (valve-point pilot: no-go) | Ranking repeats with the price encoding; gap 5-7%; local search still better |

## 5. Improvements

1. **Gap to the optimum:** HADE-NS 7.1-9.0% -> 1.6-1.7% (IEEE 30-bus) and 2.9-6.5% -> 0.01-0.30% (NREL-118), at the original budget.
2. **Front quality:** HADE-NS IGD+ about 0.20 -> 0.04-0.05; HV up in all 12 groups.
3. **Curtailment floor reached** by HADE-NS and MOEA/D in all 12 groups with the price encoding.
4. **A fair HADE-NS result:** unchanged algorithms, same seeds and budget, shared decoder, emission scale without the exact solution.
5. **New, exact flexibility analysis** for both systems.
6. **Robustness:** two systems, two modes, three RE levels, 30 seeds, a 16-fold range of the emission scale, a non-convex check.

## 6. Limitations

1. The price encoding uses the cost and emission coefficients; it is not black-box and suits quadratic costs.
2. A model this encoding suits can be solved exactly in seconds; the result concerns how the encoding drives metaheuristic performance and ranking, not a need for metaheuristics.
3. No algorithm was retuned for 25 variables; the weak results of NSGA-II and MOPSO may partly be parameter effects.
4. The ranking is encoding-specific; neither encoding gives "the best algorithm" on its own.
5. NREL-118's exact front is essentially one point: HV there measures convergence, and there is no IGD+.
6. Valve-point results: synthetic coefficients, 10 seeds, one system, no exact reference.
7. Storage was tested with the metaheuristics only in the original encoding.
8. The hybrid local search was tested on 3 seeds only.
9. The submitted conference paper covers the original encoding only; its statements remain true for that encoding.

## 7. Final decisions

| Item | Decision |
|---|---|
| Price encoding, 30 seeds | Main thesis contribution chapter |
| Representability check | Part of that chapter (answers the obvious examiner question) |
| Storage and must-run (exact model) | Thesis section; one paragraph on the metaheuristics |
| Valve-point with price encoding | Appendix or short robustness section, labelled synthetic |
| Gradient local search | One paragraph as a tested, unsuccessful idea |
| Thesis claim | "In the original encoding all four metaheuristics stay 2-10% above the exact optimum and MOPSO leads; the gap is mainly an encoding effect, and with a price encoding at the same budget HADE-NS comes within 0.01-1.7% and is the best of the four on both systems" |
| Claims to avoid | "HADE-NS is the best algorithm" without the encoding; "metaheuristics are needed for this problem"; any valve-point claim beyond robustness |

Optional before writing: a small parameter check for NSGA-II and MOPSO in 25 variables (to firm up limitation 3), and storage combined with the price encoding (limitation 7). Then merge the four branches.

## 8. Added: price encoding plus battery storage (`lambda-storage-pilot`, 10 seeds, IEEE 30-bus 70% deterministic)

Report: `results/lambda_storage_pilot/REPORT.md`. Three existing code paths reproduce bit-for-bit; all 40 runs feasible; the exact optimum with the battery is representable in the 49 variables.

| HADE-NS | original | original + battery | price | price + battery |
|---|---|---|---|---|
| Cost gap to own optimum | 7.05% | 10.30% | 1.68% | 2.41% |
| Lowest cost ($/day) | 10,345 | 10,478 | 9,826 | 9,728 |
| Lowest curtailment (MWh) | 80.3 | 56.7 | 64.6 | 0.0 |

- With the price encoding the algorithms use the battery (HADE-NS: lower cost and zero curtailment in 10 of 10 runs, both significant); in the original encoding they did not. This revises limitation 7 and the storage verdict in section 3.1: the negative result holds for the original encoding only.
- They capture part of its value (HADE-NS about 60% of the 165 $/day saving), so the gap to the new optimum widens slightly (1.68% -> 2.41%).
- Ranking with price + battery: HADE-NS > MOPSO > MOEA/D > NSGA-II; HADE-NS significantly better than each other algorithm on cost gap, curtailment and HV (9 of 9).

## 9. Added: parameter check for MOPSO and NSGA-II (`param-check`, 10 seeds, three cases)

Report: `results/param_check/REPORT.md`. Revises limitation 3.

- NSGA-II's weak price-encoding results were a parameter effect: with a smaller mutation index (eta_m = 5) its cost gap falls to 1.76% (IEEE 30-bus 70%, against 6.71% at default), 0.08% (NREL-118 70%) and 3.21% (with the battery). Tuned NSGA-II is not significantly different from default HADE-NS on IEEE 30-bus 70% (cost gap and HV); HADE-NS stays significantly ahead on NREL-118 70% and with the battery.
- MOPSO's results are not a parameter effect: no setting comes close to HADE-NS (HADE-NS significantly better in 9 of 9 tests), and tuning does not help it significantly anywhere.
- Claims must say "at default settings" for the ranking, and NSGA-II's last place must be attributed to its default mutation index.

## 10. Added: closing checks (`param-check`, `results/final_checks/REPORT.md`)

- **Tuned NSGA-II on fresh seeds (runs 10-29):** the parameter-check result holds. On IEEE 30-bus 70% tuned NSGA-II ties default HADE-NS on cost gap (1.83% / 1.71%) and has a significantly higher HV (0.827 / 0.776); on NREL-118 70% and with the battery, default HADE-NS stays significantly better on cost gap and HV.
- **NREL-118 70% with the battery:** with the price encoding HADE-NS uses the battery (lowest cost down 34,957 $/day, curtailment 9,588 -> 6,402 MWh against a floor of 6,305; both significant), capturing about 38% of its value; in the original encoding all four cut curtailment but none cuts cost. Ranking with price + battery: HADE-NS > MOEA/D > MOPSO > NSGA-II (HADE-NS against MOEA/D not significant on cost gap or HV).
- **Final ranking statement:** HADE-NS at default settings is the most reliable of the four with the price encoding across both systems; a tuned NSGA-II can match it on the IEEE 30-bus system.

## 11. Added: DC network and best-compromise / runtime tables (`network-pilot`, `results/network_pilot/REPORT.md`)

- With losses and line limits (MATPOWER IEEE 30-bus data, Alsac & Stott limits, renewable hub at bus 22), the price encoding keeps HADE-NS within 1.8-2.5% of the exact network optimum, against 8.0-9.9% in the original encoding (significant at all three RE levels); HADE-NS is significantly better than each other algorithm in 26 of 27 tests. In the original encoding with the network MOEA/D, not MOPSO, leads.
- Congestion raises the exact curtailment floor from 64.6 to 469.7 MWh at 70%; with the price encoding every algorithm stays 84-235 MWh above it.
- Best compromise (fuzzy): the price encoding improves it for HADE-NS and MOEA/D everywhere; MOEA/D gives the most accurate compromise point on the copper-plate IEEE 30-bus system. Exact QP: 0.09-0.43 s against 12-270 s per metaheuristic run.
