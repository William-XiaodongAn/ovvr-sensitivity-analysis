# 1D: Mexiletine I (BCL 750 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl750_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 195.5 ms after the stimulus, dV/dt_max 234 mV/ms, APD30/50/80/90 259.6, 285.8, 305.2, 311.3 ms. 0D cell: activation 1.0 ms, APD90 313.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 257.2, 66.9, 33.85, 24.46, 12.94 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 684 | C_Na +0.91, D -0.41 | 0.507 |
| v1 | 303 | D +0.91, C_Na +0.41 | 0.166 |
| v2 | 140 | C_CaL -0.91, C_to +0.25, C_NaK +0.22 | 1.352 |
| v3 | 61 | C_K1 +0.57, C_NaCa -0.47, C_to -0.40 | 0.413 |
| v4 | 49.2 | C_to +0.77, C_K1 +0.43, C_NaCa -0.28 | 0.295 |
| v5 | 28.5 | C_Ks +0.73, C_pK -0.37, C_Kr +0.37 | 0.541 |
| v6 | 22.2 | C_pK +0.65, C_NaK +0.47, C_K1 -0.34 | 0.160 |
| v7 | 17.6 | C_NaCa +0.56, C_pK +0.48, C_Kr +0.44 | 0.101 |
| v8 | 6.42 | C_Kr +0.64, C_NaCa -0.48, C_K1 -0.41 | 0.100 |
| v9 | 4.23 | C_Ks +0.55, C_NaK -0.48, C_Kr -0.40 | 0.052 |
| v10 | 1.81 | C_bCa +0.77, C_pCa +0.38, C_NaK +0.36 | 0.056 |
| v11 | 0.0689 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.058 |
| v12 | 0.00845 | C_bNa -0.94, C_bCa +0.34 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.94 | 0.54 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.81 | 0.77 |
| C_pK | 0.47 | 0.41 |
| C_NaK | 0.46 | 0.46 |
| C_Kr | 0.48 | 0.48 |
| C_NaCa | 0.59 | 0.52 |
| C_K1 | 0.73 | 0.59 |
| C_bCa | 0.13 | 0.13 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 591 | C_Na +1.00 | 0.513 | 0.536 |
| v1 | 150 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.211 | 1.158 |
| v2 | 75.7 | C_to -0.74, C_NaK +0.36, C_CaL -0.30 | 0.699 | 0.673 |
| v3 | 54.7 | C_K1 -0.71, C_NaCa +0.51, C_to -0.29 | 0.183 | 0.186 |
| v4 | 28.9 | C_Ks -0.72, C_pK +0.54, C_Kr -0.35 | 0.531 | 0.537 |
| v5 | 17.9 | C_NaCa -0.58, C_K1 -0.49, C_Kr -0.41 | 0.125 | 0.135 |
| v6 | 11.1 | C_pK -0.65, C_CaL -0.41, C_Kr -0.38 | 0.070 | 0.076 |
| v7 | 6.26 | C_Kr -0.57, C_NaCa +0.46, C_NaK +0.39 | 0.090 | 0.087 |
| v8 | 4.84 | C_NaK -0.55, C_Ks +0.53, C_Kr -0.37 | 0.048 | 0.069 |
| v9 | 1.13 | C_bCa -0.78, C_NaK -0.40, C_pCa -0.36 | 0.056 | 0.057 |
| v10 | 0.141 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.051 | 0.055 |
| v11 | 0.0091 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.090 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.78 | 0.78 | 0.78 | 0.78 |
| C_pK | 0.60 | 0.60 | 0.60 | 0.60 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.40 | 0.40 | 0.40 | 0.40 |
| C_NaCa | 0.29 | 0.29 | 0.29 | 0.29 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

