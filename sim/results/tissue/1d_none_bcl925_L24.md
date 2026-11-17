# 1D: test3(none) (BCL 925 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl925_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.1 ms after the stimulus, dV/dt_max 285 mV/ms, APD30/50/80/90 250.5, 274.7, 292.9, 298.8 ms. 0D cell: activation 0.9 ms, APD90 299.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.3, 75.26, 38.21, 24.99, 15.25 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 752 | C_Na +0.92, D -0.39 | 0.486 |
| v1 | 335 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 158 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.224 |
| v3 | 66.8 | C_to -0.71, C_Ks +0.35, C_NaK +0.34 | 0.513 |
| v4 | 54.8 | C_K1 +0.64, C_NaCa -0.49, C_to +0.47 | 0.165 |
| v5 | 33.3 | C_Ks +0.75, C_pK -0.47, C_Kr +0.29 | 0.563 |
| v6 | 21.1 | C_pK +0.67, C_NaK +0.43, C_CaL +0.36 | 0.078 |
| v7 | 18.6 | C_NaCa +0.56, C_Kr +0.50, C_K1 +0.43 | 0.106 |
| v8 | 6.58 | C_Kr -0.62, C_NaCa +0.50, C_K1 +0.45 | 0.085 |
| v9 | 4.98 | C_NaK -0.53, C_Ks +0.46, C_Kr -0.40 | 0.058 |
| v10 | 1.78 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.36 | 0.052 |
| v11 | 0.0705 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.050 |
| v12 | 0.00983 | C_bNa -0.94, C_bCa +0.34 | 0.018 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.81 | 0.81 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.39 | 0.39 |
| C_NaCa | 0.31 | 0.31 |
| C_K1 | 0.32 | 0.32 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 660 | C_Na +1.00 | 0.518 | 0.510 |
| v1 | 168 | C_CaL +0.81, C_to -0.53, C_pK -0.16 | 1.123 | 1.070 |
| v2 | 85.5 | C_to -0.77, C_CaL -0.34, C_Ks +0.33 | 0.682 | 0.652 |
| v3 | 55.9 | C_K1 -0.71, C_NaCa +0.53, C_Kr -0.26 | 0.143 | 0.144 |
| v4 | 34.1 | C_Ks -0.74, C_pK +0.55, C_Kr -0.27 | 0.558 | 0.558 |
| v5 | 18.6 | C_NaCa -0.57, C_Kr -0.49, C_K1 -0.44 | 0.106 | 0.119 |
| v6 | 13.3 | C_pK -0.66, C_CaL -0.42, C_K1 +0.31 | 0.041 | 0.053 |
| v7 | 6.79 | C_Kr -0.66, C_K1 +0.42, C_NaCa +0.41 | 0.081 | 0.070 |
| v8 | 5.46 | C_NaK -0.63, C_NaCa -0.42, C_Ks +0.38 | 0.072 | 0.072 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.42, C_pCa -0.34 | 0.049 | 0.054 |
| v10 | 0.144 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.043 | 0.044 |
| v11 | 0.0105 | C_bNa -0.94, C_bCa +0.35 | 0.015 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.82 | 0.82 | 0.82 | 0.82 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.32 | 0.32 | 0.32 | 0.32 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

