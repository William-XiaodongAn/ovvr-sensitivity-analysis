# 1D: test3(none) (BCL 1300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.5 ms after the stimulus, dV/dt_max 302 mV/ms, APD30/50/80/90 256.7, 280.9, 298.7, 304.2 ms. 0D cell: activation 1.0 ms, APD90 304.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255.3, 79.13, 39.85, 22.21, 16.57 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 780 | C_Na +0.92, D -0.38 | 0.477 |
| v1 | 348 | D +0.92, C_Na +0.38 | 0.133 |
| v2 | 168 | C_CaL -0.90, C_to +0.34, C_pK +0.18 | 1.062 |
| v3 | 70.5 | C_to -0.80, C_Ks +0.41, C_NaK +0.27 | 0.551 |
| v4 | 49.2 | C_K1 +0.73, C_NaCa -0.42, C_Kr +0.31 | 0.178 |
| v5 | 35.9 | C_Ks +0.74, C_pK -0.54, C_K1 -0.23 | 0.583 |
| v6 | 20.2 | C_pK +0.69, C_CaL +0.38, C_to +0.37 | 0.029 |
| v7 | 18 | C_NaCa +0.59, C_Kr +0.46, C_NaK -0.42 | 0.108 |
| v8 | 6.1 | C_Kr +0.74, C_K1 -0.46, C_NaCa -0.35 | 0.038 |
| v9 | 4.11 | C_NaK -0.62, C_NaCa -0.54, C_bCa +0.32 | 0.075 |
| v10 | 1.55 | C_bCa +0.79, C_NaK +0.40, C_pCa +0.33 | 0.052 |
| v11 | 0.0878 | C_pCa -0.94, C_bCa +0.23, C_NaK +0.21 | 0.035 |
| v12 | 0.00817 | C_bNa -0.93, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.31 | 0.31 |
| C_Kr | 0.28 | 0.28 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.26 | 0.26 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 692 | C_Na +1.00 | 0.528 | 0.500 |
| v1 | 177 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 0.999 | 0.942 |
| v2 | 89.1 | C_to -0.78, C_CaL -0.36, C_Ks +0.35 | 0.662 | 0.624 |
| v3 | 49.7 | C_K1 +0.74, C_NaCa -0.42, C_Kr +0.33 | 0.245 | 0.233 |
| v4 | 37.1 | C_Ks -0.74, C_pK +0.56, C_K1 +0.24 | 0.576 | 0.591 |
| v5 | 18.2 | C_NaCa -0.59, C_Kr -0.51, C_pK -0.35 | 0.106 | 0.127 |
| v6 | 15 | C_pK +0.62, C_CaL +0.42, C_NaK +0.33 | 0.027 | 0.037 |
| v7 | 6.69 | C_Kr -0.75, C_K1 +0.45, C_Ks +0.36 | 0.053 | 0.034 |
| v8 | 4.18 | C_NaK -0.63, C_NaCa -0.58, C_bCa +0.38 | 0.072 | 0.062 |
| v9 | 1.04 | C_bCa -0.77, C_NaK -0.48, C_pCa -0.30 | 0.050 | 0.055 |
| v10 | 0.138 | C_pCa +0.95, C_bCa -0.20, C_NaK -0.19 | 0.030 | 0.039 |
| v11 | 0.00925 | C_bNa -0.93, C_bCa +0.35 | 0.011 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.28 | 0.28 | 0.28 | 0.28 |
| C_Kr | 0.23 | 0.23 | 0.23 | 0.23 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.24 | 0.24 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

