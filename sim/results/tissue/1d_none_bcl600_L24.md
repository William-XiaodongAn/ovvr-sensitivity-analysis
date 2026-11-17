# 1D: test3(none) (BCL 600 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl600_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 188.8 ms after the stimulus, dV/dt_max 254 mV/ms, APD30/50/80/90 233.9, 257.9, 276.7, 283.2 ms. 0D cell: activation 0.9 ms, APD90 284.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.9, 67.67, 35.71, 28.5, 12.6 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 709 | C_Na +0.92, D -0.40 | 0.495 |
| v1 | 314 | D +0.92, C_Na +0.40 | 0.156 |
| v2 | 141 | C_CaL -0.91, C_to +0.26, C_NaK +0.24 | 1.380 |
| v3 | 71.3 | C_NaCa -0.61, C_K1 +0.59, C_NaK +0.34 | 0.334 |
| v4 | 51.2 | C_to +0.83, C_Ks -0.33, C_K1 +0.27 | 0.389 |
| v5 | 28.3 | C_Ks -0.70, C_Kr -0.43, C_to -0.34 | 0.434 |
| v6 | 20.6 | C_NaK +0.57, C_K1 -0.47, C_pK +0.41 | 0.162 |
| v7 | 17.2 | C_pK +0.69, C_NaCa +0.44, C_Kr +0.39 | 0.044 |
| v8 | 7.33 | C_Kr +0.51, C_NaCa -0.51, C_K1 -0.45 | 0.109 |
| v9 | 4.59 | C_Ks +0.57, C_Kr -0.50, C_NaK -0.39 | 0.039 |
| v10 | 1.84 | C_bCa -0.80, C_pCa -0.38, C_NaK -0.30 | 0.042 |
| v11 | 0.0777 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.055 |
| v12 | 0.0108 | C_bNa -0.94, C_bCa +0.33 | 0.020 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.93 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.80 | 0.79 |
| C_pK | 0.36 | 0.36 |
| C_NaK | 0.47 | 0.32 |
| C_Kr | 0.52 | 0.45 |
| C_NaCa | 0.68 | 0.30 |
| C_K1 | 0.66 | 0.29 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.05 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 613 | C_Na +1.00 | 0.516 | 0.523 |
| v1 | 151 | C_CaL +0.80, C_to -0.54, C_NaK -0.19 | 1.235 | 1.178 |
| v2 | 79.9 | C_to -0.66, C_NaK +0.39, C_NaCa -0.34 | 0.706 | 0.684 |
| v3 | 63.8 | C_K1 -0.60, C_NaCa +0.55, C_to -0.44 | 0.353 | 0.349 |
| v4 | 28.2 | C_Ks -0.71, C_pK +0.47, C_Kr -0.43 | 0.432 | 0.435 |
| v5 | 18.4 | C_K1 -0.54, C_NaCa -0.50, C_Kr -0.42 | 0.084 | 0.096 |
| v6 | 11.4 | C_pK -0.72, C_CaL -0.38, C_Kr -0.34 | 0.078 | 0.080 |
| v7 | 7.34 | C_NaK +0.53, C_NaCa +0.52, C_Kr -0.43 | 0.110 | 0.112 |
| v8 | 5.43 | C_Ks +0.56, C_Kr -0.50, C_NaK -0.44 | 0.037 | 0.048 |
| v9 | 1.09 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.35 | 0.043 | 0.042 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.050 | 0.050 |
| v11 | 0.0108 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.86 | 0.97 | 0.86 |
| C_CaL | 0.90 | 0.85 | 0.90 | 0.85 |
| C_Ks | 0.78 | 0.77 | 0.78 | 0.77 |
| C_pK | 0.52 | 0.50 | 0.52 | 0.50 |
| C_NaK | 0.44 | 0.44 | 0.44 | 0.44 |
| C_Kr | 0.51 | 0.49 | 0.51 | 0.49 |
| C_NaCa | 0.67 | 0.39 | 0.67 | 0.39 |
| C_K1 | 0.67 | 0.30 | 0.67 | 0.30 |
| C_bCa | 0.12 | 0.09 | 0.12 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

