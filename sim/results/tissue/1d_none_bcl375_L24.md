# 1D: test3(none) (BCL 375 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 11625 rows.

Measured cell: activation 214.0 ms after the stimulus, dV/dt_max 174 mV/ms, APD30/50/80/90 193.4, 215.2, 233.3, 239.8 ms. 0D cell: activation 1.0 ms, APD90 241.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 227.8, 52.48, 35.48, 23.99, 10.02 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 600 | C_Na +0.90, D -0.44 | 0.524 |
| v1 | 259 | D +0.90, C_Na +0.44 | 0.186 |
| v2 | 109 | C_CaL -0.89, C_NaK +0.32, C_to +0.17 | 1.488 |
| v3 | 78.8 | C_NaCa +0.67, C_K1 -0.61, C_NaK -0.25 | 0.385 |
| v4 | 32.9 | C_to +0.70, C_Ks -0.51, C_NaK -0.33 | 0.385 |
| v5 | 22.2 | C_to +0.57, C_Kr +0.53, C_Ks +0.41 | 0.206 |
| v6 | 19.5 | C_K1 -0.54, C_NaK +0.51, C_to +0.37 | 0.100 |
| v7 | 10.7 | C_pK -0.67, C_NaCa -0.41, C_NaK -0.41 | 0.095 |
| v8 | 5.86 | C_Kr +0.64, C_K1 -0.41, C_pK +0.38 | 0.140 |
| v9 | 2.62 | C_pK +0.56, C_Ks +0.54, C_NaK -0.44 | 0.064 |
| v10 | 1.36 | C_bCa -0.82, C_pCa -0.36, C_bNa -0.29 | 0.048 |
| v11 | 0.0658 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.21 | 0.071 |
| v12 | 0.00678 | C_bNa -0.94, C_bCa +0.34 | 0.021 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.73 | 0.73 |
| C_CaL | 0.93 | 0.93 |
| C_Ks | 0.53 | 0.53 |
| C_pK | 0.11 | 0.11 |
| C_NaK | 0.52 | 0.52 |
| C_Kr | 0.35 | 0.35 |
| C_NaCa | 0.69 | 0.69 |
| C_K1 | 0.65 | 0.65 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 |
| D | 0.44 | 0.44 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 505 | C_Na +1.00 | 0.529 | 0.574 |
| v1 | 117 | C_CaL -0.80, C_to +0.51, C_NaK +0.24 | 1.285 | 1.289 |
| v2 | 79.2 | C_NaCa -0.64, C_K1 +0.59, C_NaK +0.32 | 0.525 | 0.553 |
| v3 | 53.6 | C_to -0.74, C_CaL -0.35, C_Ks +0.34 | 0.606 | 0.622 |
| v4 | 22.4 | C_Kr -0.66, C_Ks -0.46, C_NaCa -0.40 | 0.227 | 0.248 |
| v5 | 15.6 | C_K1 +0.56, C_Ks -0.50, C_NaCa +0.40 | 0.097 | 0.108 |
| v6 | 6.93 | C_pK +0.67, C_Kr +0.53, C_K1 -0.34 | 0.134 | 0.132 |
| v7 | 5.45 | C_NaK +0.61, C_NaCa +0.40, C_pK +0.34 | 0.057 | 0.069 |
| v8 | 3.61 | C_Ks -0.56, C_pK -0.55, C_NaK +0.49 | 0.042 | 0.063 |
| v9 | 1.07 | C_bCa +0.84, C_pCa +0.36, C_bNa +0.29 | 0.060 | 0.059 |
| v10 | 0.103 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.20 | 0.063 | 0.064 |
| v11 | 0.00709 | C_bNa -0.94, C_bCa +0.34 | 0.016 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.101 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.36 | 0.36 | 0.36 | 0.36 |
| C_pK | 0.13 | 0.13 | 0.13 | 0.13 |
| C_NaK | 0.49 | 0.49 | 0.49 | 0.49 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.68 | 0.68 | 0.68 | 0.68 |
| C_K1 | 0.66 | 0.66 | 0.66 | 0.66 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

