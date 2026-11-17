# 1D: Terfenadine I (BCL 1125 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1125_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.0 ms after the stimulus, dV/dt_max 296 mV/ms, APD30/50/80/90 263.9, 291.5, 312.5, 318.9 ms. 0D cell: activation 0.9 ms, APD90 319.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248.9, 77.18, 39.73, 22.99, 17.16 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 768 | C_Na +0.92, D -0.38 | 0.482 |
| v1 | 342 | D +0.92, C_Na +0.38 | 0.138 |
| v2 | 163 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.042 |
| v3 | 69.5 | C_to -0.79, C_Ks +0.43, C_NaK +0.28 | 0.542 |
| v4 | 51.1 | C_K1 +0.76, C_NaCa -0.46, C_to +0.26 | 0.162 |
| v5 | 37.2 | C_Ks +0.77, C_pK -0.53, C_to +0.23 | 0.606 |
| v6 | 21.4 | C_pK +0.67, C_CaL +0.39, C_to +0.38 | 0.064 |
| v7 | 16.6 | C_NaCa +0.63, C_K1 +0.46, C_Kr +0.34 | 0.132 |
| v8 | 4.82 | C_Kr -0.66, C_NaCa +0.51, C_NaK +0.38 | 0.059 |
| v9 | 4.16 | C_Kr -0.60, C_NaK -0.52, C_Ks +0.36 | 0.055 |
| v10 | 1.68 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.36 | 0.057 |
| v11 | 0.0786 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.041 |
| v12 | 0.00755 | C_bNa -0.94, C_bCa +0.34 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.18 | 0.18 |
| C_NaCa | 0.16 | 0.16 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 677 | C_Na +1.00 | 0.530 | 0.505 |
| v1 | 173 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.964 | 0.909 |
| v2 | 88.8 | C_to -0.77, C_Ks +0.38, C_CaL -0.34 | 0.667 | 0.635 |
| v3 | 51.4 | C_K1 +0.78, C_NaCa -0.46, C_NaK +0.24 | 0.209 | 0.204 |
| v4 | 38.4 | C_Ks -0.77, C_pK +0.57, C_K1 +0.17 | 0.607 | 0.608 |
| v5 | 16.6 | C_NaCa +0.64, C_K1 +0.48, C_NaK -0.36 | 0.127 | 0.142 |
| v6 | 14.4 | C_pK -0.69, C_CaL -0.45, C_Ks -0.35 | 0.024 | 0.026 |
| v7 | 4.95 | C_Kr -0.83, C_NaCa +0.33, C_K1 +0.29 | 0.053 | 0.043 |
| v8 | 4.46 | C_NaK -0.64, C_NaCa -0.50, C_bCa +0.31 | 0.079 | 0.081 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.32 | 0.050 | 0.052 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.038 | 0.044 |
| v11 | 0.00877 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.076 |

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
| C_Kr | 0.15 | 0.15 | 0.15 | 0.15 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

