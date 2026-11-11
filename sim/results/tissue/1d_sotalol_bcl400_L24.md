# 1D: Sotalol I (BCL 400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12250 rows.

Measured cell: activation 199.8 ms after the stimulus, dV/dt_max 213 mV/ms, APD30/50/80/90 200.9, 225.2, 245.0, 251.5 ms. 0D cell: activation 1.0 ms, APD90 253.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.7, 49.55, 30.67, 23.06, 9.198 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 667 | C_Na +0.91, D -0.42 | 0.499 |
| v1 | 290 | D +0.91, C_Na +0.42 | 0.156 |
| v2 | 94.2 | C_CaL -0.87, C_NaK +0.32, C_to +0.26 | 1.223 |
| v3 | 65.3 | C_K1 +0.68, C_NaCa -0.58, C_NaK +0.28 | 0.337 |
| v4 | 34.7 | C_to +0.76, C_Ks -0.48, C_NaK -0.31 | 0.387 |
| v5 | 20.2 | C_Ks -0.57, C_Kr -0.45, C_NaCa -0.43 | 0.264 |
| v6 | 19 | C_K1 +0.54, C_to -0.44, C_NaK -0.42 | 0.067 |
| v7 | 9.4 | C_pK -0.73, C_NaK -0.43, C_NaCa -0.35 | 0.072 |
| v8 | 4.14 | C_Kr -0.78, C_NaCa +0.34, C_K1 +0.29 | 0.089 |
| v9 | 2.45 | C_pK -0.58, C_NaK +0.49, C_Ks -0.48 | 0.056 |
| v10 | 1.42 | C_bCa -0.83, C_pCa -0.34, C_bNa -0.29 | 0.040 |
| v11 | 0.0617 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.21 | 0.059 |
| v12 | 0.00597 | C_bNa +0.94, C_bCa -0.35 | 0.019 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.89 | 0.80 |
| C_CaL | 0.93 | 0.87 |
| C_Ks | 0.76 | 0.50 |
| C_pK | 0.18 | 0.12 |
| C_NaK | 0.53 | 0.44 |
| C_Kr | 0.50 | 0.17 |
| C_NaCa | 0.73 | 0.14 |
| C_K1 | 0.78 | 0.28 |
| C_bCa | 0.17 | 0.06 |
| C_pCa | 0.09 | 0.07 |
| C_bNa | 0.06 | 0.02 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 569 | C_Na +1.00 | 0.560 | 0.539 |
| v1 | 111 | C_CaL -0.70, C_to +0.68, C_NaK +0.18 | 0.918 | 0.896 |
| v2 | 68.5 | C_K1 +0.58, C_NaCa -0.52, C_NaK +0.41 | 0.712 | 0.675 |
| v3 | 51.6 | C_to -0.57, C_CaL -0.48, C_K1 -0.46 | 0.591 | 0.582 |
| v4 | 20.6 | C_Ks +0.60, C_Kr +0.48, C_NaCa +0.47 | 0.239 | 0.280 |
| v5 | 16.5 | C_K1 -0.51, C_Ks +0.49, C_NaCa -0.43 | 0.072 | 0.055 |
| v6 | 8.24 | C_pK +0.87, C_CaL +0.29, C_NaK +0.28 | 0.061 | 0.054 |
| v7 | 4.15 | C_Kr +0.79, C_NaCa -0.33, C_Ks -0.29 | 0.082 | 0.081 |
| v8 | 3.06 | C_NaK +0.67, C_Ks -0.42, C_pK -0.38 | 0.058 | 0.077 |
| v9 | 1.09 | C_bCa +0.81, C_pCa +0.37, C_bNa +0.29 | 0.056 | 0.065 |
| v10 | 0.134 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.21 | 0.054 | 0.054 |
| v11 | 0.00667 | C_bNa +0.93, C_bCa -0.35 | 0.015 | 0.031 |
| v12 | -0 | D +1.00 | 0.000 | 0.117 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.85 | 0.85 | 0.87 | 0.85 |
| C_Ks | 0.38 | 0.38 | 0.71 | 0.38 |
| C_pK | 0.14 | 0.14 | 0.21 | 0.14 |
| C_NaK | 0.49 | 0.49 | 0.50 | 0.49 |
| C_Kr | 0.19 | 0.19 | 0.51 | 0.19 |
| C_NaCa | 0.58 | 0.58 | 0.75 | 0.58 |
| C_K1 | 0.74 | 0.74 | 0.81 | 0.74 |
| C_bCa | 0.14 | 0.14 | 0.18 | 0.14 |
| C_pCa | 0.08 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.05 | 0.05 | 0.07 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

