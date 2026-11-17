# 1D: Terfenadine I (BCL 1050 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1050_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.7 ms after the stimulus, dV/dt_max 292 mV/ms, APD30/50/80/90 262.8, 290.4, 311.6, 318.1 ms. 0D cell: activation 0.9 ms, APD90 318.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.9, 76.4, 39.39, 23.54, 16.88 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 762 | C_Na +0.92, D -0.38 | 0.483 |
| v1 | 339 | D +0.92, C_Na +0.38 | 0.141 |
| v2 | 161 | C_CaL -0.90, C_to +0.31, C_pK +0.18 | 1.074 |
| v3 | 68.5 | C_to -0.78, C_Ks +0.42, C_NaK +0.30 | 0.542 |
| v4 | 52.3 | C_K1 +0.75, C_NaCa -0.47, C_to +0.30 | 0.148 |
| v5 | 36.6 | C_Ks +0.77, C_pK -0.52, C_to +0.24 | 0.600 |
| v6 | 21.7 | C_pK +0.67, C_NaK +0.39, C_CaL +0.38 | 0.065 |
| v7 | 16.7 | C_NaCa +0.62, C_K1 +0.48, C_Kr +0.35 | 0.137 |
| v8 | 5.03 | C_Kr -0.55, C_NaCa +0.55, C_NaK +0.47 | 0.070 |
| v9 | 4.23 | C_Kr -0.70, C_NaK -0.44, C_Ks +0.36 | 0.049 |
| v10 | 1.72 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.36 | 0.052 |
| v11 | 0.0742 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.22 | 0.049 |
| v12 | 0.00773 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.20 | 0.20 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 671 | C_Na +1.00 | 0.527 | 0.506 |
| v1 | 171 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.990 | 0.931 |
| v2 | 88.1 | C_to -0.77, C_Ks +0.38, C_CaL -0.34 | 0.669 | 0.638 |
| v3 | 52.7 | C_K1 +0.77, C_NaCa -0.48, C_NaK +0.23 | 0.183 | 0.187 |
| v4 | 37.8 | C_Ks -0.77, C_pK +0.57 | 0.602 | 0.600 |
| v5 | 16.7 | C_NaCa +0.63, C_K1 +0.50, C_NaK -0.36 | 0.129 | 0.139 |
| v6 | 14 | C_pK -0.70, C_CaL -0.44, C_Ks -0.35 | 0.023 | 0.022 |
| v7 | 5.06 | C_Kr -0.69, C_NaCa +0.46, C_NaK +0.35 | 0.072 | 0.069 |
| v8 | 4.65 | C_NaK -0.57, C_Kr -0.55, C_NaCa -0.37 | 0.060 | 0.072 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.43, C_pCa -0.33 | 0.049 | 0.049 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.039 | 0.045 |
| v11 | 0.00895 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.069 |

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
| C_Kr | 0.16 | 0.16 | 0.16 | 0.16 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

