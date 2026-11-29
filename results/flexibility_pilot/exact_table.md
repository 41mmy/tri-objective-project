# Exact model with storage and must-run sensitivity (pilot)

Assumptions (none of these are measured data):

- Battery round-trip efficiency 90% (charge and discharge efficiency 0.9487 each).
- Battery power P_s = 5%, 10%, 20% of peak demand; energy E_max = P_s x 2 h or 4 h. Sizes are assumed, not taken from a real project.
- State of charge starts at 50% of E_max and must end at or above it.
- Spinning reserve is provided by thermal units only (conservative: the battery adds no reserve).
- Deterministic mode only. Storage has no cost, emission or degradation term.
- "Pmin x k" scales every unit's minimum output by k, without storage; ramp limits are unchanged.
- A curtailment value is reported only from a solution with no simultaneous charge and discharge (max below 1e-3 MW).
  Method per solve: plain = no fix needed; penalty = 1e-6 x throughput added to the objective; least throughput = second solve that keeps the objective value and minimises throughput;
  net sign (cost and emission only) = each hour allowed only the direction of its net storage power, accepted when the result stays within 1e-6 of the plain solve, which is a lower bound;
  binary = charge/discharge flag from a mixed-integer solve (HiGHS; for the least-cost schedule the hourly thermal output is fixed at the least-cost dispatch), then a convex re-solve with the flag fixed.

| system | RE% | case | P_s (MW) | E_max (MWh) | floor (MWh/day) | floor reduction (MWh) | floor reduction (%) | least-cost ($) | cost saving ($) | cost saving (%) | curtailment of least-cost schedule (MWh) | min emission (t) | simultaneous c/d max (MW) | method (floor/cost/emission/least-cost curt.) | eq. 9 floor (MWh) | cost above relaxed bound (relative) | max violation | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IEEE 30-bus | 30 | no storage | 0.00 | 0.00 | -1.0e-08 | 0.00 | - | 12,241.42 | 0.00 | 0.00 | 4.7e-07 | 2.92 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 5.5e-10 | optimal |
| IEEE 30-bus | 30 | storage 5% / 2 h | 14.17 | 28.34 | -7.3e-09 | -3.0e-09 | - | 12,236.27 | 5.16 | 0.04 | 1.6e-07 | 2.92 | 1.6e-04 | penalty/plain/plain/plain | - | 0.00 | 3.1e-10 | optimal |
| IEEE 30-bus | 30 | storage 5% / 4 h | 14.17 | 56.68 | -1.4e-08 | 3.8e-09 | - | 12,232.48 | 8.94 | 0.07 | 9.2e-09 | 2.91 | 2.7e-04 | penalty/plain/plain/plain | - | 0.00 | 5.9e-10 | optimal |
| IEEE 30-bus | 30 | storage 10% / 2 h | 28.34 | 56.68 | 9.3e-07 | -9.4e-07 | - | 12,232.48 | 8.94 | 0.07 | 1.6e-07 | 2.91 | 5.2e-07 | least throughput/plain/plain/plain | - | 0.00 | 5.1e-13 | optimal |
| IEEE 30-bus | 30 | storage 10% / 4 h | 28.34 | 113.36 | 9.4e-07 | -9.5e-07 | - | 12,226.53 | 14.89 | 0.12 | 5.6e-09 | 2.91 | 3.6e-07 | least throughput/plain/plain/plain | - | 0.00 | 5.4e-13 | optimal |
| IEEE 30-bus | 30 | storage 20% / 2 h | 56.68 | 113.36 | 9.4e-07 | -9.5e-07 | - | 12,226.53 | 14.89 | 0.12 | 3.9e-08 | 2.91 | 3.2e-07 | least throughput/plain/plain/plain | - | 0.00 | 6.3e-13 | optimal |
| IEEE 30-bus | 30 | storage 20% / 4 h | 56.68 | 226.72 | 9.5e-07 | -9.6e-07 | - | 12,219.85 | 21.57 | 0.18 | 3.9e-08 | 2.89 | 1.4e-07 | least throughput/plain/plain/plain | - | 0.00 | 2.4e-12 | optimal |
| IEEE 30-bus | 30 | Pmin x 0.75 | 0.00 | 0.00 | -1.7e-08 | 6.2e-09 | - | 12,136.38 | 105.04 | 0.86 | 2.4e-07 | 2.82 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 1.0e-09 | optimal |
| IEEE 30-bus | 30 | Pmin x 0.5 | 0.00 | 0.00 | -1.5e-08 | 4.5e-09 | - | 12,063.81 | 177.61 | 1.45 | 1.5e-09 | 2.76 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 9.2e-10 | optimal,optimal_inaccurate |
| IEEE 30-bus | 50 | no storage | 0.00 | 0.00 | 5.29 | 0.00 | 0.00 | 10,858.91 | 0.00 | 0.00 | 5.29 | 2.80 | 0.00 | plain/plain/plain/plain | 5.29 | 0.00 | 7.6e-10 | optimal |
| IEEE 30-bus | 50 | storage 5% / 2 h | 14.17 | 28.34 | 8.9e-07 | 5.29 | 100.00 | 10,841.34 | 17.57 | 0.16 | 3.3e-08 | 2.79 | 7.0e-07 | least throughput/plain/plain/plain | - | 0.00 | 4.8e-11 | optimal |
| IEEE 30-bus | 50 | storage 5% / 4 h | 14.17 | 56.68 | 9.3e-07 | 5.29 | 100.00 | 10,837.41 | 21.50 | 0.20 | 4.8e-09 | 2.79 | 7.0e-08 | least throughput/plain/plain/plain | - | 0.00 | 2.8e-13 | optimal |
| IEEE 30-bus | 50 | storage 10% / 2 h | 28.34 | 56.68 | 9.6e-07 | 5.29 | 100.00 | 10,837.41 | 21.50 | 0.20 | 4.6e-08 | 2.79 | 4.1e-07 | least throughput/plain/plain/plain | - | 0.00 | 5.1e-13 | optimal |
| IEEE 30-bus | 50 | storage 10% / 4 h | 28.34 | 113.36 | 9.8e-07 | 5.29 | 100.00 | 10,831.33 | 27.58 | 0.25 | 9.9e-09 | 2.78 | 2.1e-07 | least throughput/plain/plain/plain | - | 0.00 | 7.4e-13 | optimal |
| IEEE 30-bus | 50 | storage 20% / 2 h | 56.68 | 113.36 | 9.8e-07 | 5.29 | 100.00 | 10,831.33 | 27.58 | 0.25 | 2.5e-08 | 2.78 | 6.5e-07 | least throughput/plain/plain/plain | - | 0.00 | 1.0e-11 | optimal |
| IEEE 30-bus | 50 | storage 20% / 4 h | 56.68 | 226.72 | 9.9e-07 | 5.29 | 100.00 | 10,825.21 | 33.70 | 0.31 | 3.3e-09 | 2.77 | 1.3e-07 | least throughput/plain/plain/plain | - | 0.00 | 4.3e-13 | optimal |
| IEEE 30-bus | 50 | Pmin x 0.75 | 0.00 | 0.00 | -4.4e-08 | 5.29 | 100.00 | 10,715.92 | 142.99 | 1.32 | 4.8e-08 | 2.67 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 2.2e-09 | optimal |
| IEEE 30-bus | 50 | Pmin x 0.5 | 0.00 | 0.00 | -5.0e-08 | 5.29 | 100.00 | 10,620.38 | 238.53 | 2.20 | 4.9e-08 | 2.58 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 2.6e-09 | optimal |
| IEEE 30-bus | 70 | no storage | 0.00 | 0.00 | 64.56 | 0.00 | 0.00 | 9,664.06 | 0.00 | 0.00 | 64.56 | 2.70 | 0.00 | plain/plain/plain/plain | 64.56 | 0.00 | 2.6e-08 | optimal |
| IEEE 30-bus | 70 | storage 5% / 2 h | 14.17 | 28.34 | 34.28 | 30.28 | 46.91 | 9,592.13 | 71.93 | 0.74 | 34.28 | 2.69 | 2.3e-06 | binary/least throughput/penalty/binary | - | 5.1e-07 | 3.7e-09 | optimal,optimal_inaccurate |
| IEEE 30-bus | 70 | storage 5% / 4 h | 14.17 | 56.68 | 16.41 | 48.15 | 74.58 | 9,546.22 | 117.84 | 1.22 | 16.41 | 2.69 | 5.9e-07 | least throughput/plain/plain/plain | - | 0.00 | 3.3e-09 | optimal |
| IEEE 30-bus | 70 | storage 10% / 2 h | 28.34 | 56.68 | 4.82 | 59.75 | 92.54 | 9,521.14 | 142.92 | 1.48 | 4.82 | 2.68 | 1.3e-07 | binary/least throughput/penalty/binary | - | 9.9e-07 | 1.1e-09 | optimal,optimal_inaccurate |
| IEEE 30-bus | 70 | storage 10% / 4 h | 28.34 | 113.36 | 1.0e-06 | 64.56 | 100.00 | 9,499.34 | 164.72 | 1.70 | -9.3e-08 | 2.68 | 7.5e-07 | least throughput/plain/plain/plain | - | 0.00 | 4.7e-09 | optimal |
| IEEE 30-bus | 70 | storage 20% / 2 h | 56.68 | 113.36 | 8.6e-07 | 64.56 | 100.00 | 9,499.34 | 164.72 | 1.70 | -2.1e-08 | 2.68 | 2.2e-07 | least throughput/plain/plain/plain | - | 0.00 | 1.2e-09 | optimal |
| IEEE 30-bus | 70 | storage 20% / 4 h | 56.68 | 226.72 | 9.8e-07 | 64.56 | 100.00 | 9,492.53 | 171.53 | 1.77 | -2.5e-07 | 2.67 | 1.5e-06 | least throughput/plain/plain/plain | - | 0.00 | 1.2e-08 | optimal |
| IEEE 30-bus | 70 | Pmin x 0.75 | 0.00 | 0.00 | -3.7e-07 | 64.56 | 100.00 | 9,356.39 | 307.67 | 3.18 | 8.9e-09 | 2.55 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 1.9e-08 | optimal |
| IEEE 30-bus | 70 | Pmin x 0.5 | 0.00 | 0.00 | -1.2e-07 | 64.56 | 100.00 | 9,237.82 | 426.24 | 4.41 | 5.4e-08 | 2.44 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 7.0e-09 | optimal |
| NREL-118 | 30 | no storage | 0.00 | 0.00 | 749.69 | 0.00 | 0.00 | 10,144,132.48 | 0.00 | 0.00 | 750.10 | 91,941.31 | 0.00 | plain/plain/plain/plain | 749.69 | 0.00 | 9.5e-09 | optimal,optimal_inaccurate |
| NREL-118 | 30 | storage 5% / 2 h | 640.61 | 1,281.21 | -6.4e-07 | 749.69 | 100.00 | 10,117,006.03 | 27,126.45 | 0.27 | 0.01 | 91,681.97 | 1.8e-06 | binary/plain/plain/binary | - | 0.00 | 1.7e-07 | optimal,optimal_inaccurate |
| NREL-118 | 30 | storage 5% / 4 h | 640.61 | 2,562.42 | 4.4e-07 | 749.69 | 100.00 | 10,112,678.41 | 31,454.07 | 0.31 | 0.01 | 91,638.64 | 3.6e-06 | least throughput/plain/plain/binary | - | 0.00 | 4.0e-08 | optimal,optimal_inaccurate |
| NREL-118 | 30 | storage 10% / 2 h | 1,281.21 | 2,562.42 | 8.3e-07 | 749.69 | 100.00 | 10,112,594.97 | 31,537.51 | 0.31 | 0.00 | 91,637.76 | 1.5e-07 | least throughput/plain/plain/binary | - | 0.00 | 1.8e-08 | optimal,optimal_inaccurate |
| NREL-118 | 30 | storage 10% / 4 h | 1,281.21 | 5,124.84 | 8.0e-07 | 749.69 | 100.00 | 10,107,298.94 | 36,833.54 | 0.36 | 0.01 | 91,582.98 | 1.5e-06 | least throughput/plain/plain/binary | - | 0.00 | 8.7e-09 | optimal,optimal_inaccurate |
| NREL-118 | 30 | storage 20% / 2 h | 2,562.42 | 5,124.84 | -3.1e-06 | 749.69 | 100.00 | 10,107,298.94 | 36,833.54 | 0.36 | 0.01 | 91,582.98 | 1.6e-06 | least throughput/plain/plain/binary | - | 0.00 | 1.3e-07 | optimal,optimal_inaccurate |
| NREL-118 | 30 | storage 20% / 4 h | 2,562.42 | 10,249.68 | -2.5e-06 | 749.69 | 100.00 | 10,101,696.98 | 42,435.50 | 0.42 | 7.3e-05 | 91,525.93 | 8.5e-05 | least throughput/plain/plain/plain | - | 0.00 | 1.0e-07 | optimal,optimal_inaccurate |
| NREL-118 | 30 | Pmin x 0.75 | 0.00 | 0.00 | -6.6e-06 | 749.69 | 100.00 | 9,951,662.73 | 192,469.75 | 1.90 | 0.03 | 90,909.11 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 2.8e-07 | optimal,optimal_inaccurate |
| NREL-118 | 30 | Pmin x 0.5 | 0.00 | 0.00 | -6.4e-06 | 749.69 | 100.00 | 9,795,292.51 | 348,839.97 | 3.44 | 0.12 | 90,199.43 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 2.7e-07 | optimal,optimal_inaccurate |
| NREL-118 | 50 | no storage | 0.00 | 0.00 | 4,067.69 | 0.00 | 0.00 | 9,507,397.89 | 0.00 | 0.00 | 4,067.75 | 85,865.50 | 0.00 | plain/plain/plain/plain | 4,067.69 | 0.00 | 1.2e-07 | optimal,optimal_inaccurate |
| NREL-118 | 50 | storage 5% / 2 h | 640.61 | 1,281.21 | 3,081.00 | 986.69 | 24.26 | 9,479,952.48 | 27,445.41 | 0.29 | 3,081.36 | 85,603.18 | 2.0e-06 | binary/net sign/net sign/binary | - | 4.2e-10 | 2.4e-06 | optimal,optimal_inaccurate |
| NREL-118 | 50 | storage 5% / 4 h | 640.61 | 2,562.42 | 2,423.26 | 1,644.43 | 40.43 | 9,458,320.69 | 49,077.21 | 0.52 | 2,423.50 | 85,396.94 | 8.4e-07 | binary/net sign/net sign/binary | - | 6.9e-10 | 1.5e-06 | optimal,optimal_inaccurate |
| NREL-118 | 50 | storage 10% / 2 h | 1,281.21 | 2,562.42 | 2,386.69 | 1,681.01 | 41.33 | 9,458,172.51 | 49,225.39 | 0.52 | 2,386.80 | 85,395.55 | 4.8e-07 | binary/net sign/net sign/binary | - | -6.7e-10 | 6.4e-07 | optimal,optimal_inaccurate |
| NREL-118 | 50 | storage 10% / 4 h | 1,281.21 | 5,124.84 | 1,057.27 | 3,010.42 | 74.01 | 9,415,725.10 | 91,672.79 | 0.96 | 1,057.58 | 84,989.59 | 1.1e-06 | binary/net sign/net sign/binary | - | -6.6e-10 | 1.8e-06 | optimal,optimal_inaccurate |
| NREL-118 | 50 | storage 20% / 2 h | 2,562.42 | 5,124.84 | 1,057.27 | 3,010.42 | 74.01 | 9,415,725.10 | 91,672.79 | 0.96 | 1,057.71 | 84,989.59 | 2.6e-06 | binary/net sign/net sign/binary | - | 2.5e-11 | 3.7e-06 | optimal,optimal_inaccurate |
| NREL-118 | 50 | storage 20% / 4 h | 2,562.42 | 10,249.68 | 5.5e-07 | 4,067.69 | 100.00 | 9,372,186.89 | 135,211.01 | 1.42 | 0.01 | 84,568.10 | 2.6e-07 | least throughput/plain/plain/binary | - | 0.00 | 6.8e-07 | optimal,optimal_inaccurate |
| NREL-118 | 50 | Pmin x 0.75 | 0.00 | 0.00 | -1.6e-05 | 4,067.69 | 100.00 | 9,206,822.34 | 300,575.56 | 3.16 | 9.7e-04 | 83,805.39 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 6.6e-07 | optimal |
| NREL-118 | 50 | Pmin x 0.5 | 0.00 | 0.00 | -1.1e-05 | 4,067.69 | 100.00 | 9,033,966.73 | 473,431.16 | 4.98 | 0.00 | 82,933.48 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 4.5e-07 | optimal,optimal_inaccurate |
| NREL-118 | 70 | no storage | 0.00 | 0.00 | 9,587.90 | 0.00 | 0.00 | 8,969,488.75 | 0.00 | 0.00 | 9,588.83 | 80,736.90 | 0.00 | plain/plain/plain/plain | 9,587.90 | 0.00 | 5.8e-07 | optimal,optimal_inaccurate |
| NREL-118 | 70 | storage 5% / 2 h | 640.61 | 1,281.21 | 8,401.51 | 1,186.39 | 12.37 | 8,938,385.78 | 31,102.98 | 0.35 | 8,401.68 | 80,438.27 | 1.3e-05 | binary/net sign/net sign/binary | - | -9.9e-13 | 1.3e-06 | optimal,optimal_inaccurate |
| NREL-118 | 70 | storage 5% / 4 h | 640.61 | 2,562.42 | 7,776.74 | 1,811.16 | 18.89 | 8,918,009.44 | 51,479.31 | 0.57 | 7,778.16 | 80,242.13 | 1.6e-05 | binary/net sign/net sign/binary | - | -6.5e-10 | 1.4e-05 | optimal,optimal_inaccurate |
| NREL-118 | 70 | storage 10% / 2 h | 1,281.21 | 2,562.42 | 7,638.53 | 1,949.36 | 20.33 | 8,917,787.96 | 51,700.80 | 0.58 | 7,644.94 | 80,239.67 | 9.7e-06 | binary/net sign/net sign/binary | - | 3.1e-12 | 5.4e-06 | optimal,optimal_inaccurate |
| NREL-118 | 70 | storage 10% / 4 h | 1,281.21 | 5,124.84 | 6,305.03 | 3,282.87 | 34.24 | 8,878,295.98 | 91,192.77 | 1.02 | 6,305.38 | 79,862.69 | 3.2e-05 | binary/net sign/net sign/binary | - | -9.9e-11 | 2.8e-06 | optimal,optimal_inaccurate |
| NREL-118 | 70 | storage 20% / 2 h | 2,562.42 | 5,124.84 | 6,217.80 | 3,370.10 | 35.15 | 8,878,295.98 | 91,192.77 | 1.02 | 6,218.01 | 79,862.69 | 2.1e-05 | binary/net sign/net sign/binary | - | 1.3e-10 | 1.9e-06 | optimal,optimal_inaccurate |
| NREL-118 | 70 | storage 20% / 4 h | 2,562.42 | 10,249.68 | 3,605.04 | 5,982.86 | 62.40 | 8,800,315.01 | 169,173.74 | 1.89 | 3,605.56 | 79,119.55 | 5.7e-05 | binary/net sign/net sign/binary | - | 6.9e-11 | 5.1e-06 | optimal,optimal_inaccurate |
| NREL-118 | 70 | Pmin x 0.75 | 0.00 | 0.00 | 867.67 | 8,720.23 | 90.95 | 8,529,482.54 | 440,006.21 | 4.91 | 867.69 | 77,353.38 | 0.00 | plain/plain/plain/plain | 867.67 | 0.00 | 9.1e-09 | optimal,optimal_inaccurate |
| NREL-118 | 70 | Pmin x 0.5 | 0.00 | 0.00 | -1.3e-05 | 9,587.90 | 100.00 | 8,311,471.86 | 658,016.89 | 7.34 | 7.2e-04 | 76,046.51 | 0.00 | plain/plain/plain/plain | 0.00 | 0.00 | 5.4e-07 | optimal |
