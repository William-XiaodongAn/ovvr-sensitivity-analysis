# 1D: test3(none) (BCL 1225 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.1 ms after the stimulus, dV/dt_max 299 mV/ms, APD30/50/80/90 255.9, 280.0, 297.8, 303.3 ms. 0D cell: activation 0.9 ms, APD90 303.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 251.5, 78.47, 39.54, 22.55, 16.37 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 775 | C_Na +0.92, D -0.38 | 0.478 |
| v1 | 345 | D +0.92, C_Na +0.38 | 0.138 |
| v2 | 166 | C_CaL -0.90, C_to +0.33, C_pK +0.17 | 1.096 |
| v3 | 69.8 | C_to -0.79, C_Ks +0.40, C_NaK +0.28 | 0.545 |
| v4 | 50 | C_K1 +0.72, C_NaCa -0.44, C_Kr +0.29 | 0.155 |
| v5 | 35.5 | C_Ks +0.75, C_pK -0.53, C_Kr +0.21 | 0.593 |
| v6 | 20.4 | C_pK +0.70, C_CaL +0.38, C_to +0.37 | 0.028 |
| v7 | 18.2 | C_NaCa +0.59, C_Kr +0.47, C_K1 +0.40 | 0.113 |
| v8 | 6.14 | C_Kr +0.73, C_K1 -0.46, C_NaCa -0.37 | 0.047 |
| v9 | 4.27 | C_NaK -0.62, C_NaCa -0.52, C_Ks +0.34 | 0.068 |
| v10 | 1.6 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.34 | 0.053 |
| v11 | 0.0849 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.036 |
| v12 | 0.00839 | C_bNa -0.93, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.30 | 0.30 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 685 | C_Na +1.00 | 0.525 | 0.502 |
| v1 | 176 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.021 | 0.970 |
| v2 | 88.4 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.667 | 0.622 |
| v3 | 50.5 | C_K1 +0.74, C_NaCa -0.44, C_Kr +0.32 | 0.218 | 0.207 |
| v4 | 36.6 | C_Ks -0.74, C_pK +0.56, C_K1 +0.21 | 0.580 | 0.581 |
| v5 | 18.3 | C_NaCa -0.59, C_Kr -0.50, C_K1 -0.33 | 0.106 | 0.124 |
| v6 | 14.5 | C_pK +0.63, C_CaL +0.42, C_Ks +0.32 | 0.022 | 0.032 |
| v7 | 6.67 | C_Kr -0.74, C_K1 +0.44, C_Ks +0.36 | 0.055 | 0.037 |
| v8 | 4.38 | C_NaK -0.64, C_NaCa -0.56, C_bCa +0.38 | 0.076 | 0.065 |
| v9 | 1.05 | C_bCa -0.77, C_NaK -0.47, C_pCa -0.31 | 0.050 | 0.059 |
| v10 | 0.14 | C_pCa +0.95, C_bCa -0.21, C_NaK -0.19 | 0.034 | 0.038 |
| v11 | 0.00936 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.25 | 0.25 | 0.25 | 0.25 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.22 | 0.22 | 0.22 | 0.22 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

