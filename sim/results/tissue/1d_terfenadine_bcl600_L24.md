# 1D: Terfenadine I (BCL 600 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl600_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 188.7 ms after the stimulus, dV/dt_max 253 mV/ms, APD30/50/80/90 244.8, 272.6, 294.9, 302.3 ms. 0D cell: activation 0.9 ms, APD90 303.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.8, 66.78, 35.75, 28.03, 13.34 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 710 | C_Na +0.92, D -0.40 | 0.492 |
| v1 | 314 | D +0.92, C_Na +0.40 | 0.145 |
| v2 | 138 | C_CaL -0.90, C_to +0.26, C_NaK +0.24 | 1.279 |
| v3 | 69.4 | C_K1 +0.63, C_NaCa -0.59, C_NaK +0.34 | 0.367 |
| v4 | 51.8 | C_to +0.80, C_Ks -0.38, C_K1 +0.31 | 0.366 |
| v5 | 29.6 | C_Ks +0.76, C_to +0.37, C_pK -0.36 | 0.444 |
| v6 | 20.9 | C_pK +0.58, C_NaK +0.51, C_K1 -0.41 | 0.164 |
| v7 | 16.3 | C_pK +0.55, C_NaCa +0.55, C_K1 +0.46 | 0.080 |
| v8 | 6.15 | C_NaK -0.52, C_NaCa -0.50, C_Kr +0.45 | 0.097 |
| v9 | 3.97 | C_Kr -0.74, C_Ks +0.44, C_NaK -0.33 | 0.036 |
| v10 | 1.86 | C_bCa +0.80, C_pCa +0.38, C_NaK +0.29 | 0.039 |
| v11 | 0.0813 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.051 |
| v12 | 0.00873 | C_bNa +0.94, C_bCa -0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.45 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.88 | 0.78 |
| C_pK | 0.43 | 0.39 |
| C_NaK | 0.48 | 0.29 |
| C_Kr | 0.29 | 0.23 |
| C_NaCa | 0.63 | 0.12 |
| C_K1 | 0.71 | 0.10 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 613 | C_Na +1.00 | 0.523 | 0.520 |
| v1 | 149 | C_CaL +0.79, C_to -0.55, C_NaK -0.19 | 1.128 | 1.078 |
| v2 | 80 | C_to -0.68, C_NaK +0.39, C_Ks +0.31 | 0.714 | 0.679 |
| v3 | 62.7 | C_K1 -0.66, C_NaCa +0.54, C_to -0.37 | 0.294 | 0.292 |
| v4 | 29.8 | C_Ks -0.78, C_pK +0.52, C_Kr -0.22 | 0.443 | 0.444 |
| v5 | 17.3 | C_K1 -0.62, C_NaCa -0.58, C_NaK +0.32 | 0.132 | 0.137 |
| v6 | 11.6 | C_pK -0.76, C_CaL -0.41, C_Ks -0.27 | 0.059 | 0.057 |
| v7 | 6.15 | C_NaK +0.63, C_NaCa +0.52, C_bCa -0.36 | 0.106 | 0.102 |
| v8 | 4.6 | C_Kr -0.78, C_Ks +0.41, C_NaK -0.32 | 0.026 | 0.031 |
| v9 | 1.08 | C_bCa -0.79, C_pCa -0.35, C_NaK -0.35 | 0.041 | 0.043 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.050 | 0.044 |
| v11 | 0.00957 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.084 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.89 | 0.96 | 0.89 |
| C_CaL | 0.89 | 0.85 | 0.89 | 0.85 |
| C_Ks | 0.86 | 0.85 | 0.86 | 0.85 |
| C_pK | 0.57 | 0.56 | 0.57 | 0.56 |
| C_NaK | 0.44 | 0.43 | 0.44 | 0.43 |
| C_Kr | 0.28 | 0.26 | 0.28 | 0.26 |
| C_NaCa | 0.63 | 0.32 | 0.63 | 0.32 |
| C_K1 | 0.71 | 0.27 | 0.71 | 0.27 |
| C_bCa | 0.12 | 0.08 | 0.12 | 0.08 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

