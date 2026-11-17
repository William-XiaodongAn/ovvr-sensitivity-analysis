# 1D: Sotalol I (BCL 450 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl450_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 193.3 ms after the stimulus, dV/dt_max 239 mV/ms, APD30/50/80/90 212.1, 237.1, 257.2, 263.7 ms. 0D cell: activation 1.0 ms, APD90 265.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.3, 53.51, 30.9, 24.22, 9.645 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 697 | C_Na +0.91, D -0.41 | 0.497 |
| v1 | 305 | D +0.91, C_Na +0.41 | 0.146 |
| v2 | 102 | C_CaL -0.88, C_to +0.30, C_NaK +0.29 | 1.199 |
| v3 | 64.2 | C_K1 +0.68, C_NaCa -0.57, C_NaK +0.32 | 0.336 |
| v4 | 39 | C_to +0.78, C_Ks -0.42, C_K1 +0.28 | 0.410 |
| v5 | 21.4 | C_Ks +0.68, C_to +0.41, C_Kr +0.40 | 0.304 |
| v6 | 19.2 | C_K1 +0.59, C_NaCa +0.47, C_NaK -0.43 | 0.099 |
| v7 | 10.9 | C_pK +0.78, C_NaK +0.37, C_NaCa +0.34 | 0.065 |
| v8 | 4.49 | C_Kr -0.73, C_NaCa +0.41, C_NaK +0.31 | 0.093 |
| v9 | 2.79 | C_pK -0.52, C_Ks -0.51, C_NaK +0.49 | 0.039 |
| v10 | 1.56 | C_bCa -0.83, C_pCa -0.35, C_bNa -0.29 | 0.056 |
| v11 | 0.0672 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.21 | 0.054 |
| v12 | 0.00664 | C_bNa +0.94, C_bCa -0.34 | 0.019 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.95 | 0.84 |
| C_CaL | 0.95 | 0.89 |
| C_Ks | 0.82 | 0.45 |
| C_pK | 0.24 | 0.16 |
| C_NaK | 0.52 | 0.40 |
| C_Kr | 0.45 | 0.14 |
| C_NaCa | 0.65 | 0.14 |
| C_K1 | 0.74 | 0.29 |
| C_bCa | 0.15 | 0.05 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.05 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 600 | C_Na +1.00 | 0.560 | 0.531 |
| v1 | 120 | C_CaL -0.70, C_to +0.68, C_NaK +0.17 | 0.926 | 0.881 |
| v2 | 69.1 | C_K1 +0.50, C_NaCa -0.46, C_to -0.44 | 0.751 | 0.720 |
| v3 | 54.2 | C_K1 -0.55, C_to -0.51, C_CaL -0.46 | 0.500 | 0.484 |
| v4 | 21.6 | C_Ks +0.70, C_Kr +0.45, C_NaCa +0.36 | 0.292 | 0.315 |
| v5 | 17.3 | C_K1 -0.56, C_NaCa -0.50, C_Ks +0.36 | 0.062 | 0.051 |
| v6 | 9.83 | C_pK +0.87, C_CaL +0.32, C_NaK +0.26 | 0.064 | 0.062 |
| v7 | 4.55 | C_Kr +0.77, C_NaCa -0.36, C_K1 -0.28 | 0.081 | 0.086 |
| v8 | 3.33 | C_NaK -0.65, C_Ks +0.44, C_NaCa -0.36 | 0.051 | 0.065 |
| v9 | 1.13 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.29 | 0.052 | 0.044 |
| v10 | 0.145 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.21 | 0.053 | 0.051 |
| v11 | 0.00737 | C_bNa +0.94, C_bCa -0.35 | 0.015 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.96 | 0.97 | 0.96 |
| C_CaL | 0.89 | 0.86 | 0.89 | 0.86 |
| C_Ks | 0.79 | 0.36 | 0.79 | 0.36 |
| C_pK | 0.30 | 0.16 | 0.30 | 0.16 |
| C_NaK | 0.48 | 0.48 | 0.48 | 0.48 |
| C_Kr | 0.48 | 0.19 | 0.48 | 0.19 |
| C_NaCa | 0.68 | 0.58 | 0.68 | 0.58 |
| C_K1 | 0.77 | 0.74 | 0.77 | 0.74 |
| C_bCa | 0.16 | 0.14 | 0.16 | 0.14 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.06 | 0.05 | 0.06 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

