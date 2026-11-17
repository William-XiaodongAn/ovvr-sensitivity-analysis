# 1D: test1(cisapride) (BCL 700 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl700_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.6 ms after the stimulus, dV/dt_max 267 mV/ms, APD30/50/80/90 254.8, 283.8, 307.0, 314.4 ms. 0D cell: activation 0.9 ms, APD90 315.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 238.9, 70.34, 37.14, 27.18, 14.86 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 728 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 323 | D +0.92, C_Na +0.39 | 0.145 |
| v2 | 147 | C_CaL -0.90, C_to +0.28, C_NaK +0.22 | 1.224 |
| v3 | 67.1 | C_K1 +0.57, C_NaCa -0.51, C_to -0.42 | 0.424 |
| v4 | 55.4 | C_to +0.73, C_K1 +0.45, C_Ks -0.33 | 0.333 |
| v5 | 32.6 | C_Ks +0.78, C_pK -0.44, C_to +0.32 | 0.511 |
| v6 | 21.9 | C_pK +0.63, C_NaK +0.48, C_CaL +0.34 | 0.137 |
| v7 | 16.3 | C_NaCa +0.58, C_K1 +0.51, C_pK +0.44 | 0.127 |
| v8 | 6.02 | C_NaK +0.58, C_NaCa +0.53, C_bCa -0.34 | 0.088 |
| v9 | 3.8 | C_Kr +0.85, C_Ks -0.34, C_NaK +0.25 | 0.024 |
| v10 | 1.88 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.31 | 0.044 |
| v11 | 0.0773 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.051 |
| v12 | 0.00828 | C_bNa -0.94, C_bCa +0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.59 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.90 | 0.83 |
| C_pK | 0.51 | 0.48 |
| C_NaK | 0.45 | 0.45 |
| C_Kr | 0.23 | 0.23 |
| C_NaCa | 0.60 | 0.52 |
| C_K1 | 0.73 | 0.57 |
| C_bCa | 0.12 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 636 | C_Na +1.00 | 0.524 | 0.513 |
| v1 | 157 | C_CaL +0.80, C_to -0.54, C_NaK -0.18 | 1.089 | 1.041 |
| v2 | 83.1 | C_to -0.73, C_NaK +0.35, C_Ks +0.35 | 0.699 | 0.661 |
| v3 | 60.8 | C_K1 -0.72, C_NaCa +0.55, C_to -0.26 | 0.203 | 0.199 |
| v4 | 33.2 | C_Ks -0.78, C_pK +0.55, C_to -0.17 | 0.511 | 0.517 |
| v5 | 16.9 | C_K1 -0.61, C_NaCa -0.59, C_NaK +0.35 | 0.143 | 0.154 |
| v6 | 12.5 | C_pK -0.75, C_CaL -0.42, C_Ks -0.32 | 0.037 | 0.042 |
| v7 | 6.13 | C_NaK +0.66, C_NaCa +0.54, C_bCa -0.37 | 0.103 | 0.107 |
| v8 | 4.27 | C_Kr -0.86, C_Ks +0.32, C_K1 +0.23 | 0.020 | 0.017 |
| v9 | 1.09 | C_bCa -0.77, C_NaK -0.37, C_pCa -0.35 | 0.043 | 0.045 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.048 |
| v11 | 0.00952 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.60 | 0.60 | 0.60 | 0.60 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.19 | 0.19 | 0.19 | 0.19 |
| C_NaCa | 0.22 | 0.22 | 0.22 | 0.22 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

