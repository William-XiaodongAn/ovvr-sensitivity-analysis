# 1D: test1(cisapride) (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 8757 rows.

Measured cell: activation -39.7 ms after the stimulus, dV/dt_max 98 mV/ms, APD30/50/80/90 176.0, 200.2, 221.1, 228.4 ms. 0D cell: activation 1.0 ms, APD90 230.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 176.2, 41.34, 34.8, 17.99, 8.596 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 473 | C_Na +0.87, D -0.49 | 0.738 |
| v1 | 195 | D +0.87, C_Na +0.49 | 0.400 |
| v2 | 90.1 | C_CaL -0.83, C_NaK +0.37, C_Ks +0.24 | inf |
| v3 | 68.9 | C_K1 -0.68, C_NaCa +0.59, C_CaL -0.38 | inf |
| v4 | 27.3 | C_Ks +0.75, C_NaK +0.42, C_CaL +0.35 | 0.377 |
| v5 | 16 | C_NaCa -0.65, C_K1 -0.59, C_Kr -0.32 | 0.510 |
| v6 | 12.6 | C_to +0.95, C_NaK +0.21, C_CaL +0.19 | 0.020 |
| v7 | 6.6 | C_pK -0.62, C_NaK -0.50, C_NaCa -0.33 | 0.140 |
| v8 | 3.39 | C_Kr +0.88, C_Ks -0.35, C_K1 -0.22 | 0.064 |
| v9 | 1.41 | C_pK +0.65, C_NaK -0.47, C_bCa +0.40 | 0.165 |
| v10 | 0.761 | C_bCa +0.77, C_pK -0.40, C_pCa +0.36 | 0.058 |
| v11 | 0.0432 | C_pCa -0.91, C_bCa +0.31, C_NaK +0.22 | 0.108 |
| v12 | 0.00729 | C_bNa -0.94, C_bCa +0.34 | 0.025 |

S (δ = 0.25) = [6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 1.00 | 1.00 |
| C_to | 0.24 | 0.24 |
| C_CaL | 0.98 | 0.98 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.10 | 0.10 |
| C_NaK | 0.61 | 0.61 |
| C_Kr | 0.37 | 0.37 |
| C_NaCa | 0.90 | 0.90 |
| C_K1 | 0.96 | 0.96 |
| C_bCa | 0.15 | 0.15 |
| C_pCa | 0.11 | 0.11 |
| C_bNa | 0.05 | 0.05 |
| D | 1.00 | 1.00 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 384 | C_Na +1.00 | 0.541 | inf |
| v1 | 92.4 | C_CaL -0.69, C_NaK +0.36, C_K1 +0.35 | inf | inf |
| v2 | 77.9 | C_K1 -0.68, C_CaL -0.47, C_NaCa +0.46 | 0.463 | 2.285 |
| v3 | 40.2 | C_to -0.73, C_Ks +0.53, C_NaK +0.32 | 0.514 | 0.613 |
| v4 | 19.2 | C_NaCa +0.68, C_K1 +0.45, C_Ks +0.42 | 0.287 | 0.362 |
| v5 | 14.7 | C_to -0.52, C_Ks -0.51, C_CaL -0.47 | 0.173 | 0.268 |
| v6 | 4.97 | C_NaK +0.65, C_Kr -0.46, C_pK +0.37 | 0.055 | 0.095 |
| v7 | 4.22 | C_Kr +0.79, C_Ks -0.37, C_pK +0.33 | 0.058 | 0.053 |
| v8 | 2.1 | C_pK -0.83, C_NaK +0.41, C_Ks -0.29 | 0.096 | 0.151 |
| v9 | 0.889 | C_bCa -0.88, C_pCa -0.31, C_bNa -0.31 | 0.100 | 0.112 |
| v10 | 0.0545 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.19 | 0.084 | 0.103 |
| v11 | 0.00616 | C_bNa -0.93, C_bCa +0.36 | 0.023 | 0.029 |
| v12 | -0 | D +1.00 | 0.000 | 0.235 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.84 | 0.83 | 0.99 | 0.83 |
| C_CaL | 0.85 | 0.84 | 0.97 | 0.84 |
| C_Ks | 0.72 | 0.58 | 0.88 | 0.58 |
| C_pK | 0.09 | 0.07 | 0.20 | 0.07 |
| C_NaK | 0.50 | 0.49 | 0.53 | 0.49 |
| C_Kr | 0.38 | 0.18 | 0.40 | 0.18 |
| C_NaCa | 0.88 | 0.55 | 0.92 | 0.55 |
| C_K1 | 0.93 | 0.81 | 0.97 | 0.81 |
| C_bCa | 0.15 | 0.10 | 0.17 | 0.10 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.05 | 0.04 | 0.06 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

