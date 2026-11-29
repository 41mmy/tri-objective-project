# Price encoding on the valve-point (non-convex) variant

Branch `lambda-vpe-pilot` (from `lambda-pilot`, with the valve-point cost term, coefficients, pilot runs and reference file brought over unchanged from `valve-point-pilot`). IEEE 30-bus, deterministic, 30% / 50% / 70% RE, 10 seeds, four algorithms: 120 new runs. Full tables and tests: `lambda_vpe_10seeds.md`; plot: `fronts_lambda_vpe.png`; fronts: `fronts_lambda_vpe_30_10seeds.json`.

**The valve-point coefficients are synthetic** (see `simulation/valve_point_data.py`). Nothing here is a result for a published valve-point data set.

## Checks

- Convex default path: a saved v2 run reproduces bit-for-bit.
- Valve-point path in the original encoding: two saved valve-point pilot runs (HADE-NS, MOPSO) reproduce bit-for-bit, so the ported cost term is identical to the pilot's.
- All 120 new runs are feasible; no archive point exceeds the tolerance. Evaluation budget as in the main study.

## Setup

- The decoder uses the quadratic cost and emission coefficients only. The valve-point term is added in the evaluation, so the decoder no longer gives the least-cost output of each hour.
- Emission scale s = 9,539.5 $/t, from the coefficients only.
- Baseline: the valve-point pilot runs in the original encoding, same seeds.
- There is no exact optimum. Cost is reported above the lower bound (the convex optimum) and above the best known cost, which in every scenario is still the pilot's multistart local search.
- HV in the pilot's frame, so the original-encoding values equal the pilot's. IGD+ against a best-known front that now includes the new runs, so those values differ from the pilot report.

## Medians over 10 seeds (price / original encoding)

| RE | Algorithm | Cost above best known | Cost above lower bound | HV | IGD+ |
|---|---|---|---|---|---|
| 30% | HADE-NS | 6.55% / 12.76% | 11.08% / 17.55% | 0.642 / 0.438 | 0.016 / 0.147 |
| 30% | MOPSO | 7.35% / 12.26% | 11.91% / 17.03% | 0.585 / 0.510 | 0.030 / 0.134 |
| 30% | MOEA/D | 7.98% / 12.67% | 12.57% / 17.45% | 0.562 / 0.481 | 0.032 / 0.120 |
| 30% | NSGA-II | 9.85% / 13.96% | 14.52% / 18.80% | 0.387 / 0.421 | 0.122 / 0.156 |
| 50% | HADE-NS | 4.82% / 13.03% | 9.89% / 18.50% | 0.534 / 0.358 | 0.022 / 0.217 |
| 50% | MOPSO | 6.56% / 12.18% | 11.72% / 17.61% | 0.453 / 0.480 | 0.046 / 0.171 |
| 50% | MOEA/D | 6.63% / 11.92% | 11.79% / 17.33% | 0.434 / 0.423 | 0.048 / 0.159 |
| 50% | NSGA-II | 11.50% / 12.68% | 16.89% / 18.13% | 0.124 / 0.350 | 0.225 / 0.197 |
| 70% | HADE-NS | 5.60% / 12.53% | 10.51% / 17.76% | 0.468 / 0.321 | 0.052 / 0.273 |
| 70% | MOPSO | 8.04% / 10.51% | 13.07% / 15.65% | 0.346 / 0.501 | 0.126 / 0.166 |
| 70% | MOEA/D | 9.31% / 11.41% | 14.39% / 16.60% | 0.262 / 0.411 | 0.158 / 0.209 |
| 70% | NSGA-II | 11.25% / 11.66% | 16.43% / 16.86% | 0.064 / 0.313 | 0.333 / 0.230 |

## Findings (two-sided Mann-Whitney U, Holm; n = 10)

- **The price encoding still helps on the non-convex cost, but less.** The cost falls significantly for all four algorithms at 30% and 50% and for HADE-NS, MOPSO and MOEA/D at 70%. For HADE-NS the distance to the best known cost roughly halves (12.5-13.0% -> 4.8-6.6%). In the convex model the same encoding brought it to about 2% of the exact optimum.
- **No run reaches the local-search cost.** 0 of 120 price-encoding runs are below the pilot's multistart local search. The best run is 5.7%, 4.2% and 5.1% above it (30 / 50 / 70%). The best original-encoding run was 9.9%, 10.3% and 9.2% above it.
- **HADE-NS is first with the price encoding** on cost, HV and IGD+ at all three levels, and significantly better than each of the other three on cost and HV everywhere (18 of 18 tests) and on IGD+ in 8 of 9 (not against MOEA/D at 50%). In the original encoding on this variant it was third or last on cost and IGD+.
- **HV.** Significantly higher for HADE-NS at all three levels. MOPSO: higher at 30%, significantly lower at 50% and 70%. MOEA/D: significantly lower at 70%. NSGA-II: significantly lower at 50% and 70%.
- **Emission gap.** Significantly better for HADE-NS at all three levels; significantly worse for MOPSO at all three and for MOEA/D at 50% and 70%.
- **NSGA-II** stays 55-111 MWh above the curtailment floor, as in the convex model.
- **Ranking.** Price encoding: HADE-NS > MOPSO > MOEA/D > NSGA-II on cost, HV and IGD+ at all three levels. Original encoding (HV): MOPSO > MOEA/D > HADE-NS > NSGA-II.

## What this means

- The ranking found with the price encoding in the convex model (HADE-NS first, NSGA-II last, MOPSO losing its HV lead at 50% and 70%) repeats under a non-convex cost. It is not an artefact of convexity.
- The size of the gain depends on convexity. The decoder is built on the quadratic part of the cost; with a valve-point term worth 6-7% of the cost at the convex optimum, about 5-7% remains for the best algorithm.
- The pilot's conclusion about this variant stands: a convex solve followed by a local search still beats every metaheuristic run in both encodings. This run does not support a claim that metaheuristics are needed for the non-convex case.

Limits: synthetic coefficients, one system, deterministic mode, 10 seeds, no exact reference.
