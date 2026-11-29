# Closing checks

## Check 1: tuned NSGA-II on fresh seeds

The best NSGA-II setting of the parameter check was chosen on runs 0-9. Here it is run on runs 10-29 (20 fresh seeds) and compared with default HADE-NS on the same seeds. Price encoding, deterministic, 70% RE. HV frames as in the parameter check. Two-sided Mann-Whitney U, n = 20, Holm over the three cases for each metric.

| Case | Tuned setting | Metric | Tuned NSGA-II, runs 0-9 | Tuned NSGA-II, runs 10-29 | Default HADE-NS, runs 10-29 | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|---|
| IEEE 30-bus 70% | eta_c=20, eta_m=5, pm=0.1 | cost gap (%) | 1.76 | 1.83 | 1.71 | 0.3507 | no | +0.17 (small) | default HADE-NS |
| NREL-118 70% | eta_c=5, eta_m=5, pm=1/D | cost gap (%) | 0.08 | 0.10 | 0.01 | 0.0002 | yes | +0.71 (large) | default HADE-NS |
| IEEE 30-bus 70% + battery | eta_c=20, eta_m=5, pm=0.1 | cost gap (%) | 3.21 | 2.98 | 2.32 | 0.0000 | yes | +0.81 (large) | default HADE-NS |
| IEEE 30-bus 70% | eta_c=20, eta_m=5, pm=0.1 | HV | 0.803 | 0.827 | 0.776 | 0.0133 | yes | +0.46 (medium) | tuned NSGA-II |
| NREL-118 70% | eta_c=5, eta_m=5, pm=1/D | HV | 1.294 | 1.286 | 1.325 | 0.0003 | yes | -0.71 (large) | default HADE-NS |
| IEEE 30-bus 70% + battery | eta_c=20, eta_m=5, pm=0.1 | HV | 0.744 | 0.786 | 0.814 | 0.0102 | yes | -0.52 (large) | default HADE-NS |
| IEEE 30-bus 70% | eta_c=20, eta_m=5, pm=0.1 | curtailment above floor (MWh) | 0.00 | 0.00 | 0.00 | 0.6267 | no | +0.09 (negligible) | default HADE-NS |
| NREL-118 70% | eta_c=5, eta_m=5, pm=1/D | curtailment above floor (MWh) | 0.00 | 0.00 | 0.00 | 0.0278 | yes | +0.30 (small) | default HADE-NS |
| IEEE 30-bus 70% + battery | eta_c=20, eta_m=5, pm=0.1 | curtailment above floor (MWh) | 0.00 | 0.00 | 0.00 | 0.1555 | no | +0.32 (small) | default HADE-NS |

Infeasible archive points or runs: 0.

## Check 2: NREL-118 70% with the battery

Battery 1,281.2 MW / 5,124.8 MWh (10% of peak demand, 4 h), 90% round trip, as on the IEEE 30-bus system. Runs 0-9, deterministic, four algorithms at default settings. Gaps against the optimum of the same configuration; HV in one frame for all four configurations.

Exact optimum without the battery: cost 8,969,489, emission 80,736.9, curtailment floor 9,587.9 MWh. With the battery: cost 8,878,296 (1.02% lower), emission 79,862.7, floor 6,305.0 MWh.
Construction in the price + battery encoding (prices matched to the optimum's thermal totals, storage of the optimum): cost 8,878,893 (0.007% above), emission 0.005% above, curtailment 6,305.0 MWh (exact 6,305.0).

Infeasible archive points or runs: 0.

### Medians over 10 seeds

| Algorithm | Configuration | cost gap (%) | lowest cost ($) | emission gap (%) | curtailment above floor (MWh) | lowest curtailment (MWh) | HV |
|---|---|---|---|---|---|---|---|
| HADE-NS | original | 2.93 | 9,232,673 | 2.30 | 990.62 | 10578.52 | 0.385 |
| HADE-NS | original + battery | 3.86 | 9,220,747 | 3.12 | 2212.23 | 8517.26 | 0.462 |
| HADE-NS | price | 0.01 | 8,970,603 | 0.01 | 0.00 | 9587.90 | 0.868 |
| HADE-NS | price + battery | 0.65 | 8,935,646 | 0.50 | 96.75 | 6401.79 | 1.169 |
| NSGA-II | original | 4.58 | 9,380,225 | 2.97 | 1373.87 | 10961.77 | 0.234 |
| NSGA-II | original + battery | 6.49 | 9,454,754 | 4.47 | 2874.07 | 9179.10 | 0.194 |
| NSGA-II | price | 0.83 | 9,044,118 | 0.70 | 1117.17 | 10705.07 | 0.673 |
| NSGA-II | price + battery | 3.75 | 9,211,560 | 3.64 | 6442.74 | 12747.77 | 0.338 |
| MOPSO | original | 1.83 | 9,133,870 | 1.42 | 20.76 | 9608.66 | 0.566 |
| MOPSO | original + battery | 4.34 | 9,263,643 | 2.62 | 604.95 | 6909.98 | 0.511 |
| MOPSO | price | 2.37 | 9,182,154 | 1.77 | 859.01 | 10446.91 | 0.459 |
| MOPSO | price + battery | 3.24 | 9,165,788 | 2.64 | 2273.82 | 8578.85 | 0.564 |
| MOEA/D | original | 4.40 | 9,364,568 | 2.51 | 355.34 | 9943.24 | 0.285 |
| MOEA/D | original + battery | 5.85 | 9,397,775 | 3.63 | 1761.68 | 8066.71 | 0.286 |
| MOEA/D | price | 0.09 | 8,977,618 | 0.07 | 0.00 | 9587.90 | 0.854 |
| MOEA/D | price + battery | 0.91 | 8,959,509 | 0.70 | 158.22 | 6463.25 | 1.107 |

### Battery effect under the price encoding: price + battery against price (Holm over the 4 algorithms)

| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Better |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.65 | 0.01 | 0.0007 | yes | price |
| cost gap (%) | NSGA-II | 3.75 | 0.83 | 0.0026 | yes | price |
| cost gap (%) | MOPSO | 3.24 | 2.37 | 0.3447 | no | price |
| cost gap (%) | MOEA/D | 0.91 | 0.09 | 0.0013 | yes | price |
| lowest cost ($) | HADE-NS | 8,935,646 | 8,970,603 | 0.0007 | yes | price + battery |
| lowest cost ($) | NSGA-II | 9,211,560 | 9,044,118 | 0.0421 | yes | price |
| lowest cost ($) | MOPSO | 9,165,788 | 9,182,154 | 0.5205 | no | price + battery |
| lowest cost ($) | MOEA/D | 8,959,509 | 8,977,618 | 0.0624 | no | price + battery |
| emission gap (%) | HADE-NS | 0.50 | 0.01 | 0.0007 | yes | price |
| emission gap (%) | NSGA-II | 3.64 | 0.70 | 0.0044 | yes | price |
| emission gap (%) | MOPSO | 2.64 | 1.77 | 0.2413 | no | price |
| emission gap (%) | MOEA/D | 0.70 | 0.07 | 0.0010 | yes | price |
| curtailment above floor (MWh) | HADE-NS | 96.75 | 0.00 | 0.0003 | yes | price |
| curtailment above floor (MWh) | NSGA-II | 6442.74 | 1117.17 | 0.0182 | yes | price |
| curtailment above floor (MWh) | MOPSO | 2273.82 | 859.01 | 0.2725 | no | price |
| curtailment above floor (MWh) | MOEA/D | 158.22 | 0.00 | 0.0020 | yes | price |
| lowest curtailment (MWh) | HADE-NS | 6401.79 | 9587.90 | 0.0003 | yes | price + battery |
| lowest curtailment (MWh) | NSGA-II | 12747.77 | 10705.07 | 0.3845 | no | price |
| lowest curtailment (MWh) | MOPSO | 8578.85 | 10446.91 | 0.1507 | no | price + battery |
| lowest curtailment (MWh) | MOEA/D | 6463.25 | 9587.90 | 0.0003 | yes | price + battery |
| HV | HADE-NS | 1.169 | 0.868 | 0.0007 | yes | price + battery |
| HV | NSGA-II | 0.338 | 0.673 | 0.1779 | no | price |
| HV | MOPSO | 0.564 | 0.459 | 0.2730 | no | price + battery |
| HV | MOEA/D | 1.107 | 0.854 | 0.0007 | yes | price + battery |

### Battery effect under the original encoding: original + battery against original (Holm over the 4 algorithms)

| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Better |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 3.86 | 2.93 | 0.0007 | yes | original |
| cost gap (%) | NSGA-II | 6.49 | 4.58 | 0.0007 | yes | original |
| cost gap (%) | MOPSO | 4.34 | 1.83 | 0.0007 | yes | original |
| cost gap (%) | MOEA/D | 5.85 | 4.40 | 0.0007 | yes | original |
| lowest cost ($) | HADE-NS | 9,220,747 | 9,232,673 | 0.2123 | no | original + battery |
| lowest cost ($) | NSGA-II | 9,454,754 | 9,380,225 | 0.0007 | yes | original |
| lowest cost ($) | MOPSO | 9,263,643 | 9,133,870 | 0.0007 | yes | original |
| lowest cost ($) | MOEA/D | 9,397,775 | 9,364,568 | 0.0423 | yes | original |
| emission gap (%) | HADE-NS | 3.12 | 2.30 | 0.0007 | yes | original |
| emission gap (%) | NSGA-II | 4.47 | 2.97 | 0.0007 | yes | original |
| emission gap (%) | MOPSO | 2.62 | 1.42 | 0.0007 | yes | original |
| emission gap (%) | MOEA/D | 3.63 | 2.51 | 0.0007 | yes | original |
| curtailment above floor (MWh) | HADE-NS | 2212.23 | 990.62 | 0.0007 | yes | original |
| curtailment above floor (MWh) | NSGA-II | 2874.07 | 1373.87 | 0.0007 | yes | original |
| curtailment above floor (MWh) | MOPSO | 604.95 | 20.76 | 0.0007 | yes | original |
| curtailment above floor (MWh) | MOEA/D | 1761.68 | 355.34 | 0.0007 | yes | original |
| lowest curtailment (MWh) | HADE-NS | 8517.26 | 10578.52 | 0.0007 | yes | original + battery |
| lowest curtailment (MWh) | NSGA-II | 9179.10 | 10961.77 | 0.0007 | yes | original + battery |
| lowest curtailment (MWh) | MOPSO | 6909.98 | 9608.66 | 0.0007 | yes | original + battery |
| lowest curtailment (MWh) | MOEA/D | 8066.71 | 9943.24 | 0.0007 | yes | original + battery |
| HV | HADE-NS | 0.462 | 0.385 | 0.0007 | yes | original + battery |
| HV | NSGA-II | 0.194 | 0.234 | 0.0421 | yes | original |
| HV | MOPSO | 0.511 | 0.566 | 0.0753 | no | original |
| HV | MOEA/D | 0.286 | 0.285 | 0.6232 | no | original + battery |

### Encoding effect with the battery: price + battery against original + battery (Holm over the 4 algorithms)

| Metric | Algorithm | Median first | Median second | p (Holm) | Significant | Better |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 0.65 | 3.86 | 0.0007 | yes | price + battery |
| cost gap (%) | NSGA-II | 3.75 | 6.49 | 0.0057 | yes | price + battery |
| cost gap (%) | MOPSO | 3.24 | 4.34 | 0.0376 | yes | price + battery |
| cost gap (%) | MOEA/D | 0.91 | 5.85 | 0.0007 | yes | price + battery |
| lowest cost ($) | HADE-NS | 8,935,646 | 9,220,747 | 0.0007 | yes | price + battery |
| lowest cost ($) | NSGA-II | 9,211,560 | 9,454,754 | 0.0057 | yes | price + battery |
| lowest cost ($) | MOPSO | 9,165,788 | 9,263,643 | 0.0376 | yes | price + battery |
| lowest cost ($) | MOEA/D | 8,959,509 | 9,397,775 | 0.0007 | yes | price + battery |
| emission gap (%) | HADE-NS | 0.50 | 3.12 | 0.0007 | yes | price + battery |
| emission gap (%) | NSGA-II | 3.64 | 4.47 | 0.8547 | no | price + battery |
| emission gap (%) | MOPSO | 2.64 | 2.62 | 0.9698 | no | price + battery |
| emission gap (%) | MOEA/D | 0.70 | 3.63 | 0.0007 | yes | price + battery |
| curtailment above floor (MWh) | HADE-NS | 96.75 | 2212.23 | 0.0007 | yes | price + battery |
| curtailment above floor (MWh) | NSGA-II | 6442.74 | 2874.07 | 0.0903 | no | original + battery |
| curtailment above floor (MWh) | MOPSO | 2273.82 | 604.95 | 0.1618 | no | original + battery |
| curtailment above floor (MWh) | MOEA/D | 158.22 | 1761.68 | 0.0007 | yes | price + battery |
| lowest curtailment (MWh) | HADE-NS | 6401.79 | 8517.26 | 0.0007 | yes | price + battery |
| lowest curtailment (MWh) | NSGA-II | 12747.77 | 9179.10 | 0.0903 | no | original + battery |
| lowest curtailment (MWh) | MOPSO | 8578.85 | 6909.98 | 0.1618 | no | original + battery |
| lowest curtailment (MWh) | MOEA/D | 6463.25 | 8066.71 | 0.0007 | yes | price + battery |
| HV | HADE-NS | 1.169 | 0.462 | 0.0007 | yes | price + battery |
| HV | NSGA-II | 0.338 | 0.194 | 0.3718 | no | price + battery |
| HV | MOPSO | 0.564 | 0.511 | 0.6776 | no | price + battery |
| HV | MOEA/D | 1.107 | 0.286 | 0.0007 | yes | price + battery |

### Ranking (best first, by median)

| Metric | original | original + battery | price | price + battery |
|---|---|---|---|---|
| cost gap (%) | MOPSO > HADE-NS > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOEA/D > NSGA-II > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| lowest cost ($) | MOPSO > HADE-NS > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOEA/D > NSGA-II > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| emission gap (%) | MOPSO > HADE-NS > MOEA/D > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II | HADE-NS > MOEA/D > NSGA-II > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| curtailment above floor (MWh) | MOPSO > MOEA/D > HADE-NS > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| lowest curtailment (MWh) | MOPSO > MOEA/D > HADE-NS > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| HV | MOPSO > HADE-NS > MOEA/D > NSGA-II | MOPSO > HADE-NS > MOEA/D > NSGA-II | HADE-NS > MOEA/D > NSGA-II > MOPSO | HADE-NS > MOEA/D > MOPSO > NSGA-II |

### Algorithm against algorithm, price + battery (Holm over the 6 pairs)

| Metric | Pair | p (Holm) | Significant | Favours |
|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0018 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.1513 | no | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.6776 | no | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0039 | yes | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0011 | yes | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0015 | yes | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.1352 | no | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0016 | yes | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.1352 | no | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0183 | yes | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.2411 | no | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0013 | yes | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0011 | yes | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0903 | no | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.2730 | no | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0039 | yes | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.0011 | yes | MOEA/D |
