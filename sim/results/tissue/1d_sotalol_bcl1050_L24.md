# 1D: Sotalol I (BCL 1050 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1050_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.6 ms after the stimulus, dV/dt_max 305 mV/ms, APD30/50/80/90 249.6, 275.6, 295.7, 301.8 ms. 0D cell: activation 1.0 ms, APD90 302.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 257, 69.08, 35.39, 21.73, 13.86 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 786 | C_Na +0.92, D -0.38 | 0.481 |
| v1 | 348 | D +0.92, C_Na +0.38 | 0.131 |
| v2 | 140 | C_CaL -0.88, C_to +0.39, C_NaK +0.17 | 0.969 |
| v3 | 61.3 | C_to -0.73, C_Ks +0.41, C_NaK +0.34 | 0.602 |
| v4 | 47.5 | C_K1 +0.78, C_NaCa -0.40, C_to +0.33 | 0.151 |
| v5 | 29.8 | C_Ks +0.77, C_pK -0.49, C_to +0.26 | 0.543 |
| v6 | 17.4 | C_NaCa -0.52, C_NaK +0.49, C_K1 -0.47 | 0.121 |
| v7 | 15.2 | C_pK -0.71, C_NaCa -0.38, C_CaL -0.32 | 0.035 |
| v8 | 4.35 | C_Kr -0.80, C_NaCa +0.40, C_K1 +0.30 | 0.045 |
| v9 | 3.57 | C_NaK -0.60, C_NaCa -0.47, C_Ks +0.37 | 0.057 |
| v10 | 1.61 | C_bCa +0.80, C_NaK +0.35, C_pCa +0.32 | 0.055 |
| v11 | 0.0955 | C_pCa -0.94, C_bCa +0.22, C_NaK +0.21 | 0.042 |
| v12 | 0.00744 | C_bNa -0.93, C_bCa +0.35 | 0.023 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.38 | 0.38 |
| C_Kr | 0.27 | 0.27 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.26 | 0.26 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 696 | C_Na +1.00 | 0.553 | 0.505 |
| v1 | 155 | C_CaL +0.74, C_to -0.63 | 0.889 | 0.819 |
| v2 | 79.1 | C_to -0.71, C_CaL -0.46, C_Ks +0.36 | 0.744 | 0.704 |
| v3 | 48.6 | C_K1 +0.81, C_NaCa -0.41, C_NaK +0.22 | 0.172 | 0.179 |
| v4 | 31 | C_Ks -0.80, C_pK +0.49, C_Kr -0.19 | 0.559 | 0.564 |
| v5 | 16.7 | C_NaCa +0.62, C_K1 +0.47, C_NaK -0.42 | 0.102 | 0.121 |
| v6 | 15.8 | C_pK -0.78, C_CaL -0.40, C_Ks -0.28 | 0.031 | 0.036 |
| v7 | 4.84 | C_Kr -0.87, C_K1 +0.31, C_Ks +0.27 | 0.049 | 0.039 |
| v8 | 3.58 | C_NaK -0.63, C_NaCa -0.58, C_bCa +0.35 | 0.063 | 0.070 |
| v9 | 1.2 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.31 | 0.051 | 0.053 |
| v10 | 0.147 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.033 | 0.033 |
| v11 | 0.00845 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.075 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.23 | 0.23 | 0.23 | 0.23 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

