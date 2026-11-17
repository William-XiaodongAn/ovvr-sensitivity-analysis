# 1D: Sotalol I (BCL 1150 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1150_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 177.7 ms after the stimulus, dV/dt_max 308 mV/ms, APD30/50/80/90 251.0, 277.1, 297.2, 303.2 ms. 0D cell: activation 1.0 ms, APD90 303.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 261, 70.02, 35.79, 21.36, 14.18 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 795 | C_Na +0.92, D -0.38 | 0.475 |
| v1 | 352 | D +0.92, C_Na +0.38 | 0.129 |
| v2 | 142 | C_CaL -0.87, C_to +0.40, C_NaK +0.16 | 0.922 |
| v3 | 62 | C_to -0.74, C_Ks +0.43, C_NaK +0.33 | 0.598 |
| v4 | 46.7 | C_K1 +0.80, C_NaCa -0.38, C_to +0.29 | 0.136 |
| v5 | 30.4 | C_Ks +0.77, C_pK -0.51, C_to +0.25 | 0.562 |
| v6 | 16.9 | C_NaCa -0.55, C_NaK +0.49, C_K1 -0.45 | 0.120 |
| v7 | 14.9 | C_pK -0.71, C_CaL -0.34, C_NaCa -0.34 | 0.039 |
| v8 | 4.29 | C_Kr -0.83, C_NaCa +0.35, C_K1 +0.31 | 0.032 |
| v9 | 3.46 | C_NaK -0.62, C_NaCa -0.53, C_Ks +0.34 | 0.065 |
| v10 | 1.54 | C_bCa +0.80, C_NaK +0.37, C_pCa +0.31 | 0.054 |
| v11 | 0.0963 | C_pCa -0.94, C_NaK +0.20, C_bCa +0.20 | 0.038 |
| v12 | 0.00732 | C_bNa -0.93, C_bCa +0.35 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.25 | 0.25 |
| C_NaCa | 0.15 | 0.15 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 704 | C_Na +1.00 | 0.555 | 0.499 |
| v1 | 157 | C_CaL +0.74, C_to -0.63 | 0.847 | 0.795 |
| v2 | 80 | C_to -0.71, C_CaL -0.46, C_Ks +0.36 | 0.736 | 0.698 |
| v3 | 47.8 | C_K1 +0.82, C_NaCa -0.39, C_NaK +0.23 | 0.196 | 0.190 |
| v4 | 31.7 | C_Ks -0.80, C_pK +0.49, C_Kr -0.17 | 0.567 | 0.574 |
| v5 | 16.7 | C_pK -0.54, C_NaK -0.43, C_CaL -0.37 | 0.073 | 0.085 |
| v6 | 16.3 | C_pK -0.56, C_NaCa -0.56, C_Kr -0.35 | 0.084 | 0.097 |
| v7 | 4.85 | C_Kr -0.87, C_K1 +0.31, C_Ks +0.27 | 0.041 | 0.024 |
| v8 | 3.42 | C_NaK -0.62, C_NaCa -0.60, C_bCa +0.35 | 0.059 | 0.051 |
| v9 | 1.16 | C_bCa -0.76, C_NaK -0.47, C_pCa -0.30 | 0.051 | 0.061 |
| v10 | 0.141 | C_pCa +0.95, C_NaK -0.20, C_bCa -0.19 | 0.029 | 0.031 |
| v11 | 0.00845 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.21 | 0.21 | 0.21 | 0.21 |
| C_NaCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.04 | 0.04 | 0.04 | 0.04 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

