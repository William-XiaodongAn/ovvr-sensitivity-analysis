# 1D: Chloropromazine I (BCL 1075 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl1075_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.4 ms after the stimulus, dV/dt_max 292 mV/ms, APD30/50/80/90 254.4, 278.8, 296.9, 302.6 ms. 0D cell: activation 0.9 ms, APD90 303.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248.3, 76.88, 38.93, 23.48, 15.93 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 765 | C_Na +0.92, D -0.38 | 0.481 |
| v1 | 341 | D +0.92, C_Na +0.38 | 0.138 |
| v2 | 162 | C_CaL -0.90, C_to +0.32, C_pK +0.17 | 1.140 |
| v3 | 68.1 | C_to -0.78, C_Ks +0.39, C_NaK +0.30 | 0.532 |
| v4 | 52 | C_K1 +0.71, C_NaCa -0.48, C_to +0.33 | 0.132 |
| v5 | 34.7 | C_Ks +0.75, C_pK -0.51, C_Kr +0.24 | 0.587 |
| v6 | 20.8 | C_pK +0.69, C_NaK +0.38, C_CaL +0.37 | 0.046 |
| v7 | 18.3 | C_NaCa +0.59, C_Kr +0.48, C_K1 +0.42 | 0.113 |
| v8 | 6.17 | C_Kr +0.71, C_K1 -0.45, C_NaCa -0.43 | 0.055 |
| v9 | 4.6 | C_NaK -0.60, C_NaCa -0.45, C_Ks +0.39 | 0.055 |
| v10 | 1.69 | C_bCa +0.79, C_NaK +0.38, C_pCa +0.36 | 0.058 |
| v11 | 0.0772 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.046 |
| v12 | 0.00886 | C_bNa -0.94, C_bCa +0.34 | 0.018 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.34 | 0.34 |
| C_Kr | 0.33 | 0.33 |
| C_NaCa | 0.22 | 0.22 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 674 | C_Na +1.00 | 0.523 | 0.504 |
| v1 | 172 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.058 | 1.004 |
| v2 | 87.1 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.675 | 0.637 |
| v3 | 52.5 | C_K1 +0.74, C_NaCa -0.49, C_Kr +0.28 | 0.167 | 0.157 |
| v4 | 35.6 | C_Ks -0.75, C_pK +0.56, C_Kr -0.22 | 0.576 | 0.585 |
| v5 | 18.3 | C_NaCa -0.59, C_Kr -0.49, C_K1 -0.40 | 0.108 | 0.127 |
| v6 | 13.9 | C_pK -0.65, C_CaL -0.42, C_Ks -0.31 | 0.028 | 0.033 |
| v7 | 6.57 | C_Kr +0.74, C_K1 -0.43, C_Ks -0.34 | 0.062 | 0.047 |
| v8 | 4.84 | C_NaK -0.65, C_NaCa -0.52, C_bCa +0.36 | 0.080 | 0.079 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.32 | 0.050 | 0.055 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.038 | 0.038 |
| v11 | 0.0097 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.27 | 0.27 | 0.27 | 0.27 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

