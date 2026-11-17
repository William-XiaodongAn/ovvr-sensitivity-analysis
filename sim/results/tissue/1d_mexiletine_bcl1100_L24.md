# 1D: Mexiletine I (BCL 1100 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1100_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.0 ms after the stimulus, dV/dt_max 253 mV/ms, APD30/50/80/90 270.4, 296.6, 315.4, 321.1 ms. 0D cell: activation 1.0 ms, APD90 322.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 271.2, 72.15, 35.52, 21.91, 14.44 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 712 | C_Na +0.92, D -0.40 | 0.504 |
| v1 | 316 | D +0.91, C_Na +0.40 | 0.159 |
| v2 | 152 | C_CaL -0.91, C_to +0.29, C_pK +0.18 | 1.199 |
| v3 | 61.3 | C_to -0.77, C_Ks +0.34, C_NaK +0.32 | 0.523 |
| v4 | 48.4 | C_K1 +0.72, C_NaCa -0.40, C_to +0.39 | 0.137 |
| v5 | 31.4 | C_Ks +0.75, C_pK -0.49, C_Kr +0.26 | 0.596 |
| v6 | 22.5 | C_pK +0.69, C_NaK +0.38, C_to +0.37 | 0.058 |
| v7 | 17.4 | C_NaCa +0.62, C_Kr +0.45, C_K1 +0.38 | 0.134 |
| v8 | 5.96 | C_Kr +0.75, C_K1 -0.42, C_NaCa -0.38 | 0.056 |
| v9 | 3.77 | C_NaK -0.60, C_NaCa -0.50, C_Ks +0.41 | 0.057 |
| v10 | 1.66 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.36 | 0.060 |
| v11 | 0.0791 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.044 |
| v12 | 0.0073 | C_bNa -0.94, C_bCa +0.35 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.84 | 0.84 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.37 | 0.37 |
| C_Kr | 0.36 | 0.36 |
| C_NaCa | 0.24 | 0.24 |
| C_K1 | 0.32 | 0.32 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 621 | C_Na +1.00 | 0.514 | 0.530 |
| v1 | 161 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.104 | 1.044 |
| v2 | 79.5 | C_to -0.77, C_CaL -0.33, C_Ks +0.31 | 0.667 | 0.647 |
| v3 | 49 | C_K1 +0.76, C_NaCa -0.42, C_Kr +0.29 | 0.193 | 0.198 |
| v4 | 32.3 | C_Ks -0.74, C_pK +0.57, C_Kr -0.24 | 0.585 | 0.590 |
| v5 | 17.3 | C_NaCa -0.63, C_Kr -0.44, C_K1 -0.38 | 0.123 | 0.142 |
| v6 | 12 | C_pK +0.64, C_CaL +0.43, C_Kr +0.30 | 0.033 | 0.041 |
| v7 | 6.08 | C_Kr -0.72, C_Ks +0.41, C_K1 +0.37 | 0.055 | 0.047 |
| v8 | 4.01 | C_NaK -0.64, C_NaCa -0.54, C_bCa +0.36 | 0.061 | 0.077 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.33 | 0.063 | 0.063 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.21 | 0.043 | 0.043 |
| v11 | 0.00818 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.65 | 0.65 | 0.65 | 0.65 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.30 | 0.30 | 0.30 | 0.30 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.22 | 0.22 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

