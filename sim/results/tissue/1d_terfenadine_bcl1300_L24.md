# 1D: Terfenadine I (BCL 1300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.5 ms after the stimulus, dV/dt_max 305 mV/ms, APD30/50/80/90 265.7, 293.3, 314.1, 320.3 ms. 0D cell: activation 1.0 ms, APD90 320.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 254.8, 78.79, 40.44, 22.04, 17.69 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 782 | C_Na +0.92, D -0.38 | 0.477 |
| v1 | 348 | D +0.92, C_Na +0.38 | 0.142 |
| v2 | 167 | C_CaL -0.89, C_to +0.34, C_pK +0.18 | 0.978 |
| v3 | 71.4 | C_to -0.79, C_Ks +0.45, C_NaK +0.26 | 0.552 |
| v4 | 48.9 | C_K1 +0.78, C_NaCa -0.41, C_NaK +0.23 | 0.215 |
| v5 | 38.3 | C_Ks +0.75, C_pK -0.55, C_K1 -0.22 | 0.609 |
| v6 | 20.7 | C_pK +0.67, C_CaL +0.40, C_to +0.39 | 0.036 |
| v7 | 16.3 | C_NaCa +0.64, C_K1 +0.44, C_NaK -0.36 | 0.134 |
| v8 | 4.58 | C_Kr -0.83, C_NaCa +0.37, C_K1 +0.31 | 0.037 |
| v9 | 3.92 | C_NaK -0.62, C_NaCa -0.51, C_Kr -0.31 | 0.063 |
| v10 | 1.56 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.34 | 0.052 |
| v11 | 0.0887 | C_pCa -0.93, C_bCa +0.23, C_NaK +0.22 | 0.042 |
| v12 | 0.00723 | C_bNa -0.93, C_bCa +0.35 | 0.022 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.62 | 0.62 |
| C_NaK | 0.31 | 0.31 |
| C_Kr | 0.16 | 0.16 |
| C_NaCa | 0.14 | 0.14 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 692 | C_Na +1.00 | 0.534 | 0.501 |
| v1 | 176 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.915 | 0.856 |
| v2 | 90.4 | C_to -0.77, C_Ks +0.39, C_CaL -0.35 | 0.660 | 0.616 |
| v3 | 49.3 | C_K1 +0.79, C_NaCa -0.41, C_NaK +0.24 | 0.274 | 0.267 |
| v4 | 39.6 | C_Ks -0.75, C_pK +0.56, C_K1 +0.25 | 0.605 | 0.607 |
| v5 | 16.3 | C_NaCa -0.63, C_K1 -0.41, C_Kr -0.34 | 0.124 | 0.135 |
| v6 | 15.3 | C_pK -0.65, C_CaL -0.44, C_Ks -0.33 | 0.027 | 0.028 |
| v7 | 4.91 | C_Kr +0.89, C_K1 -0.30, C_Ks -0.23 | 0.041 | 0.028 |
| v8 | 3.97 | C_NaK -0.64, C_NaCa -0.59, C_bCa +0.36 | 0.079 | 0.077 |
| v9 | 1.04 | C_bCa -0.76, C_NaK -0.47, C_pCa -0.31 | 0.049 | 0.050 |
| v10 | 0.14 | C_pCa +0.95, C_bCa -0.20, C_NaK -0.19 | 0.030 | 0.035 |
| v11 | 0.00855 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.075 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.89 | 0.88 | 0.89 | 0.88 |
| C_Ks | 0.87 | 0.86 | 0.87 | 0.86 |
| C_pK | 0.66 | 0.64 | 0.66 | 0.64 |
| C_NaK | 0.37 | 0.28 | 0.37 | 0.28 |
| C_Kr | 0.25 | 0.13 | 0.25 | 0.13 |
| C_NaCa | 0.43 | 0.14 | 0.43 | 0.14 |
| C_K1 | 0.82 | 0.25 | 0.82 | 0.25 |
| C_bCa | 0.15 | 0.06 | 0.15 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.05 | 0.02 | 0.05 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

