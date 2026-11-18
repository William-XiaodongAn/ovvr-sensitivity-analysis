# 1D: Mexiletine I (BCL 1300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 189.2 ms after the stimulus, dV/dt_max 261 mV/ms, APD30/50/80/90 273.5, 299.8, 318.6, 324.2 ms. 0D cell: activation 1.0 ms, APD90 325.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 279.9, 74.03, 36.19, 21.09, 14.95 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 725 | C_Na +0.92, D -0.40 | 0.499 |
| v1 | 322 | D +0.92, C_Na +0.40 | 0.154 |
| v2 | 156 | C_CaL -0.90, C_to +0.31, C_pK +0.19 | 1.078 |
| v3 | 63.2 | C_to -0.79, C_Ks +0.36, C_NaK +0.29 | 0.524 |
| v4 | 46.7 | C_K1 -0.75, C_NaCa +0.37, C_to -0.30 | 0.209 |
| v5 | 32.4 | C_Ks +0.75, C_pK -0.52, C_K1 -0.26 | 0.603 |
| v6 | 22.1 | C_pK +0.68, C_to +0.39, C_CaL +0.38 | 0.032 |
| v7 | 16.8 | C_NaCa +0.63, C_Kr +0.44, C_NaK -0.39 | 0.129 |
| v8 | 5.88 | C_Kr -0.76, C_K1 +0.42, C_Ks +0.34 | 0.049 |
| v9 | 3.45 | C_NaK -0.61, C_NaCa -0.56, C_Ks +0.35 | 0.078 |
| v10 | 1.53 | C_bCa +0.79, C_NaK +0.40, C_pCa +0.33 | 0.061 |
| v11 | 0.0895 | C_pCa -0.94, C_bCa +0.22, C_NaK +0.22 | 0.043 |
| v12 | 0.00695 | C_bNa -0.93, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.31 | 0.31 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.31 | 0.31 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 635 | C_Na +1.00 | 0.518 | 0.527 |
| v1 | 166 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.053 | 0.978 |
| v2 | 80.9 | C_to -0.78, C_CaL -0.34, C_Ks +0.32 | 0.658 | 0.624 |
| v3 | 47.2 | C_K1 +0.77, C_NaCa -0.37, C_Kr +0.33 | 0.256 | 0.265 |
| v4 | 33.4 | C_Ks -0.73, C_pK +0.57, C_K1 +0.26 | 0.593 | 0.595 |
| v5 | 16.8 | C_NaCa -0.63, C_Kr -0.46, C_NaK +0.36 | 0.119 | 0.137 |
| v6 | 12.9 | C_pK +0.63, C_CaL +0.43, C_Ks +0.29 | 0.030 | 0.027 |
| v7 | 6.15 | C_Kr -0.74, C_Ks +0.41, C_K1 +0.38 | 0.044 | 0.040 |
| v8 | 3.54 | C_NaK -0.62, C_NaCa -0.59, C_bCa +0.37 | 0.063 | 0.062 |
| v9 | 1.03 | C_bCa -0.76, C_NaK -0.48, C_pCa -0.31 | 0.065 | 0.060 |
| v10 | 0.138 | C_pCa +0.95, C_NaK -0.20, C_bCa -0.20 | 0.037 | 0.034 |
| v11 | 0.00807 | C_bNa -0.93, C_bCa +0.35 | 0.011 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.94 | 0.96 | 0.94 |
| C_CaL | 0.89 | 0.88 | 0.89 | 0.88 |
| C_Ks | 0.82 | 0.81 | 0.82 | 0.81 |
| C_pK | 0.68 | 0.65 | 0.68 | 0.65 |
| C_NaK | 0.37 | 0.30 | 0.37 | 0.30 |
| C_Kr | 0.41 | 0.25 | 0.41 | 0.25 |
| C_NaCa | 0.40 | 0.16 | 0.40 | 0.16 |
| C_K1 | 0.82 | 0.27 | 0.82 | 0.27 |
| C_bCa | 0.15 | 0.07 | 0.15 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.06 | 0.02 | 0.06 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

