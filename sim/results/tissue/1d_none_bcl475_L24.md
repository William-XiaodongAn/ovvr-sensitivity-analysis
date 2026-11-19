# 1D: test3(none) (BCL 475 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 197.1 ms after the stimulus, dV/dt_max 222 mV/ms, APD30/50/80/90 216.4, 239.5, 258.2, 264.8 ms. 0D cell: activation 0.9 ms, APD90 267.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.2, 61.14, 35.25, 27.76, 11.13 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 668 | C_Na +0.91, D -0.41 | 0.502 |
| v1 | 293 | D +0.91, C_Na +0.41 | 0.157 |
| v2 | 126 | C_CaL -0.91, C_NaK +0.27, C_to +0.23 | 1.437 |
| v3 | 76.1 | C_NaCa -0.66, C_K1 +0.61, C_NaK +0.31 | 0.314 |
| v4 | 43.1 | C_to +0.83, C_Ks -0.38, C_NaK -0.25 | 0.388 |
| v5 | 25.5 | C_Ks -0.60, C_Kr -0.51, C_to -0.42 | 0.325 |
| v6 | 20.2 | C_NaK -0.55, C_K1 +0.54, C_Kr +0.37 | 0.122 |
| v7 | 14.3 | C_pK -0.76, C_NaCa -0.37, C_Ks +0.30 | 0.066 |
| v8 | 7.06 | C_Kr -0.57, C_K1 +0.46, C_NaCa +0.46 | 0.134 |
| v9 | 3.58 | C_Ks +0.59, C_pK +0.46, C_NaK -0.42 | 0.046 |
| v10 | 1.68 | C_bCa -0.82, C_pCa -0.37, C_bNa -0.28 | 0.043 |
| v11 | 0.0792 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.055 |
| v12 | 0.00881 | C_bNa +0.94, C_bCa -0.33 | 0.011 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.86 |
| C_CaL | 0.96 | 0.91 |
| C_Ks | 0.72 | 0.40 |
| C_pK | 0.23 | 0.16 |
| C_NaK | 0.51 | 0.37 |
| C_Kr | 0.59 | 0.19 |
| C_NaCa | 0.72 | 0.15 |
| C_K1 | 0.64 | 0.22 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 572 | C_Na +1.00 | 0.518 | 0.534 |
| v1 | 137 | C_CaL -0.79, C_to +0.54, C_NaK +0.21 | 1.246 | 1.213 |
| v2 | 78.8 | C_NaCa -0.55, C_K1 +0.49, C_to -0.43 | 0.641 | 0.637 |
| v3 | 62.1 | C_to -0.65, C_K1 -0.43, C_NaCa +0.38 | 0.535 | 0.533 |
| v4 | 24.9 | C_Ks -0.62, C_Kr -0.58, C_pK +0.33 | 0.317 | 0.326 |
| v5 | 17.7 | C_K1 -0.57, C_NaCa -0.45, C_Ks +0.37 | 0.042 | 0.042 |
| v6 | 9.6 | C_pK -0.75, C_Kr -0.39, C_CaL -0.32 | 0.113 | 0.108 |
| v7 | 6.8 | C_NaK +0.51, C_NaCa +0.47, C_Kr -0.44 | 0.097 | 0.102 |
| v8 | 4.57 | C_Ks +0.57, C_NaK -0.51, C_pK +0.40 | 0.040 | 0.059 |
| v9 | 1.03 | C_bCa -0.82, C_pCa -0.36, C_NaK -0.30 | 0.047 | 0.039 |
| v10 | 0.137 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.20 | 0.055 | 0.057 |
| v11 | 0.00898 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.092 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.90 | 0.88 | 0.90 | 0.88 |
| C_Ks | 0.70 | 0.33 | 0.70 | 0.33 |
| C_pK | 0.38 | 0.18 | 0.38 | 0.18 |
| C_NaK | 0.47 | 0.47 | 0.47 | 0.47 |
| C_Kr | 0.63 | 0.26 | 0.63 | 0.26 |
| C_NaCa | 0.72 | 0.67 | 0.72 | 0.67 |
| C_K1 | 0.67 | 0.66 | 0.67 | 0.66 |
| C_bCa | 0.13 | 0.12 | 0.13 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

