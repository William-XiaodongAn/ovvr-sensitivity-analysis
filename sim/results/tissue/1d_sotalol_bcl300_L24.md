# 1D: Sotalol I (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl300_L24.npz), 20 beats, beat 21; A has 7992 rows.

Measured cell: activation -70.3 ms after the stimulus, dV/dt_max 145 mV/ms, APD30/50/80/90 169.8, 192.3, 211.3, 217.8 ms. 0D cell: activation 1.0 ms, APD90 218.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 217.8, 38.49, 32.7, 18.34, 8.856 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 563 | C_Na +0.88, D -0.47 | 0.562 |
| v1 | 237 | D +0.88, C_Na +0.47 | 0.298 |
| v2 | 77.2 | C_CaL -0.85, C_NaK +0.36, C_Ks +0.22 | inf |
| v3 | 55.4 | C_K1 -0.74, C_NaCa +0.51, C_CaL -0.34 | 0.586 |
| v4 | 25.1 | C_Ks +0.67, C_NaK +0.42, C_to -0.41 | 0.347 |
| v5 | 15.7 | C_NaCa -0.67, C_K1 -0.47, C_Kr -0.38 | 0.228 |
| v6 | 14.2 | C_to -0.88, C_CaL -0.30, C_Ks -0.25 | 0.048 |
| v7 | 5.84 | C_NaK -0.54, C_pK -0.52, C_NaCa -0.40 | 0.074 |
| v8 | 3.22 | C_Kr -0.81, C_Ks +0.45, C_K1 +0.23 | 0.060 |
| v9 | 1.23 | C_pK -0.73, C_NaK +0.42, C_bCa -0.33 | 0.096 |
| v10 | 0.788 | C_bCa +0.80, C_pK -0.38, C_pCa +0.34 | 0.069 |
| v11 | 0.0358 | C_pCa +0.91, C_bCa -0.26, C_bNa -0.22 | 0.064 |
| v12 | 0.00533 | C_bNa +0.92, C_bCa -0.37 | 0.024 |

S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 1.00 | 0.88 |
| C_to | 0.44 | 0.17 |
| C_CaL | 0.95 | 0.91 |
| C_Ks | 0.71 | 0.22 |
| C_pK | 0.06 | 0.05 |
| C_NaK | 0.58 | 0.41 |
| C_Kr | 0.25 | 0.20 |
| C_NaCa | 0.53 | 0.53 |
| C_K1 | 0.83 | 0.76 |
| C_bCa | 0.13 | 0.12 |
| C_pCa | 0.10 | 0.06 |
| C_bNa | 0.04 | 0.04 |
| D | 1.00 | 0.47 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 458 | C_Na +1.00 | 0.579 | 0.698 |
| v1 | 86 | C_CaL -0.70, C_to +0.50, C_NaK +0.30 | 1.148 | 1.106 |
| v2 | 73 | C_K1 +0.73, C_NaCa -0.47, C_to -0.32 | 0.458 | 0.574 |
| v3 | 41 | C_to +0.68, C_Ks -0.45, C_NaK -0.37 | 0.655 | 0.592 |
| v4 | 19.8 | C_NaCa +0.72, C_K1 +0.43, C_Kr +0.37 | 0.250 | 0.238 |
| v5 | 13.2 | C_Ks -0.59, C_CaL -0.50, C_to -0.39 | 0.117 | 0.118 |
| v6 | 4.12 | C_Kr -0.61, C_pK -0.55, C_Ks +0.41 | 0.060 | 0.052 |
| v7 | 3.14 | C_NaK -0.66, C_Kr +0.52, C_NaCa -0.36 | 0.056 | 0.059 |
| v8 | 2.06 | C_pK +0.80, C_Ks +0.37, C_NaK -0.34 | 0.042 | 0.049 |
| v9 | 0.904 | C_bCa -0.85, C_pCa -0.37, C_bNa -0.30 | 0.090 | 0.088 |
| v10 | 0.0964 | C_pCa +0.91, C_bCa -0.29, C_NaK -0.20 | 0.073 | 0.070 |
| v11 | 0.00535 | C_bNa -0.93, C_bCa +0.36 | 0.020 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.188 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.90 | 0.90 | 0.90 | 0.90 |
| C_CaL | 0.82 | 0.82 | 0.82 | 0.82 |
| C_Ks | 0.48 | 0.48 | 0.48 | 0.48 |
| C_pK | 0.07 | 0.07 | 0.07 | 0.07 |
| C_NaK | 0.51 | 0.51 | 0.51 | 0.51 |
| C_Kr | 0.21 | 0.21 | 0.21 | 0.21 |
| C_NaCa | 0.51 | 0.51 | 0.51 | 0.51 |
| C_K1 | 0.83 | 0.83 | 0.83 | 0.83 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

