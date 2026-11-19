# 1D: test3(none) (BCL 1350 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.1 ms after the stimulus, dV/dt_max 304 mV/ms, APD30/50/80/90 257.3, 281.5, 299.2, 304.7 ms. 0D cell: activation 1.0 ms, APD90 305.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255.3, 79.54, 40.01, 21.98, 16.71 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 784 | C_Na +0.93, D -0.38 | 0.474 |
| v1 | 349 | D +0.92, C_Na +0.38 | 0.135 |
| v2 | 169 | C_CaL -0.89, C_to +0.34, C_pK +0.18 | 1.039 |
| v3 | 71 | C_to -0.80, C_Ks +0.41, C_NaK +0.26 | 0.543 |
| v4 | 48.7 | C_K1 +0.73, C_NaCa -0.41, C_Kr +0.31 | 0.192 |
| v5 | 36.2 | C_Ks +0.74, C_pK -0.54, C_K1 -0.24 | 0.594 |
| v6 | 20 | C_pK +0.69, C_CaL +0.38, C_to +0.38 | 0.035 |
| v7 | 17.9 | C_NaCa +0.59, C_Kr +0.45, C_NaK -0.43 | 0.121 |
| v8 | 6.07 | C_Kr +0.74, C_K1 -0.46, C_NaCa -0.34 | 0.041 |
| v9 | 4.01 | C_NaK -0.62, C_NaCa -0.56, C_bCa +0.32 | 0.076 |
| v10 | 1.52 | C_bCa +0.79, C_NaK +0.41, C_pCa +0.33 | 0.052 |
| v11 | 0.0891 | C_pCa -0.94, C_bCa +0.22, C_NaK +0.21 | 0.041 |
| v12 | 0.00805 | C_bNa -0.93, C_bCa +0.35 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.93 | 0.93 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.30 | 0.30 |
| C_Kr | 0.27 | 0.27 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.27 | 0.27 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 695 | C_Na +1.00 | 0.529 | 0.498 |
| v1 | 178 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 0.986 | 0.941 |
| v2 | 89.5 | C_to -0.78, C_Ks +0.36, C_CaL -0.36 | 0.662 | 0.616 |
| v3 | 49.2 | C_K1 +0.74, C_NaCa -0.41, C_Kr +0.34 | 0.264 | 0.252 |
| v4 | 37.4 | C_Ks -0.74, C_pK +0.56, C_K1 +0.26 | 0.576 | 0.583 |
| v5 | 18.1 | C_NaCa -0.59, C_Kr -0.51, C_pK -0.37 | 0.108 | 0.128 |
| v6 | 15.2 | C_pK +0.60, C_CaL +0.41, C_NaK +0.34 | 0.028 | 0.036 |
| v7 | 6.68 | C_Kr -0.75, C_K1 +0.45, C_Ks +0.36 | 0.050 | 0.032 |
| v8 | 4.04 | C_NaK -0.63, C_NaCa -0.59, C_bCa +0.38 | 0.071 | 0.062 |
| v9 | 1.03 | C_bCa -0.76, C_NaK -0.49, C_pCa -0.29 | 0.051 | 0.063 |
| v10 | 0.136 | C_pCa +0.95, C_bCa -0.19, C_NaK -0.19 | 0.028 | 0.032 |
| v11 | 0.00917 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.90 | 0.88 | 0.90 | 0.88 |
| C_Ks | 0.84 | 0.83 | 0.84 | 0.83 |
| C_pK | 0.66 | 0.63 | 0.66 | 0.63 |
| C_NaK | 0.36 | 0.28 | 0.36 | 0.28 |
| C_Kr | 0.40 | 0.22 | 0.40 | 0.22 |
| C_NaCa | 0.44 | 0.17 | 0.44 | 0.17 |
| C_K1 | 0.79 | 0.27 | 0.79 | 0.27 |
| C_bCa | 0.16 | 0.07 | 0.16 | 0.07 |
| C_pCa | 0.05 | 0.04 | 0.05 | 0.04 |
| C_bNa | 0.06 | 0.02 | 0.06 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

