# 1D: Sotalol I (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl300_L24.npz), 20 beats, beat 21; A has 9750 rows.

Measured cell: activation 229.5 ms after the stimulus, dV/dt_max 145 mV/ms, APD30/50/80/90 169.7, 192.3, 211.2, 217.8 ms. 0D cell: activation 1.0 ms, APD90 218.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 217.8, 38.49, 32.7, 18.34, 8.856 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 564 | C_Na +0.88, D -0.47 | 0.561 |
| v1 | 238 | D +0.88, C_Na +0.47 | 0.216 |
| v2 | 81 | C_CaL -0.62, C_K1 +0.50, C_NaK +0.39 | inf |
| v3 | 69.1 | C_CaL +0.66, C_K1 +0.62, C_NaCa -0.37 | 0.473 |
| v4 | 25.7 | C_Ks -0.64, C_NaK -0.45, C_to +0.39 | 0.377 |
| v5 | 19.7 | C_NaCa -0.71, C_K1 -0.43, C_Kr -0.36 | 0.275 |
| v6 | 14.3 | C_to +0.89, C_CaL +0.30, C_Ks +0.22 | 0.043 |
| v7 | 6.05 | C_NaK +0.55, C_pK +0.51, C_Kr -0.40 | 0.077 |
| v8 | 3.38 | C_Kr -0.80, C_Ks +0.47, C_pK -0.22 | 0.058 |
| v9 | 1.33 | C_pK -0.69, C_bCa -0.43, C_NaK +0.39 | 0.107 |
| v10 | 0.824 | C_bCa +0.75, C_pK -0.46, C_pCa +0.33 | 0.058 |
| v11 | 0.0371 | C_pCa +0.91, C_bCa -0.26, C_bNa -0.22 | 0.069 |
| v12 | 0.00561 | C_bNa -0.92, C_bCa +0.37 | 0.026 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.88 | 0.88 |
| C_to | 0.44 | 0.43 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.76 | 0.68 |
| C_pK | 0.07 | 0.06 |
| C_NaK | 0.61 | 0.60 |
| C_Kr | 0.43 | 0.24 |
| C_NaCa | 0.88 | 0.53 |
| C_K1 | 0.96 | 0.86 |
| C_bCa | 0.19 | 0.13 |
| C_pCa | 0.10 | 0.10 |
| C_bNa | 0.07 | 0.04 |
| D | 0.47 | 0.47 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 458 | C_Na +1.00 | 0.579 | 0.629 |
| v1 | 86 | C_CaL -0.70, C_to +0.50, C_NaK +0.30 | 1.148 | 1.133 |
| v2 | 73 | C_K1 +0.73, C_NaCa -0.47, C_to -0.32 | 0.458 | 0.574 |
| v3 | 41 | C_to +0.68, C_Ks -0.45, C_NaK -0.37 | 0.655 | 0.635 |
| v4 | 19.8 | C_NaCa +0.72, C_K1 +0.43, C_Kr +0.37 | 0.250 | 0.263 |
| v5 | 13.2 | C_Ks -0.59, C_CaL -0.50, C_to -0.39 | 0.117 | 0.119 |
| v6 | 4.12 | C_Kr -0.61, C_pK -0.55, C_Ks +0.41 | 0.060 | 0.054 |
| v7 | 3.14 | C_NaK -0.66, C_Kr +0.52, C_NaCa -0.36 | 0.056 | 0.060 |
| v8 | 2.06 | C_pK +0.80, C_Ks +0.37, C_NaK -0.34 | 0.042 | 0.050 |
| v9 | 0.904 | C_bCa -0.85, C_pCa -0.37, C_bNa -0.30 | 0.090 | 0.092 |
| v10 | 0.0964 | C_pCa +0.91, C_bCa -0.29, C_NaK -0.20 | 0.073 | 0.075 |
| v11 | 0.00535 | C_bNa -0.93, C_bCa +0.36 | 0.020 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.100 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.90 | 0.90 | 0.90 | 0.90 |
| C_CaL | 0.82 | 0.82 | 0.82 | 0.82 |
| C_Ks | 0.48 | 0.48 | 0.59 | 0.48 |
| C_pK | 0.07 | 0.07 | 0.07 | 0.07 |
| C_NaK | 0.51 | 0.51 | 0.53 | 0.51 |
| C_Kr | 0.21 | 0.21 | 0.42 | 0.21 |
| C_NaCa | 0.51 | 0.51 | 0.88 | 0.51 |
| C_K1 | 0.83 | 0.83 | 0.94 | 0.83 |
| C_bCa | 0.12 | 0.12 | 0.18 | 0.12 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 | 0.07 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

