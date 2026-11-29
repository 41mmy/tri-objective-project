# Metaheuristic check with storage: IEEE 30-bus, 70% RE, storage 10% of peak / 4 h

Exact optimum with storage: cost 9,499.34, emission 2.6792, curtailment floor 0.000. Without storage: cost 9,664.06, floor 64.564.

| algorithm | seed | feasible | archive size | lowest cost ($) | cost gap to new optimum (%) | curtailment above new floor (MWh) | runtime (s) | evaluations | no storage: archive size | no storage: lowest cost ($) | no storage: cost gap (%) | no storage: curtailment above floor (MWh) | no storage: runtime (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HADE-NS | 700 | True | 46 | 10,407.39 | 9.56 | 56.47 | 18.00 | 16132 | 48 | 10,353.73 | 7.14 | 22.79 | 20.35 |
| HADE-NS | 1700 | True | 34 | 10,537.95 | 10.93 | 57.99 | 17.75 | 16132 | 52 | 10,334.76 | 6.94 | 15.26 | 17.34 |
| HADE-NS | 2700 | True | 20 | 10,394.09 | 9.42 | 40.55 | 17.84 | 16132 | 51 | 10,350.09 | 7.10 | 15.73 | 18.54 |
| MOPSO | 700 | True | 57 | 10,451.37 | 10.02 | 33.52 | 17.76 | 16080 | 62 | 10,507.07 | 8.72 | 0.46 | 10.83 |
| MOPSO | 1700 | True | 41 | 10,570.14 | 11.27 | 36.27 | 17.03 | 16080 | 65 | 10,316.59 | 6.75 | 1.07 | 13.62 |
| MOPSO | 2700 | True | 42 | 10,506.35 | 10.60 | 27.23 | 17.50 | 16080 | 68 | 10,418.73 | 7.81 | 1.06 | 10.66 |
