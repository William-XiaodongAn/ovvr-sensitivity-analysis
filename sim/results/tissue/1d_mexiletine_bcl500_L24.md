# 1D: Mexiletine I (BCL 500 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl500_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 205.7 ms after the stimulus, dV/dt_max 200 mV/ms, APD30/50/80/90 233.9, 259.1, 278.4, 284.7 ms. 0D cell: activation 1.0 ms, APD90 287.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 247.6, 57.15, 32.1, 24.98, 10.71 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 640 | C_Na +0.90, D -0.43 | 0.513 |
| v1 | 279 | D +0.90, C_Na +0.43 | 0.169 |
| v2 | 118 | C_CaL -0.91, C_NaK +0.28, C_to +0.21 | 1.395 |
| v3 | 67.4 | C_K1 +0.64, C_NaCa -0.60, C_NaK +0.31 | 0.313 |
| v4 | 39.2 | C_to +0.82, C_Ks -0.36, C_K1 +0.25 | 0.364 |
| v5 | 24.3 | C_Ks +0.59, C_Kr +0.50, C_to +0.43 | 0.354 |
| v6 | 20.6 | C_K1 +0.53, C_NaK -0.50, C_NaCa +0.37 | 0.152 |
| v7 | 14.8 | C_pK -0.80, C_NaCa -0.36, C_Ks +0.27 | 0.065 |
| v8 | 6.36 | C_Kr +0.64, C_NaCa -0.45, C_K1 -0.41 | 0.122 |
| v9 | 3.16 | C_Ks +0.62, C_NaK -0.47, C_pK +0.39 | 0.049 |
| v10 | 1.69 | C_bCa +0.81, C_pCa +0.37, C_bNa +0.28 | 0.046 |
| v11 | 0.0794 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.057 |
| v12 | 0.00806 | C_bNa +0.94, C_bCa -0.34 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.96 | 0.21 |
| C_CaL | 0.96 | 0.91 |
| C_Ks | 0.71 | 0.13 |
| C_pK | 0.26 | 0.13 |
| C_NaK | 0.53 | 0.28 |
| C_Kr | 0.58 | 0.11 |
| C_NaCa | 0.68 | 0.06 |
| C_K1 | 0.69 | 0.05 |
| C_bCa | 0.13 | 0.04 |
| C_pCa | 0.09 | 0.04 |
| C_bNa | 0.05 | 0.01 |
| D | 0.43 | 0.43 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 542 | C_Na +1.00 | 0.521 | 0.550 |
| v1 | 128 | C_CaL -0.79, C_to +0.54, C_NaK +0.21 | 1.210 | 1.180 |
| v2 | 71.8 | C_to -0.50, C_NaCa -0.48, C_K1 +0.47 | 0.663 | 0.658 |
| v3 | 55.9 | C_to -0.59, C_K1 -0.52, C_NaCa +0.38 | 0.465 | 0.455 |
| v4 | 23.9 | C_Ks -0.61, C_Kr -0.56, C_pK +0.37 | 0.360 | 0.373 |
| v5 | 17.4 | C_K1 -0.55, C_NaCa -0.48, C_pK -0.37 | 0.035 | 0.047 |
| v6 | 9.19 | C_pK -0.71, C_Kr -0.44, C_CaL -0.35 | 0.119 | 0.121 |
| v7 | 5.83 | C_Kr -0.50, C_NaK +0.44, C_NaCa +0.43 | 0.087 | 0.082 |
| v8 | 4 | C_Ks +0.58, C_NaK -0.57, C_pK +0.33 | 0.047 | 0.069 |
| v9 | 1.12 | C_bCa -0.81, C_pCa -0.37, C_NaK -0.31 | 0.055 | 0.051 |
| v10 | 0.133 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.21 | 0.057 | 0.055 |
| v11 | 0.00841 | C_bNa +0.94, C_bCa -0.34 | 0.015 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.091 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.89 | 0.88 | 0.89 | 0.88 |
| C_Ks | 0.68 | 0.31 | 0.68 | 0.31 |
| C_pK | 0.44 | 0.23 | 0.44 | 0.23 |
| C_NaK | 0.47 | 0.47 | 0.47 | 0.47 |
| C_Kr | 0.62 | 0.26 | 0.62 | 0.26 |
| C_NaCa | 0.70 | 0.61 | 0.70 | 0.61 |
| C_K1 | 0.71 | 0.70 | 0.71 | 0.70 |
| C_bCa | 0.14 | 0.13 | 0.14 | 0.13 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.05 | 0.05 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

