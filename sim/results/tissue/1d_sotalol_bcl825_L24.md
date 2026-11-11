# 1D: Sotalol I (BCL 825 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.7 ms after the stimulus, dV/dt_max 286 mV/ms, APD30/50/80/90 244.4, 270.4, 290.7, 296.9 ms. 0D cell: activation 0.9 ms, APD90 297.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 249.9, 66.2, 34.23, 23.04, 12.9 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 769 | C_Na +0.92, D -0.39 | 0.475 |
| v1 | 340 | D +0.92, C_Na +0.39 | 0.154 |
| v2 | 132 | C_CaL -0.88, C_to +0.37, C_NaK +0.19 | 1.137 |
| v3 | 59.7 | C_to -0.64, C_K1 +0.40, C_NaK +0.39 | 0.528 |
| v4 | 49.4 | C_K1 +0.67, C_to +0.51, C_NaCa -0.39 | 0.252 |
| v5 | 28 | C_Ks +0.78, C_pK -0.44, C_to +0.28 | 0.539 |
| v6 | 18.3 | C_K1 -0.51, C_NaK +0.49, C_NaCa -0.49 | 0.149 |
| v7 | 15.1 | C_pK -0.73, C_NaCa -0.40, C_Kr -0.30 | 0.048 |
| v8 | 4.66 | C_Kr -0.65, C_NaCa +0.51, C_NaK +0.39 | 0.071 |
| v9 | 3.73 | C_Kr -0.55, C_NaK -0.48, C_Ks +0.45 | 0.064 |
| v10 | 1.78 | C_bCa +0.80, C_pCa +0.35, C_NaK +0.33 | 0.073 |
| v11 | 0.0839 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.067 |
| v12 | 0.00796 | C_bNa -0.94, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.79 |
| C_CaL | 0.93 | 0.90 |
| C_Ks | 0.89 | 0.86 |
| C_pK | 0.51 | 0.48 |
| C_NaK | 0.44 | 0.44 |
| C_Kr | 0.33 | 0.31 |
| C_NaCa | 0.50 | 0.32 |
| C_K1 | 0.79 | 0.41 |
| C_bCa | 0.15 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.06 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 676 | C_Na +1.00 | 0.549 | 0.499 |
| v1 | 148 | C_CaL +0.74, C_to -0.64 | 0.949 | 0.871 |
| v2 | 76.5 | C_to -0.69, C_CaL -0.44, C_Ks +0.34 | 0.778 | 0.762 |
| v3 | 51.5 | C_K1 +0.78, C_NaCa -0.46, C_CaL +0.21 | 0.165 | 0.153 |
| v4 | 28.9 | C_Ks -0.80, C_pK +0.48, C_Kr -0.23 | 0.522 | 0.556 |
| v5 | 17.3 | C_NaCa +0.62, C_K1 +0.52, C_NaK -0.37 | 0.112 | 0.148 |
| v6 | 14.3 | C_pK -0.79, C_CaL -0.41, C_Ks -0.25 | 0.030 | 0.033 |
| v7 | 4.91 | C_Kr -0.81, C_NaCa +0.36, C_K1 +0.30 | 0.077 | 0.061 |
| v8 | 4.06 | C_NaK -0.62, C_NaCa -0.47, C_Ks +0.35 | 0.063 | 0.061 |
| v9 | 1.25 | C_bCa -0.77, C_NaK -0.42, C_pCa -0.34 | 0.050 | 0.064 |
| v10 | 0.153 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.21 | 0.041 | 0.056 |
| v11 | 0.00874 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.093 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.53 | 0.53 | 0.53 | 0.53 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.27 | 0.27 | 0.27 | 0.27 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

