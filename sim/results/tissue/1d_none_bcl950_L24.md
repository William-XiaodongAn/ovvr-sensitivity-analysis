# 1D: test3(none) (BCL 950 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl950_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.8 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 251.1, 275.3, 293.4, 299.3 ms. 0D cell: activation 0.9 ms, APD90 300.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.9, 75.58, 38.34, 24.75, 15.37 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 754 | C_Na +0.92, D -0.38 | 0.482 |
| v1 | 336 | D +0.92, C_Na +0.39 | 0.144 |
| v2 | 159 | C_CaL -0.90, C_to +0.30, C_NaK +0.18 | 1.218 |
| v3 | 66.9 | C_to -0.73, C_Ks +0.35, C_NaK +0.33 | 0.511 |
| v4 | 54.4 | C_K1 +0.65, C_NaCa -0.49, C_to +0.44 | 0.142 |
| v5 | 33.5 | C_Ks +0.75, C_pK -0.48, C_Kr +0.29 | 0.574 |
| v6 | 21.1 | C_pK +0.68, C_NaK +0.42, C_CaL +0.36 | 0.067 |
| v7 | 18.6 | C_NaCa +0.56, C_Kr +0.50, C_K1 +0.43 | 0.109 |
| v8 | 6.53 | C_Kr -0.64, C_NaCa +0.49, C_K1 +0.45 | 0.078 |
| v9 | 4.94 | C_NaK -0.54, C_Ks +0.45, C_Kr -0.38 | 0.052 |
| v10 | 1.77 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.36 | 0.060 |
| v11 | 0.0712 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.046 |
| v12 | 0.0097 | C_bNa -0.94, C_bCa +0.34 | 0.021 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.83 | 0.83 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.38 | 0.38 |
| C_Kr | 0.38 | 0.38 |
| C_NaCa | 0.29 | 0.29 |
| C_K1 | 0.30 | 0.30 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 662 | C_Na +1.00 | 0.519 | 0.504 |
| v1 | 169 | C_CaL +0.81, C_to -0.53, C_pK -0.16 | 1.114 | 1.069 |
| v2 | 85.7 | C_to -0.77, C_CaL -0.34, C_Ks +0.33 | 0.681 | 0.651 |
| v3 | 55.4 | C_K1 -0.71, C_NaCa +0.53, C_Kr -0.26 | 0.142 | 0.130 |
| v4 | 34.4 | C_Ks -0.75, C_pK +0.55, C_Kr -0.26 | 0.562 | 0.572 |
| v5 | 18.6 | C_NaCa -0.57, C_Kr -0.49, C_K1 -0.43 | 0.106 | 0.125 |
| v6 | 13.4 | C_pK -0.66, C_CaL -0.42, C_K1 +0.31 | 0.038 | 0.047 |
| v7 | 6.77 | C_Kr -0.68, C_K1 +0.43, C_NaCa +0.39 | 0.078 | 0.060 |
| v8 | 5.38 | C_NaK -0.64, C_NaCa -0.44, C_Ks +0.37 | 0.075 | 0.069 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.42, C_pCa -0.33 | 0.050 | 0.048 |
| v10 | 0.144 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.042 | 0.045 |
| v11 | 0.0104 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.089 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.32 | 0.32 | 0.32 | 0.32 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

