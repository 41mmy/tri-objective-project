# Price encoding, 10 seeds: IEEE 30-bus, deterministic

Same seeds (runs 0-9) and budget as the saved v2 runs of the main study, which use the original 144-variable encoding.
Emission scale s ($/t): 2,302.6 at 30% RE, 2,590.0 at 50% RE, 2,796.8 at 70% RE.
HV: frame of the main study (reference point 1.1). IGD+: exact front and normalisation of results/igd_plus_30.json.
Tests: two-sided Mann-Whitney U, n = 10 per sample, Holm correction within each table block; Cliff's delta.

## Low (30%)|Deterministic

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.86 | 2.49 | 0.00 | 0.905 | 0.039 | 160 | 16132 | 12 | 10/10 | 0 |
| HADE-NS | original | 9.04 | 5.12 | 15.95 | 0.699 | 0.212 | 54 | 16132 | 18 | 10/10 | 0 |
| NSGA-II | price | 5.42 | 4.69 | 53.54 | 0.564 | 0.173 | 160 | 16080 | 13 | 10/10 | 0 |
| NSGA-II | original | 10.02 | 8.87 | 6.93 | 0.639 | 0.240 | 90 | 16080 | 15 | 10/10 | 0 |
| MOPSO | price | 2.69 | 3.95 | 0.00 | 0.820 | 0.062 | 160 | 16080 | 12 | 10/10 | 0 |
| MOPSO | original | 8.96 | 2.66 | 2.46 | 0.774 | 0.214 | 70 | 16080 | 20 | 10/10 | 0 |
| MOEA/D | price | 3.79 | 6.92 | 8.84 | 0.775 | 0.082 | 160 | 16068 | 169 | 10/10 | 0 |
| MOEA/D | original | 8.06 | 5.96 | 4.53 | 0.751 | 0.179 | 160 | 16068 | 119 | 10/10 | 0 |
| Random search | price | 7.85 | 9.47 | 113.02 | 0.229 | 0.304 | 20 | 16080 | 5 | 10/10 | 0 |
| Random search | original | 15.45 | 21.14 | 328.03 | 0.000 | 0.680 | 8 | 16080 | 5 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > HADE-NS > MOEA/D > NSGA-II |
| curtailment above floor (MWh) | MOPSO > HADE-NS > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOEA/D > HADE-NS > MOPSO > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.86 | 9.04 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 5.42 | 10.02 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOPSO | 2.69 | 8.96 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.79 | 8.06 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.49 | 5.12 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | NSGA-II | 4.69 | 8.87 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | MOPSO | 3.95 | 2.66 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 6.92 | 5.96 | 0.0257 | 0.0257 | yes | +0.60 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 15.95 | 0.0002 | 0.0006 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 53.54 | 6.93 | 0.0028 | 0.0057 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 2.46 | 0.0002 | 0.0006 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | MOEA/D | 8.84 | 4.53 | 1.0000 | 1.0000 | no | +0.00 (negligible) | tie |
| HV | HADE-NS | 0.905 | 0.699 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.564 | 0.639 | 0.4727 | 0.9454 | no | -0.20 (small) | original |
| HV | MOPSO | 0.820 | 0.774 | 0.0002 | 0.0007 | yes | +0.98 (large) | price |
| HV | MOEA/D | 0.775 | 0.751 | 0.6776 | 0.9454 | no | +0.12 (negligible) | price |
| IGD+ | HADE-NS | 0.039 | 0.212 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.173 | 0.240 | 0.0013 | 0.0013 | yes | -0.86 (large) | price |
| IGD+ | MOPSO | 0.062 | 0.214 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | MOEA/D | 0.082 | 0.179 | 0.0002 | 0.0007 | yes | -0.98 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0004 | 0.0018 | yes | -0.94 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0008 | 0.0023 | yes | -0.90 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0022 | 0.0044 | yes | +0.82 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0173 | 0.0173 | yes | -0.64 (large) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0211 | 0.0211 | yes | +0.62 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0004 | 0.0011 | yes | -0.94 (large) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0002 | 0.0010 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.7581 | 0.7581 | no | -0.09 (negligible) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.1261 | 0.3544 | no | -0.41 (medium) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0002 | 0.0010 | yes | +1.00 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0072 | 0.0288 | yes | +0.72 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.1181 | 0.3544 | no | -0.42 (medium) | MOPSO |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0013 | 0.0026 | yes | -0.86 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.4727 | 0.4727 | no | +0.20 (small) | MOPSO |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -0.98 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0006 | 0.0012 | yes | +0.92 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.1212 | 0.1212 | no | -0.42 (medium) | MOPSO |

## High (50%)|Deterministic

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 1.95 | 2.92 | -0.00 | 0.826 | 0.044 | 160 | 16132 | 13 | 10/10 | 0 |
| HADE-NS | original | 8.47 | 5.38 | 12.43 | 0.631 | 0.206 | 44 | 16132 | 17 | 10/10 | 0 |
| NSGA-II | price | 7.57 | 6.35 | 109.74 | 0.242 | 0.239 | 160 | 16080 | 12 | 10/10 | 0 |
| NSGA-II | original | 9.10 | 7.55 | 12.55 | 0.566 | 0.227 | 67 | 16080 | 16 | 10/10 | 0 |
| MOPSO | price | 2.66 | 4.29 | -0.00 | 0.709 | 0.067 | 160 | 16080 | 11 | 10/10 | 0 |
| MOPSO | original | 8.60 | 2.49 | 1.15 | 0.757 | 0.206 | 70 | 16080 | 19 | 10/10 | 0 |
| MOEA/D | price | 2.95 | 6.85 | -0.00 | 0.726 | 0.061 | 160 | 16068 | 174 | 10/10 | 0 |
| MOEA/D | original | 8.51 | 5.26 | 6.71 | 0.687 | 0.203 | 160 | 16068 | 165 | 10/10 | 0 |
| Random search | price | 11.01 | 11.39 | 186.88 | 0.013 | 0.388 | 10 | 16080 | 4 | 10/10 | 0 |
| Random search | original | 25.10 | 23.76 | 642.91 | 0.000 | 1.070 | 4 | 16080 | 4 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > NSGA-II > MOEA/D | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOEA/D > MOPSO > HADE-NS > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 1.95 | 8.47 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 7.57 | 9.10 | 0.0312 | 0.0312 | yes | -0.58 (large) | price |
| cost gap (%) | MOPSO | 2.66 | 8.60 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 2.95 | 8.51 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 2.92 | 5.38 | 0.0002 | 0.0007 | yes | -0.98 (large) | price |
| emission gap (%) | NSGA-II | 6.35 | 7.55 | 0.0091 | 0.0182 | yes | -0.70 (large) | price |
| emission gap (%) | MOPSO | 4.29 | 2.49 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 6.85 | 5.26 | 0.0113 | 0.0182 | yes | +0.68 (large) | original |
| curtailment above floor (MWh) | HADE-NS | -0.00 | 12.43 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 109.74 | 12.55 | 0.0028 | 0.0085 | yes | +0.80 (large) | original |
| curtailment above floor (MWh) | MOPSO | -0.00 | 1.15 | 0.0252 | 0.0493 | yes | -0.60 (large) | price |
| curtailment above floor (MWh) | MOEA/D | -0.00 | 6.71 | 0.0246 | 0.0493 | yes | -0.60 (large) | price |
| HV | HADE-NS | 0.826 | 0.631 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.242 | 0.566 | 0.0211 | 0.0423 | yes | -0.62 (large) | original |
| HV | MOPSO | 0.709 | 0.757 | 0.0002 | 0.0007 | yes | -1.00 (large) | original |
| HV | MOEA/D | 0.726 | 0.687 | 0.2123 | 0.2123 | no | +0.34 (medium) | price |
| IGD+ | HADE-NS | 0.044 | 0.206 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.239 | 0.227 | 0.6776 | 0.6776 | no | +0.12 (negligible) | original |
| IGD+ | MOPSO | 0.067 | 0.206 | 0.0003 | 0.0010 | yes | -0.96 (large) | price |
| IGD+ | MOEA/D | 0.061 | 0.203 | 0.0003 | 0.0010 | yes | -0.96 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0017 | 0.0051 | yes | -0.84 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0028 | 0.0057 | yes | -0.80 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0003 | 0.0016 | yes | +0.96 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0010 | 0.0040 | yes | +0.88 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.5708 | 0.5708 | no | -0.16 (small) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0013 | 0.0040 | yes | -0.86 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0028 | 0.0057 | yes | +0.80 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.6776 | 0.6776 | no | -0.12 (negligible) | NSGA-II |
| emission gap (%) | MOPSO vs MOEA/D | 0.0010 | 0.0040 | yes | -0.88 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0002 | 0.0010 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0247 | 0.0741 | no | -0.59 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.1816 | 0.3633 | no | -0.35 (medium) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0008 | 0.0042 | yes | +0.89 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0012 | 0.0048 | yes | +0.86 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.3664 | 0.3664 | no | +0.24 (small) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0008 | 0.0023 | yes | -0.90 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0010 | 0.0023 | yes | -0.88 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.3847 | 0.3847 | no | -0.24 (small) | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0008 | 0.0023 | yes | -0.90 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0006 | 0.0023 | yes | +0.92 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0010 | 0.0023 | yes | +0.88 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.3447 | 0.3447 | no | +0.26 (small) | MOEA/D |

## Ultra-High (70%)|Deterministic

### Medians over 10 seeds

| Algorithm | Encoding | cost gap (%) | emission gap (%) | curtailment above floor (MWh) | HV | IGD+ | Archive | Evaluations | Time (s) | Feasible runs | Infeasible archive points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | price | 2.11 | 3.18 | 0.00 | 0.770 | 0.055 | 160 | 16132 | 13 | 10/10 | 0 |
| HADE-NS | original | 7.05 | 4.48 | 15.76 | 0.602 | 0.201 | 46 | 16132 | 18 | 10/10 | 0 |
| NSGA-II | price | 6.08 | 7.70 | 82.27 | 0.269 | 0.206 | 160 | 16080 | 12 | 10/10 | 0 |
| NSGA-II | original | 7.85 | 6.12 | 13.53 | 0.546 | 0.237 | 54 | 16080 | 19 | 10/10 | 0 |
| MOPSO | price | 2.74 | 4.85 | 0.00 | 0.646 | 0.081 | 160 | 16080 | 11 | 10/10 | 0 |
| MOPSO | original | 7.69 | 1.80 | 0.68 | 0.756 | 0.214 | 69 | 16080 | 14 | 10/10 | 0 |
| MOEA/D | price | 3.13 | 6.36 | 0.00 | 0.669 | 0.086 | 160 | 16068 | 155 | 10/10 | 0 |
| MOEA/D | original | 7.40 | 4.23 | 5.69 | 0.668 | 0.208 | 160 | 16068 | 159 | 10/10 | 0 |
| Random search | price | 12.94 | 13.00 | 250.26 | 0.000 | 0.539 | 5 | 16080 | 5 | 10/10 | 0 |
| Random search | original | 38.60 | 27.17 | 984.09 | 0.000 | 1.877 | 3 | 16080 | 3 | 10/10 | 0 |

### Ranking of the four algorithms (best first, by median)

| Metric | Price encoding | Original encoding |
|---|---|---|
| cost gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| emission gap (%) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| curtailment above floor (MWh) | HADE-NS > MOPSO > MOEA/D > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV | HADE-NS > MOEA/D > MOPSO > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |
| IGD+ | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |

### Price against original encoding, same algorithm and seeds (Holm over the 4 algorithms)

| Metric | Algorithm | Median price | Median original | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 2.11 | 7.05 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | NSGA-II | 6.08 | 7.85 | 0.0113 | 0.0113 | yes | -0.68 (large) | price |
| cost gap (%) | MOPSO | 2.74 | 7.69 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| cost gap (%) | MOEA/D | 3.13 | 7.40 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| emission gap (%) | HADE-NS | 3.18 | 4.48 | 0.0640 | 0.0640 | no | -0.50 (large) | price |
| emission gap (%) | NSGA-II | 7.70 | 6.12 | 0.0046 | 0.0092 | yes | +0.76 (large) | original |
| emission gap (%) | MOPSO | 4.85 | 1.80 | 0.0002 | 0.0007 | yes | +1.00 (large) | original |
| emission gap (%) | MOEA/D | 6.36 | 4.23 | 0.0003 | 0.0010 | yes | +0.96 (large) | original |
| curtailment above floor (MWh) | HADE-NS | 0.00 | 15.76 | 0.0002 | 0.0006 | yes | -1.00 (large) | price |
| curtailment above floor (MWh) | NSGA-II | 82.27 | 13.53 | 0.0002 | 0.0006 | yes | +1.00 (large) | original |
| curtailment above floor (MWh) | MOPSO | 0.00 | 0.68 | 0.1352 | 0.2704 | no | -0.40 (medium) | price |
| curtailment above floor (MWh) | MOEA/D | 0.00 | 5.69 | 0.1388 | 0.2704 | no | -0.40 (medium) | price |
| HV | HADE-NS | 0.770 | 0.602 | 0.0002 | 0.0007 | yes | +1.00 (large) | price |
| HV | NSGA-II | 0.269 | 0.546 | 0.0002 | 0.0007 | yes | -1.00 (large) | original |
| HV | MOPSO | 0.646 | 0.756 | 0.0002 | 0.0007 | yes | -1.00 (large) | original |
| HV | MOEA/D | 0.669 | 0.668 | 0.9698 | 0.9698 | no | +0.02 (negligible) | price |
| IGD+ | HADE-NS | 0.055 | 0.201 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |
| IGD+ | NSGA-II | 0.206 | 0.237 | 0.3847 | 0.3847 | no | -0.24 (small) | price |
| IGD+ | MOPSO | 0.081 | 0.214 | 0.0022 | 0.0044 | yes | -0.82 (large) | price |
| IGD+ | MOEA/D | 0.086 | 0.208 | 0.0002 | 0.0007 | yes | -1.00 (large) | price |

### Algorithm against algorithm, price encoding (Holm over the 6 pairs)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0013 | 0.0039 | yes | -0.86 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0008 | 0.0031 | yes | -0.90 (large) | HADE-NS |
| cost gap (%) | NSGA-II vs MOPSO | 0.0013 | 0.0039 | yes | +0.86 (large) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0002 | 0.0012 | yes | +0.98 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.6232 | 0.6232 | no | -0.14 (negligible) | MOPSO |
| emission gap (%) | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOPSO | 0.0211 | 0.0423 | yes | -0.62 (large) | HADE-NS |
| emission gap (%) | HADE-NS vs MOEA/D | 0.0003 | 0.0016 | yes | -0.96 (large) | HADE-NS |
| emission gap (%) | NSGA-II vs MOPSO | 0.0006 | 0.0023 | yes | +0.92 (large) | MOPSO |
| emission gap (%) | NSGA-II vs MOEA/D | 0.0452 | 0.0452 | yes | +0.54 (large) | MOEA/D |
| emission gap (%) | MOPSO vs MOEA/D | 0.0058 | 0.0174 | yes | -0.74 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.0002 | 0.0009 | yes | -1.00 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0199 | 0.0597 | no | -0.57 (large) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0339 | 0.0678 | no | -0.54 (large) | HADE-NS |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0058 | 0.0232 | yes | +0.73 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0008 | 0.0042 | yes | +0.89 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.9034 | 0.9034 | no | +0.04 (negligible) | MOEA/D |
| HV | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | HADE-NS |
| HV | NSGA-II vs MOPSO | 0.0036 | 0.0072 | yes | -0.78 (large) | MOPSO |
| HV | NSGA-II vs MOEA/D | 0.0010 | 0.0030 | yes | -0.88 (large) | MOEA/D |
| HV | MOPSO vs MOEA/D | 0.2730 | 0.2730 | no | -0.30 (small) | MOEA/D |
| IGD+ | HADE-NS vs NSGA-II | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | HADE-NS vs MOEA/D | 0.0002 | 0.0011 | yes | -1.00 (large) | HADE-NS |
| IGD+ | NSGA-II vs MOPSO | 0.0028 | 0.0057 | yes | +0.80 (large) | MOPSO |
| IGD+ | NSGA-II vs MOEA/D | 0.0004 | 0.0013 | yes | +0.94 (large) | MOEA/D |
| IGD+ | MOPSO vs MOEA/D | 0.7913 | 0.7913 | no | +0.08 (negligible) | MOEA/D |

