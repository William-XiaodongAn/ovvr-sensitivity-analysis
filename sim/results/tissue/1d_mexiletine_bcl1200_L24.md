# 1D: Mexiletine I (BCL 1200 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.1 ms after the stimulus, dV/dt_max 256 mV/ms, APD30/50/80/90 271.9, 298.1, 316.9, 322.5 ms. 0D cell: activation 1.0 ms, APD90 323.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 274.5, 73.05, 35.83, 21.49, 14.69 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 718 | C_Na +0.92, D -0.40 | 0.506 |
| v1 | 319 | D +0.91, C_Na +0.40 | 0.153 |
| v2 | 154 | C_CaL -0.91, C_to +0.30, C_pK +0.18 | 1.136 |
| v3 | 62.2 | C_to -0.79, C_Ks +0.35, C_NaK +0.30 | 0.550 |
| v4 | 47.6 | C_K1 +0.74, C_NaCa -0.39, C_to +0.34 | 0.176 |
| v5 | 31.8 | C_Ks +0.75, C_pK -0.50, C_Kr +0.24 | 0.617 |
| v6 | 22.3 | C_pK +0.69, C_to +0.38, C_CaL +0.37 | 0.048 |
| v7 | 17.2 | C_NaCa +0.62, C_Kr +0.45, C_NaK -0.37 | 0.146 |
| v8 | 5.92 | C_Kr +0.76, C_K1 -0.42, C_NaCa -0.36 | 0.048 |
| v9 | 3.62 | C_NaK -0.61, C_NaCa -0.53, C_Ks +0.38 | 0.049 |
| v10 | 1.6 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.34 | 0.070 |
| v11 | 0.0852 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.058 |
| v12 | 0.00711 | C_bNa -0.93, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.33 | 0.33 |
| C_NaCa | 0.21 | 0.21 |
| C_K1 | 0.30 | 0.30 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 627 | C_Na +1.00 | 0.510 | 0.532 |
| v1 | 163 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.090 | 1.025 |
| v2 | 80.1 | C_to -0.77, C_CaL -0.34, C_Ks +0.32 | 0.676 | 0.652 |
| v3 | 48.1 | C_K1 +0.77, C_NaCa -0.40, C_Kr +0.31 | 0.212 | 0.232 |
| v4 | 32.8 | C_Ks -0.74, C_pK +0.57, C_K1 +0.23 | 0.600 | 0.591 |
| v5 | 17.1 | C_NaCa -0.63, C_Kr -0.45, C_NaK +0.36 | 0.122 | 0.165 |
| v6 | 12.4 | C_pK +0.64, C_CaL +0.43, C_K1 -0.29 | 0.030 | 0.033 |
| v7 | 6.1 | C_Kr -0.73, C_Ks +0.42, C_K1 +0.38 | 0.063 | 0.055 |
| v8 | 3.78 | C_NaK -0.63, C_NaCa -0.57, C_bCa +0.37 | 0.076 | 0.068 |
| v9 | 1.05 | C_bCa -0.76, C_NaK -0.47, C_pCa -0.32 | 0.057 | 0.068 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.040 | 0.039 |
| v11 | 0.00809 | C_bNa -0.93, C_bCa +0.35 | 0.015 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.069 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.65 | 0.65 | 0.65 | 0.65 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.28 | 0.28 | 0.28 | 0.28 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.24 | 0.24 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

