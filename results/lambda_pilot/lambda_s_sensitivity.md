# Price encoding: sensitivity to the emission scale s (IEEE 30-bus, deterministic, 10 seeds)

Four values of s per RE level: the value taken from the exact optima (1x, the 10-seed run), a quarter of it, four times it, and a value computed from the coefficients alone (mean marginal cost / mean marginal emission at mid-range output), which needs no exact solution.

| RE | 0.25x | 1x (exact optima) | 4x | coefficients |
|---|---|---|---|---|
| 30% | 575.6 | 2,302.6 | 9,210.3 | 9,539.5 |
| 70% | 699.2 | 2,796.8 | 11,187.1 | 9,539.5 |

Tests: Kruskal-Wallis across the four s values (n = 10 each), Holm over the 4 algorithms; algorithm against algorithm and price against original encoding: two-sided Mann-Whitney U with Holm, as in the 10-seed run.

## Low (30%)|Deterministic

### Medians over 10 seeds

| Algorithm | Metric | s = 0.25x | s = 1x (exact optima) | s = 4x | s = coefficients | Original encoding | Kruskal-Wallis p (Holm) | s matters |
|---|---|---|---|---|---|---|---|---|
| HADE-NS | cost gap (%) | 1.79 | 1.86 | 1.81 | 1.71 | 9.04 | 0.2783 | no |
| NSGA-II | cost gap (%) | 4.77 | 5.42 | 4.78 | 4.75 | 10.02 | 0.2783 | no |
| MOPSO | cost gap (%) | 2.89 | 2.69 | 2.15 | 2.28 | 8.96 | 0.0055 | yes |
| MOEA/D | cost gap (%) | 3.62 | 3.79 | 3.85 | 3.56 | 8.06 | 0.9403 | no |
| HADE-NS | emission gap (%) | 2.64 | 2.49 | 2.51 | 2.43 | 5.12 | 1.0000 | no |
| NSGA-II | emission gap (%) | 5.02 | 4.69 | 4.66 | 5.19 | 8.87 | 1.0000 | no |
| MOPSO | emission gap (%) | 3.61 | 3.95 | 3.90 | 3.81 | 2.66 | 0.6676 | no |
| MOEA/D | emission gap (%) | 6.72 | 6.92 | 5.43 | 6.65 | 5.96 | 1.0000 | no |
| HADE-NS | curtailment above floor (MWh) | 0.00 | 0.00 | 0.00 | 0.00 | 15.95 | 1.0000 | no |
| NSGA-II | curtailment above floor (MWh) | 52.05 | 53.54 | 58.09 | 43.42 | 6.93 | 1.0000 | no |
| MOPSO | curtailment above floor (MWh) | 0.00 | 0.00 | 0.00 | 0.00 | 2.46 | 1.0000 | no |
| MOEA/D | curtailment above floor (MWh) | 0.00 | 8.84 | 0.00 | 0.00 | 4.53 | 1.0000 | no |
| HADE-NS | HV | 0.904 | 0.905 | 0.906 | 0.907 | 0.699 | 1.0000 | no |
| NSGA-II | HV | 0.580 | 0.564 | 0.554 | 0.649 | 0.639 | 1.0000 | no |
| MOPSO | HV | 0.800 | 0.820 | 0.830 | 0.845 | 0.774 | 0.0458 | yes |
| MOEA/D | HV | 0.812 | 0.775 | 0.836 | 0.809 | 0.751 | 1.0000 | no |
| HADE-NS | IGD+ | 0.040 | 0.039 | 0.040 | 0.038 | 0.212 | 0.3249 | no |
| NSGA-II | IGD+ | 0.158 | 0.173 | 0.151 | 0.141 | 0.240 | 1.0000 | no |
| MOPSO | IGD+ | 0.068 | 0.062 | 0.056 | 0.053 | 0.214 | 0.0347 | yes |
| MOEA/D | IGD+ | 0.078 | 0.082 | 0.083 | 0.079 | 0.179 | 1.0000 | no |

### Does the conclusion depend on s?

| s | Ranking by HV | Ranking by cost gap | Ranking by IGD+ | HADE-NS significantly better than each other algorithm (cost gap / HV / IGD+) | Cost gap significantly lower than original encoding | HV against original (HADE-NS / NSGA-II / MOPSO / MOEA/D) |
|---|---|---|---|---|---|---|
| 0.25x | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | 3/3, 3/3, 3/3 | 4/4 | higher* / lower / higher / higher |
| 1x (exact optima) | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | 3/3, 3/3, 3/3 | 4/4 | higher* / lower / higher* / higher |
| 4x | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | 3/3, 3/3, 3/3 | 4/4 | higher* / lower / higher / higher |
| coefficients | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | 3/3, 3/3, 3/3 | 4/4 | higher* / higher / higher* / higher |

* = significant after Holm correction.

## Ultra-High (70%)|Deterministic

### Medians over 10 seeds

| Algorithm | Metric | s = 0.25x | s = 1x (exact optima) | s = 4x | s = coefficients | Original encoding | Kruskal-Wallis p (Holm) | s matters |
|---|---|---|---|---|---|---|---|---|
| HADE-NS | cost gap (%) | 1.89 | 2.11 | 1.86 | 1.68 | 7.05 | 0.6870 | no |
| NSGA-II | cost gap (%) | 8.32 | 6.08 | 7.61 | 6.71 | 7.85 | 0.6870 | no |
| MOPSO | cost gap (%) | 2.89 | 2.74 | 3.06 | 2.48 | 7.69 | 0.7102 | no |
| MOEA/D | cost gap (%) | 3.05 | 3.13 | 3.47 | 2.78 | 7.40 | 0.6870 | no |
| HADE-NS | emission gap (%) | 2.88 | 3.18 | 2.88 | 3.25 | 4.48 | 1.0000 | no |
| NSGA-II | emission gap (%) | 7.94 | 7.70 | 7.85 | 7.85 | 6.12 | 1.0000 | no |
| MOPSO | emission gap (%) | 3.08 | 4.85 | 4.60 | 4.31 | 1.80 | 0.0228 | yes |
| MOEA/D | emission gap (%) | 6.83 | 6.36 | 6.65 | 5.91 | 4.23 | 0.5922 | no |
| HADE-NS | curtailment above floor (MWh) | 0.00 | 0.00 | 0.00 | 0.00 | 15.76 | 0.9292 | no |
| NSGA-II | curtailment above floor (MWh) | 120.28 | 82.27 | 130.61 | 109.42 | 13.53 | 0.9292 | no |
| MOPSO | curtailment above floor (MWh) | 0.00 | 0.00 | 23.69 | 0.00 | 0.68 | 0.9292 | no |
| MOEA/D | curtailment above floor (MWh) | 0.00 | 0.00 | 23.69 | 0.00 | 5.69 | 0.9292 | no |
| HADE-NS | HV | 0.768 | 0.770 | 0.793 | 0.768 | 0.602 | 0.8970 | no |
| NSGA-II | HV | 0.083 | 0.269 | 0.089 | 0.143 | 0.546 | 0.6857 | no |
| MOPSO | HV | 0.699 | 0.646 | 0.550 | 0.660 | 0.756 | 0.8970 | no |
| MOEA/D | HV | 0.594 | 0.669 | 0.520 | 0.693 | 0.668 | 0.2363 | no |
| HADE-NS | IGD+ | 0.052 | 0.055 | 0.050 | 0.049 | 0.201 | 0.7900 | no |
| NSGA-II | IGD+ | 0.311 | 0.206 | 0.284 | 0.247 | 0.237 | 0.6931 | no |
| MOPSO | IGD+ | 0.086 | 0.081 | 0.105 | 0.077 | 0.214 | 0.8283 | no |
| MOEA/D | IGD+ | 0.096 | 0.086 | 0.110 | 0.072 | 0.208 | 0.6931 | no |

### Does the conclusion depend on s?

| s | Ranking by HV | Ranking by cost gap | Ranking by IGD+ | HADE-NS significantly better than each other algorithm (cost gap / HV / IGD+) | Cost gap significantly lower than original encoding | HV against original (HADE-NS / NSGA-II / MOPSO / MOEA/D) |
|---|---|---|---|---|---|---|
| 0.25x | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | 3/3, 3/3, 3/3 | 3/4 | higher* / lower* / lower* / lower* |
| 1x (exact optima) | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | 3/3, 3/3, 3/3 | 4/4 | higher* / lower* / lower* / higher |
| 4x | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | 3/3, 3/3, 3/3 | 3/4 | higher* / lower* / lower* / lower |
| coefficients | HADE-NS > MOEA/D > MOPSO > NSGA-II | HADE-NS > MOPSO > MOEA/D > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II | 3/3, 3/3, 3/3 | 3/4 | higher* / lower* / lower* / higher |

* = significant after Holm correction.

