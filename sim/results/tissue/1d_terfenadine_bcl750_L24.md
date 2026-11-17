# 1D: Terfenadine I (BCL 750 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl750_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.6 ms after the stimulus, dV/dt_max 271 mV/ms, APD30/50/80/90 255.0, 283.1, 305.0, 312.1 ms. 0D cell: activation 0.9 ms, APD90 312.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239.5, 71.65, 37.44, 26.66, 15.06 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 733 | C_Na +0.92, D -0.39 | 0.490 |
| v1 | 326 | D +0.92, C_Na +0.39 | 0.144 |
| v2 | 150 | C_CaL -0.90, C_to +0.28, C_NaK +0.21 | 1.207 |
| v3 | 66.3 | C_to -0.51, C_K1 +0.50, C_NaCa -0.45 | 0.453 |
| v4 | 55.8 | C_to +0.67, C_K1 +0.52, C_NaCa -0.37 | 0.287 |
| v5 | 33 | C_Ks +0.78, C_pK -0.46, C_to +0.30 | 0.534 |
| v6 | 21.9 | C_pK +0.64, C_NaK +0.47, C_CaL +0.35 | 0.127 |
| v7 | 16.7 | C_NaCa +0.58, C_K1 +0.50, C_pK +0.41 | 0.120 |
| v8 | 6.07 | C_NaK +0.55, C_NaCa +0.54, C_Kr -0.37 | 0.089 |
| v9 | 4.23 | C_Kr +0.80, C_Ks -0.38, C_NaK +0.29 | 0.039 |
| v10 | 1.86 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.33 | 0.044 |
| v11 | 0.0728 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.051 |
| v12 | 0.00861 | C_bNa -0.94, C_bCa +0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.66 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.89 | 0.85 |
| C_pK | 0.53 | 0.50 |
| C_NaK | 0.44 | 0.44 |
| C_Kr | 0.27 | 0.27 |
| C_NaCa | 0.60 | 0.46 |
| C_K1 | 0.73 | 0.51 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 642 | C_Na +1.00 | 0.522 | 0.515 |
| v1 | 160 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.094 | 1.038 |
| v2 | 83.7 | C_to -0.75, C_Ks +0.35, C_NaK +0.34 | 0.690 | 0.656 |
| v3 | 59.7 | C_K1 -0.72, C_NaCa +0.55, C_to -0.24 | 0.182 | 0.178 |
| v4 | 33.7 | C_Ks -0.78, C_pK +0.55, C_Kr -0.18 | 0.531 | 0.533 |
| v5 | 17.1 | C_NaCa -0.59, C_K1 -0.59, C_NaK +0.35 | 0.137 | 0.152 |
| v6 | 12.8 | C_pK -0.73, C_CaL -0.43, C_Ks -0.32 | 0.037 | 0.044 |
| v7 | 6.17 | C_NaK +0.63, C_NaCa +0.55, C_bCa -0.38 | 0.101 | 0.098 |
| v8 | 4.77 | C_Kr -0.82, C_Ks +0.37, C_NaK -0.27 | 0.022 | 0.026 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.39, C_pCa -0.35 | 0.046 | 0.053 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.047 | 0.047 |
| v11 | 0.0098 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.084 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.38 | 0.38 | 0.38 | 0.38 |
| C_Kr | 0.21 | 0.21 | 0.21 | 0.21 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

