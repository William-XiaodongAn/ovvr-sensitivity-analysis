# 1D: test1(cisapride) (BCL 1050 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1050_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.7 ms after the stimulus, dV/dt_max 291 mV/ms, APD30/50/80/90 265.1, 293.8, 315.8, 322.5 ms. 0D cell: activation 0.9 ms, APD90 323.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.8, 76.44, 39.61, 23.56, 17.21 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 762 | C_Na +0.92, D -0.38 | 0.480 |
| v1 | 339 | D +0.92, C_Na +0.38 | 0.136 |
| v2 | 161 | C_CaL -0.90, C_to +0.31, C_pK +0.18 | 1.048 |
| v3 | 68.9 | C_to -0.78, C_Ks +0.43, C_NaK +0.30 | 0.538 |
| v4 | 52.4 | C_K1 +0.76, C_NaCa -0.47, C_to +0.29 | 0.154 |
| v5 | 37.3 | C_Ks +0.77, C_pK -0.53, C_to +0.25 | 0.606 |
| v6 | 21.9 | C_pK +0.66, C_NaK +0.39, C_CaL +0.38 | 0.066 |
| v7 | 16.3 | C_NaCa +0.63, C_K1 +0.49, C_NaK -0.30 | 0.138 |
| v8 | 4.83 | C_NaCa +0.58, C_NaK +0.56, C_Kr -0.36 | 0.073 |
| v9 | 3.87 | C_Kr +0.84, C_NaK +0.32, C_Ks -0.31 | 0.033 |
| v10 | 1.72 | C_bCa -0.78, C_pCa -0.37, C_NaK -0.36 | 0.057 |
| v11 | 0.0736 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.22 | 0.046 |
| v12 | 0.00741 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.16 | 0.16 |
| C_NaCa | 0.17 | 0.17 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 671 | C_Na +1.00 | 0.529 | 0.505 |
| v1 | 171 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.972 | 0.910 |
| v2 | 88.6 | C_to -0.77, C_Ks +0.38, C_CaL -0.34 | 0.670 | 0.629 |
| v3 | 52.7 | C_K1 +0.78, C_NaCa -0.47, C_NaK +0.23 | 0.194 | 0.187 |
| v4 | 38.5 | C_Ks -0.77, C_pK +0.57, C_to -0.15 | 0.610 | 0.614 |
| v5 | 16.4 | C_NaCa +0.64, C_K1 +0.52, C_NaK -0.37 | 0.132 | 0.143 |
| v6 | 14.1 | C_pK -0.71, C_CaL -0.45, C_Ks -0.36 | 0.027 | 0.027 |
| v7 | 4.81 | C_NaK +0.60, C_NaCa +0.59, C_bCa -0.39 | 0.091 | 0.086 |
| v8 | 4.28 | C_Kr -0.86, C_NaK -0.30, C_Ks +0.29 | 0.023 | 0.028 |
| v9 | 1.06 | C_bCa -0.76, C_NaK -0.43, C_pCa -0.33 | 0.049 | 0.051 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.040 | 0.040 |
| v11 | 0.00875 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.14 | 0.14 | 0.14 | 0.14 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

