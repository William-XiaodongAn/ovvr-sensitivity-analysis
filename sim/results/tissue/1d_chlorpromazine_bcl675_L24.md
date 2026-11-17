# 1D: Chloropromazine I (BCL 675 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl675_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 186.4 ms after the stimulus, dV/dt_max 262 mV/ms, APD30/50/80/90 241.0, 265.5, 284.4, 290.9 ms. 0D cell: activation 0.9 ms, APD90 291.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 238.8, 70.14, 36.38, 27.84, 13.42 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 721 | C_Na +0.92, D -0.39 | 0.491 |
| v1 | 320 | D +0.92, C_Na +0.39 | 0.152 |
| v2 | 146 | C_CaL -0.91, C_to +0.27, C_NaK +0.22 | 1.341 |
| v3 | 68.6 | C_K1 +0.57, C_NaCa -0.56, C_NaK +0.36 | 0.368 |
| v4 | 53.8 | C_to +0.80, C_K1 +0.35, C_Ks -0.32 | 0.355 |
| v5 | 29.8 | C_Ks +0.74, C_Kr +0.37, C_pK -0.36 | 0.487 |
| v6 | 20.9 | C_NaK +0.55, C_pK +0.54, C_K1 -0.41 | 0.145 |
| v7 | 17.8 | C_pK +0.58, C_NaCa +0.49, C_Kr +0.45 | 0.062 |
| v8 | 7.13 | C_NaCa +0.52, C_Kr -0.51, C_NaK +0.43 | 0.096 |
| v9 | 4.85 | C_Kr -0.54, C_Ks +0.54, C_NaK -0.39 | 0.045 |
| v10 | 1.86 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.32 | 0.049 |
| v11 | 0.0739 | C_pCa -0.92, C_bCa +0.31, C_NaK +0.22 | 0.052 |
| v12 | 0.0108 | C_bNa -0.94, C_bCa +0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.41 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.83 | 0.75 |
| C_pK | 0.43 | 0.39 |
| C_NaK | 0.45 | 0.25 |
| C_Kr | 0.47 | 0.38 |
| C_NaCa | 0.65 | 0.19 |
| C_K1 | 0.68 | 0.10 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.07 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 632 | C_Na +1.00 | 0.517 | 0.515 |
| v1 | 157 | C_CaL +0.80, C_to -0.54, C_NaK -0.18 | 1.204 | 1.158 |
| v2 | 81.4 | C_to -0.72, C_NaK +0.37, C_CaL -0.30 | 0.707 | 0.673 |
| v3 | 62.3 | C_K1 -0.65, C_NaCa +0.57, C_to -0.33 | 0.252 | 0.245 |
| v4 | 30 | C_Ks -0.74, C_pK +0.50, C_Kr -0.36 | 0.478 | 0.485 |
| v5 | 18.4 | C_NaCa -0.53, C_K1 -0.53, C_Kr -0.45 | 0.102 | 0.117 |
| v6 | 12.2 | C_pK -0.70, C_CaL -0.40, C_Kr -0.31 | 0.063 | 0.069 |
| v7 | 7.19 | C_NaCa +0.52, C_NaK +0.51, C_Kr -0.45 | 0.106 | 0.103 |
| v8 | 5.65 | C_Kr -0.53, C_Ks +0.53, C_NaK -0.45 | 0.037 | 0.046 |
| v9 | 1.1 | C_bCa -0.79, C_NaK -0.38, C_pCa -0.35 | 0.045 | 0.047 |
| v10 | 0.148 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.049 | 0.049 |
| v11 | 0.0111 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.90 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.81 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.56 | 0.55 | 0.55 | 0.55 |
| C_NaK | 0.43 | 0.41 | 0.41 | 0.41 |
| C_Kr | 0.45 | 0.41 | 0.41 | 0.41 |
| C_NaCa | 0.64 | 0.29 | 0.29 | 0.29 |
| C_K1 | 0.68 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.12 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

