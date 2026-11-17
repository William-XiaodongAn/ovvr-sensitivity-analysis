# 1D: test1(cisapride) (BCL 950 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl950_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.7 ms after the stimulus, dV/dt_max 286 mV/ms, APD30/50/80/90 263.3, 292.0, 314.3, 321.2 ms. 0D cell: activation 0.9 ms, APD90 321.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.6, 75.2, 39.08, 24.48, 16.73 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 754 | C_Na +0.92, D -0.38 | 0.485 |
| v1 | 336 | D +0.92, C_Na +0.39 | 0.141 |
| v2 | 158 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.101 |
| v3 | 67.6 | C_to -0.75, C_Ks +0.42, C_NaK +0.32 | 0.535 |
| v4 | 54.2 | C_K1 +0.73, C_NaCa -0.48, C_to +0.36 | 0.155 |
| v5 | 36.4 | C_Ks +0.78, C_pK -0.51, C_to +0.26 | 0.593 |
| v6 | 22.1 | C_pK +0.66, C_NaK +0.41, C_CaL +0.38 | 0.087 |
| v7 | 16.4 | C_NaCa +0.62, C_K1 +0.50, C_pK +0.33 | 0.145 |
| v8 | 5.23 | C_NaK +0.58, C_NaCa +0.57, C_bCa -0.34 | 0.085 |
| v9 | 3.89 | C_Kr +0.86, C_Ks -0.31, C_NaK +0.28 | 0.028 |
| v10 | 1.78 | C_bCa -0.78, C_pCa -0.37, C_NaK -0.35 | 0.052 |
| v11 | 0.0703 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.048 |
| v12 | 0.00761 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.85 | 0.85 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.38 | 0.38 |
| C_Kr | 0.18 | 0.18 |
| C_NaCa | 0.22 | 0.22 |
| C_K1 | 0.26 | 0.26 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 663 | C_Na +1.00 | 0.527 | 0.507 |
| v1 | 168 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.008 | 0.952 |
| v2 | 87.4 | C_to -0.77, C_Ks +0.38, C_CaL -0.33 | 0.675 | 0.638 |
| v3 | 54.8 | C_K1 +0.77, C_NaCa -0.50, C_NaK +0.22 | 0.167 | 0.172 |
| v4 | 37.4 | C_Ks -0.78, C_pK +0.57, C_to -0.16 | 0.595 | 0.595 |
| v5 | 16.6 | C_NaCa +0.63, C_K1 +0.55, C_NaK -0.36 | 0.136 | 0.153 |
| v6 | 13.7 | C_pK -0.72, C_CaL -0.44, C_Ks -0.35 | 0.024 | 0.024 |
| v7 | 5.27 | C_NaK +0.63, C_NaCa +0.58, C_bCa -0.39 | 0.097 | 0.094 |
| v8 | 4.3 | C_Kr -0.88, C_Ks +0.29, C_NaK -0.24 | 0.020 | 0.021 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.049 | 0.053 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.043 | 0.043 |
| v11 | 0.00903 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.075 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.15 | 0.15 | 0.15 | 0.15 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

