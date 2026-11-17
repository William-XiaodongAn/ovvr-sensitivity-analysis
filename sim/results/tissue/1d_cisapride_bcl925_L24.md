# 1D: test1(cisapride) (BCL 925 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl925_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.0 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 262.8, 291.6, 314.0, 320.9 ms. 0D cell: activation 0.9 ms, APD90 321.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.2, 74.88, 38.95, 24.7, 16.62 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 753 | C_Na +0.92, D -0.39 | 0.484 |
| v1 | 335 | D +0.92, C_Na +0.39 | 0.139 |
| v2 | 158 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.118 |
| v3 | 67.4 | C_to -0.74, C_Ks +0.41, C_NaK +0.33 | 0.527 |
| v4 | 54.6 | C_K1 +0.72, C_NaCa -0.48, C_to +0.38 | 0.152 |
| v5 | 36.2 | C_Ks +0.78, C_pK -0.51, C_to +0.27 | 0.589 |
| v6 | 22.2 | C_pK +0.66, C_NaK +0.42, C_CaL +0.37 | 0.081 |
| v7 | 16.4 | C_NaCa +0.61, C_K1 +0.51, C_pK +0.33 | 0.146 |
| v8 | 5.32 | C_NaK +0.58, C_NaCa +0.57, C_bCa -0.34 | 0.077 |
| v9 | 3.89 | C_Kr +0.86, C_Ks -0.31, C_NaK +0.27 | 0.034 |
| v10 | 1.8 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.35 | 0.058 |
| v11 | 0.07 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.048 |
| v12 | 0.00766 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.84 | 0.84 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.38 | 0.38 |
| C_Kr | 0.18 | 0.18 |
| C_NaCa | 0.24 | 0.24 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 661 | C_Na +1.00 | 0.526 | 0.506 |
| v1 | 168 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.016 | 0.966 |
| v2 | 87.1 | C_to -0.77, C_Ks +0.38, C_CaL -0.33 | 0.677 | 0.633 |
| v3 | 55.3 | C_K1 +0.77, C_NaCa -0.51, C_NaK +0.22 | 0.167 | 0.163 |
| v4 | 37.2 | C_Ks -0.78, C_pK +0.57, C_to -0.16 | 0.591 | 0.597 |
| v5 | 16.6 | C_NaCa +0.62, C_K1 +0.56, C_NaK -0.36 | 0.136 | 0.153 |
| v6 | 13.6 | C_pK -0.72, C_CaL -0.44, C_Ks -0.35 | 0.024 | 0.027 |
| v7 | 5.36 | C_NaK +0.64, C_NaCa +0.57, C_bCa -0.38 | 0.098 | 0.098 |
| v8 | 4.3 | C_Kr -0.88, C_Ks +0.29, C_NaK -0.24 | 0.019 | 0.025 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.048 | 0.055 |
| v10 | 0.144 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.043 | 0.051 |
| v11 | 0.00908 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.089 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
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

