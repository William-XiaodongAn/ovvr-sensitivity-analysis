# 1D: test3(none) (BCL 550 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl550_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.3 ms after the stimulus, dV/dt_max 243 mV/ms, APD30/50/80/90 228.2, 251.9, 270.7, 277.3 ms. 0D cell: activation 0.9 ms, APD90 279.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 234.6, 65.52, 35.39, 28.6, 12.02 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 695 | C_Na +0.92, D -0.40 | 0.498 |
| v1 | 307 | D +0.91, C_Na +0.40 | 0.155 |
| v2 | 136 | C_CaL -0.91, C_to +0.25, C_NaK +0.25 | 1.410 |
| v3 | 73 | C_NaCa -0.63, C_K1 +0.60, C_NaK +0.33 | 0.315 |
| v4 | 48.5 | C_to +0.84, C_Ks -0.35, C_K1 +0.24 | 0.388 |
| v5 | 27.2 | C_Ks -0.67, C_Kr -0.46, C_to -0.37 | 0.400 |
| v6 | 20.5 | C_NaK -0.57, C_K1 +0.50, C_Kr +0.32 | 0.148 |
| v7 | 16.3 | C_pK -0.74, C_NaCa -0.40, C_Kr -0.31 | 0.048 |
| v8 | 7.31 | C_Kr +0.53, C_NaCa -0.50, C_K1 -0.46 | 0.119 |
| v9 | 4.25 | C_Ks +0.58, C_Kr -0.46, C_pK +0.40 | 0.041 |
| v10 | 1.8 | C_bCa -0.80, C_pCa -0.38, C_NaK -0.28 | 0.047 |
| v11 | 0.0795 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.053 |
| v12 | 0.0103 | C_bNa +0.94, C_bCa -0.33 | 0.020 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.95 |
| C_CaL | 0.96 | 0.95 |
| C_Ks | 0.77 | 0.77 |
| C_pK | 0.31 | 0.31 |
| C_NaK | 0.48 | 0.36 |
| C_Kr | 0.54 | 0.48 |
| C_NaCa | 0.70 | 0.29 |
| C_K1 | 0.65 | 0.25 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 602 | C_Na +1.00 | 0.519 | 0.525 |
| v1 | 147 | C_CaL +0.80, C_to -0.54, C_NaK -0.19 | 1.237 | 1.199 |
| v2 | 79.1 | C_to -0.59, C_NaCa -0.42, C_NaK +0.41 | 0.703 | 0.679 |
| v3 | 64 | C_K1 -0.54, C_to -0.52, C_NaCa +0.50 | 0.431 | 0.425 |
| v4 | 26.9 | C_Ks -0.69, C_Kr -0.48, C_pK +0.43 | 0.389 | 0.397 |
| v5 | 18.3 | C_K1 -0.55, C_NaCa -0.48, C_Kr -0.39 | 0.071 | 0.082 |
| v6 | 10.9 | C_pK -0.73, C_CaL -0.37, C_Kr -0.35 | 0.087 | 0.089 |
| v7 | 7.25 | C_NaK +0.52, C_NaCa +0.50, C_Kr -0.44 | 0.117 | 0.114 |
| v8 | 5.17 | C_Ks +0.57, C_Kr -0.47, C_NaK -0.46 | 0.037 | 0.049 |
| v9 | 1.07 | C_bCa -0.81, C_pCa -0.36, C_NaK -0.34 | 0.043 | 0.044 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.052 | 0.050 |
| v11 | 0.0103 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.087 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.90 | 0.90 | 0.90 | 0.90 |
| C_Ks | 0.76 | 0.76 | 0.76 | 0.76 |
| C_pK | 0.47 | 0.47 | 0.47 | 0.47 |
| C_NaK | 0.45 | 0.45 | 0.45 | 0.45 |
| C_Kr | 0.55 | 0.55 | 0.55 | 0.55 |
| C_NaCa | 0.69 | 0.69 | 0.69 | 0.69 |
| C_K1 | 0.66 | 0.66 | 0.66 | 0.66 |
| C_bCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

