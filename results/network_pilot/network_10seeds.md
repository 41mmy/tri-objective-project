# IEEE 30-bus with the DC network: losses, line limits, renewable hub at bus 22 (10 seeds, deterministic)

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
| HADE-NS | original | 8.01 | 5.90 | 17.29 | 0.803 | 0.216 | 2.66 |
| HADE-NS | price | 1.89 | 2.91 | 16.47 | 0.954 | 0.073 | 1.67 |
| NSGA-II | original | 8.52 | 8.95 | 5.46 | 0.767 | 0.230 | 2.13 |
| NSGA-II | price | 5.72 | 5.00 | 78.70 | 0.667 | 0.223 | 3.22 |
| MOPSO | original | 9.13 | 3.28 | 6.90 | 0.832 | 0.249 | 2.48 |
| MOPSO | price | 2.98 | 4.36 | 31.94 | 0.848 | 0.115 | 2.38 |
| MOEA/D | original | 7.22 | 6.56 | 5.95 | 0.851 | 0.182 | 1.54 |
| MOEA/D | price | 3.94 | 6.68 | 16.45 | 0.895 | 0.101 | 1.00 |

| Metric | Ranking, original | Ranking, price |
|---|---|---|
| cost gap (%) | MOEA/D > HADE-NS > NSGA-II > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | MOPSO > HADE-NS > MOEA/D > NSGA-II | HADE-NS > MOPSO > NSGA-II > MOEA/D |
| curtailment above floor (MWh) | NSGA-II > MOEA/D > MOPSO > HADE-NS | MOEA/D > HADE-NS > MOPSO > NSGA-II |
| HV | MOEA/D > MOPSO > HADE-NS > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| IGD+ | MOEA/D > HADE-NS > NSGA-II > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| BCS cost above front (%) | MOEA/D > NSGA-II > MOPSO > HADE-NS | MOEA/D > HADE-NS > MOPSO > NSGA-II |

Price against original, same algorithm and seeds (two-sided Mann-Whitney U, n = 10, Holm over the 4 algorithms):

| Metric | Algorithm | Median price | Median original | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.89 | 8.01 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 5.72 | 8.52 | 0.0007 | yes | -0.96 (large) | price |
| cost gap (%) | MOPSO | 2.98 | 9.13 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.94 | 7.22 | 0.0007 | yes | -0.98 (large) | price |
| emission gap (%) | HADE-NS | 2.91 | 5.90 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 5.00 | 8.95 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 4.36 | 3.28 | 0.0182 | yes | +0.70 (large) | original |
| emission gap (%) | MOEA/D | 6.68 | 6.56 | 0.6232 | no | +0.14 (negligible) | original |
| curtailment above floor (MWh) | HADE-NS | 16.47 | 17.29 | 0.8501 | no | +0.06 (negligible) | original |
| curtailment above floor (MWh) | NSGA-II | 78.70 | 5.46 | 0.0007 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOPSO | 31.94 | 6.90 | 0.0007 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOEA/D | 16.45 | 5.95 | 0.0007 | yes | +1.00 (large) | original |
| HV | HADE-NS | 0.954 | 0.803 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.667 | 0.767 | 0.0219 | yes | -0.72 (large) | original |
| HV | MOPSO | 0.848 | 0.832 | 0.4727 | no | +0.20 (small) | price |
| HV | MOEA/D | 0.895 | 0.851 | 0.0423 | yes | +0.62 (large) | price |
| IGD+ | HADE-NS | 0.073 | 0.216 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.223 | 0.230 | 0.6232 | no | -0.14 (negligible) | price |
| IGD+ | MOPSO | 0.115 | 0.249 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.101 | 0.182 | 0.0015 | yes | -0.90 (large) | price |
| BCS cost above front (%) | HADE-NS | 1.67 | 2.66 | 0.0023 | yes | -0.92 (large) | price |
| BCS cost above front (%) | NSGA-II | 3.22 | 2.13 | 0.0227 | yes | +0.68 (large) | original |
| BCS cost above front (%) | MOPSO | 2.38 | 2.48 | 0.2123 | no | -0.34 (medium) | price |
| BCS cost above front (%) | MOEA/D | 1.00 | 1.54 | 0.0174 | yes | -0.74 (large) | price |

Algorithm against algorithm, price encoding (Holm over the 6 pairs):

| Metric | Pair | p (Holm) | Significant | Favours |
|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0051 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0011 | yes | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0116 | yes | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0140 | yes | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0011 | yes | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0011 | yes | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0173 | yes | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0011 | yes | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0012 | yes | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.2413 | no | MOEA/D |

## High (50%)

Exact: least cost 11,580.38, least emission 2.8682, curtailment floor 71.02 MWh. Infeasible archive points or runs: 0. Archive points below the exact minimum cost or emission: 0.

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | BCS cost above front (%) |
|---|---|---|---|---|---|---|---|
| HADE-NS | original | 9.86 | 6.22 | 149.61 | 0.601 | 0.308 | 4.96 |
| HADE-NS | price | 1.83 | 3.21 | 84.43 | 0.829 | 0.106 | 2.43 |
| NSGA-II | original | 9.74 | 9.39 | 111.53 | 0.593 | 0.297 | 4.30 |
| NSGA-II | price | 7.64 | 6.29 | 213.28 | 0.499 | 0.302 | 6.85 |
| MOPSO | original | 11.43 | 5.00 | 148.96 | 0.593 | 0.353 | 5.75 |
| MOPSO | price | 2.18 | 4.46 | 88.97 | 0.783 | 0.122 | 3.02 |
| MOEA/D | original | 9.67 | 5.90 | 119.03 | 0.649 | 0.292 | 4.26 |
| MOEA/D | price | 3.97 | 8.13 | 103.38 | 0.710 | 0.154 | 2.76 |

| Metric | Ranking, original | Ranking, price |
|---|---|---|
| cost gap (%) | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOPSO > NSGA-II > MOEA/D |
| curtailment above floor (MWh) | NSGA-II > MOEA/D > MOPSO > HADE-NS | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| HV | MOEA/D > HADE-NS > NSGA-II > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| IGD+ | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| BCS cost above front (%) | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |

Price against original, same algorithm and seeds (two-sided Mann-Whitney U, n = 10, Holm over the 4 algorithms):

| Metric | Algorithm | Median price | Median original | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.83 | 9.86 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 7.64 | 9.74 | 0.0036 | yes | -0.78 (large) | price |
| cost gap (%) | MOPSO | 2.18 | 11.43 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.97 | 9.67 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 3.21 | 6.22 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 6.29 | 9.39 | 0.0013 | yes | -0.94 (large) | price |
| emission gap (%) | MOPSO | 4.46 | 5.00 | 0.0757 | no | -0.48 (large) | price |
| emission gap (%) | MOEA/D | 8.13 | 5.90 | 0.0182 | yes | +0.70 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 84.43 | 149.61 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 213.28 | 111.53 | 0.0146 | yes | +0.72 (large) | original |
| curtailment above floor (MWh) | MOPSO | 88.97 | 148.96 | 0.0007 | yes | -0.98 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 103.38 | 119.03 | 0.9097 | no | -0.04 (negligible) | price |
| HV | HADE-NS | 0.829 | 0.601 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.499 | 0.593 | 0.1280 | no | -0.50 (large) | original |
| HV | MOPSO | 0.783 | 0.593 | 0.0007 | yes | +1.00 (large) | price |
| HV | MOEA/D | 0.710 | 0.649 | 0.1280 | no | +0.50 (large) | price |
| IGD+ | HADE-NS | 0.106 | 0.308 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.302 | 0.297 | 0.9698 | no | -0.02 (negligible) | price |
| IGD+ | MOPSO | 0.122 | 0.353 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.154 | 0.292 | 0.0007 | yes | -0.98 (large) | price |
| BCS cost above front (%) | HADE-NS | 2.43 | 4.96 | 0.0007 | yes | -1.00 (large) | price |
| BCS cost above front (%) | NSGA-II | 6.85 | 4.30 | 0.0624 | no | +0.58 (large) | original |
| BCS cost above front (%) | MOPSO | 3.02 | 5.75 | 0.0007 | yes | -1.00 (large) | price |
| BCS cost above front (%) | MOEA/D | 2.76 | 4.26 | 0.0757 | no | -0.48 (large) | price |

Algorithm against algorithm, price encoding (Holm over the 6 pairs):

| Metric | Pair | p (Holm) | Significant | Favours |
|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0757 | no | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0011 | yes | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0011 | yes | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0015 | yes | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0011 | yes | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0046 | yes | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0034 | yes | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0011 | yes | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0012 | yes | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.0073 | yes | MOPSO |

## Ultra-High (70%)

Exact: least cost 11,402.75, least emission 2.8625, curtailment floor 469.70 MWh. Infeasible archive points or runs: 0. Archive points below the exact minimum cost or emission: 0.

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | BCS cost above front (%) |
|---|---|---|---|---|---|---|---|
| HADE-NS | original | 9.93 | 6.64 | 181.11 | 0.547 | 0.318 | 5.83 |
| HADE-NS | price | 2.51 | 3.36 | 117.83 | 0.785 | 0.114 | 2.82 |
| NSGA-II | original | 9.30 | 9.16 | 137.15 | 0.579 | 0.288 | 4.22 |
| NSGA-II | price | 8.48 | 6.85 | 235.39 | 0.462 | 0.315 | 6.92 |
| MOPSO | original | 10.31 | 4.54 | 172.17 | 0.570 | 0.343 | 5.72 |
| MOPSO | price | 3.54 | 5.04 | 128.94 | 0.709 | 0.145 | 3.34 |
| MOEA/D | original | 7.26 | 7.21 | 132.28 | 0.648 | 0.232 | 4.03 |
| MOEA/D | price | 5.13 | 7.52 | 132.74 | 0.686 | 0.172 | 2.89 |

| Metric | Ranking, original | Ranking, price |
|---|---|---|
| cost gap (%) | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| emission gap (%) | MOPSO > HADE-NS > MOEA/D > NSGA-II | HADE-NS > MOPSO > NSGA-II > MOEA/D |
| curtailment above floor (MWh) | MOEA/D > NSGA-II > MOPSO > HADE-NS | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| HV | MOEA/D > NSGA-II > MOPSO > HADE-NS | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| IGD+ | MOEA/D > NSGA-II > HADE-NS > MOPSO | HADE-NS > MOPSO > MOEA/D > NSGA-II |
| BCS cost above front (%) | MOEA/D > NSGA-II > MOPSO > HADE-NS | HADE-NS > MOEA/D > MOPSO > NSGA-II |

Price against original, same algorithm and seeds (two-sided Mann-Whitney U, n = 10, Holm over the 4 algorithms):

| Metric | Algorithm | Median price | Median original | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 2.51 | 9.93 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 8.48 | 9.30 | 0.1405 | no | -0.40 (medium) | price |
| cost gap (%) | MOPSO | 3.54 | 10.31 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 5.13 | 7.26 | 0.0020 | yes | -0.88 (large) | price |
| emission gap (%) | HADE-NS | 3.36 | 6.64 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 6.85 | 9.16 | 0.0013 | yes | -0.94 (large) | price |
| emission gap (%) | MOPSO | 5.04 | 4.54 | 0.4826 | no | +0.32 (small) | original |
| emission gap (%) | MOEA/D | 7.52 | 7.21 | 0.6232 | no | +0.14 (negligible) | original |
| curtailment above floor (MWh) | HADE-NS | 117.83 | 181.11 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 235.39 | 137.15 | 0.0007 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOPSO | 128.94 | 172.17 | 0.0345 | yes | -0.64 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 132.74 | 132.28 | 0.7913 | no | +0.08 (negligible) | original |
| HV | HADE-NS | 0.785 | 0.547 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.462 | 0.579 | 0.0108 | yes | -0.78 (large) | original |
| HV | MOPSO | 0.709 | 0.570 | 0.0146 | yes | +0.72 (large) | price |
| HV | MOEA/D | 0.686 | 0.648 | 0.1405 | no | +0.40 (medium) | price |
| IGD+ | HADE-NS | 0.114 | 0.318 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.315 | 0.288 | 0.3847 | no | +0.24 (small) | original |
| IGD+ | MOPSO | 0.145 | 0.343 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.172 | 0.232 | 0.0020 | yes | -0.88 (large) | price |
| BCS cost above front (%) | HADE-NS | 2.82 | 5.83 | 0.0007 | yes | -1.00 (large) | price |
| BCS cost above front (%) | NSGA-II | 6.92 | 4.22 | 0.0013 | yes | +0.94 (large) | original |
| BCS cost above front (%) | MOPSO | 3.34 | 5.72 | 0.0092 | yes | -0.76 (large) | price |
| BCS cost above front (%) | MOEA/D | 2.89 | 4.03 | 0.0890 | no | -0.46 (medium) | price |

Algorithm against algorithm, price encoding (Holm over the 6 pairs):

| Metric | Pair | p (Holm) | Significant | Favours |
|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0011 | yes | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0044 | yes | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0312 | yes | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0017 | yes | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0017 | yes | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.3447 | no | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0011 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0011 | yes | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0013 | yes | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0013 | yes | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.1620 | no | MOPSO |

## Run times (median s per run)

| Algorithm | Original | Price |
|---|---|---|
| HADE-NS | 52.5 | 82.6 |
| NSGA-II | 49.6 | 87.6 |
| MOPSO | 51.9 | 107.3 |
| MOEA/D | 473.8 | 509.6 |
