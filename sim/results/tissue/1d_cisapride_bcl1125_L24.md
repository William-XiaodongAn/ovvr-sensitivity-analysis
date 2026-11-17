# 1D: test1(cisapride) (BCL 1125 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1125_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.0 ms after the stimulus, dV/dt_max 296 mV/ms, APD30/50/80/90 266.2, 294.8, 316.6, 323.3 ms. 0D cell: activation 0.9 ms, APD90 323.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248.8, 77.22, 39.95, 23.02, 17.49 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 768 | C_Na +0.92, D -0.38 | 0.484 |
| v1 | 342 | D +0.92, C_Na +0.38 | 0.138 |
| v2 | 163 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.016 |
| v3 | 69.8 | C_to -0.79, C_Ks +0.44, C_NaK +0.28 | 0.545 |
| v4 | 51.2 | C_K1 +0.77, C_NaCa -0.45, C_to +0.26 | 0.175 |
| v5 | 37.9 | C_Ks +0.77, C_pK -0.54, C_to +0.24 | 0.615 |
| v6 | 21.7 | C_pK +0.67, C_CaL +0.39, C_to +0.38 | 0.058 |
| v7 | 16.3 | C_NaCa +0.64, C_K1 +0.48, C_NaK -0.32 | 0.143 |
| v8 | 4.57 | C_NaCa +0.58, C_NaK +0.54, C_Kr -0.42 | 0.073 |
| v9 | 3.86 | C_Kr +0.81, C_NaK +0.36, C_Ks -0.31 | 0.041 |
| v10 | 1.68 | C_bCa -0.78, C_NaK -0.36, C_pCa -0.36 | 0.052 |
| v11 | 0.078 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.042 |
| v12 | 0.00728 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.15 | 0.15 |
| C_NaCa | 0.16 | 0.16 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 678 | C_Na +1.00 | 0.531 | 0.505 |
| v1 | 173 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.947 | 0.886 |
| v2 | 89.3 | C_to -0.77, C_Ks +0.39, C_CaL -0.34 | 0.667 | 0.626 |
| v3 | 51.5 | C_K1 +0.79, C_NaCa -0.45, C_NaK +0.24 | 0.220 | 0.215 |
| v4 | 39.1 | C_Ks -0.77, C_pK +0.57, C_K1 +0.17 | 0.615 | 0.619 |
| v5 | 16.3 | C_NaCa +0.64, C_K1 +0.50, C_NaK -0.37 | 0.130 | 0.143 |
| v6 | 14.4 | C_pK -0.70, C_CaL -0.45, C_Ks -0.36 | 0.030 | 0.029 |
| v7 | 4.55 | C_NaCa +0.57, C_NaK +0.52, C_Kr -0.46 | 0.082 | 0.078 |
| v8 | 4.25 | C_Kr -0.79, C_NaK -0.41, C_Ks +0.30 | 0.032 | 0.043 |
| v9 | 1.05 | C_bCa -0.76, C_NaK -0.44, C_pCa -0.32 | 0.050 | 0.053 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.037 | 0.038 |
| v11 | 0.00859 | C_bNa -0.94, C_bCa +0.35 | 0.013 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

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
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

