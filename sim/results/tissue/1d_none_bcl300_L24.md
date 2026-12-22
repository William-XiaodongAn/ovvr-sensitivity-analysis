# 1D: test3(none) (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl300_L24.npz), 20 beats, beat 21; A has 9750 rows.

Measured cell: activation 242.5 ms after the stimulus, dV/dt_max 121 mV/ms, APD30/50/80/90 169.7, 190.1, 207.6, 214.0 ms. 0D cell: activation 1.0 ms, APD90 214.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 194.9, 43.96, 36.95, 18.37, 10.06 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 518 | C_Na +0.88, D -0.48 | 0.580 |
| v1 | 216 | D +0.88, C_Na +0.48 | 0.240 |
| v2 | 96.6 | C_CaL -0.74, C_NaK +0.37, C_K1 +0.34 | inf |
| v3 | 81.7 | C_K1 +0.61, C_CaL +0.55, C_NaCa -0.53 | 0.474 |
| v4 | 26.2 | C_Ks +0.67, C_NaK +0.45, C_to -0.32 | 0.391 |
| v5 | 21.9 | C_NaCa -0.64, C_K1 -0.51, C_Kr -0.48 | 0.246 |
| v6 | 15 | C_to -0.92, C_NaK -0.25, C_CaL -0.24 | 0.035 |
| v7 | 8.12 | C_Kr -0.49, C_NaK +0.49, C_pK +0.46 | 0.125 |
| v8 | 4.57 | C_Kr +0.60, C_Ks -0.57, C_pK +0.42 | 0.093 |
| v9 | 1.74 | C_pK -0.65, C_bCa -0.43, C_NaK +0.41 | 0.107 |
| v10 | 0.873 | C_bCa -0.76, C_pK +0.43, C_pCa -0.34 | 0.044 |
| v11 | 0.0434 | C_pCa +0.92, C_bCa -0.29, C_NaK -0.21 | 0.085 |
| v12 | 0.00732 | C_bNa -0.93, C_bCa +0.35 | 0.024 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.88 | 0.88 |
| C_to | 0.34 | 0.34 |
| C_CaL | 0.97 | 0.97 |
| C_Ks | 0.70 | 0.70 |
| C_pK | 0.06 | 0.06 |
| C_NaK | 0.58 | 0.58 |
| C_Kr | 0.39 | 0.39 |
| C_NaCa | 0.62 | 0.62 |
| C_K1 | 0.75 | 0.75 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.10 | 0.10 |
| C_bNa | 0.03 | 0.03 |
| D | 0.48 | 0.48 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 416 | C_Na +1.00 | 0.534 | 0.654 |
| v1 | 98.2 | C_CaL -0.75, C_to +0.34, C_NaK +0.34 | inf | inf |
| v2 | 82.5 | C_K1 +0.64, C_NaCa -0.56, C_CaL +0.39 | 0.393 | 0.478 |
| v3 | 41.1 | C_to -0.77, C_Ks +0.41, C_NaK +0.35 | 0.549 | 0.569 |
| v4 | 22.4 | C_NaCa +0.63, C_Kr +0.54, C_K1 +0.43 | 0.252 | 0.277 |
| v5 | 14 | C_Ks +0.54, C_to +0.41, C_CaL +0.40 | 0.141 | 0.164 |
| v6 | 6.12 | C_Kr -0.64, C_NaK +0.48, C_NaCa +0.32 | 0.097 | 0.104 |
| v7 | 4.38 | C_NaK +0.58, C_Ks -0.48, C_pK +0.45 | 0.046 | 0.045 |
| v8 | 2.15 | C_pK -0.86, C_Ks -0.36, C_NaK +0.29 | 0.067 | 0.079 |
| v9 | 1.05 | C_bCa -0.88, C_pCa -0.31, C_bNa -0.31 | 0.082 | 0.086 |
| v10 | 0.0672 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.19 | 0.075 | 0.080 |
| v11 | 0.00635 | C_bNa -0.93, C_bCa +0.36 | 0.021 | 0.024 |
| v12 | -0 | D +1.00 | 0.000 | 0.096 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.89 | 0.89 | 0.89 | 0.89 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.52 | 0.45 | 0.52 | 0.45 |
| C_pK | 0.09 | 0.07 | 0.09 | 0.07 |
| C_NaK | 0.53 | 0.50 | 0.53 | 0.50 |
| C_Kr | 0.62 | 0.29 | 0.62 | 0.29 |
| C_NaCa | 0.88 | 0.61 | 0.88 | 0.61 |
| C_K1 | 0.85 | 0.73 | 0.85 | 0.73 |
| C_bCa | 0.14 | 0.10 | 0.14 | 0.10 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.05 | 0.03 | 0.05 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

