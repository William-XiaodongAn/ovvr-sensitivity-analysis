# 1D: test3(none) (BCL 1100 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl1100_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.3 ms after the stimulus, dV/dt_max 294 mV/ms, APD30/50/80/90 254.0, 278.1, 296.0, 301.7 ms. 0D cell: activation 0.9 ms, APD90 302.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 249.6, 77.3, 39.05, 23.4, 15.96 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 766 | C_Na +0.92, D -0.38 | 0.481 |
| v1 | 341 | D +0.92, C_Na +0.38 | 0.137 |
| v2 | 163 | C_CaL -0.90, C_to +0.32, C_pK +0.17 | 1.139 |
| v3 | 68.4 | C_to -0.78, C_Ks +0.38, C_NaK +0.30 | 0.532 |
| v4 | 51.9 | C_K1 +0.70, C_NaCa -0.47, C_to +0.32 | 0.124 |
| v5 | 34.7 | C_Ks +0.75, C_pK -0.51, C_Kr +0.24 | 0.584 |
| v6 | 20.8 | C_pK +0.69, C_CaL +0.37, C_NaK +0.36 | 0.040 |
| v7 | 18.4 | C_NaCa +0.58, C_Kr +0.48, C_K1 +0.42 | 0.121 |
| v8 | 6.27 | C_Kr +0.71, C_K1 -0.46, C_NaCa -0.42 | 0.060 |
| v9 | 4.59 | C_NaK -0.60, C_NaCa -0.46, C_Ks +0.39 | 0.059 |
| v10 | 1.68 | C_bCa +0.79, C_NaK +0.38, C_pCa +0.36 | 0.053 |
| v11 | 0.0781 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.039 |
| v12 | 0.00892 | C_bNa -0.94, C_bCa +0.35 | 0.018 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.34 | 0.34 |
| C_Kr | 0.33 | 0.33 |
| C_NaCa | 0.22 | 0.22 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 676 | C_Na +1.00 | 0.522 | 0.503 |
| v1 | 173 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.060 | 1.002 |
| v2 | 87.3 | C_to -0.78, C_CaL -0.35, C_Ks +0.34 | 0.674 | 0.636 |
| v3 | 52.3 | C_K1 +0.73, C_NaCa -0.48, C_Kr +0.29 | 0.173 | 0.167 |
| v4 | 35.7 | C_Ks -0.75, C_pK +0.56, C_Kr -0.22 | 0.575 | 0.582 |
| v5 | 18.4 | C_NaCa -0.59, C_Kr -0.50, C_K1 -0.38 | 0.105 | 0.120 |
| v6 | 14 | C_pK -0.65, C_CaL -0.42, C_Ks -0.31 | 0.028 | 0.038 |
| v7 | 6.7 | C_Kr +0.73, C_K1 -0.44, C_Ks -0.35 | 0.064 | 0.048 |
| v8 | 4.81 | C_NaK -0.65, C_NaCa -0.52, C_bCa +0.36 | 0.079 | 0.071 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.32 | 0.050 | 0.050 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.036 | 0.040 |
| v11 | 0.00974 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.28 | 0.28 | 0.28 | 0.28 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

