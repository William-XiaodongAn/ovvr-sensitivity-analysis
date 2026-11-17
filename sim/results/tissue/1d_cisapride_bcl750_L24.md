# 1D: test1(cisapride) (BCL 750 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl750_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.5 ms after the stimulus, dV/dt_max 272 mV/ms, APD30/50/80/90 257.5, 286.6, 309.6, 316.9 ms. 0D cell: activation 0.9 ms, APD90 317.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239.6, 71.64, 37.61, 26.65, 15.34 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 734 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 326 | D +0.92, C_Na +0.39 | 0.147 |
| v2 | 150 | C_CaL -0.90, C_to +0.28, C_NaK +0.21 | 1.187 |
| v3 | 66.4 | C_to -0.53, C_K1 +0.50, C_NaCa -0.44 | 0.467 |
| v4 | 56 | C_to +0.65, C_K1 +0.54, C_NaCa -0.38 | 0.282 |
| v5 | 33.7 | C_Ks +0.78, C_pK -0.47, C_to +0.30 | 0.536 |
| v6 | 22.1 | C_pK +0.65, C_NaK +0.46, C_CaL +0.35 | 0.134 |
| v7 | 16.3 | C_NaCa +0.59, C_K1 +0.52, C_pK +0.40 | 0.134 |
| v8 | 5.9 | C_NaK +0.58, C_NaCa +0.54, C_bCa -0.34 | 0.092 |
| v9 | 3.83 | C_Kr +0.86, C_Ks -0.33, C_NaK +0.25 | 0.029 |
| v10 | 1.87 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.33 | 0.043 |
| v11 | 0.0738 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.051 |
| v12 | 0.00811 | C_bNa -0.94, C_bCa +0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.93 | 0.67 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.90 | 0.85 |
| C_pK | 0.54 | 0.51 |
| C_NaK | 0.44 | 0.44 |
| C_Kr | 0.23 | 0.22 |
| C_NaCa | 0.59 | 0.45 |
| C_K1 | 0.74 | 0.51 |
| C_bCa | 0.12 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 642 | C_Na +1.00 | 0.523 | 0.512 |
| v1 | 160 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.076 | 1.016 |
| v2 | 84.1 | C_to -0.75, C_Ks +0.36, C_NaK +0.34 | 0.691 | 0.656 |
| v3 | 59.6 | C_K1 -0.73, C_NaCa +0.55, C_to -0.23 | 0.186 | 0.188 |
| v4 | 34.3 | C_Ks -0.78, C_pK +0.55, C_to -0.17 | 0.536 | 0.543 |
| v5 | 16.8 | C_K1 -0.60, C_NaCa -0.60, C_NaK +0.35 | 0.142 | 0.152 |
| v6 | 12.8 | C_pK -0.74, C_CaL -0.43, C_Ks -0.33 | 0.032 | 0.033 |
| v7 | 6.06 | C_NaK +0.66, C_NaCa +0.55, C_bCa -0.38 | 0.102 | 0.100 |
| v8 | 4.28 | C_Kr -0.87, C_Ks +0.31, C_K1 +0.23 | 0.020 | 0.018 |
| v9 | 1.09 | C_bCa -0.77, C_NaK -0.38, C_pCa -0.35 | 0.045 | 0.048 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.047 | 0.049 |
| v11 | 0.00949 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.073 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.38 | 0.38 | 0.38 | 0.38 |
| C_Kr | 0.18 | 0.18 | 0.18 | 0.18 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

