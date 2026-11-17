# 1D: Sotalol I (BCL 550 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl550_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 186.4 ms after the stimulus, dV/dt_max 266 mV/ms, APD30/50/80/90 227.4, 253.0, 273.4, 279.9 ms. 0D cell: activation 0.9 ms, APD90 281.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 243.8, 58.98, 31.77, 24.74, 10.73 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 733 | C_Na +0.92, D -0.40 | 0.489 |
| v1 | 322 | D +0.92, C_Na +0.40 | 0.137 |
| v2 | 114 | C_CaL -0.88, C_to +0.33, C_NaK +0.25 | 1.197 |
| v3 | 61.9 | C_K1 +0.65, C_NaCa -0.53, C_NaK +0.36 | 0.374 |
| v4 | 45.1 | C_to +0.78, C_Ks -0.37, C_K1 +0.35 | 0.413 |
| v5 | 23.7 | C_Ks +0.74, C_to +0.36, C_Kr +0.33 | 0.386 |
| v6 | 19 | C_K1 +0.58, C_NaCa +0.49, C_NaK -0.45 | 0.154 |
| v7 | 13.1 | C_pK -0.78, C_NaCa -0.35, C_NaK -0.28 | 0.055 |
| v8 | 4.88 | C_Kr +0.63, C_NaCa -0.48, C_NaK -0.41 | 0.087 |
| v9 | 3.31 | C_Kr -0.54, C_Ks +0.51, C_NaK -0.44 | 0.033 |
| v10 | 1.78 | C_bCa +0.81, C_pCa +0.36, C_bNa +0.29 | 0.048 |
| v11 | 0.0727 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.22 | 0.048 |
| v12 | 0.00784 | C_bNa +0.94, C_bCa -0.34 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.92 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.85 | 0.84 |
| C_pK | 0.35 | 0.35 |
| C_NaK | 0.50 | 0.34 |
| C_Kr | 0.39 | 0.34 |
| C_NaCa | 0.60 | 0.28 |
| C_K1 | 0.74 | 0.35 |
| C_bCa | 0.14 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.05 | 0.02 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 637 | C_Na +1.00 | 0.555 | 0.518 |
| v1 | 132 | C_CaL +0.71, C_to -0.67, C_NaK -0.16 | 0.960 | 0.906 |
| v2 | 71 | C_to -0.59, C_NaK +0.43, C_CaL -0.37 | 0.793 | 0.749 |
| v3 | 55.3 | C_K1 -0.68, C_NaCa +0.46, C_to -0.36 | 0.361 | 0.355 |
| v4 | 24 | C_Ks -0.78, C_pK +0.38, C_Kr -0.34 | 0.387 | 0.399 |
| v5 | 17.7 | C_K1 -0.58, C_NaCa -0.58, C_NaK +0.33 | 0.100 | 0.105 |
| v6 | 11.8 | C_pK -0.83, C_CaL -0.37, C_NaK -0.24 | 0.058 | 0.059 |
| v7 | 4.97 | C_Kr -0.71, C_NaCa +0.43, C_NaK +0.34 | 0.096 | 0.083 |
| v8 | 3.87 | C_NaK -0.58, C_Ks +0.45, C_Kr -0.44 | 0.044 | 0.056 |
| v9 | 1.22 | C_bCa -0.79, C_NaK -0.36, C_pCa -0.35 | 0.047 | 0.045 |
| v10 | 0.153 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.048 | 0.046 |
| v11 | 0.0085 | C_bNa +0.94, C_bCa -0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.98 | 0.90 | 0.98 | 0.90 |
| C_CaL | 0.90 | 0.83 | 0.90 | 0.83 |
| C_Ks | 0.85 | 0.84 | 0.85 | 0.84 |
| C_pK | 0.43 | 0.41 | 0.43 | 0.41 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.40 | 0.39 | 0.40 | 0.39 |
| C_NaCa | 0.60 | 0.38 | 0.60 | 0.38 |
| C_K1 | 0.75 | 0.32 | 0.75 | 0.32 |
| C_bCa | 0.15 | 0.11 | 0.15 | 0.11 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

