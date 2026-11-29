# Price (lambda) encoding and random-search baseline: smoke test

Branch `lambda-pilot`. IEEE 30-bus, deterministic, 30% and 70% RE, seeds of runs 0-2 (36 runs). Tables: `smoke_table.md`; plot: `fronts_lambda.png`.

## Verdict

- **Cost condition: met.** The median cost gap is below 3% for two algorithms, HADE-NS and MOPSO, at both RE levels (it was 7-9%).
- **"Without loss of HV or feasibility": met at 30%, only partly at 70%.** Feasibility is intact everywhere. At 70% HADE-NS gains HV, but MOPSO loses 0.11 and NSGA-II loses 0.29.
- **By the rule as written this is GO at 30% and not a clean GO at 70%.** My recommendation is to go to 10 seeds anyway, as a study of the encoding: it is the first change that closes most of the gap, and the HV losses at 70% are themselves a result worth measuring properly. Three seeds are indicative only.

## What was built

- Optional decoder in `System` (default off). Decision vector: 24 hourly prices and one weight w, 25 variables instead of 144.
- Blended coefficients b' = w b + (1 - w) s beta and c' = w c + (1 - w) s gamma. Each unit's output is clip((lambda_t - b') / (2 c'), Pmin, Pmax), then the existing repair and the existing evaluate.
- The price variables are stored as u_t in [0, 1] and mapped to lambda_t = lo(w) + u_t (hi(w) - lo(w)), with lo = min b' and hi = max (b' + 2 c' Pmax). The price range depends on w, so fixed bounds on lambda itself are not possible; this keeps every lambda inside the range in the task.
- Emission scale s (cost range / emission range between the exact least-cost and least-emission solutions): **2,302.6 $/t at 30% RE and 2,796.8 $/t at 70% RE.**
- Algorithms: no change inside the four algorithms. One guard in the shared `init_population`: with the decoder on, the thermal seeding of half the population is skipped, because it writes a 144-entry schedule; the population starts uniform in the 25 variables.
- Random search: uniform random vectors in batches of 80, repaired and evaluated, 16,080 evaluations, same archive rule and cap (160).
- Default code path: HADE-NS and MOPSO each reproduce a saved v2 run (30%, seed 300) bit-for-bit. No existing results file was changed.

## Medians over 3 seeds, side by side with the saved v2 runs on the same seeds

### 30% RE

| Algorithm | Encoding | Cost gap | Emission gap | Curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations |
|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.88% | 2.50% | 0.00 | 0.901 | 0.039 | 160 | 16,132 |
| HADE-NS | original | 8.97% | 4.74% | 12.79 | 0.703 | 0.214 | 53 | 16,132 |
| NSGA-II | price | 4.61% | 5.52% | 26.64 | 0.668 | 0.126 | 160 | 16,080 |
| NSGA-II | original | 9.95% | 8.85% | 5.95 | 0.634 | 0.237 | 101 | 16,080 |
| MOPSO | price | 2.55% | 3.93% | 0.00 | 0.837 | 0.057 | 160 | 16,080 |
| MOPSO | original | 8.69% | 2.36% | 5.43 | 0.773 | 0.205 | 69 | 16,080 |
| MOEA/D | price | 3.61% | 7.02% | 17.68 | 0.738 | 0.087 | 160 | 16,068 |
| MOEA/D | original | 9.20% | 6.23% | 4.95 | 0.730 | 0.207 | 160 | 16,068 |
| Random search | price | 7.14% | 9.60% | 99.66 | 0.273 | 0.282 | 16 | 16,080 |
| Random search | original | 15.27% | 21.17% | 351.54 | 0.000 | 0.689 | 10 | 16,080 |

### 70% RE

| Algorithm | Encoding | Cost gap | Emission gap | Curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations |
|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 2.06% | 2.50% | 0.00 | 0.801 | 0.054 | 160 | 16,132 |
| HADE-NS | original | 7.10% | 4.45% | 15.73 | 0.605 | 0.202 | 51 | 16,132 |
| NSGA-II | price | 6.02% | 7.66% | 82.04 | 0.239 | 0.212 | 160 | 16,080 |
| NSGA-II | original | 7.65% | 5.81% | 18.61 | 0.527 | 0.226 | 51 | 16,080 |
| MOPSO | price | 2.56% | 5.28% | 0.00 | 0.634 | 0.081 | 155 | 16,080 |
| MOPSO | original | 7.81% | 1.81% | 1.06 | 0.745 | 0.218 | 65 | 16,080 |
| MOEA/D | price | 3.18% | 5.84% | 0.00 | 0.696 | 0.089 | 160 | 16,068 |
| MOEA/D | original | 6.70% | 5.11% | 7.70 | 0.641 | 0.190 | 159 | 16,068 |
| Random search | price | 12.99% | 12.97% | 264.82 | 0.000 | 0.554 | 6 | 16,080 |
| Random search | original | 38.68% | 27.69% | 987.33 | 0.000 | 1.893 | 2 | 16,080 |

HV of 0.000 means no archive point lies inside the reference box of the main study.

## What the numbers say

- **Cost gap.** It falls for all four algorithms at both levels: to 1.9-2.1% for HADE-NS, 2.6% for MOPSO, 3.2-3.6% for MOEA/D and 4.6-6.0% for NSGA-II.
- **Low-cost end at 30%.** Yes: 11 of the 12 algorithm runs with the price encoding have points below $13,000 (all but one NSGA-II run). In the main study no run did. Lowest cost found: $12,411, against an exact minimum of $12,241.
- **IGD+.** Better for every algorithm at both levels, by a factor of 2 to 5 for HADE-NS, MOPSO and MOEA/D (for example HADE-NS 0.214 -> 0.039 at 30%); NSGA-II at 70% improves only slightly (0.226 -> 0.212).
- **HV.** Up for HADE-NS (+0.20 at both levels) and MOEA/D (+0.01, +0.06); up for MOPSO and NSGA-II at 30% (+0.06, +0.03) and down at 70% (-0.11, -0.29).
- **Where the losses come from.** With the price encoding MOPSO's emission gap grows (1.8% -> 5.3% at 70%): its fronts stop short of the low-emission end. NSGA-II and, at 30%, MOEA/D stay well above the curtailment floor (82, 27 and 18 MWh).
- **Ranking changes.** With the price encoding HADE-NS is first on cost gap, HV and IGD+ at both levels; in the main study MOPSO led on HV. This is 3 seeds and no test was run.
- **Feasibility.** All 36 runs are feasible; no archive point exceeds the tolerance.
- **Budget.** Unchanged: the algorithms use the same evaluations as in the main study.

## Random search in the original space against the v2 algorithms

Far worse than every algorithm, which shows the algorithms do real work in the original encoding:

| RE | Random search cost gap | v2 algorithms cost gap | Random search HV | v2 algorithms HV | Random search IGD+ | v2 algorithms IGD+ |
|---|---|---|---|---|---|---|
| 30% | 15.3% | 8.7-10.0% | 0.000 | 0.63-0.77 | 0.689 | 0.205-0.237 |
| 70% | 38.7% | 6.7-7.8% | 0.000 | 0.53-0.75 | 1.893 | 0.190-0.226 |

Random search in the price encoding is a different matter: at 30% its cost gap (7.1%) is lower than that of all four v2 algorithms in the original encoding (8.7-10.0%). At 70% it is not (13.0% against 6.7-7.8%). The encoding matters at least as much as the choice of algorithm.

## Points to settle before a larger run

- **The encoding uses the model's cost and emission coefficients.** It is the classical equal-incremental-cost rule, so it is not black-box and applies to quadratic costs only. It is fair, because all four algorithms get the same decoder, but the thesis must present it as an encoding that carries problem knowledge.
- **s is taken from the exact optima.** For a full study it would be cleaner to derive s without the exact solution (for example from the coefficient ranges) or to show that the results are not sensitive to it.
- **The emission end at 70%.** The fronts of all four algorithms stop short of the exact low-emission end. Whether this is the encoding, the repair after decoding, or the algorithms is not known from this test.
- **Ramp limits.** The decoder ignores them and the existing repair enforces them afterwards, which is one reason about 2% of the cost gap remains.

## Recommendation

GO to 10 seeds, with these cases: all four algorithms, 30% / 50% / 70%, deterministic first; Robust mode after that. Report HV, IGD+ and the gaps with Mann-Whitney and Holm, as in the main study, and treat the HV losses of MOPSO and NSGA-II at 70% as an open question to confirm or reject, not as noise. If the rule "no loss of HV for the two algorithms" is to be applied strictly at every RE level, the 70% case does not pass on 3 seeds (only HADE-NS does).

## 10-seed run (deterministic, 30% / 50% / 70% RE)

All four algorithms with the price encoding plus both random-search baselines, runs 0-9, against the saved v2 runs on the same seeds. 180 new runs. Full tables and all tests: `lambda_10seeds.md`; plot: `fronts_lambda_10seeds.png`; fronts: `fronts_lambda_10seeds.json`. The emission scale s is still taken from the exact optima (2,302.6, 2,590.0 and 2,796.8 $/t).

| RE | Algorithm | Cost gap: price / original | HV: price / original | IGD+: price / original | Emission gap: price / original |
|---|---|---|---|---|---|
| 30% | HADE-NS | 1.86% / 9.04% | 0.905 / 0.699 | 0.039 / 0.212 | 2.49% / 5.12% |
| 30% | MOPSO | 2.69% / 8.96% | 0.820 / 0.774 | 0.062 / 0.214 | 3.96% / 2.66% |
| 30% | MOEA/D | 3.79% / 8.06% | 0.775 / 0.751 | 0.082 / 0.179 | 6.92% / 5.96% |
| 30% | NSGA-II | 5.42% / 10.02% | 0.564 / 0.639 | 0.173 / 0.240 | 4.69% / 8.87% |
| 50% | HADE-NS | 1.95% / 8.47% | 0.826 / 0.631 | 0.044 / 0.206 | 2.92% / 5.38% |
| 50% | MOPSO | 2.66% / 8.60% | 0.709 / 0.757 | 0.067 / 0.206 | 4.30% / 2.49% |
| 50% | MOEA/D | 2.95% / 8.52% | 0.726 / 0.687 | 0.061 / 0.203 | 6.85% / 5.26% |
| 50% | NSGA-II | 7.57% / 9.10% | 0.242 / 0.566 | 0.239 / 0.227 | 6.35% / 7.55% |
| 70% | HADE-NS | 2.11% / 7.05% | 0.770 / 0.602 | 0.055 / 0.201 | 3.18% / 4.48% |
| 70% | MOPSO | 2.74% / 7.69% | 0.646 / 0.756 | 0.081 / 0.214 | 4.85% / 1.80% |
| 70% | MOEA/D | 3.13% / 7.40% | 0.669 / 0.668 | 0.086 / 0.208 | 6.36% / 4.23% |
| 70% | NSGA-II | 6.08% / 7.85% | 0.269 / 0.546 | 0.206 / 0.237 | 7.70% / 6.13% |

Findings (two-sided Mann-Whitney U, Holm; n = 10):

- **Feasibility.** All 180 new runs are feasible; no archive point exceeds the tolerance.
- **Cost gap.** Significantly lower with the price encoding for all four algorithms at all three RE levels. Three algorithms are at or below 3.8%; HADE-NS is at 1.9-2.1%.
- **IGD+.** Significantly better for HADE-NS, MOPSO and MOEA/D at all three levels. For NSGA-II it is significantly better at 30% only.
- **HV.** Significantly higher for HADE-NS at all three levels. MOPSO: significantly higher at 30%, significantly lower at 50% and 70%. MOEA/D: no significant change. NSGA-II: significantly lower at 50% and 70%.
- **Emission gap.** Better for HADE-NS (significant at 30% and 50%), significantly worse for MOPSO and MOEA/D at all three levels. The price encoding costs these two the low-emission end.
- **Curtailment.** HADE-NS, MOPSO and (from 50%) MOEA/D reach the floor. NSGA-II ends 54-110 MWh above it, significantly worse than in the original encoding.
- **Ranking with the price encoding.** HADE-NS is first on cost gap, HV and IGD+ at all three levels, and significantly better than each of the other three on all three metrics (27 of 27 pairwise tests). NSGA-II is last everywhere. MOPSO and MOEA/D are close: MOPSO has the lower cost gap, and the two are not significantly different on HV or IGD+.
- **Ranking in the original encoding (same seeds).** HV: MOPSO > MOEA/D > HADE-NS > NSGA-II at all three levels, as in the main study.
- **Random search.** In the original space: cost gap 15%, 25% and 39%, HV 0, far worse than every algorithm. In the price encoding: 7.9%, 11.0% and 12.9%; at 30% that is below all four algorithms in the original encoding, at 50% and 70% it is not.

Limits: one system, deterministic mode only, 10 seeds, and s is taken from the exact optima. The ranking is specific to this encoding: the algorithms were not retuned for 25 variables, and NSGA-II in particular behaves very differently.

## Sensitivity to the emission scale s (10 seeds, 30% and 70% RE)

Three further values of s for all four algorithms (240 runs), compared with the 10-seed run above. Full tables: `lambda_s_sensitivity.md`; fronts: `fronts_lambda_s_sensitivity.json`.

| RE | 0.25x | 1x (exact optima) | 4x | From the coefficients only |
|---|---|---|---|---|
| 30% | 575.6 | 2,302.6 | 9,210.3 | 9,539.5 |
| 70% | 699.2 | 2,796.8 | 11,187.1 | 9,539.5 |

The coefficient value is the mean marginal cost divided by the mean marginal emission at mid-range output. It needs no exact solution and is the same for every scenario.

Results:

- **Feasibility.** All 240 runs are feasible.
- **s has little effect.** Over a 16-fold range of s, a Kruskal-Wallis test (Holm over the four algorithms) finds a significant effect in 4 of 40 algorithm-metric combinations, all for MOPSO: cost gap, HV and IGD+ at 30%, and emission gap at 70%. HADE-NS, NSGA-II and MOEA/D show none.
- **HADE-NS is unaffected.** Its cost gap is 1.7-1.9% at 30% and 1.7-2.1% at 70% for every s; HV 0.904-0.907 and 0.768-0.793; IGD+ 0.038-0.040 and 0.049-0.055.
- **The ranking holds for every s.** HADE-NS is first on cost gap, HV and IGD+ at both RE levels, and significantly better than each of the other three on all three metrics for all four values of s (72 of 72 tests). NSGA-II is last everywhere. MOPSO and MOEA/D swap second and third place on HV depending on s.
- **The cost-gap gain holds for every s.** It is significantly lower than in the original encoding for all four algorithms at 30%, and for HADE-NS, MOPSO and MOEA/D at 70%. For NSGA-II at 70% it is significant only at 1x; at the other three values its gap (6.7-8.3%) is not significantly different from the original 7.85%.
- **The HV pattern holds too.** HADE-NS gains HV significantly for every s at both levels; at 70% MOPSO and NSGA-II lose HV significantly for every s.
- **The coefficient-based s is at least as good as the one from the exact optima.** With it, HADE-NS has its lowest cost gaps (1.71% and 1.68%), and MOPSO has its best HV and IGD+ at 30%. The one exception is MOPSO's emission gap at 70%, which is lowest with 0.25x (3.1%, against 4.3% with the coefficient value).

Conclusion: the results do not depend on taking s from the exact optima. The coefficient-based s (9,539.5 $/t) should be used from here on, which removes the objection that the encoding uses information from the exact solution.

## NREL-118 with the price encoding (10 seeds, deterministic, 30% / 50% / 70% RE)

Four algorithms plus both random-search baselines, runs 0-9, same budget as the main study (25,100 evaluations), against the saved v2 runs on the same seeds. 180 new runs. Emission scale s = 138.16 $/t, from the coefficients only. Full tables and tests: `lambda_118_10seeds.md`; plot: `fronts_lambda_118_10seeds.png`; fronts: `fronts_lambda_118_10seeds.json`. There is no IGD+ for this system, because its exact front is essentially one point. The largest possible HV in this frame is 1.331.

| RE | Algorithm | Cost gap: price / original | Emission gap: price / original | Curtailment above floor (MWh): price / original | HV: price / original |
|---|---|---|---|---|---|
| 30% | HADE-NS | 0.21% / 6.35% | 0.14% / 4.35% | 0 / 454 | 1.278 / 0.135 |
| 30% | MOEA/D | 0.41% / 7.86% | 0.28% / 4.55% | 0 / 258 | 1.227 / 0.114 |
| 30% | NSGA-II | 1.92% / 8.16% | 1.50% / 4.74% | 1,604 / 446 | 0.408 / 0.088 |
| 30% | MOPSO | 4.13% / 5.25% | 2.84% / 3.41% | 1,518 / 110 | 0.229 / 0.322 |
| 50% | HADE-NS | 0.20% / 4.68% | 0.14% / 3.42% | 0 / 520 | 1.268 / 0.137 |
| 50% | MOEA/D | 0.22% / 6.32% | 0.15% / 3.66% | 0 / 288 | 1.261 / 0.100 |
| 50% | NSGA-II | 1.41% / 6.42% | 1.09% / 3.88% | 1,451 / 741 | 0.428 / 0.068 |
| 50% | MOPSO | 3.22% / 3.96% | 2.32% / 2.72% | 560 / 83 | 0.344 / 0.322 |
| 70% | HADE-NS | 0.01% / 2.93% | 0.01% / 2.31% | 0 / 991 | 1.325 / 0.156 |
| 70% | MOEA/D | 0.09% / 4.41% | 0.07% / 2.51% | 0 / 355 | 1.289 / 0.119 |
| 70% | NSGA-II | 0.83% / 4.58% | 0.70% / 2.97% | 1,117 / 1,374 | 0.523 / 0.031 |
| 70% | MOPSO | 2.37% / 1.83% | 1.77% / 1.42% | 859 / 21 | 0.269 / 0.584 |

Findings (two-sided Mann-Whitney U, Holm; n = 10):

- **Feasibility and validity.** All 180 runs are feasible, no archive point exceeds the tolerance, and no run is below the exact optimum (the closest is 0.004% above it).
- **HADE-NS and MOEA/D reach the optimum.** Cost gap 0.01-0.21% and 0.09-0.41%, curtailment at the floor, HV 1.23-1.33 out of 1.331. Against the original encoding every one of these changes is significant.
- **NSGA-II improves on cost and emission (significant at all three levels) but not on curtailment**: it stays 1,100-1,600 MWh above the floor, significantly worse than before at 30% and 50%. Its HV rises (significant at 70% only).
- **MOPSO does not benefit.** Its cost gap is significantly lower at 30% and 50% but significantly higher at 70% (2.37% against 1.83%), its curtailment is far from the floor (560-1,520 MWh against 21-110), and its HV falls significantly at 70% (0.584 -> 0.269).
- **Ranking with the price encoding:** HADE-NS > MOEA/D > NSGA-II > MOPSO on cost gap, emission gap and HV at all three levels. HADE-NS is significantly better than NSGA-II and MOPSO everywhere, and significantly better than MOEA/D at 30% and 70%; at 50% the two are not significantly different.
- **Ranking in the original encoding (same seeds):** MOPSO > HADE-NS > MOEA/D > NSGA-II, as in the main study. The encoding reverses MOPSO's position from first to last.
- **Random search.** Original space: cost gap 13%, 19% and 27%, HV 0. Price encoding: 7.7%, 8.9% and 10.6%, HV 0. Unlike on the IEEE 30-bus system, random search in the price encoding does not beat the algorithms in the original encoding here.
- **Runtime.** Similar to the main study: about 35-45 s per run, MOEA/D about 320 s.

Across both systems: the price encoding closes most or all of the gap to the exact optimum for HADE-NS and MOEA/D, HADE-NS is first on both systems, and MOPSO, the leader in the original encoding, loses its lead on the IEEE 30-bus system and falls to last on NREL-118.

## Robust mode with the price encoding (both systems, 10 seeds, 30% / 50% / 70% RE)

Four algorithms plus both random-search baselines, Robust seeds of runs 0-9, against the saved v2 Robust runs on the same seeds. 360 new runs. Emission scale from the coefficients only on both systems (9,539.5 $/t and 138.16 $/t). Full tables and tests: `lambda_30_robust_10seeds.md`, `lambda_118_robust_10seeds.md`; fronts: `fronts_lambda_30_robust_10seeds.json`, `fronts_lambda_118_robust_10seeds.json`.

All 360 runs are feasible, no archive point exceeds the tolerance, and no run is below the exact optimum (closest: 1.07% above it on the IEEE 30-bus system, 0.007% on NREL-118).

### IEEE 30-bus, Robust (price / original)

| RE | Algorithm | Cost gap | HV | IGD+ |
|---|---|---|---|---|
| 30% | HADE-NS | 1.62% / 9.01% | 0.875 / 0.643 | 0.037 / 0.215 |
| 30% | MOPSO | 2.41% / 8.50% | 0.796 / 0.745 | 0.059 / 0.207 |
| 30% | MOEA/D | 3.12% / 8.84% | 0.806 / 0.705 | 0.064 / 0.199 |
| 30% | NSGA-II | 5.17% / 10.11% | 0.484 / 0.599 | 0.163 / 0.243 |
| 50% | HADE-NS | 1.78% / 8.50% | 0.830 / 0.606 | 0.040 / 0.208 |
| 50% | MOPSO | 2.32% / 8.44% | 0.717 / 0.738 | 0.059 / 0.200 |
| 50% | MOEA/D | 3.14% / 8.18% | 0.682 / 0.692 | 0.076 / 0.191 |
| 50% | NSGA-II | 6.70% / 9.19% | 0.274 / 0.566 | 0.226 / 0.228 |
| 70% | HADE-NS | 1.83% / 7.27% | 0.764 / 0.603 | 0.047 / 0.197 |
| 70% | MOPSO | 3.37% / 7.77% | 0.550 / 0.750 | 0.103 / 0.204 |
| 70% | MOEA/D | 3.59% / 7.84% | 0.445 / 0.651 | 0.123 / 0.209 |
| 70% | NSGA-II | 6.97% / 8.20% | 0.187 / 0.528 | 0.247 / 0.234 |

- Cost gap: significantly lower with the price encoding for all four algorithms at 30% and 50%, and for HADE-NS, MOPSO and MOEA/D at 70% (NSGA-II at 70% is lower but not significant).
- HADE-NS: cost gap, emission gap, curtailment, HV and IGD+ are all significantly better at all three levels.
- HV at 70%: significantly lower for MOPSO, MOEA/D and NSGA-II. In Robust mode MOEA/D also loses HV at 70% (0.651 -> 0.445), which it did not in deterministic mode.
- Ranking with the price encoding: HADE-NS first on cost gap, HV and IGD+ at all three levels, significantly better than each of the other three on all three metrics (27 of 27 tests). NSGA-II last.

### NREL-118, Robust (price / original)

| RE | Algorithm | Cost gap | Curtailment above floor (MWh) | HV (max 1.331) |
|---|---|---|---|---|
| 30% | HADE-NS | 0.31% / 6.48% | 0 / 496 | 1.254 / 0.127 |
| 30% | MOEA/D | 0.36% / 7.85% | 0 / 184 | 1.242 / 0.123 |
| 30% | NSGA-II | 1.53% / 8.20% | 1,265 / 445 | 0.570 / 0.093 |
| 30% | MOPSO | 3.43% / 5.65% | 0 / 122 | 0.603 / 0.283 |
| 50% | HADE-NS | 0.20% / 4.98% | 0 / 536 | 1.269 / 0.138 |
| 50% | MOEA/D | 0.28% / 6.61% | 0 / 242 | 1.246 / 0.106 |
| 50% | NSGA-II | 1.73% / 6.76% | 1,945 / 768 | 0.240 / 0.067 |
| 50% | MOPSO | 3.94% / 4.43% | 1,780 / 90 | 0.132 / 0.308 |
| 70% | HADE-NS | 0.02% / 3.36% | 0 / 853 | 1.325 / 0.139 |
| 70% | MOEA/D | 0.07% / 4.92% | 0 / 403 | 1.302 / 0.111 |
| 70% | NSGA-II | 1.05% / 5.07% | 1,312 / 1,280 | 0.376 / 0.034 |
| 70% | MOPSO | 2.46% / 2.40% | 0 / 55 | 0.523 / 0.500 |

- HADE-NS and MOEA/D: cost gap, emission gap, curtailment and HV are all significantly better with the price encoding at all three levels; both are within 0.4% of the exact optimum and at the curtailment floor.
- NSGA-II: cost and emission gaps significantly better at all three levels; curtailment significantly worse at 30% and 50%.
- MOPSO: cost gap significantly lower at 30% only; no significant change at 50% and 70%. Its HV rises significantly at 30% and does not change significantly at 50% and 70%.
- Ranking with the price encoding: HADE-NS > MOEA/D first and second on cost gap, emission gap and HV at all three levels; MOPSO last on cost and emission gap. HADE-NS is significantly better than NSGA-II and MOPSO everywhere. HADE-NS against MOEA/D is not significant on cost gap, emission gap or HV at any level in Robust mode; the two are effectively tied at the optimum.
- Ranking in the original encoding (same seeds): MOPSO > HADE-NS > MOEA/D > NSGA-II, as in the main study.

### Random search, Robust

Original space: cost gap 15-35% (IEEE 30-bus) and 13-25% (NREL-118), HV 0, far worse than every algorithm. Price encoding: 8.3-13.3% and 7.6-10.0%.

## Summary across systems and modes

The deterministic findings carry over to Robust mode on both systems. With the price encoding, HADE-NS has the lowest cost gap in all 12 scenario-mode-system groups: about 1.6-2.1% on the IEEE 30-bus system and 0.01-0.31% on NREL-118. It is significantly better than every other algorithm on the IEEE 30-bus system; on NREL-118 it shares first place with MOEA/D (significantly ahead in deterministic mode at 30% and 70%, not significantly in Robust mode). In the original encoding MOPSO leads on HV throughout.
