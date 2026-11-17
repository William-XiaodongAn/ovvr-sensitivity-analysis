# 1D: test1(cisapride) (BCL 1100 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1100_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.2 ms after the stimulus, dV/dt_max 294 mV/ms, APD30/50/80/90 265.8, 294.4, 316.3, 323.0 ms. 0D cell: activation 0.9 ms, APD90 323.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248.7, 76.97, 39.84, 23.2, 17.39 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 767 | C_Na +0.92, D -0.38 | 0.482 |
| v1 | 341 | D +0.92, C_Na +0.38 | 0.136 |
| v2 | 163 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.028 |
| v3 | 69.5 | C_to -0.79, C_Ks +0.44, C_NaK +0.29 | 0.538 |
| v4 | 51.6 | C_K1 +0.77, C_NaCa -0.46, C_to +0.27 | 0.163 |
| v5 | 37.7 | C_Ks +0.77, C_pK -0.53, C_to +0.24 | 0.614 |
| v6 | 21.7 | C_pK +0.66, C_CaL +0.39, C_NaK +0.38 | 0.058 |
| v7 | 16.3 | C_NaCa +0.63, C_K1 +0.48, C_NaK -0.31 | 0.145 |
| v8 | 4.66 | C_NaCa +0.58, C_NaK +0.55, C_Kr -0.39 | 0.073 |
| v9 | 3.87 | C_Kr +0.82, C_NaK +0.34, C_Ks -0.31 | 0.025 |
| v10 | 1.69 | C_bCa -0.78, C_pCa -0.36, C_NaK -0.36 | 0.057 |
| v11 | 0.0764 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.22 | 0.046 |
| v12 | 0.00733 | C_bNa -0.94, C_bCa +0.34 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.34 | 0.34 |
| C_Kr | 0.16 | 0.16 |
| C_NaCa | 0.16 | 0.16 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 676 | C_Na +1.00 | 0.530 | 0.505 |
| v1 | 172 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.955 | 0.904 |
| v2 | 89.1 | C_to -0.77, C_Ks +0.39, C_CaL -0.34 | 0.669 | 0.628 |
| v3 | 51.9 | C_K1 +0.79, C_NaCa -0.46, C_NaK +0.23 | 0.210 | 0.201 |
| v4 | 38.9 | C_Ks -0.77, C_pK +0.57, C_K1 +0.16 | 0.613 | 0.623 |
| v5 | 16.3 | C_NaCa +0.64, C_K1 +0.51, C_NaK -0.37 | 0.130 | 0.140 |
| v6 | 14.3 | C_pK -0.71, C_CaL -0.45, C_Ks -0.36 | 0.028 | 0.026 |
| v7 | 4.64 | C_NaCa +0.58, C_NaK +0.56, C_bCa -0.38 | 0.087 | 0.081 |
| v8 | 4.27 | C_Kr -0.83, C_NaK -0.36, C_Ks +0.29 | 0.028 | 0.035 |
| v9 | 1.06 | C_bCa -0.76, C_NaK -0.44, C_pCa -0.33 | 0.049 | 0.052 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.038 | 0.038 |
| v11 | 0.00865 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.018 |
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
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.13 | 0.13 | 0.13 | 0.13 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

