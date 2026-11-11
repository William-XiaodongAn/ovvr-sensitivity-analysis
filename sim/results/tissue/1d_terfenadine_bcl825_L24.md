# 1D: Terfenadine I (BCL 825 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.3 ms after the stimulus, dV/dt_max 269 mV/ms, APD30/50/80/90 257.6, 285.6, 307.3, 314.3 ms. 0D cell: activation 0.9 ms, APD90 315.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.2, 73.24, 38.07, 25.82, 15.65 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 743 | C_Na +0.92, D -0.39 | 0.469 |
| v1 | 331 | D +0.92, C_Na +0.39 | 0.179 |
| v2 | 154 | C_CaL -0.90, C_to +0.29, C_NaK +0.20 | 1.218 |
| v3 | 66.3 | C_to -0.64, C_K1 +0.39, C_NaK +0.36 | 0.495 |
| v4 | 55.9 | C_K1 +0.62, C_to +0.54, C_NaCa -0.45 | 0.240 |
| v5 | 34.2 | C_Ks +0.78, C_pK -0.48, C_to +0.28 | 0.568 |
| v6 | 22 | C_pK +0.65, C_NaK +0.45, C_CaL +0.36 | 0.108 |
| v7 | 16.7 | C_NaCa +0.59, C_K1 +0.50, C_pK +0.37 | 0.136 |
| v8 | 5.87 | C_NaK +0.55, C_NaCa +0.55, C_Kr -0.38 | 0.079 |
| v9 | 4.29 | C_Kr +0.80, C_Ks -0.37, C_NaK +0.31 | 0.054 |
| v10 | 1.84 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.34 | 0.076 |
| v11 | 0.0706 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.074 |
| v12 | 0.0084 | C_bNa -0.94, C_bCa +0.33 | 0.046 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.76 | 0.76 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.87 | 0.87 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.42 | 0.42 |
| C_Kr | 0.25 | 0.25 |
| C_NaCa | 0.36 | 0.36 |
| C_K1 | 0.40 | 0.40 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 651 | C_Na +1.00 | 0.523 | 0.491 |
| v1 | 164 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.070 | 1.053 |
| v2 | 85.1 | C_to -0.76, C_Ks +0.36, C_CaL -0.33 | 0.698 | 0.635 |
| v3 | 57.8 | C_K1 -0.74, C_NaCa +0.54, C_to -0.20 | 0.168 | 0.137 |
| v4 | 35 | C_Ks -0.78, C_pK +0.56, C_Kr -0.16 | 0.558 | 0.593 |
| v5 | 17 | C_NaCa -0.60, C_K1 -0.57, C_NaK +0.35 | 0.135 | 0.156 |
| v6 | 13.1 | C_pK -0.72, C_CaL -0.43, C_Ks -0.33 | 0.031 | 0.063 |
| v7 | 5.93 | C_NaK +0.62, C_NaCa +0.56, C_bCa -0.38 | 0.116 | 0.110 |
| v8 | 4.8 | C_Kr -0.83, C_Ks +0.36, C_NaK -0.28 | 0.024 | 0.043 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.40, C_pCa -0.34 | 0.047 | 0.067 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.045 | 0.081 |
| v11 | 0.00966 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.044 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.20 | 0.20 | 0.20 | 0.20 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

