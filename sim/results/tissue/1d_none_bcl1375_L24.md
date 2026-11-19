# 1D: test3(none) (BCL 1375 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.0 ms after the stimulus, dV/dt_max 307 mV/ms, APD30/50/80/90 257.4, 281.6, 299.3, 304.7 ms. 0D cell: activation 1.0 ms, APD90 305.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255.8, 79.67, 40.06, 21.92, 16.74 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 786 | C_Na +0.93, D -0.38 | 0.478 |
| v1 | 350 | D +0.92, C_Na +0.38 | 0.136 |
| v2 | 169 | C_CaL -0.89, C_to +0.35, C_pK +0.18 | 1.024 |
| v3 | 71.2 | C_to -0.80, C_Ks +0.41, C_NaK +0.26 | 0.555 |
| v4 | 48.5 | C_K1 +0.73, C_NaCa -0.41, C_Kr +0.32 | 0.211 |
| v5 | 36.3 | C_Ks +0.74, C_pK -0.54, C_K1 -0.25 | 0.586 |
| v6 | 19.9 | C_pK +0.69, C_CaL +0.38, C_to +0.38 | 0.035 |
| v7 | 17.8 | C_NaCa +0.59, C_Kr +0.44, C_NaK -0.44 | 0.115 |
| v8 | 6.07 | C_Kr +0.74, C_K1 -0.46, C_NaCa -0.34 | 0.038 |
| v9 | 3.99 | C_NaK -0.62, C_NaCa -0.56, C_bCa +0.32 | 0.077 |
| v10 | 1.51 | C_bCa +0.79, C_NaK +0.41, C_pCa +0.32 | 0.058 |
| v11 | 0.0893 | C_pCa -0.94, C_bCa +0.21, C_NaK +0.21 | 0.037 |
| v12 | 0.00803 | C_bNa -0.93, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.93 | 0.93 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.62 | 0.62 |
| C_NaK | 0.30 | 0.30 |
| C_Kr | 0.27 | 0.27 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.27 | 0.27 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 696 | C_Na +1.00 | 0.529 | 0.500 |
| v1 | 178 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 0.984 | 0.921 |
| v2 | 89.6 | C_to -0.78, C_Ks +0.36, C_CaL -0.36 | 0.658 | 0.622 |
| v3 | 49 | C_K1 +0.74, C_NaCa -0.40, C_Kr +0.34 | 0.269 | 0.259 |
| v4 | 37.5 | C_Ks -0.74, C_pK +0.56, C_K1 +0.27 | 0.575 | 0.586 |
| v5 | 18.1 | C_NaCa -0.58, C_Kr -0.51, C_pK -0.37 | 0.107 | 0.118 |
| v6 | 15.2 | C_pK +0.60, C_CaL +0.41, C_NaK +0.35 | 0.029 | 0.033 |
| v7 | 6.68 | C_Kr -0.75, C_K1 +0.45, C_Ks +0.35 | 0.049 | 0.038 |
| v8 | 4.01 | C_NaK -0.63, C_NaCa -0.59, C_bCa +0.38 | 0.070 | 0.070 |
| v9 | 1.03 | C_bCa -0.76, C_NaK -0.49, C_pCa -0.29 | 0.051 | 0.057 |
| v10 | 0.135 | C_pCa +0.95, C_bCa -0.19, C_NaK -0.19 | 0.027 | 0.032 |
| v11 | 0.00917 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.90 | 0.88 | 0.90 | 0.88 |
| C_Ks | 0.84 | 0.83 | 0.84 | 0.83 |
| C_pK | 0.66 | 0.63 | 0.66 | 0.63 |
| C_NaK | 0.36 | 0.27 | 0.36 | 0.27 |
| C_Kr | 0.40 | 0.22 | 0.40 | 0.22 |
| C_NaCa | 0.44 | 0.17 | 0.44 | 0.17 |
| C_K1 | 0.79 | 0.27 | 0.79 | 0.27 |
| C_bCa | 0.16 | 0.07 | 0.16 | 0.07 |
| C_pCa | 0.05 | 0.04 | 0.05 | 0.04 |
| C_bNa | 0.06 | 0.02 | 0.06 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

