# 1D: Mexiletine I (BCL 350 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl350_L24.npz), 20 beats, beat 21; A has 11000 rows.

Measured cell: activation 235.6 ms after the stimulus, dV/dt_max 134 mV/ms, APD30/50/80/90 195.5, 218.4, 236.7, 243.0 ms. 0D cell: activation 1.0 ms, APD90 245.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 210.9, 43.89, 31.72, 19.49, 9.286 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 542 | C_Na +0.88, D -0.47 | 0.559 |
| v1 | 228 | D +0.88, C_Na +0.47 | 0.221 |
| v2 | 94 | C_CaL -0.86, C_NaK +0.35, C_NaCa -0.18 | 1.456 |
| v3 | 70.6 | C_K1 -0.64, C_NaCa +0.61, C_CaL -0.36 | 0.399 |
| v4 | 26.6 | C_Ks -0.60, C_to +0.46, C_NaK -0.42 | 0.388 |
| v5 | 19.9 | C_NaCa -0.56, C_K1 -0.53, C_Kr -0.52 | 0.222 |
| v6 | 17.2 | C_to +0.86, C_NaK +0.30, C_CaL +0.28 | 0.042 |
| v7 | 8.91 | C_pK -0.69, C_NaK -0.39, C_NaCa -0.37 | 0.084 |
| v8 | 4.93 | C_Kr -0.69, C_Ks +0.45, C_pK -0.36 | 0.127 |
| v9 | 1.98 | C_Ks -0.53, C_pK -0.53, C_NaK +0.49 | 0.080 |
| v10 | 1.16 | C_bCa -0.80, C_pCa -0.36, C_pK +0.31 | 0.048 |
| v11 | 0.0611 | C_pCa -0.91, C_bCa +0.28, C_NaK +0.21 | 0.072 |
| v12 | 0.00671 | C_bNa -0.93, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.88 | 0.88 |
| C_to | 0.48 | 0.48 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.62 | 0.62 |
| C_pK | 0.10 | 0.10 |
| C_NaK | 0.58 | 0.58 |
| C_Kr | 0.41 | 0.41 |
| C_NaCa | 0.65 | 0.65 |
| C_K1 | 0.71 | 0.71 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.10 | 0.10 |
| C_bNa | 0.04 | 0.04 |
| D | 0.47 | 0.47 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 445 | C_Na +1.00 | 0.529 | 0.622 |
| v1 | 98.1 | C_CaL -0.79, C_to +0.46, C_NaK +0.28 | 1.251 | 1.295 |
| v2 | 70.7 | C_K1 +0.64, C_NaCa -0.60, C_to -0.28 | 0.442 | 0.508 |
| v3 | 43.6 | C_to +0.74, C_Ks -0.37, C_K1 +0.32 | 0.526 | 0.544 |
| v4 | 20.8 | C_Kr -0.61, C_NaCa -0.54, C_Ks -0.36 | 0.247 | 0.263 |
| v5 | 13.9 | C_Ks +0.49, C_K1 -0.48, C_CaL +0.35 | 0.099 | 0.119 |
| v6 | 5.63 | C_Kr +0.64, C_pK +0.52, C_Ks -0.39 | 0.122 | 0.131 |
| v7 | 4.63 | C_NaK +0.62, C_pK +0.50, C_CaL +0.34 | 0.032 | 0.044 |
| v8 | 2.77 | C_pK +0.60, C_Ks +0.55, C_NaK -0.51 | 0.052 | 0.085 |
| v9 | 1.13 | C_bCa +0.86, C_pCa +0.34, C_bNa +0.31 | 0.078 | 0.084 |
| v10 | 0.0894 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.20 | 0.065 | 0.069 |
| v11 | 0.00647 | C_bNa -0.93, C_bCa +0.35 | 0.018 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.106 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.92 | 0.91 |
| C_CaL | 0.86 | 0.86 | 0.87 | 0.86 |
| C_Ks | 0.40 | 0.40 | 0.54 | 0.40 |
| C_pK | 0.13 | 0.13 | 0.18 | 0.13 |
| C_NaK | 0.50 | 0.50 | 0.51 | 0.50 |
| C_Kr | 0.27 | 0.27 | 0.67 | 0.27 |
| C_NaCa | 0.62 | 0.62 | 0.82 | 0.62 |
| C_K1 | 0.72 | 0.72 | 0.81 | 0.72 |
| C_bCa | 0.12 | 0.12 | 0.16 | 0.12 |
| C_pCa | 0.09 | 0.09 | 0.10 | 0.09 |
| C_bNa | 0.04 | 0.04 | 0.06 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

