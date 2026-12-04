# Minimum spanning tree with conflicting edge pairs: new best-known and first feasible solutions

This repository holds the new best-known solutions and the first feasible solutions found by a cooperative tabu
search on the benchmark instances of the minimum spanning tree problem with conflicting edge pairs (MSTC), together
with a script that verifies each of them against the original instance files. The script uses only the Python
standard library.

The values come from the final campaign (10 runs of 60 s per instance) of the final configuration of the method, except 4 from the original configuration (same setting), which found a lower value than the final configuration or the only feasible tree: CMST_100_1485_77131_967.cms (1934), CMST_100_1485_77131_979.cms (2065), CMST_100_1980_78369_1033.cms (1170), z200-600-1797.gcc (13811); and 5 from the GPU configuration (GPU version, three runs of 60 s on the 164 instances of the discriminating set D), which found a lower value than the final configuration or the only feasible tree: 50_858_36765_0.txt (1779), CMST_100_1980_137145_1075.cms (1893), CMST_75_832_24199_703.cms (1189), 75_1943_188665_0.txt (4599), 75_2220_246309_0.txt (3638). The final configuration alone gives 42 new best-known values and 66 first feasible solutions. The column `configuration` of `data/new_best_known.csv` says which configuration found each value.

## Results

A value is a new best-known value when it is below every value published for the instance; a first feasible
solution is one for an instance with no published feasible solution. 47 of the 48 RTS instances reappear in the ERS
set under the same file names (the RTS files list every conflicting pair in both orders, the ERS files once); each instance is
listed once, under RTS, and the manifest gives the SHA-256 of the RTS file.

| Family | New best-known values | First feasible solutions | of which the planted tree |
|---|---:|---:|---:|
| ZKP type 1 | 1 | 0 | 0 |
| ZKP type 2 | 0 | 0 | 0 |
| CCPR | 36 | 25 | 0 |
| RTS | 3 | 3 | 1 |
| ERS | 2 | 42 | 36 |
| **Total** | **42** | **70** | **37** |

On the ERS and RTS instances the generator of Izer, Oncan and Altinel (2026) plants a feasible tree whose edges all
weigh 100, while every other edge weighs between 20 and 90; a feasible tree of weight 100(n-1) can therefore be
read off the weights, and we do not count those first feasible solutions as results. The column `planted_tree` of
`data/new_best_known.csv` marks them.

New best-known values:

| Instance | Family | Previous best | New value | Improvement |
|---|---|---:|---:|---:|
| CMST_75_1110_43085_799.cms | CCPR | 3448 | 1075 | 68.82% |
| 50_735_26975_0.txt | ERS | 2880 | 1873 | 34.97% |
| 50_980_47971_0.txt | ERS | 2056 | 1666 | 18.97% |
| CMST_100_990_19583_841.cms | CCPR | 1570 | 1367 | 12.93% |
| 50_858_36765_0.txt | RTS | 2016 | 1779 | 11.76% |
| CMST_100_1485_44075_955.cms | CCPR | 1370 | 1228 | 10.37% |
| CMST_100_1485_44075_931.cms | CCPR | 1374 | 1243 | 9.53% |
| CMST_75_1110_43085_793.cms | CCPR | 1194 | 1083 | 9.30% |
| CMST_100_990_19583_853.cms | CCPR | 1510 | 1376 | 8.87% |
| CMST_100_990_19583_865.cms | CCPR | 1555 | 1419 | 8.75% |
| CMST_100_1485_44075_943.cms | CCPR | 1344 | 1242 | 7.59% |
| CMST_100_1980_78369_1045.cms | CCPR | 1245 | 1158 | 6.99% |
| CMST_100_990_19583_847.cms | CCPR | 1491 | 1393 | 6.57% |
| CMST_100_1980_78369_1021.cms | CCPR | 1234 | 1165 | 5.59% |
| CMST_100_990_19583_859.cms | CCPR | 1441 | 1363 | 5.41% |
| CMST_100_1980_78369_1039.cms | CCPR | 1221 | 1158 | 5.16% |
| CMST_100_1980_78369_1027.cms | CCPR | 1187 | 1139 | 4.04% |
| CMST_100_1485_44075_949.cms | CCPR | 1286 | 1238 | 3.73% |
| CMST_100_1485_44075_937.cms | CCPR | 1291 | 1243 | 3.72% |
| CMST_100_1980_78369_1033.cms | CCPR | 1213 | 1170 | 3.54% |
| CMST_75_1110_24620_763.cms | CCPR | 881 | 868 | 1.48% |
| CMST_75_1110_24620_775.cms | CCPR | 868 | 856 | 1.38% |
| CMST_50_490_8387_517.cms | CCPR | 646 | 638 | 1.24% |
| CMST_50_490_8387_511.cms | CCPR | 666 | 658 | 1.20% |
| CMST_50_367_4702_427.cms | CCPR | 753 | 744 | 1.20% |
| 40_390_7586_0.txt | RTS | 1695 | 1675 | 1.18% |
| CMST_75_832_13828_679.cms | CCPR | 915 | 905 | 1.09% |
| CMST_50_367_4702_433.cms | CCPR | 766 | 758 | 1.04% |
| CMST_75_555_6150_577.cms | CCPR | 1046 | 1036 | 0.96% |
| CMST_50_490_8387_529.cms | CCPR | 682 | 677 | 0.73% |
| CMST_75_555_6150_589.cms | CCPR | 998 | 992 | 0.60% |
| CMST_50_490_8387_523.cms | CCPR | 676 | 672 | 0.59% |
| CMST_75_555_6150_583.cms | CCPR | 1034 | 1028 | 0.58% |
| CMST_75_832_13828_667.cms | CCPR | 929 | 924 | 0.54% |
| 40_546_14879_0.txt | RTS | 1388 | 1382 | 0.43% |
| CMST_75_1110_24620_751.cms | CCPR | 857 | 854 | 0.35% |
| CMST_75_1110_24620_769.cms | CCPR | 864 | 861 | 0.35% |
| CMST_75_832_13828_673.cms | CCPR | 892 | 889 | 0.34% |
| CMST_50_367_4702_445.cms | CCPR | 764 | 762 | 0.26% |
| CMST_75_832_13828_661.cms | CCPR | 891 | 889 | 0.22% |
| z200-600-1797.gcc | ZKP type 1 | 13831 | 13811 | 0.14% |
| CMST_75_1110_24620_757.cms | CCPR | 847 | 846 | 0.12% |

## Files

- `data/new_best_known.csv`: one row per instance, with the previous best published value and its source, the new
  value, the improvement, the number of runs that reached the value and the configuration that found it. Sources: KS2025 = Carrabs, Cerulli and
  Serra, kernel search, arXiv:2401.02222 (v2, 2025); MS2025 = Montemanni and Smith (2025), Algorithms 18, 526;
  IOA2026 = Izer, Oncan and Altinel (2026), European Journal of Operational Research 334(3), supplementary material.
- `solutions/<family>/<instance>.txt`: the tree as `u v w` lines, with the vertex numbers of the instance file.
- `data/instances_manifest.csv`: SHA-256 and size of every instance file, and where it is published. The
  instances are not redistributed here.

## Verify the solutions

Python 3.8 or later is required. Download the instances from the sources listed in `data/instances_manifest.csv`
into one folder (subfolders are fine), then run

```sh
python scripts/verify_solutions.py --instances PATH/TO/INSTANCES
```

For every solution the script checks the SHA-256 of the instance file, that the solution has n - 1 distinct edges
of the instance with their weights, that it is a spanning tree, that no two of its edges are a conflicting pair (the
conflict section is read line by line, so the largest files need little memory), and that its weight is the one in
the table.

## Instance sources

- ZKP: Zhang, R., Kabadi, S. N., & Punnen, A. P. (2011). The minimum spanning tree problem with conflict
  constraints and its variations. Discrete Optimization, 8(2), 191-205 (files in GCCLib format).
- CCPR: Carrabs, F., Cerulli, R., Pentangelo, R., & Raiconi, A. (2021). Minimum spanning tree with conflicting edge
  pairs: a branch-and-cut approach. Annals of Operations Research, 298, 65-78.
- RTS and ERS: Izer, M. U., Oncan, T., & Altinel, I. K. (2026). Finding conflict-free minimum weight spanning trees
  using maximal stable sets of the conflict graph. European Journal of Operational Research, 334(3), 781-797.
