# 1D: Terfenadine I (BCL 700 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl700_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.6 ms after the stimulus, dV/dt_max 265 mV/ms, APD30/50/80/90 252.0, 280.0, 302.1, 309.4 ms. 0D cell: activation 0.9 ms, APD90 310.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239.2, 70.38, 36.98, 27.22, 14.56 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 728 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 323 | D +0.92, C_Na +0.39 | 0.152 |
| v2 | 147 | C_CaL -0.90, C_to +0.28, C_NaK +0.22 | 1.256 |
| v3 | 67.2 | C_K1 +0.57, C_NaCa -0.52, C_to -0.40 | 0.404 |
| v4 | 55.2 | C_to +0.74, C_K1 +0.43, C_Ks -0.33 | 0.339 |
| v5 | 31.9 | C_Ks +0.78, C_pK -0.43, C_to +0.32 | 0.512 |
| v6 | 21.6 | C_pK +0.63, C_NaK +0.49, C_K1 -0.34 | 0.137 |
| v7 | 16.6 | C_NaCa +0.57, C_K1 +0.49, C_pK +0.45 | 0.126 |
| v8 | 6.22 | C_NaK +0.55, C_NaCa +0.53, C_Kr -0.38 | 0.088 |
| v9 | 4.19 | C_Kr +0.79, C_Ks -0.40, C_NaK +0.29 | 0.038 |
| v10 | 1.88 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.32 | 0.051 |
| v11 | 0.0763 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.058 |
| v12 | 0.00881 | C_bNa -0.94, C_bCa +0.33 | 0.017 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.58 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.89 | 0.83 |
| C_pK | 0.50 | 0.46 |
| C_NaK | 0.45 | 0.45 |
| C_Kr | 0.28 | 0.28 |
| C_NaCa | 0.61 | 0.53 |
| C_K1 | 0.72 | 0.58 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 636 | C_Na +1.00 | 0.522 | 0.511 |
| v1 | 157 | C_CaL +0.80, C_to -0.54, C_NaK -0.18 | 1.108 | 1.062 |
| v2 | 82.7 | C_to -0.73, C_NaK +0.35, C_Ks +0.34 | 0.698 | 0.661 |
| v3 | 60.9 | C_K1 -0.70, C_NaCa +0.56, C_to -0.27 | 0.203 | 0.186 |
| v4 | 32.6 | C_Ks -0.78, C_pK +0.54, C_Kr -0.19 | 0.506 | 0.517 |
| v5 | 17.1 | C_K1 -0.60, C_NaCa -0.58, C_NaK +0.34 | 0.139 | 0.156 |
| v6 | 12.5 | C_pK -0.74, C_CaL -0.42, C_Ks -0.30 | 0.042 | 0.047 |
| v7 | 6.28 | C_NaK +0.64, C_NaCa +0.54, C_bCa -0.37 | 0.102 | 0.095 |
| v8 | 4.75 | C_Kr -0.82, C_Ks +0.38, C_NaK -0.27 | 0.023 | 0.031 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.38, C_pCa -0.35 | 0.043 | 0.053 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.054 |
| v11 | 0.00985 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.092 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.23 | 0.23 | 0.23 | 0.23 |
| C_NaCa | 0.23 | 0.23 | 0.23 | 0.23 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

