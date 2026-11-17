# 1D: Mexiletine I (BCL 525 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl525_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 203.5 ms after the stimulus, dV/dt_max 207 mV/ms, APD30/50/80/90 238.0, 263.4, 282.8, 289.2 ms. 0D cell: activation 1.0 ms, APD90 292.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.7, 58.58, 32.13, 25.19, 10.95 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 649 | C_Na +0.91, D -0.42 | 0.510 |
| v1 | 284 | D +0.90, C_Na +0.42 | 0.168 |
| v2 | 121 | C_CaL -0.91, C_NaK +0.27, C_to +0.22 | 1.402 |
| v3 | 66.6 | C_K1 +0.64, C_NaCa -0.60, C_NaK +0.32 | 0.313 |
| v4 | 41 | C_to +0.83, C_Ks -0.34, C_K1 +0.26 | 0.360 |
| v5 | 24.8 | C_Ks +0.62, C_Kr +0.48, C_to +0.40 | 0.381 |
| v6 | 20.7 | C_K1 +0.51, C_NaK -0.50, C_NaCa +0.36 | 0.171 |
| v7 | 15.4 | C_pK -0.78, C_NaCa -0.38, C_K1 -0.26 | 0.057 |
| v8 | 6.46 | C_Kr +0.63, C_NaCa -0.46, C_K1 -0.41 | 0.119 |
| v9 | 3.36 | C_Ks +0.62, C_NaK -0.46, C_pK +0.37 | 0.048 |
| v10 | 1.74 | C_bCa +0.80, C_pCa +0.37, C_NaK +0.28 | 0.045 |
| v11 | 0.0793 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.057 |
| v12 | 0.00834 | C_bNa +0.94, C_bCa -0.34 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.46 |
| C_CaL | 0.96 | 0.94 |
| C_Ks | 0.72 | 0.63 |
| C_pK | 0.28 | 0.22 |
| C_NaK | 0.53 | 0.34 |
| C_Kr | 0.56 | 0.49 |
| C_NaCa | 0.67 | 0.27 |
| C_K1 | 0.69 | 0.09 |
| C_bCa | 0.13 | 0.04 |
| C_pCa | 0.09 | 0.05 |
| C_bNa | 0.05 | 0.01 |
| D | 0.43 | 0.43 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 548 | C_Na +1.00 | 0.518 | 0.548 |
| v1 | 131 | C_CaL -0.79, C_to +0.54, C_NaK +0.20 | 1.219 | 1.183 |
| v2 | 71.8 | C_to -0.54, C_NaCa -0.44, C_K1 +0.43 | 0.678 | 0.666 |
| v3 | 56.3 | C_K1 -0.56, C_to -0.55, C_NaCa +0.41 | 0.439 | 0.434 |
| v4 | 24.5 | C_Ks -0.64, C_Kr -0.53, C_pK +0.41 | 0.383 | 0.397 |
| v5 | 17.6 | C_K1 -0.55, C_NaCa -0.50, C_pK -0.35 | 0.047 | 0.062 |
| v6 | 9.5 | C_pK -0.70, C_Kr -0.44, C_CaL -0.36 | 0.116 | 0.117 |
| v7 | 5.98 | C_Kr -0.50, C_NaK +0.45, C_NaCa +0.44 | 0.085 | 0.086 |
| v8 | 4.16 | C_Ks +0.59, C_NaK -0.56, C_pK +0.33 | 0.046 | 0.064 |
| v9 | 1.14 | C_bCa -0.80, C_pCa -0.37, C_NaK -0.32 | 0.054 | 0.050 |
| v10 | 0.135 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.21 | 0.056 | 0.055 |
| v11 | 0.00865 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.094 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.70 | 0.70 | 0.70 | 0.70 |
| C_pK | 0.48 | 0.48 | 0.48 | 0.48 |
| C_NaK | 0.47 | 0.47 | 0.47 | 0.47 |
| C_Kr | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaCa | 0.68 | 0.68 | 0.68 | 0.68 |
| C_K1 | 0.71 | 0.71 | 0.71 | 0.71 |
| C_bCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

