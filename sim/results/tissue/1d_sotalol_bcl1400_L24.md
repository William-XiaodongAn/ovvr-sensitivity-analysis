# 1D: Sotalol I (BCL 1400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 176.0 ms after the stimulus, dV/dt_max 322 mV/ms, APD30/50/80/90 253.6, 279.8, 299.9, 305.9 ms. 0D cell: activation 1.0 ms, APD90 305.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 276.1, 72.29, 36.8, 20.69, 14.93 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 814 | C_Na +0.93, D -0.38 | 0.474 |
| v1 | 360 | D +0.93, C_Na +0.38 | 0.124 |
| v2 | 148 | C_CaL -0.87, C_to +0.42, C_pK +0.16 | 0.856 |
| v3 | 63.8 | C_to -0.74, C_Ks +0.46, C_NaK +0.30 | 0.620 |
| v4 | 45.3 | C_K1 +0.82, C_NaCa -0.35, C_to +0.24 | 0.152 |
| v5 | 31.9 | C_Ks +0.75, C_pK -0.55, C_to +0.23 | 0.559 |
| v6 | 16 | C_NaCa -0.60, C_NaK +0.47, C_K1 -0.41 | 0.110 |
| v7 | 14.1 | C_pK -0.69, C_CaL -0.39, C_to -0.38 | 0.029 |
| v8 | 4.22 | C_Kr -0.85, C_K1 +0.31, C_NaCa +0.28 | 0.026 |
| v9 | 3.21 | C_NaK -0.61, C_NaCa -0.60, C_pK +0.29 | 0.058 |
| v10 | 1.36 | C_bCa +0.79, C_NaK +0.43, C_bNa +0.29 | 0.057 |
| v11 | 0.0816 | C_pCa -0.96, C_NaK +0.18, C_bNa +0.16 | 0.030 |
| v12 | 0.00729 | C_bNa -0.93, C_bCa +0.36 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.93 | 0.93 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.62 | 0.62 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.23 | 0.23 |
| C_NaCa | 0.11 | 0.11 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.04 | 0.04 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 725 | C_Na +1.00 | 0.558 | 0.497 |
| v1 | 162 | C_CaL +0.75, C_to -0.63, C_pK -0.15 | 0.747 | 0.715 |
| v2 | 82.3 | C_to -0.72, C_CaL -0.47, C_Ks +0.36 | 0.706 | 0.688 |
| v3 | 46.3 | C_K1 +0.82, C_NaCa -0.34, C_Kr +0.24 | 0.243 | 0.245 |
| v4 | 33.4 | C_Ks -0.79, C_pK +0.49, C_K1 +0.23 | 0.580 | 0.597 |
| v5 | 18.5 | C_pK -0.76, C_CaL -0.42, C_Ks -0.29 | 0.030 | 0.024 |
| v6 | 15.8 | C_NaCa -0.65, C_NaK +0.39, C_K1 -0.38 | 0.104 | 0.114 |
| v7 | 4.9 | C_Kr -0.88, C_K1 +0.31, C_Ks +0.27 | 0.029 | 0.022 |
| v8 | 3.08 | C_NaCa +0.64, C_NaK +0.58, C_bCa -0.38 | 0.052 | 0.064 |
| v9 | 1.03 | C_bCa -0.74, C_NaK -0.52, C_bNa -0.27 | 0.061 | 0.056 |
| v10 | 0.114 | C_pCa +0.96, C_NaK -0.17 | 0.027 | 0.026 |
| v11 | 0.00875 | C_bNa -0.93, C_bCa +0.35 | 0.008 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.27 | 0.27 | 0.27 | 0.27 |
| C_Kr | 0.18 | 0.18 | 0.18 | 0.18 |
| C_NaCa | 0.10 | 0.10 | 0.10 | 0.10 |
| C_K1 | 0.24 | 0.24 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.03 | 0.03 | 0.03 | 0.03 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

