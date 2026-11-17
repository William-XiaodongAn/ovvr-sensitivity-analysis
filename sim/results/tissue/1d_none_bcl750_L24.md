# 1D: test3(none) (BCL 750 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl750_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.9 ms after the stimulus, dV/dt_max 270 mV/ms, APD30/50/80/90 244.7, 269.0, 287.5, 293.8 ms. 0D cell: activation 0.9 ms, APD90 294.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239, 72.2, 37.05, 27.04, 14.14 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 729 | C_Na +0.92, D -0.39 | 0.492 |
| v1 | 324 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 151 | C_CaL -0.91, C_to +0.28, C_NaK +0.21 | 1.313 |
| v3 | 67.1 | C_K1 +0.52, C_NaCa -0.49, C_to -0.45 | 0.419 |
| v4 | 55.4 | C_to +0.73, C_K1 +0.44, C_NaCa -0.35 | 0.315 |
| v5 | 31.2 | C_Ks +0.74, C_pK -0.40, C_Kr +0.35 | 0.518 |
| v6 | 21.2 | C_pK +0.61, C_NaK +0.52, C_K1 -0.35 | 0.127 |
| v7 | 18.3 | C_NaCa +0.52, C_pK +0.49, C_Kr +0.49 | 0.081 |
| v8 | 7.05 | C_NaCa +0.53, C_Kr -0.52, C_K1 +0.43 | 0.103 |
| v9 | 5.04 | C_Ks +0.52, C_Kr -0.52, C_NaK -0.43 | 0.047 |
| v10 | 1.84 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.34 | 0.050 |
| v11 | 0.0705 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.048 |
| v12 | 0.0108 | C_bNa -0.94, C_bCa +0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.60 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.84 | 0.79 |
| C_pK | 0.48 | 0.44 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.46 | 0.46 |
| C_NaCa | 0.63 | 0.53 |
| C_K1 | 0.68 | 0.53 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 640 | C_Na +1.00 | 0.515 | 0.515 |
| v1 | 162 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.189 | 1.136 |
| v2 | 82.9 | C_to -0.75, C_NaK +0.34, C_CaL -0.31 | 0.695 | 0.675 |
| v3 | 60.5 | C_K1 -0.67, C_NaCa +0.57, C_to -0.27 | 0.193 | 0.188 |
| v4 | 31.6 | C_Ks -0.74, C_pK +0.53, C_Kr -0.33 | 0.514 | 0.516 |
| v5 | 18.6 | C_NaCa -0.54, C_K1 -0.49, C_Kr -0.47 | 0.103 | 0.118 |
| v6 | 12.5 | C_pK -0.68, C_CaL -0.41, C_K1 +0.30 | 0.057 | 0.069 |
| v7 | 7.13 | C_NaCa +0.51, C_Kr -0.50, C_NaK +0.46 | 0.100 | 0.103 |
| v8 | 5.78 | C_Ks +0.50, C_NaK -0.50, C_Kr -0.49 | 0.042 | 0.057 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.39, C_pCa -0.35 | 0.046 | 0.051 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.046 | 0.047 |
| v11 | 0.0111 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.58 | 0.58 | 0.58 | 0.58 |
| C_NaK | 0.38 | 0.38 | 0.38 | 0.38 |
| C_Kr | 0.39 | 0.39 | 0.39 | 0.39 |
| C_NaCa | 0.25 | 0.25 | 0.25 | 0.25 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

