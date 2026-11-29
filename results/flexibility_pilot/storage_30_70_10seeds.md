# Storage, 10 seeds: IEEE 30-bus, 70% RE, deterministic, battery 10% of peak / 4 h

Seeds 700 to 9700 (runs 0-9), main-study budget, storage-off code path unchanged.

Exact optimum with storage: cost 9,499.34, emission 2.6792, curtailment floor 0.000. Without storage: cost 9,664.06, emission 2.7013, floor 64.564.

Each gap is measured against the optimum of its own configuration. "HV (own frame)" uses that configuration's exact optimum as ideal point and the worst point of its own 40 runs as nadir, so it ranks algorithms within a configuration only. "HV (common frame)" uses one frame for both configurations and can be compared across them.

## Medians over 10 seeds

| Algorithm | Cost gap, storage | Cost gap, none | Curtailment above floor, storage | none | HV own frame, storage | none | HV common frame, storage | none |
|---|---|---|---|---|---|---|---|---|
| HADE-NS | 10.30% | 7.05% | 56.74 | 15.76 | 0.3767 | 0.5946 | 0.4163 | 0.4012 |
| NSGA-II | 11.18% | 7.85% | 59.79 | 13.53 | 0.3215 | 0.5417 | 0.3593 | 0.3700 |
| MOPSO | 10.73% | 7.69% | 27.70 | 0.68 | 0.5135 | 0.7517 | 0.5626 | 0.4963 |
| MOEA/D | 9.26% | 7.40% | 36.23 | 5.69 | 0.4995 | 0.6633 | 0.5401 | 0.4422 |

## Ranking of the algorithms (best first, by median)

| Metric | With storage | Without storage |
|---|---|---|
| cost gap (%) | MOEA/D > HADE-NS > MOPSO > NSGA-II | HADE-NS > MOEA/D > MOPSO > NSGA-II |
| curtailment above floor (MWh) | MOPSO > MOEA/D > HADE-NS > NSGA-II | MOPSO > MOEA/D > NSGA-II > HADE-NS |
| HV (own frame) | MOPSO > MOEA/D > HADE-NS > NSGA-II | MOPSO > MOEA/D > HADE-NS > NSGA-II |

## Algorithm against algorithm, with storage (two-sided Mann-Whitney U, Holm over the 6 pairs, n = 10 each)

| Metric | Pair | p | p (Holm) | Significant | Cliff's delta | Favours |
|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS vs NSGA-II | 0.0211 | 0.0634 | no | -0.62 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOPSO | 0.0452 | 0.0903 | no | -0.54 (large) | HADE-NS |
| cost gap (%) | HADE-NS vs MOEA/D | 0.0058 | 0.0232 | yes | +0.74 (large) | MOEA/D |
| cost gap (%) | NSGA-II vs MOPSO | 0.3847 | 0.3847 | no | +0.24 (small) | MOPSO |
| cost gap (%) | NSGA-II vs MOEA/D | 0.0003 | 0.0016 | yes | +0.96 (large) | MOEA/D |
| cost gap (%) | MOPSO vs MOEA/D | 0.0002 | 0.0011 | yes | +1.00 (large) | MOEA/D |
| curtailment above floor (MWh) | HADE-NS vs NSGA-II | 0.1405 | 0.2809 | no | -0.40 (medium) | HADE-NS |
| curtailment above floor (MWh) | HADE-NS vs MOPSO | 0.0002 | 0.0012 | yes | +0.98 (large) | MOPSO |
| curtailment above floor (MWh) | HADE-NS vs MOEA/D | 0.0028 | 0.0085 | yes | +0.80 (large) | MOEA/D |
| curtailment above floor (MWh) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | +1.00 (large) | MOPSO |
| curtailment above floor (MWh) | NSGA-II vs MOEA/D | 0.0008 | 0.0031 | yes | +0.90 (large) | MOEA/D |
| curtailment above floor (MWh) | MOPSO vs MOEA/D | 0.2123 | 0.2809 | no | -0.34 (medium) | MOPSO |
| HV (own frame) | HADE-NS vs NSGA-II | 0.0640 | 0.1280 | no | +0.50 (large) | HADE-NS |
| HV (own frame) | HADE-NS vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | MOPSO |
| HV (own frame) | HADE-NS vs MOEA/D | 0.0010 | 0.0030 | yes | -0.88 (large) | MOEA/D |
| HV (own frame) | NSGA-II vs MOPSO | 0.0002 | 0.0011 | yes | -1.00 (large) | MOPSO |
| HV (own frame) | NSGA-II vs MOEA/D | 0.0003 | 0.0013 | yes | -0.96 (large) | MOEA/D |
| HV (own frame) | MOPSO vs MOEA/D | 0.5708 | 0.5708 | no | +0.16 (small) | MOPSO |

## With storage against without, same algorithm and seeds (two-sided Mann-Whitney U, Holm over the 4 algorithms)

| Metric | Algorithm | Median with | Median without | p | p (Holm) | Significant | Cliff's delta | Better |
|---|---|---|---|---|---|---|---|---|
| cost gap (%) | HADE-NS | 10.3025 | 7.0476 | 0.0002 | 0.0007 | yes | +1.00 (large) | without storage |
| cost gap (%) | NSGA-II | 11.1847 | 7.8475 | 0.0002 | 0.0007 | yes | +1.00 (large) | without storage |
| cost gap (%) | MOPSO | 10.7315 | 7.6915 | 0.0002 | 0.0007 | yes | +1.00 (large) | without storage |
| cost gap (%) | MOEA/D | 9.2591 | 7.4029 | 0.0002 | 0.0007 | yes | +0.98 (large) | without storage |
| curtailment above floor (MWh) | HADE-NS | 56.7360 | 15.7586 | 0.0002 | 0.0007 | yes | +1.00 (large) | without storage |
| curtailment above floor (MWh) | NSGA-II | 59.7854 | 13.5278 | 0.0002 | 0.0007 | yes | +1.00 (large) | without storage |
| curtailment above floor (MWh) | MOPSO | 27.7037 | 0.6848 | 0.0002 | 0.0007 | yes | +1.00 (large) | without storage |
| curtailment above floor (MWh) | MOEA/D | 36.2344 | 5.6858 | 0.0002 | 0.0007 | yes | +1.00 (large) | without storage |
| HV (common frame) | HADE-NS | 0.4163 | 0.4012 | 0.1212 | 0.2424 | no | +0.42 (medium) | with storage |
| HV (common frame) | NSGA-II | 0.3593 | 0.3700 | 1.0000 | 1.0000 | no | +0.00 (negligible) | tie |
| HV (common frame) | MOPSO | 0.5626 | 0.4963 | 0.0002 | 0.0007 | yes | +1.00 (large) | with storage |
| HV (common frame) | MOEA/D | 0.5401 | 0.4422 | 0.0022 | 0.0066 | yes | +0.82 (large) | with storage |

## Run facts

| Algorithm | Feasible runs | Median archive size | Evaluations | Median time (s) |
|---|---|---|---|---|
| HADE-NS | 10/10 | 34 | 16132 | 21.3 |
| NSGA-II | 10/10 | 70 | 16080 | 18.9 |
| MOPSO | 10/10 | 48 | 16080 | 15.5 |
| MOEA/D | 10/10 | 109 | 16068 | 224.0 |
