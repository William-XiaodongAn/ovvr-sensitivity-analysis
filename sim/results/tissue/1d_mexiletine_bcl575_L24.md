# 1D: Mexiletine I (BCL 575 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl575_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 200.8 ms after the stimulus, dV/dt_max 215 mV/ms, APD30/50/80/90 245.1, 270.9, 290.3, 296.6 ms. 0D cell: activation 1.0 ms, APD90 299.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.8, 61.18, 32.5, 25.44, 11.43 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 659 | C_Na +0.91, D -0.42 | 0.509 |
| v1 | 289 | D +0.91, C_Na +0.42 | 0.164 |
| v2 | 126 | C_CaL -0.91, C_NaK +0.25, C_to +0.23 | 1.400 |
| v3 | 65 | C_K1 +0.63, C_NaCa -0.58, C_NaK +0.34 | 0.330 |
| v4 | 43.6 | C_to +0.83, C_Ks -0.32, C_K1 +0.28 | 0.352 |
| v5 | 25.8 | C_Ks +0.66, C_Kr +0.45, C_to +0.37 | 0.423 |
| v6 | 21 | C_NaK -0.50, C_K1 +0.47, C_pK -0.45 | 0.191 |
| v7 | 16.4 | C_pK -0.72, C_NaCa -0.44, C_Kr -0.32 | 0.049 |
| v8 | 6.55 | C_Kr +0.62, C_NaCa -0.48, C_K1 -0.41 | 0.115 |
| v9 | 3.69 | C_Ks +0.60, C_NaK -0.44, C_Kr -0.39 | 0.046 |
| v10 | 1.79 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.31 | 0.050 |
| v11 | 0.078 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.056 |
| v12 | 0.00869 | C_bNa +0.94, C_bCa -0.34 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.43 |
| C_CaL | 0.96 | 0.94 |
| C_Ks | 0.75 | 0.67 |
| C_pK | 0.33 | 0.27 |
| C_NaK | 0.51 | 0.33 |
| C_Kr | 0.53 | 0.46 |
| C_NaCa | 0.65 | 0.25 |
| C_K1 | 0.70 | 0.12 |
| C_bCa | 0.13 | 0.04 |
| C_pCa | 0.08 | 0.05 |
| C_bNa | 0.05 | 0.01 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 564 | C_Na +1.00 | 0.514 | 0.544 |
| v1 | 137 | C_CaL -0.79, C_to +0.54, C_NaK +0.20 | 1.233 | 1.187 |
| v2 | 72.7 | C_to -0.62, C_NaK +0.41, C_NaCa -0.37 | 0.695 | 0.682 |
| v3 | 56.9 | C_K1 -0.62, C_to -0.48, C_NaCa +0.47 | 0.380 | 0.380 |
| v4 | 25.6 | C_Ks -0.67, C_Kr -0.47, C_pK +0.46 | 0.432 | 0.438 |
| v5 | 17.9 | C_K1 -0.54, C_NaCa -0.53, C_Kr -0.34 | 0.072 | 0.095 |
| v6 | 10.1 | C_pK -0.69, C_Kr -0.42, C_CaL -0.38 | 0.107 | 0.105 |
| v7 | 6.22 | C_Kr -0.50, C_NaK +0.47, C_NaCa +0.46 | 0.085 | 0.091 |
| v8 | 4.47 | C_Ks +0.59, C_NaK -0.52, C_Kr -0.38 | 0.040 | 0.056 |
| v9 | 1.15 | C_bCa -0.79, C_pCa -0.36, C_NaK -0.35 | 0.052 | 0.049 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.21 | 0.055 | 0.054 |
| v11 | 0.00904 | C_bNa +0.94, C_bCa -0.34 | 0.015 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.091 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.73 | 0.73 | 0.73 | 0.73 |
| C_pK | 0.53 | 0.53 | 0.53 | 0.53 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.54 | 0.54 | 0.54 | 0.54 |
| C_NaCa | 0.66 | 0.66 | 0.66 | 0.66 |
| C_K1 | 0.71 | 0.71 | 0.71 | 0.71 |
| C_bCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

