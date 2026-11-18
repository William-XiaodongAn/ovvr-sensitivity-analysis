# 1D: Sotalol I (BCL 1300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 176.7 ms after the stimulus, dV/dt_max 319 mV/ms, APD30/50/80/90 252.3, 278.4, 298.4, 304.4 ms. 0D cell: activation 1.0 ms, APD90 305.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 270.4, 71.49, 36.45, 20.88, 14.67 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 808 | C_Na +0.93, D -0.38 | 0.474 |
| v1 | 358 | D +0.92, C_Na +0.38 | 0.128 |
| v2 | 146 | C_CaL -0.87, C_to +0.42, C_pK +0.16 | 0.869 |
| v3 | 63.1 | C_to -0.74, C_Ks +0.44, C_NaK +0.31 | 0.619 |
| v4 | 45.8 | C_K1 +0.81, C_NaCa -0.36, C_to +0.25 | 0.149 |
| v5 | 31.2 | C_Ks +0.76, C_pK -0.53, C_to +0.24 | 0.557 |
| v6 | 16.4 | C_NaCa -0.58, C_NaK +0.48, C_K1 -0.43 | 0.119 |
| v7 | 14.4 | C_pK -0.70, C_CaL -0.37, C_to -0.36 | 0.033 |
| v8 | 4.25 | C_Kr -0.85, C_K1 +0.31, C_NaCa +0.30 | 0.028 |
| v9 | 3.34 | C_NaK -0.62, C_NaCa -0.58, C_pK +0.31 | 0.072 |
| v10 | 1.43 | C_bCa +0.80, C_NaK +0.40, C_bNa +0.29 | 0.052 |
| v11 | 0.0897 | C_pCa -0.95, C_NaK +0.19, C_bCa +0.17 | 0.033 |
| v12 | 0.0073 | C_bNa -0.93, C_bCa +0.35 | 0.023 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.93 | 0.93 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.24 | 0.24 |
| C_NaCa | 0.12 | 0.12 |
| C_K1 | 0.23 | 0.23 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 718 | C_Na +1.00 | 0.557 | 0.498 |
| v1 | 160 | C_CaL +0.74, C_to -0.63, C_pK -0.15 | 0.767 | 0.722 |
| v2 | 81.5 | C_to -0.72, C_CaL -0.46, C_Ks +0.36 | 0.719 | 0.684 |
| v3 | 46.7 | C_K1 +0.82, C_NaCa -0.36, C_Kr +0.23 | 0.231 | 0.227 |
| v4 | 32.8 | C_Ks -0.80, C_pK +0.49, C_K1 +0.21 | 0.574 | 0.588 |
| v5 | 17.8 | C_pK -0.75, C_CaL -0.42, C_Ks -0.28 | 0.028 | 0.027 |
| v6 | 16 | C_NaCa -0.65, C_K1 -0.39, C_NaK +0.38 | 0.100 | 0.117 |
| v7 | 4.88 | C_Kr -0.88, C_K1 +0.31, C_Ks +0.27 | 0.032 | 0.024 |
| v8 | 3.18 | C_NaCa -0.63, C_NaK -0.60, C_bCa +0.37 | 0.050 | 0.052 |
| v9 | 1.09 | C_bCa -0.75, C_NaK -0.50, C_bNa -0.28 | 0.055 | 0.056 |
| v10 | 0.125 | C_pCa +0.96, C_NaK -0.18, C_bCa -0.16 | 0.027 | 0.028 |
| v11 | 0.00861 | C_bNa -0.93, C_bCa +0.35 | 0.009 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.077 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.28 | 0.28 | 0.28 | 0.28 |
| C_Kr | 0.19 | 0.19 | 0.19 | 0.19 |
| C_NaCa | 0.10 | 0.10 | 0.10 | 0.10 |
| C_K1 | 0.22 | 0.22 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.04 | 0.04 | 0.04 | 0.04 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

