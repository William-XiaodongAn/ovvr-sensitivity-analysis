# 1D: Mexiletine I (BCL 700 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl700_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 196.5 ms after the stimulus, dV/dt_max 230 mV/ms, APD30/50/80/90 256.4, 282.6, 302.0, 308.2 ms. 0D cell: activation 1.0 ms, APD90 310.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255.5, 65.64, 33.48, 24.87, 12.55 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 680 | C_Na +0.91, D -0.41 | 0.506 |
| v1 | 300 | D +0.91, C_Na +0.41 | 0.161 |
| v2 | 137 | C_CaL -0.91, C_to +0.25, C_NaK +0.23 | 1.370 |
| v3 | 62 | C_K1 +0.60, C_NaCa -0.51, C_NaK +0.37 | 0.377 |
| v4 | 48.2 | C_to +0.80, C_K1 +0.38, C_Ks -0.27 | 0.322 |
| v5 | 27.8 | C_Ks +0.72, C_Kr +0.39, C_pK -0.33 | 0.510 |
| v6 | 21.9 | C_pK +0.62, C_NaK +0.48, C_K1 -0.37 | 0.177 |
| v7 | 17.5 | C_pK +0.54, C_NaCa +0.53, C_Kr +0.43 | 0.079 |
| v8 | 6.52 | C_Kr +0.62, C_NaCa -0.49, C_K1 -0.41 | 0.097 |
| v9 | 4.18 | C_Ks +0.57, C_NaK -0.45, C_Kr -0.42 | 0.054 |
| v10 | 1.82 | C_bCa +0.78, C_pCa +0.38, C_NaK +0.35 | 0.055 |
| v11 | 0.0715 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.063 |
| v12 | 0.00867 | C_bNa -0.94, C_bCa +0.33 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.95 | 0.50 |
| C_CaL | 0.95 | 0.94 |
| C_Ks | 0.80 | 0.75 |
| C_pK | 0.43 | 0.37 |
| C_NaK | 0.48 | 0.46 |
| C_Kr | 0.49 | 0.49 |
| C_NaCa | 0.61 | 0.56 |
| C_K1 | 0.72 | 0.61 |
| C_bCa | 0.13 | 0.13 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.05 | 0.05 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 585 | C_Na +1.00 | 0.513 | 0.537 |
| v1 | 147 | C_CaL +0.80, C_to -0.53, C_NaK -0.18 | 1.224 | 1.181 |
| v2 | 74.9 | C_to -0.72, C_NaK +0.38, C_CaL -0.28 | 0.703 | 0.684 |
| v3 | 55.7 | C_K1 -0.69, C_NaCa +0.51, C_to -0.33 | 0.224 | 0.232 |
| v4 | 28.1 | C_Ks -0.71, C_pK +0.53, C_Kr -0.37 | 0.510 | 0.515 |
| v5 | 17.9 | C_NaCa -0.57, C_K1 -0.51, C_Kr -0.40 | 0.119 | 0.131 |
| v6 | 10.9 | C_pK -0.66, C_CaL -0.41, C_Kr -0.39 | 0.075 | 0.081 |
| v7 | 6.31 | C_Kr -0.53, C_NaCa +0.47, C_NaK +0.43 | 0.092 | 0.088 |
| v8 | 4.83 | C_Ks +0.56, C_NaK -0.52, C_Kr -0.40 | 0.043 | 0.061 |
| v9 | 1.15 | C_bCa -0.78, C_NaK -0.39, C_pCa -0.36 | 0.055 | 0.055 |
| v10 | 0.141 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.21 | 0.052 | 0.056 |
| v11 | 0.00921 | C_bNa +0.94, C_bCa -0.34 | 0.015 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.90 | 0.90 | 0.90 | 0.90 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.77 | 0.77 | 0.77 | 0.77 |
| C_pK | 0.58 | 0.58 | 0.58 | 0.58 |
| C_NaK | 0.42 | 0.42 | 0.42 | 0.42 |
| C_Kr | 0.43 | 0.43 | 0.43 | 0.43 |
| C_NaCa | 0.32 | 0.32 | 0.32 | 0.32 |
| C_K1 | 0.22 | 0.22 | 0.22 | 0.22 |
| C_bCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

