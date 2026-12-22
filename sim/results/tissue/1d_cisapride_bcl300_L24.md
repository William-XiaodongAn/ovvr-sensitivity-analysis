# 1D: test1(cisapride) (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl300_L24.npz), 20 beats, beat 21; A has 9750 rows.

Measured cell: activation 259.9 ms after the stimulus, dV/dt_max 98 mV/ms, APD30/50/80/90 176.0, 200.1, 221.1, 228.3 ms. 0D cell: activation 1.0 ms, APD90 230.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 176.2, 41.34, 34.8, 17.99, 8.596 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 474 | C_Na +0.87, D -0.49 | 0.620 |
| v1 | 196 | D +0.87, C_Na +0.49 | 0.268 |
| v2 | 93.4 | C_CaL -0.66, C_K1 +0.43, C_NaK +0.39 | inf |
| v3 | 79.3 | C_CaL +0.62, C_K1 +0.62, C_NaCa -0.44 | 0.497 |
| v4 | 28.1 | C_Ks -0.73, C_NaK -0.44, C_CaL -0.36 | 0.354 |
| v5 | 19 | C_NaCa -0.70, C_K1 -0.52, C_Kr -0.31 | 0.363 |
| v6 | 12.7 | C_to +0.95, C_NaK +0.22, C_CaL +0.19 | 0.030 |
| v7 | 6.76 | C_pK +0.61, C_NaK +0.50, C_Kr -0.34 | 0.123 |
| v8 | 3.81 | C_Kr +0.86, C_Ks -0.39, C_K1 -0.21 | 0.063 |
| v9 | 1.48 | C_pK -0.65, C_NaK +0.46, C_bCa -0.43 | 0.156 |
| v10 | 0.772 | C_bCa -0.76, C_pK +0.41, C_pCa -0.35 | 0.056 |
| v11 | 0.0435 | C_pCa -0.91, C_bCa +0.31, C_NaK +0.22 | 0.106 |
| v12 | 0.00758 | C_bNa -0.94, C_bCa +0.34 | 0.025 |

S (δ = 0.25) = [6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 1.00 | 0.87 |
| C_to | 0.23 | 0.10 |
| C_CaL | 0.98 | 0.91 |
| C_Ks | 0.83 | 0.25 |
| C_pK | 0.08 | 0.05 |
| C_NaK | 0.61 | 0.39 |
| C_Kr | 0.37 | 0.16 |
| C_NaCa | 0.91 | 0.57 |
| C_K1 | 0.97 | 0.76 |
| C_bCa | 0.15 | 0.09 |
| C_pCa | 0.11 | 0.06 |
| C_bNa | 0.05 | 0.03 |
| D | 1.00 | 0.49 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 384 | C_Na +1.00 | 0.541 | inf |
| v1 | 92.4 | C_CaL -0.69, C_NaK +0.36, C_K1 +0.35 | inf | inf |
| v2 | 77.9 | C_K1 -0.68, C_CaL -0.47, C_NaCa +0.46 | 0.463 | 2.336 |
| v3 | 40.2 | C_to -0.73, C_Ks +0.53, C_NaK +0.32 | 0.514 | 0.538 |
| v4 | 19.2 | C_NaCa +0.68, C_K1 +0.45, C_Ks +0.42 | 0.287 | 0.325 |
| v5 | 14.7 | C_to -0.52, C_Ks -0.51, C_CaL -0.47 | 0.173 | 0.224 |
| v6 | 4.97 | C_NaK +0.65, C_Kr -0.46, C_pK +0.37 | 0.055 | 0.090 |
| v7 | 4.22 | C_Kr +0.79, C_Ks -0.37, C_pK +0.33 | 0.058 | 0.054 |
| v8 | 2.1 | C_pK -0.83, C_NaK +0.41, C_Ks -0.29 | 0.096 | 0.146 |
| v9 | 0.889 | C_bCa -0.88, C_pCa -0.31, C_bNa -0.31 | 0.100 | 0.114 |
| v10 | 0.0545 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.19 | 0.084 | 0.100 |
| v11 | 0.00616 | C_bNa -0.93, C_bCa +0.36 | 0.023 | 0.029 |
| v12 | -0 | D +1.00 | 0.000 | 0.096 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.84 | 0.83 | 0.84 | 0.83 |
| C_CaL | 0.85 | 0.84 | 0.85 | 0.84 |
| C_Ks | 0.72 | 0.58 | 0.72 | 0.58 |
| C_pK | 0.09 | 0.07 | 0.09 | 0.07 |
| C_NaK | 0.50 | 0.49 | 0.50 | 0.49 |
| C_Kr | 0.38 | 0.18 | 0.38 | 0.18 |
| C_NaCa | 0.88 | 0.55 | 0.88 | 0.55 |
| C_K1 | 0.93 | 0.81 | 0.93 | 0.81 |
| C_bCa | 0.15 | 0.10 | 0.15 | 0.10 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

