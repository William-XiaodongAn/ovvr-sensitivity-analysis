# 1D: Sotalol I (BCL 525 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl525_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.6 ms after the stimulus, dV/dt_max 261 mV/ms, APD30/50/80/90 224.2, 249.7, 270.1, 276.6 ms. 0D cell: activation 0.9 ms, APD90 278.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 243.5, 57.83, 31.48, 24.73, 10.46 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 726 | C_Na +0.92, D -0.40 | 0.491 |
| v1 | 319 | D +0.92, C_Na +0.40 | 0.141 |
| v2 | 112 | C_CaL -0.88, C_to +0.33, C_NaK +0.26 | 1.202 |
| v3 | 62.4 | C_K1 +0.66, C_NaCa -0.54, C_NaK +0.35 | 0.361 |
| v4 | 43.9 | C_to +0.78, C_Ks -0.38, C_K1 +0.33 | 0.421 |
| v5 | 23.1 | C_Ks +0.73, C_to +0.37, C_Kr +0.34 | 0.367 |
| v6 | 19.1 | C_K1 +0.58, C_NaCa +0.49, C_NaK -0.44 | 0.139 |
| v7 | 12.7 | C_pK -0.79, C_NaCa -0.35, C_NaK -0.30 | 0.059 |
| v8 | 4.82 | C_Kr +0.66, C_NaCa -0.47, C_NaK -0.39 | 0.088 |
| v9 | 3.2 | C_Ks +0.51, C_Kr -0.51, C_NaK -0.45 | 0.038 |
| v10 | 1.74 | C_bCa +0.81, C_pCa +0.35, C_bNa +0.29 | 0.048 |
| v11 | 0.0719 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.22 | 0.050 |
| v12 | 0.00762 | C_bNa +0.94, C_bCa -0.34 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.85 |
| C_CaL | 0.95 | 0.90 |
| C_Ks | 0.85 | 0.41 |
| C_pK | 0.33 | 0.19 |
| C_NaK | 0.51 | 0.34 |
| C_Kr | 0.40 | 0.10 |
| C_NaCa | 0.61 | 0.17 |
| C_K1 | 0.74 | 0.33 |
| C_bCa | 0.14 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.05 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 630 | C_Na +1.00 | 0.557 | 0.520 |
| v1 | 129 | C_CaL +0.71, C_to -0.67, C_NaK -0.16 | 0.954 | 0.896 |
| v2 | 70.4 | C_to -0.56, C_NaK +0.43, C_K1 +0.35 | 0.792 | 0.751 |
| v3 | 55.3 | C_K1 -0.66, C_NaCa +0.45, C_to -0.40 | 0.399 | 0.396 |
| v4 | 23.4 | C_Ks +0.77, C_Kr +0.37, C_pK -0.35 | 0.366 | 0.386 |
| v5 | 17.6 | C_K1 -0.58, C_NaCa -0.57, C_NaK +0.32 | 0.092 | 0.096 |
| v6 | 11.5 | C_pK -0.84, C_CaL -0.36, C_NaK -0.25 | 0.062 | 0.059 |
| v7 | 4.9 | C_Kr +0.73, C_NaCa -0.41, C_NaK -0.32 | 0.093 | 0.084 |
| v8 | 3.75 | C_NaK -0.60, C_Ks +0.45, C_Kr -0.41 | 0.045 | 0.060 |
| v9 | 1.2 | C_bCa -0.79, C_pCa -0.35, C_NaK -0.34 | 0.047 | 0.045 |
| v10 | 0.152 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.048 | 0.047 |
| v11 | 0.00828 | C_bNa +0.94, C_bCa -0.35 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.075 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.96 | 0.97 | 0.97 |
| C_CaL | 0.90 | 0.87 | 0.90 | 0.90 |
| C_Ks | 0.85 | 0.35 | 0.85 | 0.85 |
| C_pK | 0.40 | 0.20 | 0.40 | 0.40 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.41 | 0.19 | 0.41 | 0.41 |
| C_NaCa | 0.61 | 0.56 | 0.61 | 0.61 |
| C_K1 | 0.75 | 0.75 | 0.75 | 0.75 |
| C_bCa | 0.15 | 0.14 | 0.15 | 0.15 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

