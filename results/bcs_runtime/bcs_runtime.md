# Best-compromise solutions and run times

Best compromise (BCS) of each run: the archive point with the largest normalised sum of linear fuzzy memberships. Medians over 30 seeds. "BCS cost above front" (IEEE 30-bus only) compares the BCS cost with the exact front's least cost at the same or lower emission; NREL-118 has no front (essentially one point), so its BCS is compared with the exact minimum cost.

## IEEE 30-bus

| Mode | RE | Algorithm | Encoding | BCS cost ($/day) | BCS emission (t/day) | BCS curtailment (MWh) | BCS cost above front / optimum |
|---|---|---|---|---|---|---|---|
| Deterministic | Low (30%) | HADE-NS | original | 13,705.6 | 3.2394 | 15.10 | 2.38% |
| Deterministic | Low (30%) | HADE-NS | price | 13,494.6 | 3.2399 | 0.00 | 0.85% |
| Deterministic | Low (30%) | NSGA-II | original | 13,689.0 | 3.2536 | 6.56 | 2.50% |
| Deterministic | Low (30%) | NSGA-II | price | 13,583.8 | 3.3089 | 57.68 | 2.42% |
| Deterministic | Low (30%) | MOPSO | original | 14,028.9 | 3.1370 | 3.46 | 2.29% |
| Deterministic | Low (30%) | MOPSO | price | 13,488.0 | 3.2596 | 0.00 | 1.02% |
| Deterministic | Low (30%) | MOEA/D | original | 13,704.9 | 3.2007 | 5.22 | 1.61% |
| Deterministic | Low (30%) | MOEA/D | price | 13,440.6 | 3.2533 | 0.00 | 0.54% |
| Deterministic | High (50%) | HADE-NS | original | 12,099.7 | 3.0332 | 23.11 | 2.40% |
| Deterministic | High (50%) | HADE-NS | price | 11,917.7 | 3.0219 | 5.29 | 0.78% |
| Deterministic | High (50%) | NSGA-II | original | 12,001.8 | 3.0587 | 16.59 | 2.41% |
| Deterministic | High (50%) | NSGA-II | price | 12,008.5 | 3.1117 | 91.06 | 3.73% |
| Deterministic | High (50%) | MOPSO | original | 12,276.0 | 2.9606 | 8.07 | 2.17% |
| Deterministic | High (50%) | MOPSO | price | 11,837.6 | 3.0794 | 5.29 | 1.08% |
| Deterministic | High (50%) | MOEA/D | original | 12,082.6 | 3.0026 | 12.68 | 1.72% |
| Deterministic | High (50%) | MOEA/D | price | 11,676.3 | 3.1076 | 5.29 | 0.39% |
| Deterministic | Ultra-High (70%) | HADE-NS | original | 10,548.4 | 2.8865 | 83.10 | 2.23% |
| Deterministic | Ultra-High (70%) | HADE-NS | price | 10,429.3 | 2.8681 | 64.56 | 0.63% |
| Deterministic | Ultra-High (70%) | NSGA-II | original | 10,485.1 | 2.9108 | 77.09 | 2.35% |
| Deterministic | Ultra-High (70%) | NSGA-II | price | 10,712.1 | 2.9696 | 193.53 | 5.72% |
| Deterministic | Ultra-High (70%) | MOPSO | original | 10,722.9 | 2.8248 | 66.92 | 2.15% |
| Deterministic | Ultra-High (70%) | MOPSO | price | 10,411.2 | 2.9250 | 66.95 | 1.38% |
| Deterministic | Ultra-High (70%) | MOEA/D | original | 10,574.5 | 2.8590 | 71.23 | 1.62% |
| Deterministic | Ultra-High (70%) | MOEA/D | price | 10,264.1 | 2.9440 | 64.56 | 0.39% |
| Robust | Low (30%) | HADE-NS | original | 13,840.6 | 3.2485 | 12.57 | 2.29% |
| Robust | Low (30%) | HADE-NS | price | 13,608.5 | 3.2596 | 0.00 | 0.87% |
| Robust | Low (30%) | NSGA-II | original | 13,758.3 | 3.2784 | 5.64 | 2.33% |
| Robust | Low (30%) | NSGA-II | price | 13,692.1 | 3.3207 | 61.44 | 2.84% |
| Robust | Low (30%) | MOPSO | original | 14,032.1 | 3.1769 | 2.76 | 2.23% |
| Robust | Low (30%) | MOPSO | price | 13,573.2 | 3.2795 | 0.00 | 0.97% |
| Robust | Low (30%) | MOEA/D | original | 13,843.7 | 3.2107 | 5.43 | 1.67% |
| Robust | Low (30%) | MOEA/D | price | 13,488.6 | 3.3011 | 0.00 | 0.54% |
| Robust | High (50%) | HADE-NS | original | 12,259.7 | 3.0553 | 21.19 | 2.23% |
| Robust | High (50%) | HADE-NS | price | 12,105.2 | 3.0447 | 5.29 | 0.72% |
| Robust | High (50%) | NSGA-II | original | 12,182.6 | 3.0950 | 15.35 | 2.30% |
| Robust | High (50%) | NSGA-II | price | 12,207.1 | 3.1289 | 93.02 | 3.86% |
| Robust | High (50%) | MOPSO | original | 12,435.5 | 2.9989 | 7.95 | 2.19% |
| Robust | High (50%) | MOPSO | price | 12,008.9 | 3.0938 | 5.29 | 1.00% |
| Robust | High (50%) | MOEA/D | original | 12,266.7 | 3.0304 | 11.66 | 1.65% |
| Robust | High (50%) | MOEA/D | price | 11,823.7 | 3.1416 | 5.29 | 0.36% |
| Robust | Ultra-High (70%) | HADE-NS | original | 10,828.9 | 2.9144 | 82.26 | 2.15% |
| Robust | Ultra-High (70%) | HADE-NS | price | 10,699.7 | 2.8999 | 64.56 | 0.61% |
| Robust | Ultra-High (70%) | NSGA-II | original | 10,787.9 | 2.9271 | 78.23 | 2.28% |
| Robust | Ultra-High (70%) | NSGA-II | price | 10,847.7 | 2.9809 | 174.88 | 4.92% |
| Robust | Ultra-High (70%) | MOPSO | original | 10,981.0 | 2.8559 | 65.94 | 2.00% |
| Robust | Ultra-High (70%) | MOPSO | price | 10,669.3 | 2.9640 | 85.16 | 2.35% |
| Robust | Ultra-High (70%) | MOEA/D | original | 10,874.4 | 2.8838 | 70.01 | 1.72% |
| Robust | Ultra-High (70%) | MOEA/D | price | 10,536.3 | 2.9733 | 64.56 | 0.37% |

## NREL-118

| Mode | RE | Algorithm | Encoding | BCS cost ($/day) | BCS emission (t/day) | BCS curtailment (MWh) | BCS cost above front / optimum |
|---|---|---|---|---|---|---|---|
| Deterministic | Low (30%) | HADE-NS | original | 10,823,400.5 | 95,964.6434 | 1,883.39 | 6.70% |
| Deterministic | Low (30%) | HADE-NS | price | 10,174,599.5 | 92,127.6325 | 749.69 | 0.30% |
| Deterministic | Low (30%) | NSGA-II | original | 10,989,913.7 | 96,321.9864 | 1,320.01 | 8.34% |
| Deterministic | Low (30%) | NSGA-II | price | 10,303,489.9 | 93,114.5175 | 2,302.86 | 1.57% |
| Deterministic | Low (30%) | MOPSO | original | 10,718,289.3 | 95,277.8193 | 1,001.32 | 5.66% |
| Deterministic | Low (30%) | MOPSO | price | 10,555,027.5 | 94,483.5983 | 1,632.52 | 4.05% |
| Deterministic | Low (30%) | MOEA/D | original | 10,970,669.9 | 96,139.9864 | 1,228.14 | 8.15% |
| Deterministic | Low (30%) | MOEA/D | price | 10,195,100.2 | 92,254.3872 | 752.09 | 0.50% |
| Deterministic | High (50%) | HADE-NS | original | 9,985,629.7 | 88,818.8390 | 5,217.70 | 5.03% |
| Deterministic | High (50%) | HADE-NS | price | 9,527,996.9 | 85,992.2594 | 4,067.69 | 0.22% |
| Deterministic | High (50%) | NSGA-II | original | 10,138,007.7 | 89,192.6990 | 4,979.84 | 6.63% |
| Deterministic | High (50%) | NSGA-II | price | 9,643,524.1 | 86,786.7644 | 5,187.21 | 1.43% |
| Deterministic | High (50%) | MOPSO | original | 9,907,253.6 | 88,164.0933 | 4,282.93 | 4.21% |
| Deterministic | High (50%) | MOPSO | price | 9,841,260.0 | 87,983.0395 | 5,184.86 | 3.51% |
| Deterministic | High (50%) | MOEA/D | original | 10,132,001.3 | 89,028.1988 | 4,586.49 | 6.57% |
| Deterministic | High (50%) | MOEA/D | price | 9,535,132.9 | 86,041.1395 | 4,068.20 | 0.29% |
| Deterministic | Ultra-High (70%) | HADE-NS | original | 9,252,669.7 | 82,616.1747 | 10,743.31 | 3.16% |
| Deterministic | Ultra-High (70%) | HADE-NS | price | 8,970,792.7 | 80,744.4542 | 9,587.90 | 0.01% |
| Deterministic | Ultra-High (70%) | NSGA-II | original | 9,384,069.1 | 83,125.9138 | 11,193.98 | 4.62% |
| Deterministic | Ultra-High (70%) | NSGA-II | price | 9,045,671.0 | 81,276.3853 | 10,464.84 | 0.85% |
| Deterministic | Ultra-High (70%) | MOPSO | original | 9,145,746.4 | 81,936.4089 | 9,671.59 | 1.97% |
| Deterministic | Ultra-High (70%) | MOPSO | price | 9,186,749.4 | 82,184.8481 | 10,464.84 | 2.42% |
| Deterministic | Ultra-High (70%) | MOEA/D | original | 9,373,293.6 | 82,769.2091 | 10,111.38 | 4.50% |
| Deterministic | Ultra-High (70%) | MOEA/D | price | 8,976,849.7 | 80,781.5050 | 9,587.90 | 0.08% |
| Robust | Low (30%) | HADE-NS | original | 10,899,618.5 | 96,575.8673 | 1,981.85 | 6.86% |
| Robust | Low (30%) | HADE-NS | price | 10,232,687.5 | 92,673.4068 | 749.69 | 0.32% |
| Robust | Low (30%) | NSGA-II | original | 11,056,988.1 | 96,894.5571 | 1,398.77 | 8.40% |
| Robust | Low (30%) | NSGA-II | price | 10,346,316.7 | 93,467.6709 | 1,679.37 | 1.43% |
| Robust | Low (30%) | MOPSO | original | 10,812,910.1 | 95,871.4588 | 1,000.04 | 6.01% |
| Robust | Low (30%) | MOPSO | price | 10,576,408.4 | 94,754.3816 | 950.05 | 3.69% |
| Robust | Low (30%) | MOEA/D | original | 11,034,734.1 | 96,733.0431 | 1,214.22 | 8.18% |
| Robust | Low (30%) | MOEA/D | price | 10,241,977.2 | 92,725.3730 | 750.36 | 0.41% |
| Robust | High (50%) | HADE-NS | original | 10,098,035.8 | 89,791.1497 | 5,287.82 | 5.24% |
| Robust | High (50%) | HADE-NS | price | 9,615,295.1 | 86,824.9515 | 4,067.69 | 0.21% |
| Robust | High (50%) | NSGA-II | original | 10,258,561.3 | 90,206.6842 | 5,056.65 | 6.92% |
| Robust | High (50%) | NSGA-II | price | 9,751,360.3 | 87,940.5110 | 5,909.55 | 1.63% |
| Robust | High (50%) | MOPSO | original | 10,026,616.0 | 89,206.0310 | 4,274.72 | 4.50% |
| Robust | High (50%) | MOPSO | price | 9,987,481.4 | 89,219.0192 | 5,966.78 | 4.09% |
| Robust | High (50%) | MOEA/D | original | 10,254,959.7 | 90,016.7541 | 4,600.31 | 6.88% |
| Robust | High (50%) | MOEA/D | price | 9,624,945.7 | 86,895.8679 | 4,067.70 | 0.31% |
| Robust | Ultra-High (70%) | HADE-NS | original | 9,415,861.8 | 83,977.6560 | 10,749.08 | 3.65% |
| Robust | Ultra-High (70%) | HADE-NS | price | 9,086,375.3 | 81,842.2996 | 9,587.90 | 0.03% |
| Robust | Ultra-High (70%) | NSGA-II | original | 9,561,983.0 | 84,452.7349 | 11,048.99 | 5.26% |
| Robust | Ultra-High (70%) | NSGA-II | price | 9,166,930.8 | 82,447.6315 | 10,469.38 | 0.91% |
| Robust | Ultra-High (70%) | MOPSO | original | 9,304,709.6 | 83,261.3770 | 9,686.29 | 2.43% |
| Robust | Ultra-High (70%) | MOPSO | price | 9,327,046.6 | 83,456.1060 | 10,566.06 | 2.68% |
| Robust | Ultra-High (70%) | MOEA/D | original | 9,548,822.4 | 84,186.2452 | 10,171.78 | 5.12% |
| Robust | Ultra-High (70%) | MOEA/D | price | 9,092,486.2 | 81,880.0755 | 9,587.90 | 0.09% |

## Run times

Median wall-clock time per run (s), all scenarios and modes, 30 seeds. Runs were executed 6-7 at a time on an 8-core laptop, so absolute times are indicative. Exact solver: one convex QP for the least-cost dispatch (cvxpy + Clarabel).

| System | Algorithm | Original encoding | Price encoding |
|---|---|---|---|
| IEEE 30-bus | HADE-NS | 15.8 | 13.7 |
| IEEE 30-bus | NSGA-II | 16.1 | 13.7 |
| IEEE 30-bus | MOPSO | 16.4 | 12.3 |
| IEEE 30-bus | MOEA/D | 162.1 | 174.8 |
| NREL-118 | HADE-NS | 36.7 | 36.4 |
| NREL-118 | NSGA-II | 41.6 | 38.6 |
| NREL-118 | MOPSO | 36.9 | 33.8 |
| NREL-118 | MOEA/D | 213.4 | 270.4 |

| System | Exact least-cost QP: median solve time (s) over the six scenario-mode groups |
|---|---|
| IEEE 30-bus | 0.09 |
| NREL-118 | 0.43 |
