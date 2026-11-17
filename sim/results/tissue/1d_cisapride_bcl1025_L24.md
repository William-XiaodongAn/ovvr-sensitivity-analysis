# 1D: test1(cisapride) (BCL 1025 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1025_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.0 ms after the stimulus, dV/dt_max 288 mV/ms, APD30/50/80/90 264.7, 293.4, 315.5, 322.3 ms. 0D cell: activation 0.9 ms, APD90 322.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.5, 76.14, 39.49, 23.8, 17.1 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 760 | C_Na +0.92, D -0.38 | 0.480 |
| v1 | 338 | D +0.92, C_Na +0.38 | 0.132 |
| v2 | 161 | C_CaL -0.90, C_to +0.31, C_pK +0.18 | 1.072 |
| v3 | 68.6 | C_to -0.78, C_Ks +0.43, C_NaK +0.30 | 0.534 |
| v4 | 52.8 | C_K1 +0.75, C_NaCa -0.47, C_to +0.30 | 0.153 |
| v5 | 37.1 | C_Ks +0.77, C_pK -0.52, C_to +0.25 | 0.615 |
| v6 | 22 | C_pK +0.66, C_NaK +0.40, C_CaL +0.38 | 0.065 |
| v7 | 16.4 | C_NaCa +0.63, C_K1 +0.49, C_pK +0.30 | 0.142 |
| v8 | 4.93 | C_NaCa +0.58, C_NaK +0.57, C_Kr -0.34 | 0.073 |
| v9 | 3.87 | C_Kr +0.85, C_Ks -0.31, C_NaK +0.30 | 0.037 |
| v10 | 1.74 | C_bCa -0.78, C_pCa -0.37, C_NaK -0.36 | 0.052 |
| v11 | 0.0723 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.051 |
| v12 | 0.00745 | C_bNa -0.94, C_bCa +0.34 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.17 | 0.17 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.23 | 0.23 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 669 | C_Na +1.00 | 0.528 | 0.502 |
| v1 | 170 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.981 | 0.922 |
| v2 | 88.3 | C_to -0.77, C_Ks +0.38, C_CaL -0.33 | 0.671 | 0.625 |
| v3 | 53.3 | C_K1 +0.78, C_NaCa -0.48, C_NaK +0.23 | 0.183 | 0.182 |
| v4 | 38.2 | C_Ks -0.77, C_pK +0.57, C_to -0.15 | 0.606 | 0.619 |
| v5 | 16.5 | C_NaCa +0.63, C_K1 +0.53, C_NaK -0.37 | 0.133 | 0.145 |
| v6 | 14 | C_pK -0.71, C_CaL -0.45, C_Ks -0.36 | 0.027 | 0.022 |
| v7 | 4.93 | C_NaK +0.61, C_NaCa +0.58, C_bCa -0.39 | 0.093 | 0.091 |
| v8 | 4.29 | C_Kr -0.87, C_Ks +0.29, C_NaK -0.28 | 0.021 | 0.026 |
| v9 | 1.06 | C_bCa -0.76, C_NaK -0.42, C_pCa -0.33 | 0.048 | 0.059 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.040 | 0.044 |
| v11 | 0.00882 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.017 |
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
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

