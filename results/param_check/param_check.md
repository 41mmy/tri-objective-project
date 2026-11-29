# Parameter check: MOPSO and NSGA-II with the price encoding (10 seeds, deterministic, 70% RE)

Grids: MOPSO vmax_frac in {0.05, 0.1, 0.2} x mut_rate in {0.1, 0.3} (6 settings; default 0.2 / 0.1). NSGA-II eta_c in {5, 20} x eta_m in {5, 20} x pm in {1/D, 0.1} (8 settings; default 20 / 20 / 1/D). HADE-NS and MOEA/D at their defaults (runs of the earlier studies, same seeds).
Best setting = highest median HV (ties: lower median cost gap). Choosing the best of 6 or 8 settings on the same 10 seeds favours MOPSO and NSGA-II, so the comparison with HADE-NS is conservative for HADE-NS.
HV frame: as in the main study for the cases without battery; with the battery the ideal point is the exact optimum with the battery and the nadir is the IEEE 30-bus 70% one. Cost gap and curtailment against the optimum of the same case.
Tests: two-sided Mann-Whitney U, n = 10; Holm over the two comparisons in each block.

Default setting reproduces the earlier runs bit-for-bit: {'IEEE 30-bus 70%|MOPSO': True, 'IEEE 30-bus 70%|NSGA-II': True, 'NREL-118 70%|MOPSO': True, 'NREL-118 70%|NSGA-II': True, 'IEEE 30-bus 70% + battery|MOPSO': True, 'IEEE 30-bus 70% + battery|NSGA-II': True}

## IEEE 30-bus 70%

Default HADE-NS: cost gap 1.68%, HV 0.768, curtailment above floor 0.00 MWh. Default MOEA/D: cost gap 2.78%, HV 0.693.

| Algorithm | Setting | Cost gap | HV | Curtailment above floor (MWh) | Infeasible |
|---|---|---|---|---|---|
| MOPSO | vmax_frac=0.05, mut_rate=0.1 | 3.24% | 0.472 | 41.02 | 0 |
| MOPSO | vmax_frac=0.05, mut_rate=0.3 | 2.18% | 0.705 | 0.00 | 0 |
| MOPSO | vmax_frac=0.1, mut_rate=0.1 | 2.47% | 0.689 | 0.00 | 0 |
| MOPSO | vmax_frac=0.1, mut_rate=0.3 | 2.48% | 0.682 | 0.00 | 0 |
| MOPSO | vmax_frac=0.2, mut_rate=0.1 (default) | 2.48% | 0.660 | 0.00 | 0 |
| MOPSO | vmax_frac=0.2, mut_rate=0.3 | 2.70% | 0.664 | 0.00 | 0 |
| NSGA-II | eta_c=5, eta_m=5, pm=1/D | 1.80% | 0.770 | 0.00 | 0 |
| NSGA-II | eta_c=5, eta_m=5, pm=0.1 | 2.04% | 0.754 | 0.00 | 0 |
| NSGA-II | eta_c=5, eta_m=20, pm=1/D | 4.37% | 0.374 | 58.61 | 0 |
| NSGA-II | eta_c=5, eta_m=20, pm=0.1 | 3.71% | 0.553 | 20.62 | 0 |
| NSGA-II | eta_c=20, eta_m=5, pm=1/D | 1.92% | 0.791 | 0.00 | 0 |
| NSGA-II | eta_c=20, eta_m=5, pm=0.1 | 1.76% | 0.803 | 0.00 | 0 |
| NSGA-II | eta_c=20, eta_m=20, pm=1/D (default) | 6.71% | 0.143 | 109.42 | 0 |
| NSGA-II | eta_c=20, eta_m=20, pm=0.1 | 6.00% | 0.167 | 103.25 | 0 |

Best settings: MOPSO vmax_frac=0.05, mut_rate=0.3; NSGA-II eta_c=20, eta_m=5, pm=0.1.

| Comparison | Metric | Median first | Median second | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| best MOPSO vs default HADE-NS | cost gap (%) | 2.18 | 1.68 | 0.0044 | yes | +0.82 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | cost gap (%) | 1.76 | 1.68 | 0.6232 | no | +0.14 (negligible) | default HADE-NS |
| best MOPSO vs default MOPSO | cost gap (%) | 2.18 | 2.48 | 0.0890 | no | -0.46 (medium) | best MOPSO |
| best NSGA-II vs default NSGA-II | cost gap (%) | 1.76 | 6.71 | 0.0004 | yes | -1.00 (large) | best NSGA-II |
| best MOPSO vs default HADE-NS | HV | 0.705 | 0.768 | 0.0034 | yes | -0.84 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | HV | 0.803 | 0.768 | 0.2413 | no | +0.32 (small) | best NSGA-II |
| best MOPSO vs default MOPSO | HV | 0.705 | 0.660 | 0.1620 | no | +0.38 (medium) | best MOPSO |
| best NSGA-II vs default NSGA-II | HV | 0.803 | 0.143 | 0.0004 | yes | +1.00 (large) | best NSGA-II |
| best MOPSO vs default HADE-NS | curtailment above floor (MWh) | 0.00 | 0.00 | 0.0742 | no | +0.46 (medium) | default HADE-NS |
| best NSGA-II vs default HADE-NS | curtailment above floor (MWh) | 0.00 | 0.00 | 0.0361 | yes | +0.60 (large) | default HADE-NS |
| best MOPSO vs default MOPSO | curtailment above floor (MWh) | 0.00 | 0.00 | 0.1729 | no | -0.36 (medium) | best MOPSO |
| best NSGA-II vs default NSGA-II | curtailment above floor (MWh) | 0.00 | 109.42 | 0.0024 | yes | -0.85 (large) | best NSGA-II |

## NREL-118 70%

Default HADE-NS: cost gap 0.01%, HV 1.325, curtailment above floor 0.00 MWh. Default MOEA/D: cost gap 0.09%, HV 1.289.

| Algorithm | Setting | Cost gap | HV | Curtailment above floor (MWh) | Infeasible |
|---|---|---|---|---|---|
| MOPSO | vmax_frac=0.05, mut_rate=0.1 | 4.56% | 0.000 | 8568.10 | 0 |
| MOPSO | vmax_frac=0.05, mut_rate=0.3 | 3.65% | 0.000 | 6312.58 | 0 |
| MOPSO | vmax_frac=0.1, mut_rate=0.1 | 3.16% | 0.000 | 4065.23 | 0 |
| MOPSO | vmax_frac=0.1, mut_rate=0.3 | 2.78% | 0.000 | 3243.40 | 0 |
| MOPSO | vmax_frac=0.2, mut_rate=0.1 (default) | 2.37% | 0.269 | 859.01 | 0 |
| MOPSO | vmax_frac=0.2, mut_rate=0.3 | 2.83% | 0.172 | 1119.09 | 0 |
| NSGA-II | eta_c=5, eta_m=5, pm=1/D | 0.08% | 1.294 | 0.00 | 0 |
| NSGA-II | eta_c=5, eta_m=5, pm=0.1 | 0.20% | 1.242 | 0.00 | 0 |
| NSGA-II | eta_c=5, eta_m=20, pm=1/D | 0.53% | 0.782 | 727.17 | 0 |
| NSGA-II | eta_c=5, eta_m=20, pm=0.1 | 0.52% | 0.894 | 438.47 | 0 |
| NSGA-II | eta_c=20, eta_m=5, pm=1/D | 0.11% | 1.281 | 0.00 | 0 |
| NSGA-II | eta_c=20, eta_m=5, pm=0.1 | 0.22% | 1.233 | 0.00 | 0 |
| NSGA-II | eta_c=20, eta_m=20, pm=1/D (default) | 0.83% | 0.523 | 1117.17 | 0 |
| NSGA-II | eta_c=20, eta_m=20, pm=0.1 | 1.15% | 0.342 | 1297.48 | 0 |

Best settings: MOPSO vmax_frac=0.2, mut_rate=0.1; NSGA-II eta_c=5, eta_m=5, pm=1/D.

| Comparison | Metric | Median first | Median second | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| best MOPSO vs default HADE-NS | cost gap (%) | 2.37 | 0.01 | 0.0004 | yes | +1.00 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | cost gap (%) | 0.08 | 0.01 | 0.0004 | yes | +1.00 (large) | default HADE-NS |
| best MOPSO vs default MOPSO | cost gap (%) | 2.37 | 2.37 | 1.0000 | no | +0.00 (negligible) | tie |
| best NSGA-II vs default NSGA-II | cost gap (%) | 0.08 | 0.83 | 0.0004 | yes | -1.00 (large) | best NSGA-II |
| best MOPSO vs default HADE-NS | HV | 0.269 | 1.325 | 0.0004 | yes | -1.00 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | HV | 1.294 | 1.325 | 0.0004 | yes | -0.98 (large) | default HADE-NS |
| best MOPSO vs default MOPSO | HV | 0.269 | 0.269 | 1.0000 | no | +0.00 (negligible) | tie |
| best NSGA-II vs default NSGA-II | HV | 1.294 | 0.523 | 0.0004 | yes | +1.00 (large) | best NSGA-II |
| best MOPSO vs default HADE-NS | curtailment above floor (MWh) | 859.01 | 0.00 | 0.0006 | yes | +0.91 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | curtailment above floor (MWh) | 0.00 | 0.00 | 1.0000 | no | +0.00 (negligible) | tie |
| best MOPSO vs default MOPSO | curtailment above floor (MWh) | 859.01 | 859.01 | 1.0000 | no | +0.00 (negligible) | tie |
| best NSGA-II vs default NSGA-II | curtailment above floor (MWh) | 0.00 | 1117.17 | 0.0002 | yes | -1.00 (large) | best NSGA-II |

## IEEE 30-bus 70% + battery

Default HADE-NS: cost gap 2.41%, HV 0.820, curtailment above floor 0.00 MWh. Default MOEA/D: cost gap 4.37%, HV 0.575.

| Algorithm | Setting | Cost gap | HV | Curtailment above floor (MWh) | Infeasible |
|---|---|---|---|---|---|
| MOPSO | vmax_frac=0.05, mut_rate=0.1 | 4.26% | 0.437 | 61.48 | 0 |
| MOPSO | vmax_frac=0.05, mut_rate=0.3 | 3.43% | 0.655 | 2.83 | 0 |
| MOPSO | vmax_frac=0.1, mut_rate=0.1 | 4.28% | 0.488 | 46.90 | 0 |
| MOPSO | vmax_frac=0.1, mut_rate=0.3 | 3.90% | 0.562 | 20.40 | 0 |
| MOPSO | vmax_frac=0.2, mut_rate=0.1 (default) | 3.28% | 0.641 | 0.00 | 0 |
| MOPSO | vmax_frac=0.2, mut_rate=0.3 | 3.35% | 0.652 | 0.00 | 0 |
| NSGA-II | eta_c=5, eta_m=5, pm=1/D | 3.75% | 0.687 | 0.71 | 0 |
| NSGA-II | eta_c=5, eta_m=5, pm=0.1 | 2.97% | 0.744 | 0.00 | 0 |
| NSGA-II | eta_c=5, eta_m=20, pm=1/D | 6.70% | 0.294 | 90.57 | 0 |
| NSGA-II | eta_c=5, eta_m=20, pm=0.1 | 5.27% | 0.428 | 62.41 | 0 |
| NSGA-II | eta_c=20, eta_m=5, pm=1/D | 4.21% | 0.701 | 1.50 | 0 |
| NSGA-II | eta_c=20, eta_m=5, pm=0.1 | 3.21% | 0.744 | 0.00 | 0 |
| NSGA-II | eta_c=20, eta_m=20, pm=1/D (default) | 10.63% | 0.025 | 210.37 | 0 |
| NSGA-II | eta_c=20, eta_m=20, pm=0.1 | 6.41% | 0.269 | 94.21 | 0 |

Best settings: MOPSO vmax_frac=0.05, mut_rate=0.3; NSGA-II eta_c=20, eta_m=5, pm=0.1.

| Comparison | Metric | Median first | Median second | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|
| best MOPSO vs default HADE-NS | cost gap (%) | 3.43 | 2.41 | 0.0182 | yes | +0.70 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | cost gap (%) | 3.21 | 2.41 | 0.0452 | yes | +0.54 (large) | default HADE-NS |
| best MOPSO vs default MOPSO | cost gap (%) | 3.43 | 3.28 | 0.9698 | no | -0.02 (negligible) | best MOPSO |
| best NSGA-II vs default NSGA-II | cost gap (%) | 3.21 | 10.63 | 0.0004 | yes | -1.00 (large) | best NSGA-II |
| best MOPSO vs default HADE-NS | HV | 0.655 | 0.820 | 0.0004 | yes | -1.00 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | HV | 0.744 | 0.820 | 0.0004 | yes | -1.00 (large) | default HADE-NS |
| best MOPSO vs default MOPSO | HV | 0.655 | 0.641 | 0.5708 | no | +0.16 (small) | best MOPSO |
| best NSGA-II vs default NSGA-II | HV | 0.744 | 0.025 | 0.0004 | yes | +1.00 (large) | best NSGA-II |
| best MOPSO vs default HADE-NS | curtailment above floor (MWh) | 2.83 | 0.00 | 0.0108 | yes | +0.74 (large) | default HADE-NS |
| best NSGA-II vs default HADE-NS | curtailment above floor (MWh) | 0.00 | 0.00 | 0.0194 | yes | +0.62 (large) | default HADE-NS |
| best MOPSO vs default MOPSO | curtailment above floor (MWh) | 2.83 | 0.00 | 0.9093 | no | -0.04 (negligible) | best MOPSO |
| best NSGA-II vs default NSGA-II | curtailment above floor (MWh) | 0.00 | 210.37 | 0.0004 | yes | -1.00 (large) | best NSGA-II |

