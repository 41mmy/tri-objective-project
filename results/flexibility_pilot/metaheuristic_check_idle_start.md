# Metaheuristic check with storage: IEEE 30-bus, 70% RE, storage 10% of peak / 4 h

Exact optimum with storage: cost 9,499.34, emission 2.6792, curtailment floor 0.000. Without storage: cost 9,664.06, floor 64.564.

| algorithm | seed | feasible | archive size | lowest cost ($) | cost gap to new optimum (%) | curtailment above new floor (MWh) | runtime (s) | evaluations | no storage: archive size | no storage: lowest cost ($) | no storage: cost gap (%) | no storage: curtailment above floor (MWh) | no storage: runtime (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | 700 | True | 35 | 10,407.76 | 9.56 | 54.67 | 11.55 | 16132 | 48 | 10,353.73 | 7.14 | 22.79 | 20.35 |
| HADE-NS | 1700 | True | 31 | 10,317.68 | 8.61 | 51.68 | 11.36 | 16132 | 52 | 10,334.76 | 6.94 | 15.26 | 17.34 |
| HADE-NS | 2700 | True | 44 | 10,439.63 | 9.90 | 40.32 | 11.02 | 16132 | 51 | 10,350.09 | 7.10 | 15.73 | 18.54 |
| MOPSO | 700 | True | 47 | 10,495.48 | 10.49 | 32.80 | 11.06 | 16080 | 62 | 10,507.07 | 8.72 | 0.46 | 10.83 |
| MOPSO | 1700 | True | 37 | 10,530.40 | 10.85 | 31.62 | 11.40 | 16080 | 65 | 10,316.59 | 6.75 | 1.07 | 13.62 |
| MOPSO | 2700 | True | 52 | 10,473.96 | 10.26 | 24.79 | 10.54 | 16080 | 68 | 10,418.73 | 7.81 | 1.06 | 10.66 |
