# 1D: Sotalol I (BCL 675 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl675_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.9 ms after the stimulus, dV/dt_max 281 mV/ms, APD30/50/80/90 237.9, 263.8, 284.3, 290.7 ms. 0D cell: activation 0.9 ms, APD90 291.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.9, 63.17, 33.07, 24.09, 11.91 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 753 | C_Na +0.92, D -0.39 | 0.486 |
| v1 | 333 | D +0.92, C_Na +0.39 | 0.137 |
| v2 | 125 | C_CaL -0.88, C_to +0.35, C_NaK +0.22 | 1.162 |
| v3 | 60 | C_K1 +0.57, C_to -0.44, C_NaCa -0.44 | 0.456 |
| v4 | 48.7 | C_to +0.69, C_K1 +0.50, C_Ks -0.31 | 0.357 |
| v5 | 26.1 | C_Ks +0.77, C_pK -0.38, C_to +0.31 | 0.467 |
| v6 | 18.8 | C_K1 -0.55, C_NaCa -0.48, C_NaK +0.48 | 0.159 |
| v7 | 14.5 | C_pK +0.76, C_NaCa +0.38, C_CaL +0.27 | 0.038 |
| v8 | 4.92 | C_Kr +0.59, C_NaCa -0.52, C_NaK -0.44 | 0.076 |
| v9 | 3.64 | C_Kr -0.61, C_Ks +0.48, C_NaK -0.42 | 0.033 |
| v10 | 1.83 | C_bCa +0.80, C_pCa +0.36, C_NaK +0.30 | 0.056 |
| v11 | 0.0763 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.22 | 0.054 |
| v12 | 0.00822 | C_bNa -0.94, C_bCa +0.34 | 0.022 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.65 |
| C_CaL | 0.93 | 0.91 |
| C_Ks | 0.88 | 0.82 |
| C_pK | 0.45 | 0.41 |
| C_NaK | 0.47 | 0.46 |
| C_Kr | 0.35 | 0.35 |
| C_NaCa | 0.55 | 0.47 |
| C_K1 | 0.76 | 0.58 |
| C_bCa | 0.15 | 0.14 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.05 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 660 | C_Na +1.00 | 0.550 | 0.511 |
| v1 | 141 | C_CaL +0.73, C_to -0.65 | 0.969 | 0.907 |
| v2 | 74 | C_to -0.66, C_CaL -0.42, C_NaK +0.38 | 0.779 | 0.755 |
| v3 | 53.9 | C_K1 -0.74, C_NaCa +0.49, C_CaL -0.26 | 0.220 | 0.216 |
| v4 | 26.6 | C_Ks -0.80, C_pK +0.45, C_Kr -0.27 | 0.470 | 0.480 |
| v5 | 17.6 | C_NaCa -0.60, C_K1 -0.55, C_NaK +0.35 | 0.115 | 0.124 |
| v6 | 13.2 | C_pK -0.80, C_CaL -0.39, C_NaK -0.23 | 0.044 | 0.046 |
| v7 | 5.03 | C_Kr -0.71, C_NaCa +0.45, C_NaK +0.34 | 0.085 | 0.077 |
| v8 | 4.16 | C_NaK -0.56, C_Kr -0.48, C_Ks +0.42 | 0.047 | 0.053 |
| v9 | 1.25 | C_bCa -0.77, C_NaK -0.40, C_pCa -0.34 | 0.048 | 0.047 |
| v10 | 0.154 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.046 | 0.044 |
| v11 | 0.00892 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.49 | 0.49 | 0.49 | 0.49 |
| C_NaK | 0.41 | 0.41 | 0.41 | 0.41 |
| C_Kr | 0.31 | 0.31 | 0.31 | 0.31 |
| C_NaCa | 0.25 | 0.25 | 0.25 | 0.25 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

