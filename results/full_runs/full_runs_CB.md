# Full 30-seed runs: tuned NSGA-II baseline (C) and battery at 70% RE (B)

Part A (network) is in results/network_pilot/network_30seeds.md.

## C: tuned NSGA-II as an extra baseline (price encoding, 30 seeds, all 12 groups)

Setting: IEEE 30-bus {'eta_c': 20, 'eta_m': 5, 'pm': 0.1}, NREL-118 {'eta_c': 5, 'eta_m': 5, 'pm': None} (pm None = 1/D), from the parameter check. Compared with default HADE-NS, MOPSO and MOEA/D of the 30-seed price-encoding study (same seeds). HV frames and IGD+ as in the main study. Tests: tuned NSGA-II against default HADE-NS, two-sided Mann-Whitney U, n = 30, Holm over the 12 groups for each metric.

| System | Group | Cost gap: tuned NSGA-II / HADE-NS / MOPSO / MOEA/D | HV: tuned NSGA-II / HADE-NS / MOPSO / MOEA/D | IGD+: tuned NSGA-II / HADE-NS |
|---|---|---|---|---|
| 30 | Low (30%)|Deterministic | 1.77 / 1.70 / 2.39 / 3.01 (n.s.) | 0.915 / 0.906 / 0.837 / 0.813 (tuned NSGA-II*) | 0.037 / 0.038 (n.s.) |
| 30 | High (50%)|Deterministic | 1.74 / 1.67 / 2.48 / 2.92 (n.s.) | 0.858 / 0.834 / 0.719 / 0.700 (tuned NSGA-II*) | 0.038 / 0.041 (n.s.) |
| 30 | Ultra-High (70%)|Deterministic | 1.79 / 1.69 / 2.66 / 3.03 (n.s.) | 0.820 / 0.772 / 0.639 / 0.652 (tuned NSGA-II*) | 0.048 / 0.049 (n.s.) |
| 30 | Low (30%)|Robust | 1.74 / 1.69 / 2.20 / 3.06 (n.s.) | 0.884 / 0.877 / 0.806 / 0.810 (tuned NSGA-II*) | 0.036 / 0.038 (n.s.) |
| 30 | High (50%)|Robust | 1.78 / 1.63 / 2.36 / 3.03 (n.s.) | 0.856 / 0.825 / 0.719 / 0.706 (tuned NSGA-II*) | 0.037 / 0.039 (n.s.) |
| 30 | Ultra-High (70%)|Robust | 1.77 / 1.71 / 3.32 / 3.55 (n.s.) | 0.825 / 0.768 / 0.544 / 0.582 (tuned NSGA-II*) | 0.044 / 0.046 (n.s.) |
| 118 | Low (30%)|Deterministic | 0.48 / 0.28 / 3.89 / 0.43 (HADE-NS*) | 1.214 / 1.259 / 0.368 / 1.226 (HADE-NS*) | - |
| 118 | High (50%)|Deterministic | 0.32 / 0.19 / 3.42 / 0.24 (HADE-NS*) | 1.228 / 1.270 / 0.251 / 1.254 (HADE-NS*) | - |
| 118 | Ultra-High (70%)|Deterministic | 0.10 / 0.01 / 2.37 / 0.07 (HADE-NS*) | 1.287 / 1.325 / 0.262 / 1.300 (HADE-NS*) | - |
| 118 | Low (30%)|Robust | 0.48 / 0.30 / 3.55 / 0.36 (HADE-NS*) | 1.215 / 1.258 / 0.494 / 1.242 (HADE-NS*) | - |
| 118 | High (50%)|Robust | 0.33 / 0.20 / 3.87 / 0.27 (HADE-NS*) | 1.230 / 1.269 / 0.121 / 1.240 (HADE-NS*) | - |
| 118 | Ultra-High (70%)|Robust | 0.14 / 0.02 / 2.67 / 0.08 (HADE-NS*) | 1.277 / 1.322 / 0.282 / 1.300 (HADE-NS*) | - |

Significant results (tuned NSGA-II against default HADE-NS, over 12 groups x cost and HV plus 6 groups x IGD+ = 30 tests): tuned NSGA-II better in 6, HADE-NS better in 12, no significant difference in 12. Infeasible archive points or runs: 0.

## B: battery 10% / 4 h at 70% RE, 30 seeds, deterministic

Four configurations on the same seeds: original and price encoding, without battery (main study and 30-seed price study) and with it. Gaps against the optimum of the same configuration; HV in one frame for all four configurations of a system.

### IEEE 30-bus

Exact optimum without / with the battery: cost 9,664.06 / 9,499.34; curtailment floor 64.56 / 0.00 MWh. Infeasible archive points or runs: 0.

| Algorithm | Configuration | cost gap (%) | lowest cost ($) | curtailment above floor (MWh) | lowest curtailment (MWh) | HV |
|---|---|---|---|---|---|---|
| HADE-NS | original | 7.10 | 10,350 | 16.14 | 81 | 0.723 |
| HADE-NS | original + battery | 10.19 | 10,468 | 58.58 | 59 | 0.693 |
| HADE-NS | price | 1.69 | 9,827 | 0.00 | 65 | 0.850 |
| HADE-NS | price + battery | 2.37 | 9,724 | -0.00 | 0 | 1.026 |
| NSGA-II | original | 7.93 | 10,431 | 12.36 | 77 | 0.667 |
| NSGA-II | original + battery | 10.97 | 10,542 | 70.62 | 71 | 0.636 |
| NSGA-II | price | 6.73 | 10,314 | 126.92 | 191 | 0.497 |
| NSGA-II | price + battery | 10.31 | 10,479 | 178.54 | 179 | 0.445 |
| MOPSO | original | 7.24 | 10,364 | 0.57 | 65 | 0.809 |
| MOPSO | original + battery | 10.39 | 10,486 | 27.99 | 28 | 0.819 |
| MOPSO | price | 2.66 | 9,921 | 0.00 | 65 | 0.785 |
| MOPSO | price + battery | 3.34 | 9,817 | -0.00 | 0 | 0.912 |
| MOEA/D | original | 7.76 | 10,414 | 5.69 | 70 | 0.732 |
| MOEA/D | original + battery | 9.26 | 10,379 | 38.70 | 39 | 0.771 |
| MOEA/D | price | 3.03 | 9,957 | 0.00 | 65 | 0.749 |
| MOEA/D | price + battery | 4.65 | 9,941 | -0.00 | 0 | 0.824 |

Battery under the price encoding: price + battery against price (Holm over the 4 algorithms):

| Metric | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|
| cost gap (%) | price * | price * | price * | price * |
| lowest cost ($) | price + battery * | price | price + battery * | price + battery |
| curtailment above floor (MWh) | price + battery * | price * | price + battery * | price + battery |
| lowest curtailment (MWh) | price + battery * | price + battery | price + battery * | price + battery * |
| HV | price + battery * | price | price + battery * | price + battery * |

Battery under the original encoding: original + battery against original (Holm over the 4 algorithms):

| Metric | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|
| cost gap (%) | original * | original * | original * | original * |
| lowest cost ($) | original * | original * | original * | original + battery |
| curtailment above floor (MWh) | original * | original * | original * | original * |
| lowest curtailment (MWh) | original + battery * | original + battery * | original + battery * | original + battery * |
| HV | original * | original * | original + battery * | original + battery * |

Encoding with the battery: price + battery against original + battery (Holm over the 4 algorithms):

| Metric | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|
| cost gap (%) | price + battery * | price + battery | price + battery * | price + battery * |
| lowest cost ($) | price + battery * | price + battery | price + battery * | price + battery * |
| curtailment above floor (MWh) | price + battery * | original + battery * | price + battery * | price + battery |
| lowest curtailment (MWh) | price + battery * | original + battery * | price + battery * | price + battery |
| HV | price + battery * | original + battery * | price + battery * | price + battery |

Algorithm against algorithm, price + battery (Holm over the 6 pairs):

| Metric | Ranking | Pairs involving HADE-NS |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS/NSGA-II: HADE-NS*; HADE-NS/MOPSO: HADE-NS*; HADE-NS/MOEA/D: HADE-NS* |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS/NSGA-II: HADE-NS*; HADE-NS/MOPSO: HADE-NS*; HADE-NS/MOEA/D: HADE-NS* |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS/NSGA-II: HADE-NS*; HADE-NS/MOPSO: HADE-NS*; HADE-NS/MOEA/D: HADE-NS* |

### NREL-118

Exact optimum without / with the battery: cost 8,969,488.75 / 8,878,295.98; curtailment floor 9,587.90 / 6,305.03 MWh. Infeasible archive points or runs: 0.

| Algorithm | Configuration | cost gap (%) | lowest cost ($) | curtailment above floor (MWh) | lowest curtailment (MWh) | HV |
|---|---|---|---|---|---|---|
| HADE-NS | original | 2.91 | 9,230,191 | 939.96 | 10,528 | 0.390 |
| HADE-NS | original + battery | 3.83 | 9,218,009 | 2240.87 | 8,546 | 0.471 |
| HADE-NS | price | 0.01 | 8,970,606 | 0.00 | 9,588 | 0.868 |
| HADE-NS | price + battery | 0.69 | 8,939,637 | 41.71 | 6,347 | 1.165 |
| NSGA-II | original | 4.56 | 9,378,293 | 1426.33 | 11,014 | 0.236 |
| NSGA-II | original + battery | 6.52 | 9,457,059 | 3070.61 | 9,376 | 0.181 |
| NSGA-II | price | 0.85 | 9,045,635 | 876.94 | 10,465 | 0.693 |
| NSGA-II | price + battery | 3.43 | 9,183,164 | 5081.69 | 11,387 | 0.422 |
| MOPSO | original | 1.85 | 9,135,152 | 34.77 | 9,623 | 0.562 |
| MOPSO | original + battery | 4.36 | 9,265,724 | 596.33 | 6,901 | 0.503 |
| MOPSO | price | 2.37 | 9,181,938 | 876.94 | 10,465 | 0.461 |
| MOPSO | price + battery | 3.40 | 9,180,000 | 2760.81 | 9,066 | 0.503 |
| MOEA/D | original | 4.31 | 9,356,256 | 332.33 | 9,920 | 0.290 |
| MOEA/D | original + battery | 5.71 | 9,385,557 | 1811.58 | 8,117 | 0.298 |
| MOEA/D | price | 0.07 | 8,975,584 | 0.00 | 9,588 | 0.858 |
| MOEA/D | price + battery | 0.84 | 8,952,672 | 200.77 | 6,506 | 1.108 |

Battery under the price encoding: price + battery against price (Holm over the 4 algorithms):

| Metric | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|
| cost gap (%) | price * | price * | price * | price * |
| lowest cost ($) | price + battery * | price * | price + battery | price + battery * |
| curtailment above floor (MWh) | price * | price * | price * | price * |
| lowest curtailment (MWh) | price + battery * | price * | price + battery * | price + battery * |
| HV | price + battery * | price * | price + battery | price + battery * |

Battery under the original encoding: original + battery against original (Holm over the 4 algorithms):

| Metric | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|
| cost gap (%) | original * | original * | original * | original * |
| lowest cost ($) | original + battery * | original * | original * | original * |
| curtailment above floor (MWh) | original * | original * | original * | original * |
| lowest curtailment (MWh) | original + battery * | original + battery * | original + battery * | original + battery * |
| HV | original + battery * | original * | original * | original + battery |

Encoding with the battery: price + battery against original + battery (Holm over the 4 algorithms):

| Metric | HADE-NS | NSGA-II | MOPSO | MOEA/D |
|---|---|---|---|---|
| cost gap (%) | price + battery * | price + battery * | price + battery * | price + battery * |
| lowest cost ($) | price + battery * | price + battery * | price + battery * | price + battery * |
| curtailment above floor (MWh) | price + battery * | original + battery * | original + battery * | price + battery * |
| lowest curtailment (MWh) | price + battery * | original + battery * | original + battery * | price + battery * |
| HV | price + battery * | price + battery * | price + battery | price + battery * |

Algorithm against algorithm, price + battery (Holm over the 6 pairs):

| Metric | Ranking | Pairs involving HADE-NS |
|---|---|---|
| cost gap (%) | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS/NSGA-II: HADE-NS*; HADE-NS/MOPSO: HADE-NS*; HADE-NS/MOEA/D: HADE-NS* |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS/NSGA-II: HADE-NS*; HADE-NS/MOPSO: HADE-NS*; HADE-NS/MOEA/D: HADE-NS* |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS/NSGA-II: HADE-NS*; HADE-NS/MOPSO: HADE-NS*; HADE-NS/MOEA/D: HADE-NS* |

