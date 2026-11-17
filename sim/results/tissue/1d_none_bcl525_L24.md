# 1D: test3(none) (BCL 525 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl525_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 192.8 ms after the stimulus, dV/dt_max 238 mV/ms, APD30/50/80/90 224.7, 248.3, 267.0, 273.6 ms. 0D cell: activation 0.9 ms, APD90 275.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.6, 64.21, 35.25, 28.46, 11.71 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 688 | C_Na +0.91, D -0.41 | 0.500 |
| v1 | 303 | D +0.91, C_Na +0.41 | 0.156 |
| v2 | 133 | C_CaL -0.91, C_NaK +0.26, C_to +0.24 | 1.418 |
| v3 | 74 | C_NaCa -0.64, C_K1 +0.60, C_NaK +0.32 | 0.314 |
| v4 | 46.9 | C_to -0.84, C_Ks +0.35, C_K1 -0.23 | 0.394 |
| v5 | 26.6 | C_Ks -0.65, C_Kr -0.48, C_to -0.39 | 0.373 |
| v6 | 20.4 | C_NaK -0.56, C_K1 +0.52, C_Kr +0.35 | 0.143 |
| v7 | 15.8 | C_pK -0.76, C_NaCa -0.39, C_Kr -0.27 | 0.056 |
| v8 | 7.26 | C_Kr +0.54, C_NaCa -0.49, C_K1 -0.46 | 0.124 |
| v9 | 4.04 | C_Ks +0.59, C_Kr -0.44, C_pK +0.42 | 0.044 |
| v10 | 1.77 | C_bCa +0.81, C_pCa +0.37, C_bNa +0.28 | 0.040 |
| v11 | 0.0799 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.060 |
| v12 | 0.00991 | C_bNa +0.94, C_bCa -0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.87 |
| C_CaL | 0.96 | 0.91 |
| C_Ks | 0.76 | 0.38 |
| C_pK | 0.28 | 0.19 |
| C_NaK | 0.49 | 0.34 |
| C_Kr | 0.56 | 0.16 |
| C_NaCa | 0.70 | 0.17 |
| C_K1 | 0.65 | 0.23 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 593 | C_Na +1.00 | 0.521 | 0.528 |
| v1 | 144 | C_CaL +0.79, C_to -0.54, C_NaK -0.20 | 1.241 | 1.199 |
| v2 | 78.8 | C_to -0.54, C_NaCa -0.46, C_K1 +0.42 | 0.691 | 0.676 |
| v3 | 63.7 | C_to -0.57, C_K1 -0.51, C_NaCa +0.47 | 0.469 | 0.459 |
| v4 | 26.2 | C_Ks -0.68, C_Kr -0.51, C_pK +0.40 | 0.366 | 0.374 |
| v5 | 18.1 | C_K1 -0.56, C_NaCa -0.47, C_Kr -0.36 | 0.062 | 0.076 |
| v6 | 10.5 | C_pK -0.74, C_Kr -0.36, C_CaL -0.35 | 0.093 | 0.097 |
| v7 | 7.14 | C_NaK +0.52, C_NaCa +0.50, C_Kr -0.44 | 0.115 | 0.114 |
| v8 | 4.98 | C_Ks +0.57, C_NaK -0.48, C_Kr -0.45 | 0.037 | 0.052 |
| v9 | 1.06 | C_bCa -0.81, C_pCa -0.36, C_NaK -0.33 | 0.044 | 0.042 |
| v10 | 0.144 | C_pCa +0.93, C_bCa -0.28, C_NaK -0.20 | 0.052 | 0.058 |
| v11 | 0.00994 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.95 | 0.97 | 0.95 |
| C_CaL | 0.90 | 0.89 | 0.90 | 0.89 |
| C_Ks | 0.75 | 0.32 | 0.75 | 0.32 |
| C_pK | 0.45 | 0.20 | 0.45 | 0.20 |
| C_NaK | 0.46 | 0.45 | 0.46 | 0.45 |
| C_Kr | 0.57 | 0.26 | 0.57 | 0.26 |
| C_NaCa | 0.70 | 0.66 | 0.70 | 0.66 |
| C_K1 | 0.66 | 0.66 | 0.66 | 0.66 |
| C_bCa | 0.13 | 0.12 | 0.13 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

