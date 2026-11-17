# 1D: test1(cisapride) (BCL 1150 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1150_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.7 ms after the stimulus, dV/dt_max 296 mV/ms, APD30/50/80/90 266.5, 295.1, 317.0, 323.6 ms. 0D cell: activation 0.9 ms, APD90 323.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 249.2, 77.46, 40.05, 22.85, 17.57 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 770 | C_Na +0.92, D -0.38 | 0.478 |
| v1 | 343 | D +0.92, C_Na +0.38 | 0.139 |
| v2 | 164 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.014 |
| v3 | 70.1 | C_to -0.79, C_Ks +0.44, C_NaK +0.28 | 0.544 |
| v4 | 50.8 | C_K1 +0.78, C_NaCa -0.45, C_to +0.25 | 0.171 |
| v5 | 38.1 | C_Ks +0.77, C_pK -0.54, C_to +0.24 | 0.622 |
| v6 | 21.6 | C_pK +0.67, C_CaL +0.39, C_to +0.39 | 0.047 |
| v7 | 16.2 | C_NaCa +0.64, C_K1 +0.47, C_NaK -0.32 | 0.140 |
| v8 | 4.49 | C_NaCa +0.58, C_NaK +0.53, C_Kr -0.45 | 0.066 |
| v9 | 3.85 | C_Kr +0.80, C_NaK +0.38, C_Ks -0.31 | 0.034 |
| v10 | 1.66 | C_bCa -0.78, C_NaK -0.37, C_pCa -0.36 | 0.055 |
| v11 | 0.0795 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.044 |
| v12 | 0.00723 | C_bNa -0.94, C_bCa +0.35 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.15 | 0.15 |
| C_NaCa | 0.15 | 0.15 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 679 | C_Na +1.00 | 0.531 | 0.503 |
| v1 | 173 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.940 | 0.876 |
| v2 | 89.6 | C_to -0.77, C_Ks +0.39, C_CaL -0.34 | 0.666 | 0.621 |
| v3 | 51.1 | C_K1 +0.79, C_NaCa -0.45, C_NaK +0.24 | 0.229 | 0.224 |
| v4 | 39.3 | C_Ks -0.77, C_pK +0.57, C_K1 +0.18 | 0.617 | 0.625 |
| v5 | 16.3 | C_NaCa +0.65, C_K1 +0.50, C_NaK -0.37 | 0.129 | 0.148 |
| v6 | 14.5 | C_pK -0.70, C_CaL -0.45, C_Ks -0.36 | 0.030 | 0.034 |
| v7 | 4.48 | C_Kr -0.56, C_NaCa +0.54, C_NaK +0.46 | 0.076 | 0.068 |
| v8 | 4.23 | C_Kr -0.72, C_NaK -0.48, C_Ks +0.30 | 0.041 | 0.050 |
| v9 | 1.05 | C_bCa -0.76, C_NaK -0.44, C_pCa -0.32 | 0.049 | 0.056 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.037 | 0.039 |
| v11 | 0.00855 | C_bNa -0.93, C_bCa +0.35 | 0.014 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.12 | 0.12 | 0.12 | 0.12 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

