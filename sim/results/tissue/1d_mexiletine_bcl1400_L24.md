# 1D: Mexiletine I (BCL 1400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 188.5 ms after the stimulus, dV/dt_max 265 mV/ms, APD30/50/80/90 274.5, 300.9, 319.7, 325.2 ms. 0D cell: activation 1.0 ms, APD90 325.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 286.3, 74.78, 36.49, 20.87, 15.16 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 731 | C_Na +0.92, D -0.40 | 0.497 |
| v1 | 325 | D +0.92, C_Na +0.40 | 0.153 |
| v2 | 158 | C_CaL -0.90, C_to +0.32, C_pK +0.19 | 1.046 |
| v3 | 64 | C_to -0.80, C_Ks +0.36, C_NaK +0.28 | 0.530 |
| v4 | 46.2 | C_K1 -0.75, C_NaCa +0.35, C_Kr -0.32 | 0.230 |
| v5 | 32.8 | C_Ks +0.74, C_pK -0.53, C_K1 -0.28 | 0.602 |
| v6 | 21.8 | C_pK -0.68, C_to -0.40, C_CaL -0.38 | 0.032 |
| v7 | 16.6 | C_NaCa +0.63, C_Kr +0.44, C_NaK -0.40 | 0.129 |
| v8 | 5.87 | C_Kr +0.76, C_K1 -0.42, C_Ks -0.35 | 0.041 |
| v9 | 3.36 | C_NaK -0.61, C_NaCa -0.58, C_Ks +0.33 | 0.082 |
| v10 | 1.47 | C_bCa +0.79, C_NaK +0.41, C_pCa +0.32 | 0.064 |
| v11 | 0.0897 | C_pCa -0.94, C_NaK +0.21, C_bCa +0.20 | 0.040 |
| v12 | 0.00689 | C_bNa -0.93, C_bCa +0.35 | 0.012 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.62 | 0.62 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.29 | 0.29 |
| C_NaCa | 0.17 | 0.17 |
| C_K1 | 0.32 | 0.32 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 642 | C_Na +1.00 | 0.519 | 0.526 |
| v1 | 167 | C_CaL +0.81, C_to -0.53, C_pK -0.19 | 0.987 | 0.939 |
| v2 | 81.6 | C_to -0.78, C_CaL -0.35, C_Ks +0.32 | 0.661 | 0.625 |
| v3 | 46.7 | C_K1 +0.77, C_NaCa -0.35, C_Kr +0.34 | 0.276 | 0.284 |
| v4 | 33.9 | C_Ks -0.73, C_pK +0.56, C_K1 +0.29 | 0.597 | 0.593 |
| v5 | 16.6 | C_NaCa -0.63, C_Kr -0.47, C_NaK +0.36 | 0.122 | 0.139 |
| v6 | 13.4 | C_pK +0.63, C_CaL +0.44, C_Ks +0.30 | 0.034 | 0.037 |
| v7 | 6.21 | C_Kr -0.75, C_Ks +0.41, C_K1 +0.39 | 0.043 | 0.034 |
| v8 | 3.4 | C_NaK -0.61, C_NaCa -0.61, C_bCa +0.38 | 0.071 | 0.057 |
| v9 | 1.02 | C_bCa -0.75, C_NaK -0.50, C_pCa -0.29 | 0.066 | 0.067 |
| v10 | 0.134 | C_pCa +0.95, C_NaK -0.19, C_bCa -0.18 | 0.032 | 0.031 |
| v11 | 0.00813 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.011 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.94 | 0.95 | 0.94 |
| C_CaL | 0.89 | 0.88 | 0.89 | 0.88 |
| C_Ks | 0.82 | 0.81 | 0.82 | 0.81 |
| C_pK | 0.68 | 0.65 | 0.68 | 0.65 |
| C_NaK | 0.36 | 0.29 | 0.36 | 0.29 |
| C_Kr | 0.41 | 0.24 | 0.41 | 0.24 |
| C_NaCa | 0.38 | 0.15 | 0.38 | 0.15 |
| C_K1 | 0.82 | 0.30 | 0.82 | 0.30 |
| C_bCa | 0.15 | 0.07 | 0.15 | 0.07 |
| C_pCa | 0.05 | 0.04 | 0.05 | 0.04 |
| C_bNa | 0.06 | 0.02 | 0.06 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

