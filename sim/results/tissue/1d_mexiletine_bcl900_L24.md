# 1D: Mexiletine I (BCL 900 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl900_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 193.2 ms after the stimulus, dV/dt_max 241 mV/ms, APD30/50/80/90 265.6, 291.8, 310.9, 316.8 ms. 0D cell: activation 1.0 ms, APD90 318.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 263.6, 69.69, 34.71, 23.24, 13.74 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 698 | C_Na +0.91, D -0.41 | 0.501 |
| v1 | 309 | D +0.91, C_Na +0.41 | 0.155 |
| v2 | 146 | C_CaL -0.91, C_to +0.27, C_NaK +0.20 | 1.291 |
| v3 | 59.9 | C_to -0.63, C_K1 +0.41, C_NaK +0.37 | 0.480 |
| v4 | 50.1 | C_K1 +0.61, C_to +0.59, C_NaCa -0.39 | 0.183 |
| v5 | 30 | C_Ks +0.75, C_pK -0.44, C_Kr +0.32 | 0.585 |
| v6 | 22.6 | C_pK +0.68, C_NaK +0.43, C_to +0.35 | 0.102 |
| v7 | 17.7 | C_NaCa +0.59, C_Kr +0.45, C_K1 +0.41 | 0.125 |
| v8 | 6.17 | C_Kr +0.69, C_NaCa -0.45, C_K1 -0.42 | 0.070 |
| v9 | 4.15 | C_NaK -0.54, C_Ks +0.49, C_NaCa -0.39 | 0.052 |
| v10 | 1.77 | C_bCa +0.78, C_NaK +0.37, C_pCa +0.37 | 0.063 |
| v11 | 0.0677 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.23 | 0.052 |
| v12 | 0.00789 | C_bNa -0.94, C_bCa +0.34 | 0.021 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.72 | 0.72 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.81 | 0.81 |
| C_pK | 0.50 | 0.50 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.43 | 0.43 |
| C_NaCa | 0.37 | 0.37 |
| C_K1 | 0.44 | 0.44 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 605 | C_Na +1.00 | 0.513 | 0.529 |
| v1 | 156 | C_CaL +0.81, C_to -0.52, C_pK -0.17 | 1.170 | 1.122 |
| v2 | 77.6 | C_to -0.76, C_NaK +0.33, C_CaL -0.32 | 0.685 | 0.663 |
| v3 | 52 | C_K1 -0.74, C_NaCa +0.48, C_Kr -0.25 | 0.150 | 0.148 |
| v4 | 30.7 | C_Ks -0.73, C_pK +0.56, C_Kr -0.29 | 0.567 | 0.581 |
| v5 | 17.7 | C_NaCa -0.61, C_K1 -0.44, C_Kr -0.43 | 0.128 | 0.137 |
| v6 | 11.5 | C_pK -0.64, C_CaL -0.42, C_Kr -0.35 | 0.054 | 0.061 |
| v7 | 6.11 | C_Kr -0.66, C_NaCa +0.38, C_Ks +0.36 | 0.074 | 0.065 |
| v8 | 4.61 | C_NaK -0.62, C_NaCa -0.45, C_Ks +0.42 | 0.061 | 0.068 |
| v9 | 1.1 | C_bCa -0.77, C_NaK -0.42, C_pCa -0.35 | 0.061 | 0.063 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.050 | 0.055 |
| v11 | 0.00867 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.092 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.35 | 0.35 | 0.35 | 0.35 |
| C_NaCa | 0.22 | 0.22 | 0.22 | 0.22 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

