# Price encoding plus battery storage (IEEE 30-bus, 70% RE, deterministic, 10 seeds)

Branch `lambda-storage-pilot` (from `lambda-pilot`, with the battery code of `flexibility-pilot` added next to the price decoder). 40 new runs; compared with three saved sets on the same seeds. Full tables and tests: `lambda_storage_10seeds.md`; plot: `fronts_lambda_storage.png`; fronts: `fronts_lambda_storage_30_70_10seeds.json`.

## Checks

- Three existing code paths reproduce a saved run bit-for-bit with the combined code: the convex default, the price encoding without a battery, and the battery without the price encoding.
- All 40 new runs are feasible; no archive point exceeds the tolerance. Evaluations as in the main study (16,068-16,132).
- The exact optimum with the battery is representable in the 49 variables (24 prices, one weight, 24 storage powers): a construction reaches cost 9,499.34 (exact 9,499.34), emission 2.6833 (exact 2.6792) and curtailment 0. Any remaining gap is the search's.

## Medians over 10 seeds

| Algorithm | Configuration | Cost gap to own optimum | Lowest cost ($/day) | Lowest curtailment (MWh) | HV (one frame for all four) |
|---|---|---|---|---|---|
| HADE-NS | original | 7.05% | 10,345 | 80.3 | 0.710 |
| HADE-NS | original + battery | 10.30% | 10,478 | 56.7 | 0.683 |
| HADE-NS | price | 1.68% | 9,826 | 64.6 | 0.839 |
| HADE-NS | price + battery | 2.41% | 9,728 | 0.0 | 1.026 |
| MOPSO | original | 7.69% | 10,407 | 65.3 | 0.792 |
| MOPSO | original + battery | 10.73% | 10,519 | 27.7 | 0.796 |
| MOPSO | price | 2.48% | 9,903 | 64.6 | 0.783 |
| MOPSO | price + battery | 3.28% | 9,811 | 0.0 | 0.910 |
| MOEA/D | original | 7.40% | 10,379 | 70.3 | 0.727 |
| MOEA/D | original + battery | 9.26% | 10,379 | 36.2 | 0.772 |
| MOEA/D | price | 2.78% | 9,933 | 64.6 | 0.773 |
| MOEA/D | price + battery | 4.37% | 9,914 | 0.0 | 0.814 |
| NSGA-II | original | 7.85% | 10,422 | 78.1 | 0.657 |
| NSGA-II | original + battery | 11.18% | 10,562 | 59.8 | 0.633 |
| NSGA-II | price | 6.71% | 10,312 | 174.0 | 0.489 |
| NSGA-II | price + battery | 10.63% | 10,509 | 210.4 | 0.385 |

Exact optimum: without the battery cost 9,664.06 and curtailment floor 64.56 MWh; with the battery cost 9,499.34 (1.70% lower) and floor 0.

## Findings (two-sided Mann-Whitney U, Holm; n = 10)

1. **With the price encoding the algorithms do use the battery; in the original encoding they did not.**
   - HADE-NS: lowest cost 9,826 -> 9,728 $/day and lowest curtailment 64.6 -> 0 MWh (both significant), HV 0.839 -> 1.026 (significant). In the original encoding the battery made its lowest cost worse (10,345 -> 10,478).
   - MOPSO: lowest curtailment 64.6 -> 0 (significant); lowest cost 9,903 -> 9,811 and HV 0.783 -> 0.910 (not significant).
   - HADE-NS reaches zero curtailment in 10 of 10 runs, MOPSO in 7, MOEA/D in 6, NSGA-II in none.
2. **They capture only part of the battery's value.** The battery lowers the exact optimum by 165 $/day; HADE-NS's median lowest cost falls by 98 $/day (about 60% of it), MOPSO's by 92, MOEA/D's by 19. So the cost gap to the new, lower optimum widens: HADE-NS 1.68% -> 2.41% (significant), MOEA/D 2.78% -> 4.37% (significant), MOPSO 2.48% -> 3.28% (not significant).
3. **The price encoding is far better than the original encoding when a battery is present.** Against the original encoding with the battery: HADE-NS cost gap 10.30% -> 2.41%, MOPSO 10.73% -> 3.28%, MOEA/D 9.26% -> 4.37% (all significant); HADE-NS curtailment 56.7 -> 0 MWh and HV 0.683 -> 1.026 (significant).
4. **Ranking with the price encoding and the battery:** HADE-NS > MOPSO > MOEA/D > NSGA-II on cost gap, lowest cost, emission gap, curtailment and HV. HADE-NS is significantly better than each other algorithm on cost gap, curtailment and HV (9 of 9 tests). MOPSO is significantly ahead of MOEA/D on HV only.
5. **NSGA-II does not cope:** 10.6% cost gap, 146-342 MWh of curtailment in every run, and lower HV than in any other configuration.
6. **Emission:** HADE-NS's emission gap does not change significantly with the battery (3.25% -> 3.03%); MOEA/D's worsens significantly (5.91% -> 8.15%).

## What this adds to the thesis

- The storage extension's negative result ("the algorithms do not exploit storage") holds only for the original encoding. With the price encoding, HADE-NS, MOPSO and MOEA/D use the battery to remove curtailment, and HADE-NS also lowers its cost.
- The price encoding's advantage is larger with a battery than without it: about 8 points of cost gap for HADE-NS against about 5 points without the battery.
- The extra 24 variables still cost accuracy: the gap to the optimum is larger with the battery than without it, for every algorithm.

Limits: one system, one RE level, deterministic mode, 10 seeds; battery size, efficiency and the thermal-only reserve are assumptions from the storage pilot; storage has no cost term.
