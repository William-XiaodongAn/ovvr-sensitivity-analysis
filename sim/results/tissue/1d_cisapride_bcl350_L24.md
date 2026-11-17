# 1D: test1(cisapride) (BCL 350 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl350_L24.npz), 20 beats, beat 21; A has 11000 rows.

Measured cell: activation 228.6 ms after the stimulus, dV/dt_max 143 mV/ms, APD30/50/80/90 196.0, 221.6, 243.2, 250.4 ms. 0D cell: activation 1.0 ms, APD90 252.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 215.4, 46.76, 34.96, 22.41, 8.771 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 553 | C_Na +0.89, D -0.46 | 0.558 |
| v1 | 235 | D +0.89, C_Na +0.46 | 0.211 |
| v2 | 99.4 | C_CaL -0.85, C_NaK +0.35, C_Ks +0.21 | 1.470 |
| v3 | 77.5 | C_K1 -0.67, C_NaCa +0.61, C_CaL -0.35 | 0.506 |
| v4 | 31.2 | C_Ks +0.71, C_to -0.46, C_NaK +0.39 | 0.378 |
| v5 | 18.9 | C_to -0.86, C_Ks -0.31, C_CaL -0.29 | 0.065 |
| v6 | 18 | C_K1 +0.60, C_NaCa +0.59, C_Kr +0.33 | 0.283 |
| v7 | 9.47 | C_pK -0.73, C_NaK -0.43, C_NaCa -0.35 | 0.096 |
| v8 | 3.75 | C_Kr +0.87, C_K1 -0.25, C_pK +0.24 | 0.102 |
| v9 | 2.22 | C_pK +0.57, C_NaK -0.56, C_Ks +0.42 | 0.102 |
| v10 | 1.18 | C_bCa -0.83, C_pCa -0.36, C_bNa -0.29 | 0.058 |
| v11 | 0.0546 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.21 | 0.076 |
| v12 | 0.0068 | C_bNa -0.94, C_bCa +0.35 | 0.021 |

S (δ = 0.25) = [1, 5, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.49 | 0.49 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.78 | 0.74 |
| C_pK | 0.16 | 0.09 |
| C_NaK | 0.61 | 0.55 |
| C_Kr | 0.38 | 0.19 |
| C_NaCa | 0.87 | 0.64 |
| C_K1 | 0.95 | 0.74 |
| C_bCa | 0.17 | 0.11 |
| C_pCa | 0.11 | 0.09 |
| C_bNa | 0.06 | 0.04 |
| D | 0.46 | 0.46 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 459 | C_Na +1.00 | 0.534 | 0.615 |
| v1 | 105 | C_CaL -0.79, C_to +0.47, C_NaK +0.28 | 1.239 | 1.302 |
| v2 | 77.7 | C_K1 +0.68, C_NaCa -0.59, C_to -0.26 | 0.552 | 0.645 |
| v3 | 50 | C_to -0.72, C_Ks +0.47, C_NaK +0.29 | 0.548 | 0.560 |
| v4 | 19.5 | C_Ks -0.62, C_NaCa -0.45, C_Kr -0.37 | 0.256 | 0.261 |
| v5 | 15.7 | C_K1 +0.51, C_NaCa +0.50, C_Ks -0.40 | 0.167 | 0.190 |
| v6 | 5.46 | C_pK +0.77, C_NaK +0.36, C_Kr +0.35 | 0.079 | 0.081 |
| v7 | 3.89 | C_Kr +0.68, C_NaK -0.55, C_NaCa -0.35 | 0.090 | 0.107 |
| v8 | 3.07 | C_pK -0.53, C_NaK +0.50, C_Kr +0.48 | 0.054 | 0.082 |
| v9 | 1.1 | C_bCa +0.86, C_pCa +0.34, C_bNa +0.30 | 0.082 | 0.083 |
| v10 | 0.0813 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.070 | 0.073 |
| v11 | 0.00644 | C_bNa +0.93, C_bCa -0.35 | 0.018 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.104 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.90 | 0.92 | 0.90 |
| C_CaL | 0.87 | 0.84 | 0.87 | 0.84 |
| C_Ks | 0.80 | 0.50 | 0.80 | 0.50 |
| C_pK | 0.24 | 0.12 | 0.24 | 0.12 |
| C_NaK | 0.49 | 0.48 | 0.49 | 0.48 |
| C_Kr | 0.40 | 0.15 | 0.40 | 0.15 |
| C_NaCa | 0.76 | 0.61 | 0.76 | 0.61 |
| C_K1 | 0.83 | 0.75 | 0.83 | 0.75 |
| C_bCa | 0.13 | 0.11 | 0.13 | 0.11 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

