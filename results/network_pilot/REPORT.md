# Items 1 and 4: DC network (losses, line limits) and best-compromise / runtime tables

Branch `network-pilot` (from `param-check`). Tables: `network_10seeds.md`, `exact_network.json`, `../bcs_runtime/bcs_runtime.md`.

## Item 1: IEEE 30-bus with the DC network

### Model

- Network data: MATPOWER `case_ieee30.m` (bus loads, generator buses 1, 2, 5, 8, 11, 13, branch r and x) and the Alsac & Stott line limits from MATPOWER `case30.m` (same 41 branches). The total bus load is 283.4 MW, equal to the model's peak demand, and the generator buses match the six units.
- DC power flow with a PTDF matrix (slack bus 1, tap ratios ignored); losses r f^2 on every line; hourly demand spread by the IEEE bus-load shares.
- **Assumption:** wind and solar sit at one hub at bus 22 (a generator site in MATPOWER case30). With this placement no line limit binds at 30% RE, and 15-18 line-hours bind at 50-70%. In the exact model a hub at bus 27 gives stronger congestion (floor 245 / 694 MWh at 50% / 70%), and splitting wind and solar between buses 22 and 27 gives milder congestion (27 / 300 MWh).
- Exact reference: the convex model with the losses linearised successively until the nonlinear balance holds (residual at most 2.2e-12 MW); 50-point exact cost-emission fronts per RE level. The algorithms' evaluation reproduces the exact solutions with no violation.
- Convergence: the cost and emission solves stop within 9 iterations. At 50% RE the curtailment floor converged within 3 iterations; the remaining iterations only moved the thermal dispatch among solutions with equal curtailment (dispatch steps of 3e-5 to 4e-4 MW, curtailment change at most 2e-11 MWh), so the 60-iteration cap was reached without affecting the floor (71.020 MWh).
- Evaluation shared by both encodings: the hub is curtailed when demand is covered or when its injection would overload a line, and the thermal repair targets demand plus losses. The price decoder adds loss penalty factors 1 / (1 - dLoss/dP).
- All earlier code paths reproduce their saved runs bit-for-bit (convex default, price encoding, price encoding with the battery).

### Exact effect of the network

| RE | Least cost: copper plate / network ($/day) | Unavoidable curtailment: copper plate / network (MWh/day) | Losses at least cost (MWh/day) | Binding line-hours |
|---|---|---|---|---|
| 30% | 12,241 / 12,619 | 0 / 0 | 123.2 | 0 |
| 50% | 10,859 / 11,580 | 5.3 / 71.0 | 113.1 | 15 |
| 70% | 9,664 / 11,403 | 64.6 / 469.7 | 112.5 | 18 |

### Results, 10 seeds, deterministic (median, original / price encoding)

| RE | Algorithm | Cost gap | HV | IGD+ | Curtailment above floor (MWh) |
|---|---|---|---|---|---|
| 30% | HADE-NS | 8.01% / 1.89% | 0.803 / 0.954 | 0.216 / 0.073 | 17.3 / 16.5 |
| 30% | MOPSO | 9.13% / 2.98% | 0.832 / 0.848 | 0.249 / 0.115 | 6.9 / 31.9 |
| 30% | MOEA/D | 7.22% / 3.94% | 0.851 / 0.895 | 0.182 / 0.101 | 6.0 / 16.5 |
| 30% | NSGA-II | 8.52% / 5.72% | 0.767 / 0.667 | 0.230 / 0.223 | 5.5 / 78.7 |
| 50% | HADE-NS | 9.86% / 1.83% | 0.601 / 0.829 | 0.308 / 0.106 | 149.6 / 84.4 |
| 50% | MOPSO | 11.43% / 2.18% | 0.593 / 0.783 | 0.353 / 0.122 | 149.0 / 89.0 |
| 50% | MOEA/D | 9.67% / 3.97% | 0.649 / 0.710 | 0.292 / 0.154 | 119.0 / 103.4 |
| 50% | NSGA-II | 9.74% / 7.64% | 0.593 / 0.499 | 0.297 / 0.302 | 111.5 / 213.3 |
| 70% | HADE-NS | 9.93% / 2.51% | 0.547 / 0.785 | 0.318 / 0.114 | 181.1 / 117.8 |
| 70% | MOPSO | 10.31% / 3.54% | 0.570 / 0.709 | 0.343 / 0.145 | 172.2 / 128.9 |
| 70% | MOEA/D | 7.26% / 5.13% | 0.648 / 0.686 | 0.232 / 0.172 | 132.3 / 132.7 |
| 70% | NSGA-II | 9.30% / 8.48% | 0.579 / 0.462 | 0.288 / 0.315 | 137.2 / 235.4 |

All 240 runs are feasible; no archive point is below the exact optimum.

Findings (two-sided Mann-Whitney U, Holm; n = 10):

1. **The price encoding still works with losses and congestion.** The cost gap falls significantly for HADE-NS, MOPSO and MOEA/D at all three RE levels (and for NSGA-II at 30% and 50%). HADE-NS goes from 8.0-9.9% to 1.8-2.5%; its IGD+ falls from 0.22-0.32 to 0.07-0.11 (significant everywhere).
2. **Ranking with the price encoding:** HADE-NS first on cost gap, HV and IGD+ at all three levels, significantly better than each other algorithm in 26 of 27 tests (the exception: cost gap against MOPSO at 50%).
3. **Ranking in the original encoding changes with the network:** MOEA/D, not MOPSO, is first on HV, cost gap and IGD+ at most levels. The ranking depends on the model as well as on the encoding.
4. **Congestion-driven curtailment:** with the price encoding HADE-NS and MOPSO are significantly closer to the congestion floor at 50% and 70% (HADE-NS 181 -> 118 MWh above it at 70%), but with the price encoding every algorithm stays 84-235 MWh above it; at 30% the original encoding is significantly closer to the floor for MOPSO, MOEA/D and NSGA-II.
5. **NSGA-II at default settings again loses with the price encoding on HV** (significantly lower at 30% and 70%) **and on curtailment** (significantly worse at all three levels), as in the copper-plate model; its mutation index was not tuned here.
6. **Cost of the network model:** runs take 50-110 s (MOEA/D about 500 s), against 12-40 s without the network.

## Item 4: best-compromise solutions and run times (30 seeds, saved runs)

Best compromise = the archive point with the largest normalised sum of linear fuzzy memberships. Its accuracy is measured as the cost above the exact front at the same emission (IEEE 30-bus) or above the exact minimum cost (NREL-118).

- With the price encoding the best-compromise point improves for HADE-NS and MOEA/D in every group (IEEE 30-bus deterministic: HADE-NS 2.2-2.4% -> 0.6-0.9%; NREL-118: 3.2-6.7% -> 0.01-0.30%).
- On the IEEE 30-bus system MOEA/D has the most accurate compromise point with the price encoding (0.39-0.54%), slightly ahead of HADE-NS (0.63-0.85%): decomposition places good points in the middle of the front, while HADE-NS is best at the extremes. With the network (10 seeds) HADE-NS's compromise point is best at 50% and 70%, MOEA/D's at 30%.
- Run times (median per run, 30 seeds): HADE-NS, NSGA-II and MOPSO 12-42 s, MOEA/D 160-270 s; the exact least-cost QP takes 0.09 s (IEEE 30-bus) and 0.43 s (NREL-118).

## What this adds

- The price encoding generalises beyond a single system price: with network losses (penalty factors) and congestion (network-aware curtailment in the shared evaluation) it keeps HADE-NS within 1.8-2.5% of the exact network optimum, against 8-10% in the original encoding.
- The results become comparable with the network-based IEEE 30-bus literature, and the exact network reference (successive linearisation of the losses) is reusable.
- Limits: DC approximation (no reactive power or voltage), tap ratios ignored, the hub location is an assumption, 10 seeds, deterministic mode only.
