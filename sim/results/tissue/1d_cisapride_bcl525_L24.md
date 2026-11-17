# 1D: test1(cisapride) (BCL 525 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl525_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 193.3 ms after the stimulus, dV/dt_max 237 mV/ms, APD30/50/80/90 238.3, 266.8, 290.0, 297.7 ms. 0D cell: activation 0.9 ms, APD90 299.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 235, 62.84, 34.98, 28.17, 12.35 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 687 | C_Na +0.91, D -0.41 | 0.498 |
| v1 | 303 | D +0.91, C_Na +0.41 | 0.150 |
| v2 | 129 | C_CaL -0.90, C_NaK +0.26, C_to +0.24 | 1.284 |
| v3 | 71.6 | C_K1 +0.65, C_NaCa -0.61, C_NaK +0.32 | 0.372 |
| v4 | 47.7 | C_to +0.80, C_Ks -0.44, C_K1 +0.27 | 0.386 |
| v5 | 27.8 | C_Ks +0.74, C_to +0.44, C_pK -0.30 | 0.366 |
| v6 | 20.2 | C_pK +0.51, C_NaK +0.49, C_K1 -0.48 | 0.176 |
| v7 | 15.4 | C_pK +0.63, C_NaCa +0.53, C_K1 +0.42 | 0.051 |
| v8 | 5.46 | C_Kr +0.51, C_NaK -0.50, C_NaCa -0.46 | 0.105 |
| v9 | 3.42 | C_Kr -0.72, C_Ks +0.43, C_NaK -0.38 | 0.035 |
| v10 | 1.77 | C_bCa +0.81, C_pCa +0.38, C_bNa +0.28 | 0.042 |
| v11 | 0.0839 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.054 |
| v12 | 0.00779 | C_bNa +0.94, C_bCa -0.33 | 0.012 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.84 |
| C_CaL | 0.95 | 0.90 |
| C_Ks | 0.88 | 0.47 |
| C_pK | 0.36 | 0.21 |
| C_NaK | 0.51 | 0.35 |
| C_Kr | 0.25 | 0.08 |
| C_NaCa | 0.64 | 0.14 |
| C_K1 | 0.71 | 0.27 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 590 | C_Na +1.00 | 0.530 | 0.530 |
| v1 | 141 | C_CaL -0.78, C_to +0.55, C_NaK +0.20 | 1.110 | 1.059 |
| v2 | 78.2 | C_to -0.59, C_NaCa -0.42, C_NaK +0.41 | 0.725 | 0.703 |
| v3 | 63 | C_K1 -0.60, C_to -0.49, C_NaCa +0.46 | 0.384 | 0.371 |
| v4 | 27.6 | C_Ks -0.79, C_pK +0.49, C_Kr -0.22 | 0.385 | 0.396 |
| v5 | 17.1 | C_K1 -0.64, C_NaCa -0.59, C_NaK +0.29 | 0.124 | 0.131 |
| v6 | 10.7 | C_pK -0.78, C_CaL -0.40, C_Ks -0.25 | 0.073 | 0.072 |
| v7 | 5.38 | C_NaK +0.64, C_NaCa +0.49, C_bCa -0.36 | 0.102 | 0.109 |
| v8 | 4.08 | C_Kr -0.78, C_Ks +0.39, C_NaK -0.35 | 0.028 | 0.032 |
| v9 | 1.04 | C_bCa -0.79, C_pCa -0.36, C_NaK -0.32 | 0.043 | 0.040 |
| v10 | 0.142 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.052 | 0.053 |
| v11 | 0.00875 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.83 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.83 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.85 |
| C_pK | 0.54 | 0.54 | 0.54 | 0.52 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.63 | 0.63 | 0.63 | 0.43 |
| C_K1 | 0.71 | 0.71 | 0.71 | 0.39 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.10 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

