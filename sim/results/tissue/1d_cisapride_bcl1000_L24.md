# 1D: test1(cisapride) (BCL 1000 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1000_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.2 ms after the stimulus, dV/dt_max 289 mV/ms, APD30/50/80/90 264.4, 293.0, 315.2, 322.0 ms. 0D cell: activation 0.9 ms, APD90 322.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.7, 75.86, 39.36, 23.99, 16.99 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 758 | C_Na +0.92, D -0.38 | 0.484 |
| v1 | 338 | D +0.92, C_Na +0.38 | 0.142 |
| v2 | 160 | C_CaL -0.90, C_to +0.31, C_NaK +0.18 | 1.070 |
| v3 | 68.3 | C_to -0.77, C_Ks +0.43, C_NaK +0.31 | 0.538 |
| v4 | 53.2 | C_K1 +0.75, C_NaCa -0.48, C_to +0.32 | 0.153 |
| v5 | 36.9 | C_Ks +0.77, C_pK -0.52, C_to +0.26 | 0.601 |
| v6 | 22.1 | C_pK +0.66, C_NaK +0.40, C_CaL +0.38 | 0.074 |
| v7 | 16.4 | C_NaCa +0.62, C_K1 +0.50, C_pK +0.31 | 0.141 |
| v8 | 5.01 | C_NaCa +0.58, C_NaK +0.57, C_bCa -0.33 | 0.086 |
| v9 | 3.88 | C_Kr +0.85, C_Ks -0.31, C_NaK +0.30 | 0.029 |
| v10 | 1.75 | C_bCa -0.78, C_pCa -0.37, C_NaK -0.35 | 0.054 |
| v11 | 0.0715 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.045 |
| v12 | 0.0075 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.17 | 0.17 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.23 | 0.23 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 667 | C_Na +1.00 | 0.528 | 0.509 |
| v1 | 170 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.989 | 0.934 |
| v2 | 88 | C_to -0.77, C_Ks +0.38, C_CaL -0.33 | 0.672 | 0.636 |
| v3 | 53.7 | C_K1 +0.78, C_NaCa -0.49, C_NaK +0.23 | 0.176 | 0.180 |
| v4 | 38 | C_Ks -0.77, C_pK +0.57, C_to -0.16 | 0.604 | 0.605 |
| v5 | 16.5 | C_NaCa +0.63, C_K1 +0.54, C_NaK -0.37 | 0.134 | 0.149 |
| v6 | 13.9 | C_pK -0.71, C_CaL -0.45, C_Ks -0.36 | 0.026 | 0.023 |
| v7 | 5.03 | C_NaK +0.62, C_NaCa +0.58, C_bCa -0.39 | 0.094 | 0.092 |
| v8 | 4.29 | C_Kr -0.87, C_Ks +0.29, C_NaK -0.26 | 0.020 | 0.023 |
| v9 | 1.06 | C_bCa -0.76, C_NaK -0.42, C_pCa -0.33 | 0.048 | 0.051 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.041 | 0.045 |
| v11 | 0.00888 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.016 |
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
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.14 | 0.14 | 0.14 | 0.14 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

