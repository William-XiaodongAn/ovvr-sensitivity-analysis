# 1D: Mexiletine I (BCL 400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl400_L24.npz), 20 beats, beat 21; A has 12250 rows.

Measured cell: activation 220.7 ms after the stimulus, dV/dt_max 162 mV/ms, APD30/50/80/90 211.3, 235.2, 254.0, 260.3 ms. 0D cell: activation 1.0 ms, APD90 263.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 231.8, 49.15, 32.15, 22.15, 9.912 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 585 | C_Na +0.89, D -0.45 | 0.529 |
| v1 | 251 | D +0.89, C_Na +0.45 | 0.190 |
| v2 | 102 | C_CaL -0.89, C_NaK +0.32, C_to +0.17 | 1.403 |
| v3 | 70.5 | C_K1 -0.64, C_NaCa +0.62, C_CaL -0.28 | 0.352 |
| v4 | 30.9 | C_to -0.68, C_Ks +0.49, C_NaK +0.34 | 0.369 |
| v5 | 21.6 | C_Kr -0.58, C_to -0.46, C_NaCa -0.44 | 0.244 |
| v6 | 19.8 | C_to -0.53, C_K1 +0.49, C_NaK -0.48 | 0.058 |
| v7 | 11.1 | C_pK +0.79, C_NaCa +0.33, C_Ks -0.31 | 0.070 |
| v8 | 5.59 | C_Kr -0.68, C_K1 +0.38, C_NaCa +0.37 | 0.129 |
| v9 | 2.41 | C_Ks -0.59, C_NaK +0.50, C_pK -0.47 | 0.066 |
| v10 | 1.42 | C_bCa -0.82, C_pCa -0.36, C_bNa -0.29 | 0.052 |
| v11 | 0.0718 | C_pCa +0.92, C_bCa -0.29, C_NaK -0.22 | 0.062 |
| v12 | 0.00679 | C_bNa +0.94, C_bCa -0.35 | 0.021 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.71 | 0.17 |
| C_CaL | 0.93 | 0.89 |
| C_Ks | 0.51 | 0.14 |
| C_pK | 0.14 | 0.10 |
| C_NaK | 0.54 | 0.32 |
| C_Kr | 0.35 | 0.14 |
| C_NaCa | 0.64 | 0.12 |
| C_K1 | 0.70 | 0.10 |
| C_bCa | 0.13 | 0.05 |
| C_pCa | 0.09 | 0.05 |
| C_bNa | 0.05 | 0.02 |
| D | 0.45 | 0.45 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 487 | C_Na +1.00 | 0.525 | 0.581 |
| v1 | 110 | C_CaL -0.79, C_to +0.52, C_NaK +0.24 | 1.193 | 1.199 |
| v2 | 71.8 | C_K1 +0.60, C_NaCa -0.59, C_NaK +0.34 | 0.529 | 0.549 |
| v3 | 49.5 | C_to -0.71, C_K1 -0.37, C_CaL -0.36 | 0.538 | 0.559 |
| v4 | 22.2 | C_Kr -0.64, C_NaCa -0.47, C_Ks -0.43 | 0.266 | 0.277 |
| v5 | 15.5 | C_K1 +0.51, C_Ks -0.49, C_NaCa +0.38 | 0.070 | 0.078 |
| v6 | 7.02 | C_pK +0.70, C_Kr +0.51, C_K1 -0.30 | 0.125 | 0.135 |
| v7 | 4.9 | C_NaK +0.50, C_Kr -0.44, C_NaCa +0.38 | 0.057 | 0.053 |
| v8 | 3.3 | C_NaK -0.59, C_Ks +0.58, C_pK +0.43 | 0.048 | 0.069 |
| v9 | 1.15 | C_bCa +0.84, C_pCa +0.36, C_bNa +0.29 | 0.066 | 0.070 |
| v10 | 0.106 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.21 | 0.061 | 0.057 |
| v11 | 0.00703 | C_bNa -0.94, C_bCa +0.35 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.106 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.93 | 0.94 | 0.93 |
| C_CaL | 0.88 | 0.87 | 0.88 | 0.87 |
| C_Ks | 0.56 | 0.35 | 0.56 | 0.35 |
| C_pK | 0.25 | 0.17 | 0.25 | 0.17 |
| C_NaK | 0.50 | 0.49 | 0.50 | 0.49 |
| C_Kr | 0.69 | 0.26 | 0.69 | 0.26 |
| C_NaCa | 0.79 | 0.63 | 0.79 | 0.63 |
| C_K1 | 0.77 | 0.70 | 0.77 | 0.70 |
| C_bCa | 0.16 | 0.13 | 0.16 | 0.13 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.06 | 0.05 | 0.06 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

