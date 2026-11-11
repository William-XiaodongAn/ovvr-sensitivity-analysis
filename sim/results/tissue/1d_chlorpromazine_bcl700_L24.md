# 1D: Chloropromazine I (BCL 700 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.7 ms after the stimulus, dV/dt_max 258 mV/ms, APD30/50/80/90 242.6, 267.1, 286.1, 292.4 ms. 0D cell: activation 0.9 ms, APD90 293.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.4, 70.74, 36.54, 27.53, 13.68 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 726 | C_Na +0.92, D -0.39 | 0.474 |
| v1 | 323 | D +0.92, C_Na +0.39 | 0.185 |
| v2 | 148 | C_CaL -0.91, C_to +0.28, C_NaK +0.22 | 1.355 |
| v3 | 68 | C_K1 +0.56, C_NaCa -0.54, C_to -0.36 | 0.354 |
| v4 | 54.5 | C_to +0.78, C_K1 +0.38, C_Ks -0.31 | 0.362 |
| v5 | 30.3 | C_Ks +0.74, C_pK -0.38, C_Kr +0.36 | 0.526 |
| v6 | 21 | C_pK +0.56, C_NaK +0.54, C_K1 -0.39 | 0.153 |
| v7 | 18 | C_pK +0.55, C_NaCa +0.50, C_Kr +0.47 | 0.104 |
| v8 | 7.08 | C_NaCa +0.53, C_Kr -0.51, C_NaK +0.43 | 0.103 |
| v9 | 4.93 | C_Kr -0.54, C_Ks +0.53, C_NaK -0.40 | 0.050 |
| v10 | 1.86 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.33 | 0.075 |
| v11 | 0.0728 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.080 |
| v12 | 0.0107 | C_bNa -0.94, C_bCa +0.33 | 0.029 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.41 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.84 | 0.75 |
| C_pK | 0.45 | 0.41 |
| C_NaK | 0.44 | 0.24 |
| C_Kr | 0.46 | 0.37 |
| C_NaCa | 0.64 | 0.19 |
| C_K1 | 0.68 | 0.10 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.07 | 0.03 |
| C_bNa | 0.04 | 0.01 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 632 | C_Na +1.00 | 0.515 | 0.498 |
| v1 | 158 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.200 | 1.160 |
| v2 | 81.7 | C_to -0.73, C_NaK +0.36, C_CaL -0.30 | 0.721 | 0.667 |
| v3 | 61.6 | C_K1 -0.66, C_NaCa +0.57, C_to -0.31 | 0.236 | 0.208 |
| v4 | 30.6 | C_Ks -0.74, C_pK +0.51, C_Kr -0.34 | 0.493 | 0.502 |
| v5 | 18.4 | C_NaCa -0.53, C_K1 -0.52, C_Kr -0.45 | 0.104 | 0.146 |
| v6 | 12.2 | C_pK -0.70, C_CaL -0.40, C_Kr -0.30 | 0.061 | 0.071 |
| v7 | 7.13 | C_NaCa +0.52, C_NaK +0.51, C_Kr -0.46 | 0.128 | 0.115 |
| v8 | 5.67 | C_Kr -0.54, C_Ks +0.52, C_NaK -0.45 | 0.037 | 0.037 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.38, C_pCa -0.35 | 0.045 | 0.081 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.080 |
| v11 | 0.0111 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.032 |
| v12 | -0 | D +1.00 | 0.000 | 0.104 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.40 | 0.40 | 0.40 | 0.40 |
| C_NaCa | 0.28 | 0.28 | 0.28 | 0.28 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

