# What the price encoding can represent

Upper bounds on the best cost and emission reachable in the 25 price-encoding variables, against the exact optimum. "Construction" sets each hourly price so that the decoded thermal total equals that of the exact optimum. "Search" is a single-objective differential-evolution run of about 0.6 million evaluations in the 25 variables, started from the construction and polished with Nelder-Mead. Both go through the normal decode, repair and evaluate chain; all are feasible.
These are bounds from above: the true best representable value can only be lower. A gap of -0.000% means the point is at the exact optimum within the feasibility tolerance (the search may use up to half of the 0.01 tolerance).

| System | Group | Ramp limits binding at the exact optimum | Cost: construction | Cost: search | Cost: best representable gap | HADE-NS median cost gap (30 seeds) | MOPSO | MOEA/D | NSGA-II | Emission: best representable gap | HADE-NS median emission gap |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IEEE 30-bus | Low (30%)|Deterministic | 0 | -0.000% | -0.000% | -0.000% | 1.70% | 2.39% | 3.01% | 4.95% | 0.104% | 2.51% |
| IEEE 30-bus | High (50%)|Deterministic | 0 | -0.000% | -0.000% | -0.000% | 1.67% | 2.48% | 2.92% | 6.34% | 0.016% | 2.76% |
| IEEE 30-bus | Ultra-High (70%)|Deterministic | 0 | -0.000% | -0.000% | -0.000% | 1.69% | 2.66% | 3.03% | 6.73% | 0.043% | 3.44% |
| IEEE 30-bus | Low (30%)|Robust | 0 | -0.000% | -0.000% | -0.000% | 1.69% | 2.20% | 3.06% | 4.77% | 0.122% | 2.50% |
| IEEE 30-bus | High (50%)|Robust | 0 | -0.000% | -0.000% | -0.000% | 1.63% | 2.36% | 3.03% | 6.19% | 0.020% | 2.76% |
| IEEE 30-bus | Ultra-High (70%)|Robust | 0 | -0.000% | -0.000% | -0.000% | 1.71% | 3.32% | 3.55% | 6.53% | 0.019% | 3.12% |
| NREL-118 | Low (30%)|Deterministic | 6 | 0.145% | 0.034% | 0.034% | 0.28% | 3.89% | 0.43% | 1.49% | 0.003% | 0.20% |
| NREL-118 | High (50%)|Deterministic | 8 | 0.120% | 0.035% | 0.035% | 0.19% | 3.42% | 0.24% | 1.40% | 0.003% | 0.13% |
| NREL-118 | Ultra-High (70%)|Deterministic | 2 | 0.014% | 0.000% | 0.000% | 0.01% | 2.37% | 0.07% | 0.85% | 0.000% | 0.01% |
| NREL-118 | Low (30%)|Robust | 7 | 0.144% | 0.006% | 0.006% | 0.30% | 3.55% | 0.36% | 1.40% | 0.008% | 0.20% |
| NREL-118 | High (50%)|Robust | 8 | 0.136% | 0.003% | 0.003% | 0.20% | 3.87% | 0.27% | 1.60% | 0.004% | 0.14% |
| NREL-118 | Ultra-High (70%)|Robust | 2 | 0.014% | 0.000% | 0.000% | 0.02% | 2.67% | 0.08% | 0.89% | 0.000% | 0.01% |
