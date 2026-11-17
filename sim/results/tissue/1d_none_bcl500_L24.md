# 1D: test3(none) (BCL 500 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl500_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 194.7 ms after the stimulus, dV/dt_max 230 mV/ms, APD30/50/80/90 220.7, 244.1, 262.8, 269.4 ms. 0D cell: activation 0.9 ms, APD90 271.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.2, 62.75, 35.22, 28.2, 11.4 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 679 | C_Na +0.91, D -0.41 | 0.496 |
| v1 | 299 | D +0.91, C_Na +0.41 | 0.161 |
| v2 | 130 | C_CaL -0.91, C_NaK +0.26, C_to +0.24 | 1.437 |
| v3 | 75.1 | C_NaCa -0.65, C_K1 +0.61, C_NaK +0.31 | 0.306 |
| v4 | 45.2 | C_to +0.84, C_Ks -0.36, C_NaK -0.23 | 0.385 |
| v5 | 26.1 | C_Ks -0.63, C_Kr -0.50, C_to -0.40 | 0.341 |
| v6 | 20.3 | C_NaK -0.55, C_K1 +0.53, C_Kr +0.36 | 0.122 |
| v7 | 15.1 | C_pK +0.76, C_NaCa +0.37, C_Ks -0.28 | 0.062 |
| v8 | 7.19 | C_Kr -0.56, C_NaCa +0.47, C_K1 +0.46 | 0.122 |
| v9 | 3.82 | C_Ks +0.59, C_pK +0.44, C_Kr -0.42 | 0.048 |
| v10 | 1.73 | C_bCa -0.81, C_pCa -0.37, C_bNa -0.28 | 0.046 |
| v11 | 0.08 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.051 |
| v12 | 0.00941 | C_bNa +0.94, C_bCa -0.33 | 0.020 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.87 |
| C_CaL | 0.96 | 0.91 |
| C_Ks | 0.74 | 0.38 |
| C_pK | 0.25 | 0.18 |
| C_NaK | 0.50 | 0.35 |
| C_Kr | 0.57 | 0.18 |
| C_NaCa | 0.71 | 0.16 |
| C_K1 | 0.65 | 0.22 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 583 | C_Na +1.00 | 0.521 | 0.527 |
| v1 | 140 | C_CaL -0.79, C_to +0.54, C_NaK +0.20 | 1.246 | 1.210 |
| v2 | 78.8 | C_NaCa -0.51, C_to -0.49, C_K1 +0.46 | 0.669 | 0.650 |
| v3 | 63.1 | C_to -0.61, C_K1 -0.47, C_NaCa +0.43 | 0.492 | 0.481 |
| v4 | 25.5 | C_Ks -0.65, C_Kr -0.55, C_pK +0.37 | 0.344 | 0.358 |
| v5 | 17.9 | C_K1 -0.57, C_NaCa -0.46, C_Ks +0.32 | 0.048 | 0.050 |
| v6 | 10.1 | C_pK -0.75, C_Kr -0.38, C_CaL -0.34 | 0.098 | 0.107 |
| v7 | 7.01 | C_NaK +0.52, C_NaCa +0.49, C_Kr -0.44 | 0.108 | 0.102 |
| v8 | 4.78 | C_Ks +0.58, C_NaK -0.49, C_Kr -0.42 | 0.038 | 0.052 |
| v9 | 1.05 | C_bCa -0.81, C_pCa -0.36, C_NaK -0.31 | 0.045 | 0.050 |
| v10 | 0.141 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.20 | 0.055 | 0.052 |
| v11 | 0.00949 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.023 |
| v12 | -0 | D +1.00 | 0.000 | 0.096 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.90 | 0.89 | 0.90 | 0.89 |
| C_Ks | 0.73 | 0.32 | 0.73 | 0.32 |
| C_pK | 0.41 | 0.19 | 0.41 | 0.19 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.60 | 0.26 | 0.60 | 0.26 |
| C_NaCa | 0.71 | 0.66 | 0.71 | 0.66 |
| C_K1 | 0.66 | 0.66 | 0.66 | 0.66 |
| C_bCa | 0.13 | 0.12 | 0.13 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

