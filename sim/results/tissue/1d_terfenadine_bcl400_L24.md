# 1D: Terfenadine I (BCL 400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl400_L24.npz), 20 beats, beat 21; A has 12250 rows.

Measured cell: activation 211.3 ms after the stimulus, dV/dt_max 181 mV/ms, APD30/50/80/90 209.8, 235.6, 257.0, 264.2 ms. 0D cell: activation 1.0 ms, APD90 266.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 229.8, 52.93, 34.79, 25.14, 9.774 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 610 | C_Na +0.90, D -0.44 | 0.519 |
| v1 | 264 | D +0.90, C_Na +0.44 | 0.177 |
| v2 | 109 | C_CaL -0.89, C_NaK +0.32, C_Ks +0.18 | 1.379 |
| v3 | 76.5 | C_K1 -0.65, C_NaCa +0.64, C_NaK -0.26 | 0.427 |
| v4 | 35.8 | C_to +0.69, C_Ks -0.57, C_NaK -0.32 | 0.371 |
| v5 | 22.6 | C_to +0.67, C_Ks +0.55, C_CaL +0.33 | 0.174 |
| v6 | 19.1 | C_K1 -0.60, C_NaCa -0.49, C_NaK +0.37 | 0.210 |
| v7 | 12 | C_pK -0.77, C_NaCa -0.38, C_NaK -0.34 | 0.078 |
| v8 | 4.8 | C_Kr -0.77, C_NaCa +0.33, C_K1 +0.30 | 0.117 |
| v9 | 2.77 | C_NaK -0.52, C_pK +0.49, C_Ks +0.49 | 0.069 |
| v10 | 1.45 | C_bCa -0.83, C_pCa -0.36, C_bNa -0.29 | 0.051 |
| v11 | 0.0692 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.21 | 0.063 |
| v12 | 0.00641 | C_bNa -0.94, C_bCa +0.34 | 0.015 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.72 | 0.20 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.60 | 0.18 |
| C_pK | 0.13 | 0.10 |
| C_NaK | 0.52 | 0.41 |
| C_Kr | 0.20 | 0.15 |
| C_NaCa | 0.66 | 0.65 |
| C_K1 | 0.69 | 0.66 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.09 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.44 | 0.44 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 513 | C_Na +1.00 | 0.531 | 0.566 |
| v1 | 118 | C_CaL -0.78, C_to +0.53, C_NaK +0.24 | 1.170 | 1.165 |
| v2 | 77.7 | C_NaCa -0.61, C_K1 +0.60, C_NaK +0.34 | 0.605 | 0.625 |
| v3 | 56.2 | C_to -0.69, C_Ks +0.39, C_K1 -0.36 | 0.523 | 0.527 |
| v4 | 21.8 | C_Ks +0.70, C_Kr +0.40, C_pK -0.32 | 0.253 | 0.272 |
| v5 | 16.7 | C_K1 +0.61, C_NaCa +0.53, C_Ks -0.29 | 0.129 | 0.129 |
| v6 | 7.42 | C_pK +0.80, C_Kr +0.37, C_CaL +0.33 | 0.103 | 0.107 |
| v7 | 4.49 | C_Kr +0.63, C_NaK -0.49, C_NaCa -0.39 | 0.087 | 0.094 |
| v8 | 3.67 | C_NaK +0.58, C_Ks -0.47, C_Kr +0.45 | 0.049 | 0.072 |
| v9 | 1.07 | C_bCa +0.82, C_pCa +0.36, C_bNa +0.29 | 0.059 | 0.058 |
| v10 | 0.105 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.20 | 0.061 | 0.061 |
| v11 | 0.00694 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.102 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.93 | 0.95 | 0.93 |
| C_CaL | 0.89 | 0.86 | 0.89 | 0.86 |
| C_Ks | 0.82 | 0.43 | 0.82 | 0.43 |
| C_pK | 0.35 | 0.16 | 0.35 | 0.16 |
| C_NaK | 0.48 | 0.48 | 0.48 | 0.48 |
| C_Kr | 0.44 | 0.17 | 0.44 | 0.17 |
| C_NaCa | 0.71 | 0.65 | 0.71 | 0.65 |
| C_K1 | 0.73 | 0.70 | 0.73 | 0.70 |
| C_bCa | 0.13 | 0.12 | 0.13 | 0.12 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

