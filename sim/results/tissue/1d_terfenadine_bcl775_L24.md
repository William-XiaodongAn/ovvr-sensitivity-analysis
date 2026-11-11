# 1D: Terfenadine I (BCL 775 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.1 ms after the stimulus, dV/dt_max 268 mV/ms, APD30/50/80/90 256.2, 284.2, 306.1, 313.1 ms. 0D cell: activation 0.9 ms, APD90 313.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 240.7, 72.24, 37.69, 26.35, 15.29 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 735 | C_Na +0.92, D -0.39 | 0.482 |
| v1 | 327 | D +0.92, C_Na +0.39 | 0.161 |
| v2 | 151 | C_CaL -0.90, C_to +0.28, C_NaK +0.21 | 1.220 |
| v3 | 66.2 | C_to -0.56, C_K1 +0.46, C_NaCa -0.41 | 0.454 |
| v4 | 55.9 | C_to +0.63, C_K1 +0.56, C_NaCa -0.40 | 0.282 |
| v5 | 33.5 | C_Ks +0.78, C_pK -0.47, C_to +0.29 | 0.548 |
| v6 | 22 | C_pK +0.65, C_NaK +0.46, C_CaL +0.35 | 0.107 |
| v7 | 16.7 | C_NaCa +0.59, C_K1 +0.50, C_pK +0.40 | 0.152 |
| v8 | 5.99 | C_NaK +0.55, C_NaCa +0.54, C_Kr -0.37 | 0.082 |
| v9 | 4.24 | C_Kr +0.80, C_Ks -0.38, C_NaK +0.30 | 0.050 |
| v10 | 1.85 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.34 | 0.064 |
| v11 | 0.0715 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.058 |
| v12 | 0.00851 | C_bNa -0.94, C_bCa +0.33 | 0.031 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.70 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.89 | 0.86 |
| C_pK | 0.54 | 0.51 |
| C_NaK | 0.44 | 0.43 |
| C_Kr | 0.27 | 0.26 |
| C_NaCa | 0.59 | 0.43 |
| C_K1 | 0.73 | 0.47 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 646 | C_Na +1.00 | 0.522 | 0.502 |
| v1 | 162 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.084 | 1.032 |
| v2 | 84.3 | C_to -0.75, C_Ks +0.35, C_NaK +0.33 | 0.703 | 0.634 |
| v3 | 59 | C_K1 -0.73, C_NaCa +0.55, C_to -0.22 | 0.176 | 0.157 |
| v4 | 34.2 | C_Ks -0.78, C_pK +0.55, C_Kr -0.17 | 0.541 | 0.562 |
| v5 | 17.1 | C_NaCa -0.60, C_K1 -0.58, C_NaK +0.35 | 0.137 | 0.146 |
| v6 | 12.9 | C_pK -0.73, C_CaL -0.43, C_Ks -0.32 | 0.035 | 0.051 |
| v7 | 6.09 | C_NaK +0.63, C_NaCa +0.55, C_bCa -0.38 | 0.117 | 0.102 |
| v8 | 4.79 | C_Kr -0.82, C_Ks +0.36, C_NaK -0.27 | 0.023 | 0.041 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.39, C_pCa -0.35 | 0.046 | 0.058 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.046 | 0.061 |
| v11 | 0.00976 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.033 |
| v12 | -0 | D +1.00 | 0.000 | 0.106 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.21 | 0.21 | 0.21 | 0.21 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

