# 1D: Terfenadine I (BCL 650 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl650_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.1 ms after the stimulus, dV/dt_max 260 mV/ms, APD30/50/80/90 249.0, 277.0, 299.2, 306.5 ms. 0D cell: activation 0.9 ms, APD90 307.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 237.7, 68.81, 36.43, 27.7, 14.01 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 717 | C_Na +0.92, D -0.39 | 0.492 |
| v1 | 318 | D +0.92, C_Na +0.39 | 0.146 |
| v2 | 143 | C_CaL -0.90, C_to +0.27, C_NaK +0.23 | 1.268 |
| v3 | 68.1 | C_K1 +0.61, C_NaCa -0.56, C_NaK +0.36 | 0.384 |
| v4 | 53.7 | C_to +0.78, C_K1 +0.36, C_Ks -0.36 | 0.355 |
| v5 | 30.8 | C_Ks +0.77, C_pK -0.40, C_to +0.34 | 0.484 |
| v6 | 21.4 | C_pK +0.61, C_NaK +0.50, C_K1 -0.37 | 0.157 |
| v7 | 16.5 | C_NaCa +0.56, C_pK +0.49, C_K1 +0.48 | 0.102 |
| v8 | 6.21 | C_NaK -0.54, C_NaCa -0.52, C_Kr +0.40 | 0.093 |
| v9 | 4.08 | C_Kr +0.78, C_Ks -0.41, C_NaK +0.30 | 0.035 |
| v10 | 1.87 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.31 | 0.043 |
| v11 | 0.0787 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.050 |
| v12 | 0.00883 | C_bNa +0.94, C_bCa -0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.53 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.89 | 0.81 |
| C_pK | 0.47 | 0.43 |
| C_NaK | 0.47 | 0.45 |
| C_Kr | 0.28 | 0.28 |
| C_NaCa | 0.62 | 0.57 |
| C_K1 | 0.71 | 0.61 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 627 | C_Na +1.00 | 0.523 | 0.517 |
| v1 | 154 | C_CaL +0.79, C_to -0.54, C_NaK -0.18 | 1.116 | 1.062 |
| v2 | 81.5 | C_to -0.71, C_NaK +0.37, C_Ks +0.33 | 0.705 | 0.674 |
| v3 | 62 | C_K1 -0.69, C_NaCa +0.55, C_to -0.31 | 0.240 | 0.239 |
| v4 | 31.3 | C_Ks -0.78, C_pK +0.53, C_Kr -0.20 | 0.475 | 0.479 |
| v5 | 17.2 | C_K1 -0.61, C_NaCa -0.58, C_NaK +0.33 | 0.137 | 0.150 |
| v6 | 12.2 | C_pK -0.75, C_CaL -0.42, C_Ks -0.29 | 0.049 | 0.053 |
| v7 | 6.28 | C_NaK +0.63, C_NaCa +0.53, C_bCa -0.37 | 0.105 | 0.110 |
| v8 | 4.71 | C_Kr -0.80, C_Ks +0.39, C_NaK -0.29 | 0.024 | 0.027 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.37, C_pCa -0.35 | 0.042 | 0.042 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.049 | 0.051 |
| v11 | 0.00979 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.58 | 0.58 | 0.58 | 0.58 |
| C_NaK | 0.41 | 0.41 | 0.41 | 0.41 |
| C_Kr | 0.24 | 0.24 | 0.24 | 0.24 |
| C_NaCa | 0.27 | 0.27 | 0.27 | 0.27 |
| C_K1 | 0.22 | 0.22 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

