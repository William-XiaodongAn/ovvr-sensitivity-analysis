# 1D: test3(none) (BCL 325 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl325_L24.npz), 20 beats, beat 21; A has 10375 rows.

Measured cell: activation 230.2 ms after the stimulus, dV/dt_max 141 mV/ms, APD30/50/80/90 177.1, 197.9, 215.6, 222.1 ms. 0D cell: activation 1.0 ms, APD90 224.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 213.1, 46.68, 35.46, 20.71, 9.355 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 550 | C_Na +0.89, D -0.46 | 0.554 |
| v1 | 233 | D +0.89, C_Na +0.46 | 0.216 |
| v2 | 100 | C_CaL -0.86, C_NaK +0.35, C_Kr +0.18 | 1.556 |
| v3 | 80.1 | C_NaCa +0.66, C_K1 -0.61, C_CaL -0.35 | 0.444 |
| v4 | 27.8 | C_Ks +0.62, C_to -0.47, C_NaK +0.41 | 0.397 |
| v5 | 19.5 | C_Kr +0.54, C_NaCa +0.52, C_K1 +0.50 | 0.204 |
| v6 | 17.6 | C_to +0.80, C_NaK +0.38, C_CaL +0.28 | 0.059 |
| v7 | 8.91 | C_pK -0.51, C_NaK -0.48, C_NaCa -0.43 | 0.120 |
| v8 | 4.86 | C_Kr +0.63, C_Ks -0.50, C_pK +0.44 | 0.116 |
| v9 | 2.04 | C_pK -0.63, C_Ks -0.45, C_NaK +0.40 | 0.080 |
| v10 | 1.06 | C_bCa +0.78, C_pK -0.37, C_pCa +0.34 | 0.043 |
| v11 | 0.0522 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.20 | 0.075 |
| v12 | 0.00691 | C_bNa -0.94, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.49 | 0.49 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.64 | 0.64 |
| C_pK | 0.07 | 0.07 |
| C_NaK | 0.57 | 0.57 |
| C_Kr | 0.40 | 0.40 |
| C_NaCa | 0.69 | 0.69 |
| C_K1 | 0.67 | 0.67 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 |
| D | 0.46 | 0.46 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 454 | C_Na +1.00 | 0.533 | 0.616 |
| v1 | 104 | C_CaL -0.80, C_to +0.45, C_NaK +0.29 | 1.344 | 1.405 |
| v2 | 78.9 | C_NaCa -0.64, C_K1 +0.62, C_NaK +0.25 | 0.421 | 0.526 |
| v3 | 46.3 | C_to +0.76, C_Ks -0.39, C_NaK -0.32 | 0.572 | 0.591 |
| v4 | 20.9 | C_Kr -0.63, C_NaCa -0.50, C_Ks -0.38 | 0.223 | 0.237 |
| v5 | 14.2 | C_K1 -0.51, C_Ks +0.51, C_NaCa -0.37 | 0.135 | 0.156 |
| v6 | 5.82 | C_Kr -0.67, C_Ks +0.38, C_K1 +0.36 | 0.122 | 0.132 |
| v7 | 4.76 | C_NaK -0.67, C_pK -0.52, C_CaL -0.32 | 0.045 | 0.047 |
| v8 | 2.77 | C_pK +0.75, C_Ks +0.47, C_NaK -0.37 | 0.052 | 0.086 |
| v9 | 1.1 | C_bCa +0.87, C_pCa +0.33, C_bNa +0.30 | 0.076 | 0.077 |
| v10 | 0.0813 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.19 | 0.068 | 0.071 |
| v11 | 0.00652 | C_bNa -0.93, C_bCa +0.35 | 0.019 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.101 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.42 | 0.42 | 0.42 | 0.42 |
| C_pK | 0.09 | 0.09 | 0.09 | 0.09 |
| C_NaK | 0.49 | 0.49 | 0.49 | 0.49 |
| C_Kr | 0.27 | 0.27 | 0.27 | 0.27 |
| C_NaCa | 0.66 | 0.66 | 0.66 | 0.66 |
| C_K1 | 0.68 | 0.68 | 0.68 | 0.68 |
| C_bCa | 0.11 | 0.11 | 0.11 | 0.11 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

