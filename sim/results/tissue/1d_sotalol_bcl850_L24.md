# 1D: Sotalol I (BCL 850 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl850_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.4 ms after the stimulus, dV/dt_max 294 mV/ms, APD30/50/80/90 245.2, 271.2, 291.4, 297.6 ms. 0D cell: activation 0.9 ms, APD90 298.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.9, 66.59, 34.38, 22.88, 13.03 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 771 | C_Na +0.92, D -0.39 | 0.482 |
| v1 | 341 | D +0.92, C_Na +0.39 | 0.136 |
| v2 | 133 | C_CaL -0.88, C_to +0.37, C_NaK +0.19 | 1.099 |
| v3 | 59.8 | C_to -0.66, C_NaK +0.38, C_K1 +0.37 | 0.559 |
| v4 | 49.3 | C_K1 +0.69, C_to +0.48, C_NaCa -0.40 | 0.214 |
| v5 | 28.2 | C_Ks +0.78, C_pK -0.45, C_to +0.28 | 0.521 |
| v6 | 18.2 | C_K1 -0.51, C_NaK +0.49, C_NaCa -0.49 | 0.139 |
| v7 | 15.2 | C_pK -0.73, C_NaCa -0.40, C_Kr -0.30 | 0.036 |
| v8 | 4.62 | C_Kr -0.67, C_NaCa +0.51, C_NaK +0.38 | 0.071 |
| v9 | 3.73 | C_Kr -0.53, C_NaK -0.50, C_Ks +0.44 | 0.037 |
| v10 | 1.76 | C_bCa +0.80, C_pCa +0.35, C_NaK +0.33 | 0.051 |
| v11 | 0.0854 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.046 |
| v12 | 0.0079 | C_bNa -0.94, C_bCa +0.35 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.81 | 0.81 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.87 | 0.87 |
| C_pK | 0.49 | 0.49 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.31 | 0.31 |
| C_NaCa | 0.30 | 0.30 |
| C_K1 | 0.39 | 0.39 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 678 | C_Na +1.00 | 0.549 | 0.508 |
| v1 | 149 | C_CaL +0.74, C_to -0.64 | 0.943 | 0.880 |
| v2 | 76.9 | C_to -0.70, C_CaL -0.44, C_Ks +0.35 | 0.763 | 0.730 |
| v3 | 51.2 | C_K1 +0.78, C_NaCa -0.46, C_CaL +0.21 | 0.163 | 0.161 |
| v4 | 29.1 | C_Ks -0.80, C_pK +0.48, C_Kr -0.22 | 0.528 | 0.536 |
| v5 | 17.2 | C_NaCa +0.63, C_K1 +0.51, C_NaK -0.38 | 0.111 | 0.130 |
| v6 | 14.5 | C_pK -0.79, C_CaL -0.41, C_Ks -0.26 | 0.028 | 0.038 |
| v7 | 4.89 | C_Kr -0.82, C_NaCa +0.34, C_K1 +0.30 | 0.065 | 0.059 |
| v8 | 4.02 | C_NaK -0.63, C_NaCa -0.49, C_Ks +0.34 | 0.064 | 0.072 |
| v9 | 1.25 | C_bCa -0.77, C_NaK -0.42, C_pCa -0.33 | 0.050 | 0.051 |
| v10 | 0.152 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.21 | 0.040 | 0.041 |
| v11 | 0.0087 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.54 | 0.54 | 0.54 | 0.54 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

