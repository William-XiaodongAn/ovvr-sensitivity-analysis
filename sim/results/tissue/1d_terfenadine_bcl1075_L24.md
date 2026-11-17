# 1D: Terfenadine I (BCL 1075 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1075_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.4 ms after the stimulus, dV/dt_max 293 mV/ms, APD30/50/80/90 263.1, 290.8, 311.8, 318.3 ms. 0D cell: activation 0.9 ms, APD90 318.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248, 76.67, 39.52, 23.36, 16.98 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 764 | C_Na +0.92, D -0.38 | 0.483 |
| v1 | 340 | D +0.92, C_Na +0.38 | 0.140 |
| v2 | 162 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.058 |
| v3 | 68.9 | C_to -0.78, C_Ks +0.43, C_NaK +0.29 | 0.537 |
| v4 | 51.9 | C_K1 +0.75, C_NaCa -0.47, C_to +0.28 | 0.156 |
| v5 | 36.8 | C_Ks +0.77, C_pK -0.53, C_to +0.24 | 0.600 |
| v6 | 21.6 | C_pK +0.67, C_NaK +0.39, C_CaL +0.38 | 0.059 |
| v7 | 16.7 | C_NaCa +0.62, C_K1 +0.47, C_Kr +0.35 | 0.138 |
| v8 | 4.95 | C_Kr -0.59, C_NaCa +0.54, C_NaK +0.44 | 0.074 |
| v9 | 4.21 | C_Kr -0.67, C_NaK -0.46, C_Ks +0.36 | 0.044 |
| v10 | 1.71 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.36 | 0.053 |
| v11 | 0.0757 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.22 | 0.043 |
| v12 | 0.00767 | C_bNa -0.94, C_bCa +0.34 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.34 | 0.34 |
| C_Kr | 0.19 | 0.19 |
| C_NaCa | 0.17 | 0.17 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 674 | C_Na +1.00 | 0.528 | 0.505 |
| v1 | 172 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.981 | 0.927 |
| v2 | 88.4 | C_to -0.77, C_Ks +0.38, C_CaL -0.34 | 0.669 | 0.631 |
| v3 | 52.3 | C_K1 +0.78, C_NaCa -0.47, C_NaK +0.23 | 0.191 | 0.189 |
| v4 | 38 | C_Ks -0.77, C_pK +0.57, C_K1 +0.15 | 0.602 | 0.608 |
| v5 | 16.7 | C_NaCa +0.63, C_K1 +0.50, C_NaK -0.36 | 0.128 | 0.142 |
| v6 | 14.2 | C_pK -0.70, C_CaL -0.45, C_Ks -0.35 | 0.023 | 0.024 |
| v7 | 5.02 | C_Kr -0.75, C_NaCa +0.42, C_K1 +0.28 | 0.065 | 0.059 |
| v8 | 4.6 | C_NaK -0.60, C_Kr -0.46, C_NaCa -0.42 | 0.068 | 0.076 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.33 | 0.048 | 0.051 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.038 | 0.041 |
| v11 | 0.0089 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.022 |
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
| C_Kr | 0.16 | 0.16 | 0.16 | 0.16 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

