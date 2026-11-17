# 1D: Sotalol I (BCL 750 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl750_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.6 ms after the stimulus, dV/dt_max 287 mV/ms, APD30/50/80/90 241.6, 267.6, 287.9, 294.2 ms. 0D cell: activation 0.9 ms, APD90 295.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248, 64.86, 33.71, 23.58, 12.46 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 762 | C_Na +0.92, D -0.39 | 0.482 |
| v1 | 337 | D +0.92, C_Na +0.39 | 0.136 |
| v2 | 129 | C_CaL -0.88, C_to +0.36, C_NaK +0.20 | 1.145 |
| v3 | 59.6 | C_to -0.55, C_K1 +0.49, C_NaK +0.40 | 0.510 |
| v4 | 49.4 | C_to +0.61, C_K1 +0.59, C_NaCa -0.36 | 0.306 |
| v5 | 27.1 | C_Ks +0.78, C_pK -0.41, C_to +0.30 | 0.492 |
| v6 | 18.5 | C_K1 -0.53, C_NaK +0.49, C_NaCa -0.48 | 0.148 |
| v7 | 14.9 | C_pK -0.75, C_NaCa -0.39, C_Kr -0.29 | 0.032 |
| v8 | 4.81 | C_Kr -0.60, C_NaCa +0.52, C_NaK +0.43 | 0.071 |
| v9 | 3.72 | C_Kr -0.60, C_Ks +0.46, C_NaK -0.44 | 0.031 |
| v10 | 1.81 | C_bCa +0.80, C_pCa +0.35, C_NaK +0.32 | 0.051 |
| v11 | 0.0797 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.047 |
| v12 | 0.00813 | C_bNa -0.94, C_bCa +0.34 | 0.012 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.72 |
| C_CaL | 0.93 | 0.91 |
| C_Ks | 0.88 | 0.84 |
| C_pK | 0.48 | 0.45 |
| C_NaK | 0.45 | 0.45 |
| C_Kr | 0.34 | 0.33 |
| C_NaCa | 0.53 | 0.39 |
| C_K1 | 0.78 | 0.50 |
| C_bCa | 0.15 | 0.13 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 669 | C_Na +1.00 | 0.549 | 0.507 |
| v1 | 145 | C_CaL +0.73, C_to -0.64 | 0.963 | 0.906 |
| v2 | 75.4 | C_to -0.68, C_CaL -0.44, C_NaK +0.36 | 0.771 | 0.745 |
| v3 | 52.7 | C_K1 +0.76, C_NaCa -0.48, C_CaL +0.23 | 0.178 | 0.177 |
| v4 | 27.9 | C_Ks -0.80, C_pK +0.47, C_Kr -0.25 | 0.500 | 0.506 |
| v5 | 17.4 | C_NaCa +0.62, C_K1 +0.54, C_NaK -0.36 | 0.115 | 0.128 |
| v6 | 13.8 | C_pK -0.79, C_CaL -0.40, C_Ks -0.24 | 0.036 | 0.038 |
| v7 | 4.97 | C_Kr -0.75, C_NaCa +0.42, C_K1 +0.29 | 0.077 | 0.066 |
| v8 | 4.16 | C_NaK -0.59, C_Kr -0.41, C_NaCa -0.40 | 0.055 | 0.061 |
| v9 | 1.25 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.049 | 0.050 |
| v10 | 0.153 | C_pCa +0.93, C_bCa -0.24, C_NaK -0.21 | 0.044 | 0.048 |
| v11 | 0.00888 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.52 | 0.52 | 0.52 | 0.52 |
| C_NaK | 0.39 | 0.39 | 0.39 | 0.39 |
| C_Kr | 0.29 | 0.29 | 0.29 | 0.29 |
| C_NaCa | 0.21 | 0.21 | 0.21 | 0.21 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

