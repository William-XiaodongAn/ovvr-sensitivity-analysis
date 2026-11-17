# 1D: Mexiletine I (BCL 450 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl450_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 212.0 ms after the stimulus, dV/dt_max 183 mV/ms, APD30/50/80/90 223.6, 248.2, 267.3, 273.6 ms. 0D cell: activation 1.0 ms, APD90 276.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.1, 53.58, 32.13, 23.96, 10.28 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 615 | C_Na +0.90, D -0.44 | 0.519 |
| v1 | 266 | D +0.90, C_Na +0.44 | 0.180 |
| v2 | 111 | C_CaL -0.90, C_NaK +0.30, C_to +0.19 | 1.405 |
| v3 | 69.3 | C_K1 -0.64, C_NaCa +0.62, C_NaK -0.29 | 0.324 |
| v4 | 35.2 | C_to +0.78, C_Ks -0.41, C_NaK -0.29 | 0.363 |
| v5 | 23.1 | C_Kr -0.53, C_Ks -0.52, C_to -0.49 | 0.299 |
| v6 | 20.4 | C_K1 +0.55, C_NaK -0.49, C_NaCa +0.37 | 0.109 |
| v7 | 13.1 | C_pK +0.81, C_NaCa +0.33, C_Ks -0.31 | 0.069 |
| v8 | 6.05 | C_Kr +0.66, C_NaCa -0.42, C_K1 -0.40 | 0.132 |
| v9 | 2.76 | C_Ks +0.62, C_NaK -0.48, C_pK +0.43 | 0.061 |
| v10 | 1.57 | C_bCa -0.82, C_pCa -0.37, C_bNa -0.29 | 0.047 |
| v11 | 0.0781 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.060 |
| v12 | 0.00739 | C_bNa +0.94, C_bCa -0.34 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.95 | 0.19 |
| C_CaL | 0.96 | 0.90 |
| C_Ks | 0.67 | 0.13 |
| C_pK | 0.22 | 0.11 |
| C_NaK | 0.53 | 0.30 |
| C_Kr | 0.61 | 0.12 |
| C_NaCa | 0.71 | 0.08 |
| C_K1 | 0.69 | 0.07 |
| C_bCa | 0.13 | 0.05 |
| C_pCa | 0.09 | 0.05 |
| C_bNa | 0.05 | 0.01 |
| D | 0.44 | 0.44 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 518 | C_Na +1.00 | 0.521 | 0.563 |
| v1 | 120 | C_CaL -0.79, C_to +0.54, C_NaK +0.22 | 1.203 | 1.178 |
| v2 | 71.8 | C_NaCa -0.55, C_K1 +0.55, C_to -0.40 | 0.603 | 0.611 |
| v3 | 53.6 | C_to -0.66, C_K1 -0.44, C_CaL -0.38 | 0.514 | 0.517 |
| v4 | 23 | C_Kr -0.62, C_Ks -0.52, C_NaCa -0.41 | 0.308 | 0.320 |
| v5 | 16.7 | C_K1 -0.54, C_Ks +0.43, C_NaCa -0.43 | 0.037 | 0.056 |
| v6 | 8.25 | C_pK -0.71, C_Kr -0.47, C_CaL -0.31 | 0.123 | 0.128 |
| v7 | 5.39 | C_Kr +0.48, C_NaK -0.44, C_NaCa -0.40 | 0.071 | 0.073 |
| v8 | 3.65 | C_NaK -0.60, C_Ks +0.58, C_pK +0.36 | 0.047 | 0.071 |
| v9 | 1.12 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.29 | 0.059 | 0.054 |
| v10 | 0.122 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.21 | 0.059 | 0.060 |
| v11 | 0.00775 | C_bNa +0.94, C_bCa -0.35 | 0.015 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.098 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.94 | 0.95 | 0.94 |
| C_CaL | 0.89 | 0.87 | 0.89 | 0.87 |
| C_Ks | 0.62 | 0.32 | 0.62 | 0.32 |
| C_pK | 0.35 | 0.20 | 0.35 | 0.20 |
| C_NaK | 0.49 | 0.48 | 0.49 | 0.48 |
| C_Kr | 0.67 | 0.26 | 0.67 | 0.26 |
| C_NaCa | 0.75 | 0.62 | 0.75 | 0.62 |
| C_K1 | 0.73 | 0.70 | 0.73 | 0.70 |
| C_bCa | 0.15 | 0.13 | 0.15 | 0.13 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.06 | 0.05 | 0.06 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

