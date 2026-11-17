# 1D: test1(cisapride) (BCL 1175 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1175_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.5 ms after the stimulus, dV/dt_max 299 mV/ms, APD30/50/80/90 266.7, 295.3, 317.1, 323.7 ms. 0D cell: activation 0.9 ms, APD90 323.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.4, 77.7, 40.15, 22.71, 17.64 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 772 | C_Na +0.92, D -0.38 | 0.480 |
| v1 | 344 | D +0.92, C_Na +0.38 | 0.134 |
| v2 | 164 | C_CaL -0.89, C_to +0.33, C_pK +0.18 | 1.002 |
| v3 | 70.4 | C_to -0.79, C_Ks +0.45, C_NaK +0.28 | 0.548 |
| v4 | 50.5 | C_K1 +0.78, C_NaCa -0.44, C_to +0.24 | 0.176 |
| v5 | 38.2 | C_Ks +0.76, C_pK -0.54, C_to +0.24 | 0.610 |
| v6 | 21.5 | C_pK +0.67, C_CaL +0.39, C_to +0.39 | 0.054 |
| v7 | 16.2 | C_NaCa +0.64, C_K1 +0.47, C_NaK -0.33 | 0.134 |
| v8 | 4.43 | C_NaCa +0.58, C_NaK +0.51, C_Kr -0.47 | 0.066 |
| v9 | 3.85 | C_Kr -0.78, C_NaK -0.39, C_Ks +0.31 | 0.033 |
| v10 | 1.65 | C_bCa +0.78, C_NaK +0.37, C_pCa +0.36 | 0.059 |
| v11 | 0.0811 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.039 |
| v12 | 0.0072 | C_bNa -0.94, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.15 | 0.15 |
| C_NaCa | 0.15 | 0.15 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 682 | C_Na +1.00 | 0.532 | 0.503 |
| v1 | 174 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.933 | 0.875 |
| v2 | 89.8 | C_to -0.77, C_Ks +0.39, C_CaL -0.34 | 0.666 | 0.629 |
| v3 | 50.8 | C_K1 +0.79, C_NaCa -0.44, C_NaK +0.24 | 0.237 | 0.231 |
| v4 | 39.5 | C_Ks -0.77, C_pK +0.57, C_K1 +0.19 | 0.616 | 0.622 |
| v5 | 16.2 | C_NaCa +0.65, C_K1 +0.49, C_NaK -0.37 | 0.128 | 0.142 |
| v6 | 14.7 | C_pK -0.70, C_CaL -0.45, C_Ks -0.36 | 0.030 | 0.031 |
| v7 | 4.43 | C_Kr -0.67, C_NaCa +0.49, C_NaK +0.37 | 0.068 | 0.065 |
| v8 | 4.2 | C_Kr -0.62, C_NaK -0.54, C_NaCa -0.36 | 0.052 | 0.059 |
| v9 | 1.05 | C_bCa -0.76, C_NaK -0.45, C_pCa -0.32 | 0.049 | 0.049 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.035 | 0.037 |
| v11 | 0.00851 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.075 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.12 | 0.12 | 0.12 | 0.12 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

