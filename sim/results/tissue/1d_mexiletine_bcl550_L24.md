# 1D: Mexiletine I (BCL 550 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl550_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 202.4 ms after the stimulus, dV/dt_max 209 mV/ms, APD30/50/80/90 241.9, 267.5, 286.9, 293.3 ms. 0D cell: activation 1.0 ms, APD90 295.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.6, 60, 32.34, 25.4, 11.19 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 651 | C_Na +0.91, D -0.42 | 0.511 |
| v1 | 285 | D +0.91, C_Na +0.42 | 0.167 |
| v2 | 124 | C_CaL -0.91, C_NaK +0.26, C_to +0.22 | 1.396 |
| v3 | 65.7 | C_K1 +0.63, C_NaCa -0.59, C_NaK +0.33 | 0.319 |
| v4 | 42.2 | C_to +0.83, C_Ks -0.33, C_K1 +0.27 | 0.355 |
| v5 | 25.3 | C_Ks +0.64, C_Kr +0.46, C_to +0.39 | 0.403 |
| v6 | 20.9 | C_NaK -0.50, C_K1 +0.49, C_pK -0.40 | 0.187 |
| v7 | 16 | C_pK -0.75, C_NaCa -0.41, C_K1 -0.29 | 0.056 |
| v8 | 6.49 | C_Kr +0.62, C_NaCa -0.47, C_K1 -0.41 | 0.117 |
| v9 | 3.52 | C_Ks +0.61, C_NaK -0.45, C_Kr -0.38 | 0.055 |
| v10 | 1.76 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.30 | 0.046 |
| v11 | 0.0789 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.057 |
| v12 | 0.00855 | C_bNa +0.94, C_bCa -0.34 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.45 |
| C_CaL | 0.96 | 0.94 |
| C_Ks | 0.74 | 0.65 |
| C_pK | 0.30 | 0.24 |
| C_NaK | 0.52 | 0.34 |
| C_Kr | 0.54 | 0.47 |
| C_NaCa | 0.66 | 0.26 |
| C_K1 | 0.70 | 0.11 |
| C_bCa | 0.13 | 0.04 |
| C_pCa | 0.08 | 0.05 |
| C_bNa | 0.05 | 0.01 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 558 | C_Na +1.00 | 0.517 | 0.547 |
| v1 | 134 | C_CaL -0.79, C_to +0.54, C_NaK +0.20 | 1.225 | 1.187 |
| v2 | 72.3 | C_to -0.58, C_NaK +0.41, C_NaCa -0.41 | 0.690 | 0.684 |
| v3 | 56.8 | C_K1 -0.59, C_to -0.51, C_NaCa +0.44 | 0.411 | 0.406 |
| v4 | 25 | C_Ks -0.66, C_Kr -0.50, C_pK +0.44 | 0.408 | 0.418 |
| v5 | 17.8 | C_K1 -0.54, C_NaCa -0.51, C_pK -0.34 | 0.061 | 0.080 |
| v6 | 9.84 | C_pK -0.69, C_Kr -0.43, C_CaL -0.37 | 0.111 | 0.106 |
| v7 | 6.13 | C_Kr -0.50, C_NaK +0.46, C_NaCa +0.45 | 0.087 | 0.091 |
| v8 | 4.33 | C_Ks +0.59, C_NaK -0.54, C_Kr -0.35 | 0.045 | 0.059 |
| v9 | 1.14 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.34 | 0.053 | 0.049 |
| v10 | 0.138 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.21 | 0.057 | 0.057 |
| v11 | 0.00889 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.091 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.72 | 0.72 | 0.72 | 0.72 |
| C_pK | 0.50 | 0.50 | 0.50 | 0.50 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.57 | 0.57 | 0.57 | 0.57 |
| C_NaCa | 0.67 | 0.67 | 0.67 | 0.67 |
| C_K1 | 0.71 | 0.71 | 0.71 | 0.71 |
| C_bCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

