# 1D: test1(cisapride) (BCL 675 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl675_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 186.3 ms after the stimulus, dV/dt_max 264 mV/ms, APD30/50/80/90 253.1, 282.2, 305.4, 312.9 ms. 0D cell: activation 0.9 ms, APD90 314.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 238.9, 69.6, 36.89, 27.42, 14.6 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 723 | C_Na +0.92, D -0.39 | 0.490 |
| v1 | 321 | D +0.92, C_Na +0.39 | 0.146 |
| v2 | 145 | C_CaL -0.90, C_to +0.27, C_NaK +0.23 | 1.230 |
| v3 | 67.5 | C_K1 +0.59, C_NaCa -0.53, C_NaK +0.37 | 0.412 |
| v4 | 54.7 | C_to +0.75, C_K1 +0.41, C_Ks -0.35 | 0.345 |
| v5 | 32 | C_Ks +0.78, C_pK -0.43, C_to +0.33 | 0.506 |
| v6 | 21.7 | C_pK +0.63, C_NaK +0.48, C_K1 -0.35 | 0.156 |
| v7 | 16.2 | C_NaCa +0.58, C_K1 +0.51, C_pK +0.45 | 0.116 |
| v8 | 6.04 | C_NaK +0.57, C_NaCa +0.52, C_bCa -0.34 | 0.092 |
| v9 | 3.76 | C_Kr +0.85, C_Ks -0.35, C_NaK +0.26 | 0.025 |
| v10 | 1.88 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.31 | 0.044 |
| v11 | 0.0788 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.052 |
| v12 | 0.00833 | C_bNa +0.94, C_bCa -0.33 | 0.016 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.56 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.90 | 0.82 |
| C_pK | 0.50 | 0.46 |
| C_NaK | 0.46 | 0.45 |
| C_Kr | 0.23 | 0.23 |
| C_NaCa | 0.61 | 0.54 |
| C_K1 | 0.73 | 0.60 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 633 | C_Na +1.00 | 0.524 | 0.516 |
| v1 | 156 | C_CaL +0.79, C_to -0.54, C_NaK -0.18 | 1.090 | 1.044 |
| v2 | 82.5 | C_to -0.73, C_NaK +0.36, C_Ks +0.34 | 0.703 | 0.674 |
| v3 | 61.4 | C_K1 -0.71, C_NaCa +0.55, C_to -0.28 | 0.213 | 0.208 |
| v4 | 32.7 | C_Ks -0.78, C_pK +0.54, C_to -0.17 | 0.496 | 0.503 |
| v5 | 16.9 | C_K1 -0.62, C_NaCa -0.59, C_NaK +0.34 | 0.144 | 0.157 |
| v6 | 12.4 | C_pK -0.75, C_CaL -0.42, C_Ks -0.32 | 0.040 | 0.044 |
| v7 | 6.12 | C_NaK +0.66, C_NaCa +0.53, C_bCa -0.37 | 0.104 | 0.108 |
| v8 | 4.27 | C_Kr -0.86, C_Ks +0.33, C_NaK -0.23 | 0.021 | 0.021 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.37, C_pCa -0.35 | 0.042 | 0.043 |
| v10 | 0.148 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.054 |
| v11 | 0.00951 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.20 | 0.20 | 0.20 | 0.20 |
| C_NaCa | 0.24 | 0.24 | 0.24 | 0.24 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

