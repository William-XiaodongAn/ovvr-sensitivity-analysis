# 1D: Chloropromazine I (BCL 1050 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl1050_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.7 ms after the stimulus, dV/dt_max 291 mV/ms, APD30/50/80/90 253.9, 278.3, 296.5, 302.3 ms. 0D cell: activation 0.9 ms, APD90 303.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 247.7, 76.6, 38.81, 23.71, 15.82 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 762 | C_Na +0.92, D -0.38 | 0.484 |
| v1 | 340 | D +0.92, C_Na +0.38 | 0.141 |
| v2 | 162 | C_CaL -0.90, C_to +0.32, C_NaK +0.17 | 1.160 |
| v3 | 67.8 | C_to -0.77, C_Ks +0.38, C_NaK +0.31 | 0.532 |
| v4 | 52.5 | C_K1 +0.70, C_NaCa -0.48, C_to +0.34 | 0.125 |
| v5 | 34.5 | C_Ks +0.75, C_pK -0.50, C_Kr +0.25 | 0.585 |
| v6 | 20.9 | C_pK +0.68, C_NaK +0.39, C_CaL +0.37 | 0.056 |
| v7 | 18.3 | C_NaCa +0.58, C_Kr +0.48, C_K1 +0.42 | 0.116 |
| v8 | 6.21 | C_Kr -0.70, C_K1 +0.45, C_NaCa +0.44 | 0.064 |
| v9 | 4.67 | C_NaK -0.59, C_NaCa -0.43, C_Ks +0.41 | 0.057 |
| v10 | 1.71 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.36 | 0.050 |
| v11 | 0.0756 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.22 | 0.048 |
| v12 | 0.009 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.33 | 0.33 |
| C_NaCa | 0.23 | 0.23 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 672 | C_Na +1.00 | 0.522 | 0.505 |
| v1 | 171 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.068 | 1.005 |
| v2 | 86.8 | C_to -0.78, C_CaL -0.35, C_Ks +0.34 | 0.676 | 0.636 |
| v3 | 53.1 | C_K1 +0.73, C_NaCa -0.49, C_Kr +0.27 | 0.156 | 0.152 |
| v4 | 35.4 | C_Ks -0.75, C_pK +0.56, C_Kr -0.23 | 0.574 | 0.580 |
| v5 | 18.3 | C_NaCa -0.59, C_Kr -0.49, C_K1 -0.41 | 0.108 | 0.118 |
| v6 | 13.8 | C_pK -0.66, C_CaL -0.42, C_Ks -0.31 | 0.029 | 0.040 |
| v7 | 6.58 | C_Kr +0.73, C_K1 -0.43, C_Ks -0.34 | 0.065 | 0.053 |
| v8 | 4.95 | C_NaK -0.65, C_NaCa -0.51, C_bCa +0.36 | 0.081 | 0.078 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.33 | 0.050 | 0.051 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.039 | 0.042 |
| v11 | 0.00982 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.084 |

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
| C_Kr | 0.28 | 0.28 | 0.28 | 0.28 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

