# 1D: test3(none) (BCL 650 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl650_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.2 ms after the stimulus, dV/dt_max 259 mV/ms, APD30/50/80/90 238.2, 262.3, 281.1, 287.5 ms. 0D cell: activation 0.9 ms, APD90 289.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.8, 69.52, 36.19, 28.15, 13.18 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 716 | C_Na +0.92, D -0.39 | 0.492 |
| v1 | 318 | D +0.92, C_Na +0.39 | 0.149 |
| v2 | 145 | C_CaL -0.91, C_to +0.27, C_NaK +0.23 | 1.361 |
| v3 | 69.7 | C_NaCa -0.58, C_K1 +0.58, C_NaK +0.35 | 0.351 |
| v4 | 53.1 | C_to +0.81, C_Ks -0.32, C_K1 +0.31 | 0.373 |
| v5 | 29.3 | C_Ks +0.72, C_Kr +0.40, C_pK -0.33 | 0.466 |
| v6 | 20.8 | C_NaK +0.56, C_pK +0.49, C_K1 -0.43 | 0.150 |
| v7 | 17.7 | C_pK +0.63, C_NaCa +0.47, C_Kr +0.44 | 0.051 |
| v8 | 7.29 | C_NaCa +0.52, C_Kr -0.50, C_K1 +0.44 | 0.107 |
| v9 | 4.82 | C_Ks +0.55, C_Kr -0.52, C_NaK -0.39 | 0.043 |
| v10 | 1.86 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.31 | 0.045 |
| v11 | 0.0754 | C_pCa -0.92, C_bCa +0.31, C_NaK +0.21 | 0.050 |
| v12 | 0.011 | C_bNa -0.94, C_bCa +0.33 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.42 |
| C_CaL | 0.95 | 0.93 |
| C_Ks | 0.81 | 0.73 |
| C_pK | 0.40 | 0.36 |
| C_NaK | 0.46 | 0.25 |
| C_Kr | 0.49 | 0.41 |
| C_NaCa | 0.67 | 0.20 |
| C_K1 | 0.67 | 0.09 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.07 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 626 | C_Na +1.00 | 0.515 | 0.518 |
| v1 | 156 | C_CaL +0.80, C_to -0.53, C_NaK -0.18 | 1.219 | 1.176 |
| v2 | 80.9 | C_to -0.70, C_NaK +0.38, C_CaL -0.29 | 0.705 | 0.678 |
| v3 | 63 | C_K1 -0.63, C_NaCa +0.57, C_to -0.36 | 0.283 | 0.277 |
| v4 | 29.5 | C_Ks -0.73, C_pK +0.49, C_Kr -0.39 | 0.465 | 0.466 |
| v5 | 18.5 | C_K1 -0.52, C_NaCa -0.51, C_Kr -0.45 | 0.094 | 0.104 |
| v6 | 11.9 | C_pK -0.70, C_CaL -0.39, C_Kr -0.32 | 0.070 | 0.074 |
| v7 | 7.33 | C_NaCa +0.52, C_NaK +0.52, C_Kr -0.44 | 0.107 | 0.103 |
| v8 | 5.64 | C_Ks +0.54, C_Kr -0.51, C_NaK -0.45 | 0.037 | 0.050 |
| v9 | 1.09 | C_bCa -0.80, C_NaK -0.37, C_pCa -0.35 | 0.043 | 0.047 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.049 | 0.048 |
| v11 | 0.0111 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.89 | 0.97 | 0.89 |
| C_CaL | 0.90 | 0.86 | 0.90 | 0.86 |
| C_Ks | 0.80 | 0.79 | 0.80 | 0.79 |
| C_pK | 0.55 | 0.53 | 0.55 | 0.53 |
| C_NaK | 0.43 | 0.42 | 0.43 | 0.42 |
| C_Kr | 0.48 | 0.45 | 0.48 | 0.45 |
| C_NaCa | 0.66 | 0.33 | 0.66 | 0.33 |
| C_K1 | 0.67 | 0.24 | 0.67 | 0.24 |
| C_bCa | 0.12 | 0.08 | 0.12 | 0.08 |
| C_pCa | 0.08 | 0.07 | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

