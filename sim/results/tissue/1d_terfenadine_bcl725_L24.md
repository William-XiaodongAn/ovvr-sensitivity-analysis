# 1D: Terfenadine I (BCL 725 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.0 ms after the stimulus, dV/dt_max 263 mV/ms, APD30/50/80/90 253.6, 281.6, 303.7, 310.8 ms. 0D cell: activation 0.9 ms, APD90 311.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239.8, 71.06, 37.24, 26.94, 14.83 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 732 | C_Na +0.92, D -0.39 | 0.473 |
| v1 | 325 | D +0.92, C_Na +0.39 | 0.146 |
| v2 | 148 | C_CaL -0.90, C_to +0.28, C_NaK +0.22 | 1.244 |
| v3 | 66.7 | C_K1 +0.54, C_NaCa -0.48, C_to -0.46 | 0.408 |
| v4 | 55.7 | C_to +0.71, C_K1 +0.48, C_NaCa -0.34 | 0.344 |
| v5 | 32.5 | C_Ks +0.78, C_pK -0.44, C_to +0.31 | 0.531 |
| v6 | 21.7 | C_pK +0.63, C_NaK +0.48, C_CaL +0.34 | 0.137 |
| v7 | 16.6 | C_NaCa +0.58, C_K1 +0.50, C_pK +0.43 | 0.134 |
| v8 | 6.15 | C_NaK +0.55, C_NaCa +0.53, C_Kr -0.37 | 0.109 |
| v9 | 4.23 | C_Kr +0.80, C_Ks -0.39, C_NaK +0.29 | 0.045 |
| v10 | 1.88 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.32 | 0.074 |
| v11 | 0.0745 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.064 |
| v12 | 0.00871 | C_bNa -0.94, C_bCa +0.33 | 0.042 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.62 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.89 | 0.84 |
| C_pK | 0.52 | 0.48 |
| C_NaK | 0.45 | 0.44 |
| C_Kr | 0.27 | 0.27 |
| C_NaCa | 0.60 | 0.50 |
| C_K1 | 0.72 | 0.55 |
| C_bCa | 0.12 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 640 | C_Na +1.00 | 0.522 | 0.501 |
| v1 | 159 | C_CaL +0.80, C_to -0.54, C_NaK -0.17 | 1.099 | 1.044 |
| v2 | 83.3 | C_to -0.74, C_NaK +0.34, C_Ks +0.34 | 0.709 | 0.649 |
| v3 | 60.3 | C_K1 -0.71, C_NaCa +0.56, C_to -0.25 | 0.191 | 0.170 |
| v4 | 33.2 | C_Ks -0.78, C_pK +0.55, C_Kr -0.18 | 0.519 | 0.552 |
| v5 | 17.1 | C_K1 -0.59, C_NaCa -0.59, C_NaK +0.34 | 0.138 | 0.163 |
| v6 | 12.7 | C_pK -0.73, C_CaL -0.42, C_Ks -0.31 | 0.040 | 0.047 |
| v7 | 6.23 | C_NaK +0.63, C_NaCa +0.54, C_bCa -0.37 | 0.116 | 0.105 |
| v8 | 4.77 | C_Kr -0.82, C_Ks +0.37, C_NaK -0.27 | 0.023 | 0.046 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.38, C_pCa -0.35 | 0.044 | 0.066 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.047 | 0.071 |
| v11 | 0.00984 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.045 |
| v12 | -0 | D +1.00 | 0.000 | 0.084 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.60 | 0.60 | 0.60 | 0.60 |
| C_NaK | 0.39 | 0.39 | 0.39 | 0.39 |
| C_Kr | 0.22 | 0.22 | 0.22 | 0.22 |
| C_NaCa | 0.21 | 0.21 | 0.21 | 0.21 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

