# 1D: Mexiletine I (BCL 650 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl650_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 197.8 ms after the stimulus, dV/dt_max 226 mV/ms, APD30/50/80/90 252.5, 278.4, 297.9, 304.2 ms. 0D cell: activation 1.0 ms, APD90 306.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 253.5, 64.12, 33.09, 25.2, 12.14 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 674 | C_Na +0.91, D -0.41 | 0.508 |
| v1 | 297 | D +0.91, C_Na +0.41 | 0.162 |
| v2 | 133 | C_CaL -0.91, C_to +0.24, C_NaK +0.24 | 1.392 |
| v3 | 63.1 | C_K1 +0.62, C_NaCa -0.55, C_NaK +0.35 | 0.357 |
| v4 | 46.7 | C_to +0.82, C_K1 +0.33, C_Ks -0.29 | 0.338 |
| v5 | 27 | C_Ks +0.70, C_Kr +0.41, C_to +0.32 | 0.480 |
| v6 | 21.5 | C_pK -0.56, C_NaK -0.50, C_K1 +0.41 | 0.187 |
| v7 | 17.2 | C_pK -0.61, C_NaCa -0.50, C_Kr -0.40 | 0.061 |
| v8 | 6.58 | C_Kr +0.61, C_NaCa -0.49, C_K1 -0.41 | 0.102 |
| v9 | 4.05 | C_Ks +0.59, C_NaK -0.44, C_Kr -0.42 | 0.052 |
| v10 | 1.82 | C_bCa +0.78, C_pCa +0.38, C_NaK +0.34 | 0.051 |
| v11 | 0.0744 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.062 |
| v12 | 0.00881 | C_bNa +0.94, C_bCa -0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.95 | 0.40 |
| C_CaL | 0.95 | 0.94 |
| C_Ks | 0.78 | 0.71 |
| C_pK | 0.39 | 0.33 |
| C_NaK | 0.49 | 0.30 |
| C_Kr | 0.51 | 0.42 |
| C_NaCa | 0.63 | 0.24 |
| C_K1 | 0.71 | 0.13 |
| C_bCa | 0.13 | 0.03 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.05 | 0.01 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 578 | C_Na +1.00 | 0.513 | 0.540 |
| v1 | 143 | C_CaL +0.80, C_to -0.53, C_NaK -0.19 | 1.229 | 1.182 |
| v2 | 74 | C_to -0.69, C_NaK +0.39, C_NaCa -0.28 | 0.704 | 0.685 |
| v3 | 56.4 | C_K1 -0.67, C_NaCa +0.50, C_to -0.38 | 0.277 | 0.283 |
| v4 | 27.1 | C_Ks -0.70, C_pK +0.51, C_Kr -0.41 | 0.481 | 0.486 |
| v5 | 18 | C_NaCa -0.56, C_K1 -0.52, C_Kr -0.39 | 0.106 | 0.119 |
| v6 | 10.6 | C_pK -0.67, C_Kr -0.40, C_CaL -0.40 | 0.085 | 0.092 |
| v7 | 6.33 | C_Kr -0.51, C_NaCa +0.48, C_NaK +0.46 | 0.092 | 0.091 |
| v8 | 4.74 | C_Ks +0.58, C_NaK -0.51, C_Kr -0.41 | 0.040 | 0.058 |
| v9 | 1.15 | C_bCa -0.79, C_NaK -0.38, C_pCa -0.36 | 0.052 | 0.057 |
| v10 | 0.141 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.21 | 0.053 | 0.053 |
| v11 | 0.00923 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.092 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.88 | 0.96 | 0.88 |
| C_CaL | 0.89 | 0.85 | 0.89 | 0.85 |
| C_Ks | 0.76 | 0.75 | 0.76 | 0.75 |
| C_pK | 0.58 | 0.56 | 0.58 | 0.56 |
| C_NaK | 0.44 | 0.44 | 0.44 | 0.44 |
| C_Kr | 0.49 | 0.47 | 0.49 | 0.47 |
| C_NaCa | 0.62 | 0.36 | 0.62 | 0.36 |
| C_K1 | 0.72 | 0.26 | 0.72 | 0.26 |
| C_bCa | 0.13 | 0.09 | 0.13 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.03 | 0.05 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

