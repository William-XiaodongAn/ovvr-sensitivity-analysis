# 1D: Terfenadine I (BCL 850 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl850_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.0 ms after the stimulus, dV/dt_max 281 mV/ms, APD30/50/80/90 258.4, 286.3, 307.9, 314.8 ms. 0D cell: activation 0.9 ms, APD90 315.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 243.2, 73.7, 38.25, 25.54, 15.81 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 745 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 332 | D +0.92, C_Na +0.39 | 0.143 |
| v2 | 155 | C_CaL -0.90, C_to +0.29, C_NaK +0.20 | 1.168 |
| v3 | 66.4 | C_to -0.67, C_Ks +0.37, C_NaK +0.36 | 0.508 |
| v4 | 55.7 | C_K1 +0.65, C_to +0.50, C_NaCa -0.46 | 0.196 |
| v5 | 34.5 | C_Ks +0.78, C_pK -0.49, C_to +0.27 | 0.568 |
| v6 | 22 | C_pK +0.65, C_NaK +0.44, C_CaL +0.36 | 0.112 |
| v7 | 16.8 | C_NaCa +0.60, C_K1 +0.50, C_pK +0.36 | 0.136 |
| v8 | 5.78 | C_NaCa +0.55, C_NaK +0.55, C_Kr -0.38 | 0.087 |
| v9 | 4.29 | C_Kr +0.80, C_Ks -0.37, C_NaK +0.31 | 0.035 |
| v10 | 1.83 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.34 | 0.049 |
| v11 | 0.0701 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.047 |
| v12 | 0.00831 | C_bNa -0.94, C_bCa +0.33 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.79 | 0.79 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.54 | 0.54 |
| C_NaK | 0.41 | 0.41 |
| C_Kr | 0.24 | 0.24 |
| C_NaCa | 0.33 | 0.33 |
| C_K1 | 0.37 | 0.37 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 654 | C_Na +1.00 | 0.524 | 0.513 |
| v1 | 165 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.061 | 1.005 |
| v2 | 85.5 | C_to -0.76, C_Ks +0.36, C_CaL -0.33 | 0.683 | 0.647 |
| v3 | 57.1 | C_K1 -0.74, C_NaCa +0.54, C_NaK -0.21 | 0.165 | 0.172 |
| v4 | 35.4 | C_Ks -0.78, C_pK +0.56, C_Kr -0.16 | 0.565 | 0.569 |
| v5 | 17 | C_NaCa -0.61, C_K1 -0.56, C_NaK +0.35 | 0.135 | 0.149 |
| v6 | 13.2 | C_pK -0.72, C_CaL -0.43, C_Ks -0.33 | 0.029 | 0.035 |
| v7 | 5.82 | C_NaK +0.62, C_NaCa +0.56, C_bCa -0.38 | 0.100 | 0.096 |
| v8 | 4.8 | C_Kr -0.82, C_Ks +0.35, C_NaK -0.29 | 0.024 | 0.030 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.40, C_pCa -0.34 | 0.048 | 0.052 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.046 | 0.047 |
| v11 | 0.00959 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.19 | 0.19 | 0.19 | 0.19 |
| C_NaCa | 0.16 | 0.16 | 0.16 | 0.16 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

