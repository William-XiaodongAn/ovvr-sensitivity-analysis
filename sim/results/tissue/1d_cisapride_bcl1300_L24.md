# 1D: test1(cisapride) (BCL 1300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.4 ms after the stimulus, dV/dt_max 305 mV/ms, APD30/50/80/90 268.1, 296.6, 318.3, 324.7 ms. 0D cell: activation 1.0 ms, APD90 324.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 254.7, 78.79, 40.64, 22.1, 18 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 781 | C_Na +0.93, D -0.38 | 0.480 |
| v1 | 348 | D +0.92, C_Na +0.38 | 0.133 |
| v2 | 167 | C_CaL -0.89, C_to +0.34, C_pK +0.19 | 0.957 |
| v3 | 71.8 | C_to -0.79, C_Ks +0.46, C_NaK +0.26 | 0.556 |
| v4 | 49 | C_K1 +0.79, C_NaCa -0.41, C_NaK +0.23 | 0.220 |
| v5 | 39 | C_Ks +0.75, C_pK -0.55, C_K1 -0.22 | 0.615 |
| v6 | 20.9 | C_pK +0.66, C_CaL +0.40, C_to +0.40 | 0.038 |
| v7 | 15.9 | C_NaCa +0.64, C_K1 +0.45, C_NaK -0.35 | 0.132 |
| v8 | 4.16 | C_Kr -0.67, C_NaCa +0.52, C_NaK +0.38 | 0.057 |
| v9 | 3.78 | C_Kr -0.62, C_NaK -0.52, C_NaCa -0.36 | 0.048 |
| v10 | 1.56 | C_bCa +0.79, C_NaK +0.38, C_pCa +0.34 | 0.055 |
| v11 | 0.0885 | C_pCa -0.93, C_bCa +0.23, C_NaK +0.22 | 0.039 |
| v12 | 0.00702 | C_bNa -0.93, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.93 | 0.93 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.62 | 0.62 |
| C_NaK | 0.31 | 0.31 |
| C_Kr | 0.13 | 0.13 |
| C_NaCa | 0.14 | 0.14 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 692 | C_Na +1.00 | 0.536 | 0.501 |
| v1 | 176 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.899 | 0.840 |
| v2 | 90.9 | C_to -0.77, C_Ks +0.39, C_CaL -0.35 | 0.660 | 0.615 |
| v3 | 49.4 | C_K1 +0.79, C_NaCa -0.40, C_NaK +0.24 | 0.282 | 0.282 |
| v4 | 40.3 | C_Ks -0.76, C_pK +0.56, C_K1 +0.25 | 0.612 | 0.614 |
| v5 | 16 | C_NaCa -0.64, C_K1 -0.44, C_NaK +0.35 | 0.127 | 0.134 |
| v6 | 15.3 | C_pK -0.67, C_CaL -0.45, C_Ks -0.35 | 0.030 | 0.033 |
| v7 | 4.34 | C_Kr +0.90, C_K1 -0.26, C_NaCa -0.24 | 0.040 | 0.026 |
| v8 | 3.94 | C_NaK -0.64, C_NaCa -0.58, C_bCa +0.34 | 0.077 | 0.072 |
| v9 | 1.03 | C_bCa -0.76, C_NaK -0.46, C_pCa -0.31 | 0.049 | 0.049 |
| v10 | 0.141 | C_pCa +0.95, C_bCa -0.20, C_NaK -0.19 | 0.030 | 0.032 |
| v11 | 0.0084 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.072 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.89 | 0.88 | 0.89 | 0.88 |
| C_Ks | 0.88 | 0.86 | 0.88 | 0.86 |
| C_pK | 0.66 | 0.64 | 0.66 | 0.64 |
| C_NaK | 0.37 | 0.28 | 0.37 | 0.28 |
| C_Kr | 0.22 | 0.11 | 0.22 | 0.11 |
| C_NaCa | 0.43 | 0.14 | 0.43 | 0.14 |
| C_K1 | 0.83 | 0.26 | 0.83 | 0.26 |
| C_bCa | 0.15 | 0.06 | 0.15 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.05 | 0.02 | 0.05 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

