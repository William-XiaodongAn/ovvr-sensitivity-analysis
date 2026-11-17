# 1D: Chloropromazine I (BCL 1200 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl1200_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.3 ms after the stimulus, dV/dt_max 297 mV/ms, APD30/50/80/90 256.1, 280.5, 298.6, 304.2 ms. 0D cell: activation 0.9 ms, APD90 304.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 251.4, 78.08, 39.44, 22.64, 16.34 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 774 | C_Na +0.92, D -0.38 | 0.476 |
| v1 | 345 | D +0.92, C_Na +0.38 | 0.139 |
| v2 | 165 | C_CaL -0.90, C_to +0.33, C_pK +0.17 | 1.104 |
| v3 | 69.4 | C_to -0.79, C_Ks +0.40, C_NaK +0.28 | 0.535 |
| v4 | 50.3 | C_K1 +0.73, C_NaCa -0.45, C_to +0.28 | 0.147 |
| v5 | 35.4 | C_Ks +0.75, C_pK -0.53, C_Kr +0.21 | 0.594 |
| v6 | 20.4 | C_pK +0.69, C_CaL +0.38, C_to +0.37 | 0.032 |
| v7 | 18.1 | C_NaCa +0.59, C_Kr +0.47, C_K1 +0.41 | 0.126 |
| v8 | 6.05 | C_Kr +0.74, C_K1 -0.45, C_NaCa -0.38 | 0.039 |
| v9 | 4.31 | C_NaK -0.62, C_NaCa -0.51, C_Ks +0.35 | 0.073 |
| v10 | 1.62 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.35 | 0.058 |
| v11 | 0.0839 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.046 |
| v12 | 0.00838 | C_bNa -0.94, C_bCa +0.35 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.30 | 0.30 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 684 | C_Na +1.00 | 0.526 | 0.497 |
| v1 | 175 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.018 | 0.971 |
| v2 | 88.2 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.669 | 0.632 |
| v3 | 50.6 | C_K1 +0.74, C_NaCa -0.45, C_Kr +0.30 | 0.211 | 0.201 |
| v4 | 36.6 | C_Ks -0.75, C_pK +0.56, C_K1 +0.20 | 0.581 | 0.596 |
| v5 | 18.1 | C_NaCa -0.60, C_Kr -0.49, C_K1 -0.35 | 0.108 | 0.128 |
| v6 | 14.5 | C_pK +0.64, C_CaL +0.42, C_Ks +0.32 | 0.023 | 0.030 |
| v7 | 6.55 | C_Kr -0.75, C_K1 +0.43, C_Ks +0.35 | 0.055 | 0.038 |
| v8 | 4.41 | C_NaK -0.64, C_NaCa -0.56, C_bCa +0.37 | 0.077 | 0.061 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.46, C_pCa -0.31 | 0.050 | 0.063 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.033 | 0.039 |
| v11 | 0.00934 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.090 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.84 | 0.84 | 0.84 | 0.84 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.25 | 0.25 | 0.25 | 0.25 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.21 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

