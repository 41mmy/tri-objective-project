# IEEE 30-bus with the DC network: losses, line limits, renewable hub at bus 22 (30 seeds, deterministic)

Network: MATPOWER IEEE 30-bus branch data (r, x) and the Alsac & Stott line limits; DC power flow (tap ratios ignored); losses r f^2 on every line; demand spread by the IEEE bus-load shares; wind and solar at one hub at bus 22 (a generator site in MATPOWER case30; an assumption of this study). Exact reference: convex model with the losses linearised successively until the nonlinear balance holds (residual below 1e-9 MW). The hub is curtailed when demand is covered or when its injection would overload a line, in the evaluation shared by both encodings; the price decoder adds loss penalty factors.

| RE | Copper plate: least cost / floor | Network: least cost / floor | Losses at least cost (MWh/day) | Binding line-hours at least cost |
|---|---|---|---|---|
| Low (30%) | 12,241.42 / 0.00 | 12,618.66 / -0.00 | 123.2 | 0 |
| High (50%) | 10,858.91 / 5.29 | 11,580.38 / 71.02 | 113.1 | 15 |
| Ultra-High (70%) | 9,664.06 / 64.56 | 11,402.75 / 469.70 | 112.5 | 18 |

## Low (30%)

Exact: least cost 12,618.66, least emission 2.9379, curtailment floor 0.00 MWh. Infeasible archive points or runs: 0. Archive points below the exact minimum cost or emission: 0.

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | BCS cost above front (%) |
|---|---|---|---|---|---|---|---|
| HADE-NS | original | 8.16 | 6.09 | 19.32 | 0.791 | 0.224 | 2.64 |
| HADE-NS | price | 1.88 | 2.87 | 17.25 | 0.960 | 0.073 | 1.68 |
| NSGA-II | original | 8.46 | 8.99 | 4.43 | 0.773 | 0.231 | 2.11 |
| NSGA-II | price | 5.72 | 5.16 | 94.91 | 0.648 | 0.227 | 3.98 |
| MOPSO | original | 8.81 | 3.07 | 7.47 | 0.840 | 0.240 | 2.26 |
| MOPSO | price | 2.83 | 4.03 | 33.80 | 0.858 | 0.113 | 2.40 |
| MOEA/D | original | 7.40 | 5.91 | 5.40 | 0.864 | 0.189 | 1.63 |
| MOEA/D | price | 4.29 | 6.53 | 19.97 | 0.888 | 0.115 | 1.17 |

| Metric | Ranking, original | Ranking, price |
|---|---|---|
| cost gap (%) | MOEA/D > HADE-NS > NSGA-II > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOPSO > NSGA-II > MOEA/D |
| curtailment above floor (MWh) | NSGA-II > MOEA/D > MOPSO > HADE-NS | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| HV | MOEA/D > MOPSO > HADE-NS > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| IGD+ | MOEA/D > HADE-NS > NSGA-II > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| BCS cost above front (%) | MOEA/D > NSGA-II > MOPSO > HADE-NS | MOEA/D > HADE-NS > MOPSO > NSGA-II |

Price against original, same algorithm and seeds (two-sided Mann-Whitney U, n = 30, Holm over the 4 algorithms):

| Metric | Algorithm | Median price | Median original | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.88 | 8.16 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 5.72 | 8.46 | 0.0000 | yes | -0.94 (large) | price |
| cost gap (%) | MOPSO | 2.83 | 8.81 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 4.29 | 7.40 | 0.0000 | yes | -0.99 (large) | price |
| emission gap (%) | HADE-NS | 2.87 | 6.09 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 5.16 | 8.99 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 4.03 | 3.07 | 0.0000 | yes | +0.73 (large) | original |
| emission gap (%) | MOEA/D | 6.53 | 5.91 | 0.0724 | no | +0.27 (small) | original |
| curtailment above floor (MWh) | HADE-NS | 17.25 | 19.32 | 0.2772 | no | -0.16 (small) | price |
| curtailment above floor (MWh) | NSGA-II | 94.91 | 4.43 | 0.0000 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOPSO | 33.80 | 7.47 | 0.0000 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOEA/D | 19.97 | 5.40 | 0.0000 | yes | +1.00 (large) | original |
| HV | HADE-NS | 0.960 | 0.791 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.648 | 0.773 | 0.0000 | yes | -0.85 (large) | original |
| HV | MOPSO | 0.858 | 0.840 | 0.2905 | no | +0.16 (small) | price |
| HV | MOEA/D | 0.888 | 0.864 | 0.1111 | no | +0.29 (small) | price |
| IGD+ | HADE-NS | 0.073 | 0.224 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.227 | 0.231 | 0.9117 | no | -0.02 (negligible) | price |
| IGD+ | MOPSO | 0.113 | 0.240 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.115 | 0.189 | 0.0000 | yes | -0.89 (large) | price |
| BCS cost above front (%) | HADE-NS | 1.68 | 2.64 | 0.0000 | yes | -0.92 (large) | price |
| BCS cost above front (%) | NSGA-II | 3.98 | 2.11 | 0.0000 | yes | +0.84 (large) | original |
| BCS cost above front (%) | MOPSO | 2.40 | 2.26 | 0.0176 | yes | +0.36 (medium) | original |
| BCS cost above front (%) | MOEA/D | 1.17 | 1.63 | 0.0050 | yes | -0.46 (medium) | price |

Algorithm against algorithm, price encoding (Holm over the 6 pairs):

| Metric | Pair | p (Holm) | Significant | Favours |
|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | yes | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0242 | yes | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.7283 | no | MOEA/D |

## High (50%)

Exact: least cost 11,580.38, least emission 2.8682, curtailment floor 71.02 MWh. Infeasible archive points or runs: 0. Archive points below the exact minimum cost or emission: 0.

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | BCS cost above front (%) |
|---|---|---|---|---|---|---|---|
| HADE-NS | original | 9.84 | 6.42 | 143.54 | 0.621 | 0.311 | 4.90 |
| HADE-NS | price | 1.83 | 3.32 | 85.12 | 0.850 | 0.107 | 2.42 |
| NSGA-II | original | 9.56 | 8.96 | 110.13 | 0.627 | 0.288 | 4.10 |
| NSGA-II | price | 7.20 | 6.07 | 173.03 | 0.584 | 0.262 | 5.97 |
| MOPSO | original | 10.92 | 4.77 | 140.79 | 0.628 | 0.343 | 5.22 |
| MOPSO | price | 2.18 | 4.59 | 89.00 | 0.807 | 0.121 | 2.97 |
| MOEA/D | original | 9.44 | 6.06 | 118.87 | 0.686 | 0.284 | 4.12 |
| MOEA/D | price | 3.39 | 8.11 | 101.28 | 0.747 | 0.143 | 2.67 |

| Metric | Ranking, original | Ranking, price |
|---|---|---|
| cost gap (%) | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOPSO > NSGA-II > MOEA/D |
| curtailment above floor (MWh) | NSGA-II > MOEA/D > MOPSO > HADE-NS | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| HV | MOEA/D > MOPSO > NSGA-II > HADE-NS | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| IGD+ | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| BCS cost above front (%) | NSGA-II > MOEA/D > HADE-NS > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |

Price against original, same algorithm and seeds (two-sided Mann-Whitney U, n = 30, Holm over the 4 algorithms):

| Metric | Algorithm | Median price | Median original | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.83 | 9.84 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 7.20 | 9.56 | 0.0000 | yes | -0.78 (large) | price |
| cost gap (%) | MOPSO | 2.18 | 10.92 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.39 | 9.44 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 3.32 | 6.42 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 6.07 | 8.96 | 0.0000 | yes | -0.91 (large) | price |
| emission gap (%) | MOPSO | 4.59 | 4.77 | 0.7394 | no | -0.05 (negligible) | price |
| emission gap (%) | MOEA/D | 8.11 | 6.06 | 0.0000 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 85.12 | 143.54 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 173.03 | 110.13 | 0.0000 | yes | +0.82 (large) | original |
| curtailment above floor (MWh) | MOPSO | 89.00 | 140.79 | 0.0000 | yes | -0.84 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 101.28 | 118.87 | 0.2062 | no | -0.19 (small) | price |
| HV | HADE-NS | 0.850 | 0.621 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.584 | 0.627 | 0.0215 | yes | -0.35 (medium) | original |
| HV | MOPSO | 0.807 | 0.628 | 0.0000 | yes | +0.92 (large) | price |
| HV | MOEA/D | 0.747 | 0.686 | 0.0070 | yes | +0.44 (medium) | price |
| IGD+ | HADE-NS | 0.107 | 0.311 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.262 | 0.288 | 0.0877 | no | -0.26 (small) | price |
| IGD+ | MOPSO | 0.121 | 0.343 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.143 | 0.284 | 0.0000 | yes | -0.96 (large) | price |
| BCS cost above front (%) | HADE-NS | 2.42 | 4.90 | 0.0000 | yes | -0.99 (large) | price |
| BCS cost above front (%) | NSGA-II | 5.97 | 4.10 | 0.0000 | yes | +0.66 (large) | original |
| BCS cost above front (%) | MOPSO | 2.97 | 5.22 | 0.0000 | yes | -0.92 (large) | price |
| BCS cost above front (%) | MOEA/D | 2.67 | 4.12 | 0.0010 | yes | -0.50 (large) | price |

Algorithm against algorithm, price encoding (Holm over the 6 pairs):

| Metric | Pair | p (Holm) | Significant | Favours |
|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0133 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | yes | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0000 | yes | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.0117 | yes | MOPSO |

## Ultra-High (70%)

Exact: least cost 11,402.75, least emission 2.8625, curtailment floor 469.70 MWh. Infeasible archive points or runs: 0. Archive points below the exact minimum cost or emission: 0.

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | BCS cost above front (%) |
|---|---|---|---|---|---|---|---|
| HADE-NS | original | 9.82 | 6.99 | 182.02 | 0.576 | 0.314 | 5.73 |
| HADE-NS | price | 2.43 | 3.06 | 117.87 | 0.820 | 0.114 | 2.84 |
| NSGA-II | original | 9.16 | 9.35 | 140.00 | 0.605 | 0.286 | 4.20 |
| NSGA-II | price | 9.31 | 6.77 | 268.61 | 0.440 | 0.341 | 7.48 |
| MOPSO | original | 10.71 | 4.64 | 186.23 | 0.574 | 0.356 | 5.98 |
| MOPSO | price | 3.54 | 5.16 | 129.54 | 0.741 | 0.146 | 3.27 |
| MOEA/D | original | 8.69 | 7.41 | 136.23 | 0.657 | 0.270 | 4.12 |
| MOEA/D | price | 5.13 | 8.21 | 134.49 | 0.695 | 0.187 | 3.15 |

| Metric | Ranking, original | Ranking, price |
|---|---|---|
| cost gap (%) | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | MOPSO > HADE-NS > MOEA/D > NSGA-II | HADE-NS > MOPSO > NSGA-II > MOEA/D |
| curtailment above floor (MWh) | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| HV | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| IGD+ | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| BCS cost above front (%) | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |

Price against original, same algorithm and seeds (two-sided Mann-Whitney U, n = 30, Holm over the 4 algorithms):

| Metric | Algorithm | Median price | Median original | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 2.43 | 9.82 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 9.31 | 9.16 | 0.6843 | no | +0.06 (negligible) | original |
| cost gap (%) | MOPSO | 3.54 | 10.71 | 0.0000 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 5.13 | 8.69 | 0.0000 | yes | -0.96 (large) | price |
| emission gap (%) | HADE-NS | 3.06 | 6.99 | 0.0000 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 6.77 | 9.35 | 0.0000 | yes | -0.99 (large) | price |
| emission gap (%) | MOPSO | 5.16 | 4.64 | 0.0406 | yes | +0.31 (small) | original |
| emission gap (%) | MOEA/D | 8.21 | 7.41 | 0.0189 | yes | +0.39 (medium) | original |
| curtailment above floor (MWh) | HADE-NS | 117.87 | 182.02 | 0.0000 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 268.61 | 140.00 | 0.0000 | yes | +0.94 (large) | original |
| curtailment above floor (MWh) | MOPSO | 129.54 | 186.23 | 0.0000 | yes | -0.84 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 134.49 | 136.23 | 0.4464 | no | +0.12 (negligible) | original |
| HV | HADE-NS | 0.820 | 0.576 | 0.0000 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.440 | 0.605 | 0.0000 | yes | -0.77 (large) | original |
| HV | MOPSO | 0.741 | 0.574 | 0.0000 | yes | +0.90 (large) | price |
| HV | MOEA/D | 0.695 | 0.657 | 0.1055 | no | +0.24 (small) | price |
| IGD+ | HADE-NS | 0.114 | 0.314 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.341 | 0.286 | 0.0003 | yes | +0.55 (large) | original |
| IGD+ | MOPSO | 0.146 | 0.356 | 0.0000 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.187 | 0.270 | 0.0000 | yes | -0.89 (large) | price |
| BCS cost above front (%) | HADE-NS | 2.84 | 5.73 | 0.0000 | yes | -1.00 (large) | price |
| BCS cost above front (%) | NSGA-II | 7.48 | 4.20 | 0.0000 | yes | +0.87 (large) | original |
| BCS cost above front (%) | MOPSO | 3.27 | 5.98 | 0.0000 | yes | -0.93 (large) | price |
| BCS cost above front (%) | MOEA/D | 3.15 | 4.12 | 0.0091 | yes | -0.39 (medium) | price |

Algorithm against algorithm, price encoding (Holm over the 6 pairs):

| Metric | Pair | p (Holm) | Significant | Favours |
|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0000 | yes | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0001 | yes | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0000 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0000 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0000 | yes | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0000 | yes | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0000 | yes | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.0007 | yes | MOPSO |

## Run times (median s per run)

| Algorithm | Original | Price |
|---|---|---|
| HADE-NS | 47.4 | 82.1 |
| NSGA-II | 49.0 | 85.7 |
| MOPSO | 48.9 | 80.2 |
| MOEA/D | 256.0 | 363.8 |
