# 1D: Terfenadine I (BCL 1100 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1100_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.2 ms after the stimulus, dV/dt_max 293 mV/ms, APD30/50/80/90 263.4, 291.0, 312.0, 318.5 ms. 0D cell: activation 0.9 ms, APD90 319.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248.6, 76.94, 39.62, 23.16, 17.06 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 767 | C_Na +0.92, D -0.38 | 0.481 |
| v1 | 341 | D +0.92, C_Na +0.38 | 0.140 |
| v2 | 162 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.059 |
| v3 | 69.1 | C_to -0.79, C_Ks +0.43, C_NaK +0.29 | 0.534 |
| v4 | 51.5 | C_K1 +0.76, C_NaCa -0.46, C_to +0.27 | 0.155 |
| v5 | 37 | C_Ks +0.77, C_pK -0.53, C_to +0.24 | 0.606 |
| v6 | 21.5 | C_pK +0.67, C_CaL +0.39, C_NaK +0.38 | 0.060 |
| v7 | 16.7 | C_NaCa +0.63, C_K1 +0.47, C_Kr +0.35 | 0.134 |
| v8 | 4.89 | C_Kr -0.62, C_NaCa +0.53, C_NaK +0.42 | 0.068 |
| v9 | 4.2 | C_Kr -0.64, C_NaK -0.49, C_Ks +0.36 | 0.046 |
| v10 | 1.69 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.36 | 0.053 |
| v11 | 0.0771 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.046 |
| v12 | 0.00762 | C_bNa -0.94, C_bCa +0.34 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.34 | 0.34 |
| C_Kr | 0.19 | 0.19 |
| C_NaCa | 0.17 | 0.17 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 676 | C_Na +1.00 | 0.529 | 0.504 |
| v1 | 172 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.973 | 0.922 |
| v2 | 88.6 | C_to -0.77, C_Ks +0.38, C_CaL -0.34 | 0.668 | 0.631 |
| v3 | 51.8 | C_K1 +0.78, C_NaCa -0.46, C_NaK +0.23 | 0.201 | 0.190 |
| v4 | 38.2 | C_Ks -0.77, C_pK +0.57, C_K1 +0.16 | 0.605 | 0.612 |
| v5 | 16.7 | C_NaCa +0.63, C_K1 +0.49, C_NaK -0.36 | 0.128 | 0.137 |
| v6 | 14.3 | C_pK -0.69, C_CaL -0.45, C_Ks -0.35 | 0.023 | 0.021 |
| v7 | 4.98 | C_Kr -0.80, C_NaCa +0.37, C_K1 +0.29 | 0.058 | 0.044 |
| v8 | 4.53 | C_NaK -0.63, C_NaCa -0.47, C_Kr -0.38 | 0.075 | 0.071 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.32 | 0.050 | 0.053 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.037 | 0.038 |
| v11 | 0.00883 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.16 | 0.16 | 0.16 | 0.16 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

