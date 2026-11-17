# 1D: test3(none) (BCL 400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl400_L24.npz), 20 beats, beat 21; A has 12250 rows.

Measured cell: activation 208.5 ms after the stimulus, dV/dt_max 187 mV/ms, APD30/50/80/90 200.2, 222.4, 240.7, 247.2 ms. 0D cell: activation 1.0 ms, APD90 249.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 229.6, 54.96, 35.59, 25.23, 10.36 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 620 | C_Na +0.90, D -0.43 | 0.513 |
| v1 | 269 | D +0.90, C_Na +0.43 | 0.176 |
| v2 | 114 | C_CaL -0.90, C_NaK +0.31, C_to +0.19 | 1.467 |
| v3 | 78.7 | C_NaCa +0.67, C_K1 -0.61, C_NaK -0.27 | 0.355 |
| v4 | 35.6 | C_to +0.76, C_Ks -0.46, C_NaK -0.30 | 0.377 |
| v5 | 23.3 | C_Kr +0.54, C_to +0.52, C_Ks +0.48 | 0.238 |
| v6 | 19.9 | C_K1 +0.55, C_NaK -0.52, C_Kr +0.34 | 0.092 |
| v7 | 11.7 | C_pK -0.71, C_NaCa -0.39, C_NaK -0.36 | 0.079 |
| v8 | 6.3 | C_Kr -0.62, C_K1 +0.43, C_NaCa +0.37 | 0.141 |
| v9 | 2.9 | C_Ks +0.57, C_pK +0.53, C_NaK -0.43 | 0.056 |
| v10 | 1.48 | C_bCa -0.82, C_pCa -0.36, C_bNa -0.28 | 0.041 |
| v11 | 0.0709 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.21 | 0.061 |
| v12 | 0.00727 | C_bNa +0.94, C_bCa -0.34 | 0.017 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.79 | 0.78 |
| C_CaL | 0.93 | 0.90 |
| C_Ks | 0.48 | 0.48 |
| C_pK | 0.12 | 0.12 |
| C_NaK | 0.51 | 0.43 |
| C_Kr | 0.32 | 0.26 |
| C_NaCa | 0.69 | 0.15 |
| C_K1 | 0.65 | 0.22 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.09 | 0.07 |
| C_bNa | 0.04 | 0.01 |
| D | 0.43 | 0.43 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 524 | C_Na +1.00 | 0.526 | 0.557 |
| v1 | 123 | C_CaL -0.79, C_to +0.52, C_NaK +0.23 | 1.261 | 1.250 |
| v2 | 79.5 | C_NaCa -0.62, C_K1 +0.57, C_NaK +0.35 | 0.552 | 0.568 |
| v3 | 56.4 | C_to -0.72, C_CaL -0.37, C_Ks +0.32 | 0.601 | 0.621 |
| v4 | 23.2 | C_Kr -0.65, C_Ks -0.50, C_NaCa -0.37 | 0.246 | 0.258 |
| v5 | 16.3 | C_K1 +0.56, C_Ks -0.48, C_NaCa +0.41 | 0.072 | 0.087 |
| v6 | 7.7 | C_pK +0.72, C_Kr +0.48, C_K1 -0.33 | 0.122 | 0.127 |
| v7 | 5.88 | C_NaK -0.56, C_NaCa -0.43, C_Kr +0.38 | 0.074 | 0.077 |
| v8 | 3.9 | C_Ks -0.57, C_NaK +0.51, C_pK -0.48 | 0.041 | 0.063 |
| v9 | 1.06 | C_bCa +0.83, C_pCa +0.37, C_bNa +0.29 | 0.056 | 0.052 |
| v10 | 0.113 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.20 | 0.061 | 0.060 |
| v11 | 0.00754 | C_bNa +0.94, C_bCa -0.34 | 0.015 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.102 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.95 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.90 | 0.87 |
| C_Ks | 0.35 | 0.35 | 0.61 | 0.35 |
| C_pK | 0.14 | 0.14 | 0.25 | 0.14 |
| C_NaK | 0.48 | 0.48 | 0.50 | 0.48 |
| C_Kr | 0.25 | 0.25 | 0.70 | 0.25 |
| C_NaCa | 0.67 | 0.67 | 0.77 | 0.67 |
| C_K1 | 0.66 | 0.66 | 0.70 | 0.66 |
| C_bCa | 0.12 | 0.12 | 0.15 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

