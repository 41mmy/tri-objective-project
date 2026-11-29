# Price encoding: 30-seed study (both systems, both modes)

IEEE 30-bus and NREL-118, Deterministic and Robust, 30% / 50% / 70% RE, runs 0-29, four algorithms plus two random-search baselines: 2,160 runs (650 reused from the 10-seed studies, checked identical to fresh runs; 1,510 new). Same seeds, budget, reference optimum and HV frame as the main study. Emission scale from the coefficients only: 9,539.5 $/t (IEEE 30-bus) and 138.16 $/t (NREL-118).

Per-case tables and every test: `lambda_30_deterministic_30seeds.md`, `lambda_30_robust_30seeds.md`, `lambda_118_deterministic_30seeds.md`, `lambda_118_robust_30seeds.md`. Fronts: `fronts_lambda_<system>_<mode>_30seeds.json`.

All 2,160 runs are feasible, no archive point exceeds the tolerance, and no run is below the exact optimum (closest: 1.07% above it on the IEEE 30-bus system, 0.004% on NREL-118).

Tests: two-sided Mann-Whitney U, n = 30, Holm correction; price against original encoding per algorithm (Holm over 4), algorithm against algorithm (Holm over 6).

## Median cost gap to the exact optimum (price / original encoding)

| System | Mode | RE | HADE-NS | MOPSO | MOEA/D | NSGA-II |
|---|---|---|---|---|---|---|
| IEEE 30-bus | Deterministic | 30% | 1.70% / 8.97% | 2.39% / 8.83% | 3.01% / 8.40% | 4.95% / 9.97% |
| IEEE 30-bus | Deterministic | 50% | 1.67% / 8.26% | 2.48% / 8.66% | 2.92% / 8.49% | 6.34% / 9.18% |
| IEEE 30-bus | Deterministic | 70% | 1.69% / 7.10% | 2.66% / 7.24% | 3.03% / 7.76% | 6.73% / 7.93% |
| IEEE 30-bus | Robust | 30% | 1.69% / 8.77% | 2.20% / 9.04% | 3.06% / 8.48% | 4.77% / 10.10% |
| IEEE 30-bus | Robust | 50% | 1.63% / 8.30% | 2.36% / 8.38% | 3.03% / 8.52% | 6.19% / 9.27% |
| IEEE 30-bus | Robust | 70% | 1.71% / 7.28% | 3.32% / 7.78% | 3.55% / 8.02% | 6.53% / 8.17% |
| NREL-118 | Deterministic | 30% | 0.28% / 6.33% | 3.89% / 5.46% | 0.43% / 7.84% | 1.49% / 8.17% |
| NREL-118 | Deterministic | 50% | 0.19% / 4.71% | 3.42% / 3.96% | 0.24% / 6.31% | 1.40% / 6.47% |
| NREL-118 | Deterministic | 70% | 0.01% / 2.91% | 2.37% / 1.85% | 0.07% / 4.31% | 0.85% / 4.56% |
| NREL-118 | Robust | 30% | 0.30% / 6.49% | 3.55% / 5.61% | 0.36% / 7.86% | 1.40% / 8.24% |
| NREL-118 | Robust | 50% | 0.20% / 4.89% | 3.87% / 4.29% | 0.27% / 6.56% | 1.60% / 6.77% |
| NREL-118 | Robust | 70% | 0.02% / 3.37% | 2.67% / 2.35% | 0.08% / 4.93% | 0.89% / 5.07% |

## Median hypervolume (price / original encoding)

| System | Mode | RE | HADE-NS | MOPSO | MOEA/D | NSGA-II |
|---|---|---|---|---|---|---|
| IEEE 30-bus | Deterministic | 30% | 0.906 / 0.689 | 0.837 / 0.779 | 0.813 / 0.747 | 0.568 / 0.639 |
| IEEE 30-bus | Deterministic | 50% | 0.834 / 0.632 | 0.719 / 0.752 | 0.700 / 0.685 | 0.344 / 0.570 |
| IEEE 30-bus | Deterministic | 70% | 0.772 / 0.593 | 0.639 / 0.753 | 0.652 / 0.654 | 0.102 / 0.533 |
| IEEE 30-bus | Robust | 30% | 0.877 / 0.654 | 0.806 / 0.741 | 0.810 / 0.728 | 0.453 / 0.609 |
| IEEE 30-bus | Robust | 50% | 0.825 / 0.628 | 0.719 / 0.743 | 0.706 / 0.683 | 0.327 / 0.568 |
| IEEE 30-bus | Robust | 70% | 0.768 / 0.593 | 0.544 / 0.745 | 0.582 / 0.646 | 0.173 / 0.537 |
| NREL-118 | Deterministic | 30% | 1.259 / 0.134 | 0.368 / 0.296 | 1.226 / 0.114 | 0.447 / 0.087 |
| NREL-118 | Deterministic | 50% | 1.270 / 0.141 | 0.251 / 0.351 | 1.254 / 0.103 | 0.528 / 0.068 |
| NREL-118 | Deterministic | 70% | 1.325 / 0.159 | 0.262 / 0.560 | 1.300 / 0.121 | 0.625 / 0.032 |
| NREL-118 | Robust | 30% | 1.258 / 0.139 | 0.494 / 0.299 | 1.242 / 0.121 | 0.662 / 0.091 |
| NREL-118 | Robust | 50% | 1.269 / 0.143 | 0.121 / 0.329 | 1.240 / 0.105 | 0.271 / 0.066 |
| NREL-118 | Robust | 70% | 1.322 / 0.143 | 0.282 / 0.513 | 1.300 / 0.110 | 0.581 / 0.034 |

The largest possible HV in these frames is 1.331.

## Findings

IEEE 30-bus (IGD+ for HADE-NS: 0.038-0.049 with the price encoding against 0.198-0.213):

- Cost gap: significantly lower with the price encoding for all four algorithms in all six groups, except NSGA-II at 70% deterministic (lower, not significant).
- HADE-NS: cost gap, emission gap, curtailment, HV and IGD+ all significantly better in all six groups.
- HADE-NS is first on cost gap, HV and IGD+ in all six groups and significantly better than each other algorithm on all three metrics (54 of 54 tests).
- HV losses: MOPSO significantly lower at 50% and 70% in both modes (higher at 30%); NSGA-II significantly lower in five of six groups; MOEA/D significantly lower at 70% Robust only.
- Emission gap: significantly worse for MOPSO and MOEA/D in all six groups.
- NSGA-II stays 58-127 MWh above the curtailment floor.

NREL-118:

- HADE-NS and MOEA/D: cost gap, emission gap, curtailment and HV all significantly better in all six groups; both within 0.43% of the exact optimum and at the curtailment floor.
- HADE-NS is first on cost gap and HV in all six groups; significantly better than NSGA-II and MOPSO everywhere, and than MOEA/D in five of six groups (not at 30% Robust). With 10 seeds the Robust comparisons with MOEA/D were not significant; with 30 seeds two of the three are.
- NSGA-II: cost and emission gaps significantly better in all six groups; curtailment 880-1,840 MWh above the floor.
- MOPSO: cost gap significantly lower at 30% (both modes) and 50% deterministic, significantly higher at 70% deterministic, no significant change otherwise. It is last on cost gap in all six groups. Its HV falls significantly at 70% deterministic and 50% Robust and rises significantly at 30% Robust.

Both systems:

- Ranking with the price encoding: HADE-NS first in all 12 groups on cost gap and HV. Ranking in the original encoding on HV: MOPSO first in all 12 groups.
- Random search in the original space: cost gap 15-39% (IEEE 30-bus) and 13-27% (NREL-118), HV 0 everywhere: far worse than every algorithm. In the price encoding: 8.3-14.3% and 7.5-10.3%.

The 30-seed results agree with the 10-seed results in every conclusion; the only changes are in which near-ties reach significance.

Limits: quadratic costs only (the decoder uses the cost and emission coefficients); no algorithm was retuned for 25 variables.
