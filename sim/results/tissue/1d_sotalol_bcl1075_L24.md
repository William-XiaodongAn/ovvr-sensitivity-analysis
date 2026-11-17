# 1D: Sotalol I (BCL 1075 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1075_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.3 ms after the stimulus, dV/dt_max 304 mV/ms, APD30/50/80/90 250.1, 276.1, 296.2, 302.2 ms. 0D cell: activation 1.0 ms, APD90 302.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 258.6, 69.35, 35.51, 21.62, 13.95 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 788 | C_Na +0.92, D -0.38 | 0.475 |
| v1 | 349 | D +0.92, C_Na +0.38 | 0.125 |
| v2 | 141 | C_CaL -0.88, C_to +0.40, C_NaK +0.16 | 0.948 |
| v3 | 61.5 | C_to -0.74, C_Ks +0.42, C_NaK +0.34 | 0.592 |
| v4 | 47.3 | C_K1 +0.78, C_NaCa -0.39, C_to +0.31 | 0.136 |
| v5 | 30 | C_Ks +0.77, C_pK -0.50, C_to +0.26 | 0.549 |
| v6 | 17.2 | C_NaCa -0.53, C_NaK +0.49, C_K1 -0.47 | 0.117 |
| v7 | 15.1 | C_pK -0.71, C_NaCa -0.37, C_CaL -0.33 | 0.037 |
| v8 | 4.32 | C_Kr -0.81, C_NaCa +0.38, C_K1 +0.30 | 0.037 |
| v9 | 3.53 | C_NaK -0.61, C_NaCa -0.49, C_Ks +0.36 | 0.062 |
| v10 | 1.59 | C_bCa +0.80, C_NaK +0.36, C_pCa +0.32 | 0.051 |
| v11 | 0.0961 | C_pCa -0.94, C_bCa +0.21, C_NaK +0.21 | 0.040 |
| v12 | 0.00739 | C_bNa -0.93, C_bCa +0.35 | 0.018 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.56 | 0.56 |
| C_NaK | 0.37 | 0.37 |
| C_Kr | 0.26 | 0.26 |
| C_NaCa | 0.17 | 0.17 |
| C_K1 | 0.26 | 0.26 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 698 | C_Na +1.00 | 0.553 | 0.501 |
| v1 | 155 | C_CaL +0.74, C_to -0.63 | 0.883 | 0.829 |
| v2 | 79.4 | C_to -0.71, C_CaL -0.46, C_Ks +0.36 | 0.741 | 0.704 |
| v3 | 48.4 | C_K1 +0.81, C_NaCa -0.40, C_NaK +0.22 | 0.179 | 0.172 |
| v4 | 31.2 | C_Ks -0.80, C_pK +0.49, C_Kr -0.18 | 0.561 | 0.574 |
| v5 | 16.7 | C_NaCa +0.60, C_K1 +0.47, C_NaK -0.44 | 0.101 | 0.115 |
| v6 | 16 | C_pK -0.78, C_CaL -0.39, C_Ks -0.27 | 0.038 | 0.039 |
| v7 | 4.84 | C_Kr -0.87, C_K1 +0.31, C_Ks +0.27 | 0.046 | 0.026 |
| v8 | 3.53 | C_NaK -0.63, C_NaCa -0.58, C_bCa +0.35 | 0.061 | 0.062 |
| v9 | 1.19 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.31 | 0.051 | 0.060 |
| v10 | 0.146 | C_pCa +0.94, C_bCa -0.20, C_NaK -0.20 | 0.031 | 0.035 |
| v11 | 0.00845 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.22 | 0.22 | 0.22 | 0.22 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

