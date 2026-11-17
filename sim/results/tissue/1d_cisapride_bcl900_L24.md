# 1D: test1(cisapride) (BCL 900 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl900_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.2 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 262.2, 291.1, 313.5, 320.5 ms. 0D cell: activation 0.9 ms, APD90 321.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.1, 74.48, 38.77, 24.94, 16.49 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 751 | C_Na +0.92, D -0.39 | 0.484 |
| v1 | 334 | D +0.92, C_Na +0.39 | 0.146 |
| v2 | 157 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.122 |
| v3 | 67.1 | C_to -0.73, C_Ks +0.40, C_NaK +0.34 | 0.524 |
| v4 | 55 | C_K1 +0.70, C_NaCa -0.48, C_to +0.41 | 0.164 |
| v5 | 35.9 | C_Ks +0.78, C_pK -0.50, C_to +0.27 | 0.585 |
| v6 | 22.2 | C_pK +0.66, C_NaK +0.42, C_CaL +0.37 | 0.092 |
| v7 | 16.4 | C_NaCa +0.61, C_K1 +0.51, C_pK +0.34 | 0.144 |
| v8 | 5.42 | C_NaK +0.58, C_NaCa +0.57, C_bCa -0.34 | 0.084 |
| v9 | 3.89 | C_Kr +0.86, C_Ks -0.31, C_NaK +0.27 | 0.025 |
| v10 | 1.81 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.35 | 0.055 |
| v11 | 0.0699 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.052 |
| v12 | 0.00771 | C_bNa -0.94, C_bCa +0.33 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.83 | 0.83 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.56 | 0.56 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.19 | 0.19 |
| C_NaCa | 0.26 | 0.26 |
| C_K1 | 0.30 | 0.30 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 657 | C_Na +1.00 | 0.525 | 0.508 |
| v1 | 167 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.027 | 0.969 |
| v2 | 86.7 | C_to -0.76, C_Ks +0.37, C_CaL -0.33 | 0.675 | 0.645 |
| v3 | 55.8 | C_K1 +0.76, C_NaCa -0.52, C_NaK +0.21 | 0.167 | 0.170 |
| v4 | 36.9 | C_Ks -0.78, C_pK +0.57, C_to -0.16 | 0.586 | 0.588 |
| v5 | 16.6 | C_NaCa +0.62, C_K1 +0.56, C_NaK -0.36 | 0.136 | 0.153 |
| v6 | 13.4 | C_pK -0.72, C_CaL -0.44, C_Ks -0.35 | 0.024 | 0.024 |
| v7 | 5.47 | C_NaK +0.64, C_NaCa +0.57, C_bCa -0.38 | 0.096 | 0.103 |
| v8 | 4.29 | C_Kr -0.88, C_Ks +0.29, C_K1 +0.23 | 0.018 | 0.027 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.047 | 0.050 |
| v10 | 0.144 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.044 | 0.044 |
| v11 | 0.00913 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.076 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.15 | 0.15 | 0.15 | 0.15 |
| C_NaCa | 0.15 | 0.15 | 0.15 | 0.15 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

