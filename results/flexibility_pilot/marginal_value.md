# Marginal value of storage energy (per day, exact model)

| system | RE% | duration (h) | step | added E_max (MWh) | curtailment avoided per MWh of storage (step) | $ saved per MWh of storage (step) | curtailment avoided per MWh of storage (average) | $ saved per MWh of storage (average) |
|---|---|---|---|---|---|---|---|---|
| IEEE 30-bus | 30 | 2 | no storage -> storage 5% / 2 h | 28.34 | -1.1e-10 | 0.18 | -1.1e-10 | 0.18 |
| IEEE 30-bus | 30 | 2 | storage 5% / 2 h -> storage 10% / 2 h | 28.34 | -3.3e-08 | 0.13 | -1.7e-08 | 0.16 |
| IEEE 30-bus | 30 | 2 | storage 10% / 2 h -> storage 20% / 2 h | 56.68 | -7.7e-11 | 0.10 | -8.4e-09 | 0.13 |
| IEEE 30-bus | 30 | 4 | no storage -> storage 5% / 4 h | 56.68 | 6.7e-11 | 0.16 | 6.7e-11 | 0.16 |
| IEEE 30-bus | 30 | 4 | storage 5% / 4 h -> storage 10% / 4 h | 56.68 | -1.7e-08 | 0.10 | -8.3e-09 | 0.13 |
| IEEE 30-bus | 30 | 4 | storage 10% / 4 h -> storage 20% / 4 h | 113.36 | -1.0e-10 | 0.06 | -4.2e-09 | 0.10 |
| IEEE 30-bus | 50 | 2 | no storage -> storage 5% / 2 h | 28.34 | 0.19 | 0.62 | 0.19 | 0.62 |
| IEEE 30-bus | 50 | 2 | storage 5% / 2 h -> storage 10% / 2 h | 28.34 | -2.8e-09 | 0.14 | 0.09 | 0.38 |
| IEEE 30-bus | 50 | 2 | storage 10% / 2 h -> storage 20% / 2 h | 56.68 | -3.5e-10 | 0.11 | 0.05 | 0.24 |
| IEEE 30-bus | 50 | 4 | no storage -> storage 5% / 4 h | 56.68 | 0.09 | 0.38 | 0.09 | 0.38 |
| IEEE 30-bus | 50 | 4 | storage 5% / 4 h -> storage 10% / 4 h | 56.68 | -7.6e-10 | 0.11 | 0.05 | 0.24 |
| IEEE 30-bus | 50 | 4 | storage 10% / 4 h -> storage 20% / 4 h | 113.36 | -1.1e-10 | 0.05 | 0.02 | 0.15 |
| IEEE 30-bus | 70 | 2 | no storage -> storage 5% / 2 h | 28.34 | 1.07 | 2.54 | 1.07 | 2.54 |
| IEEE 30-bus | 70 | 2 | storage 5% / 2 h -> storage 10% / 2 h | 28.34 | 1.04 | 2.51 | 1.05 | 2.52 |
| IEEE 30-bus | 70 | 2 | storage 10% / 2 h -> storage 20% / 2 h | 56.68 | 0.09 | 0.38 | 0.57 | 1.45 |
| IEEE 30-bus | 70 | 4 | no storage -> storage 5% / 4 h | 56.68 | 0.85 | 2.08 | 0.85 | 2.08 |
| IEEE 30-bus | 70 | 4 | storage 5% / 4 h -> storage 10% / 4 h | 56.68 | 0.29 | 0.83 | 0.57 | 1.45 |
| IEEE 30-bus | 70 | 4 | storage 10% / 4 h -> storage 20% / 4 h | 113.36 | 1.5e-10 | 0.06 | 0.28 | 0.76 |
| NREL-118 | 30 | 2 | no storage -> storage 5% / 2 h | 1,281.21 | 0.59 | 21.17 | 0.59 | 21.17 |
| NREL-118 | 30 | 2 | storage 5% / 2 h -> storage 10% / 2 h | 1,281.21 | -1.1e-09 | 3.44 | 0.29 | 12.31 |
| NREL-118 | 30 | 2 | storage 10% / 2 h -> storage 20% / 2 h | 2,562.42 | 1.5e-09 | 2.07 | 0.15 | 7.19 |
| NREL-118 | 30 | 4 | no storage -> storage 5% / 4 h | 2,562.42 | 0.29 | 12.28 | 0.29 | 12.28 |
| NREL-118 | 30 | 4 | storage 5% / 4 h -> storage 10% / 4 h | 2,562.42 | -1.4e-10 | 2.10 | 0.15 | 7.19 |
| NREL-118 | 30 | 4 | storage 10% / 4 h -> storage 20% / 4 h | 5,124.84 | 6.4e-10 | 1.09 | 0.07 | 4.14 |
| NREL-118 | 50 | 2 | no storage -> storage 5% / 2 h | 1,281.21 | 0.77 | 21.42 | 0.77 | 21.42 |
| NREL-118 | 50 | 2 | storage 5% / 2 h -> storage 10% / 2 h | 1,281.21 | 0.54 | 17.00 | 0.66 | 19.21 |
| NREL-118 | 50 | 2 | storage 10% / 2 h -> storage 20% / 2 h | 2,562.42 | 0.52 | 16.57 | 0.59 | 17.89 |
| NREL-118 | 50 | 4 | no storage -> storage 5% / 4 h | 2,562.42 | 0.64 | 19.15 | 0.64 | 19.15 |
| NREL-118 | 50 | 4 | storage 5% / 4 h -> storage 10% / 4 h | 2,562.42 | 0.53 | 16.62 | 0.59 | 17.89 |
| NREL-118 | 50 | 4 | storage 10% / 4 h -> storage 20% / 4 h | 5,124.84 | 0.21 | 8.50 | 0.40 | 13.19 |
| NREL-118 | 70 | 2 | no storage -> storage 5% / 2 h | 1,281.21 | 0.93 | 24.28 | 0.93 | 24.28 |
| NREL-118 | 70 | 2 | storage 5% / 2 h -> storage 10% / 2 h | 1,281.21 | 0.60 | 16.08 | 0.76 | 20.18 |
| NREL-118 | 70 | 2 | storage 10% / 2 h -> storage 20% / 2 h | 2,562.42 | 0.55 | 15.41 | 0.66 | 17.79 |
| NREL-118 | 70 | 4 | no storage -> storage 5% / 4 h | 2,562.42 | 0.71 | 20.09 | 0.71 | 20.09 |
| NREL-118 | 70 | 4 | storage 5% / 4 h -> storage 10% / 4 h | 2,562.42 | 0.57 | 15.50 | 0.64 | 17.79 |
| NREL-118 | 70 | 4 | storage 10% / 4 h -> storage 20% / 4 h | 5,124.84 | 0.53 | 15.22 | 0.58 | 16.51 |
