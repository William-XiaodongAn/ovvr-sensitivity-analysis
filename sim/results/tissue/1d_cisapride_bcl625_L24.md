# 1D: test1(cisapride) (BCL 625 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl625_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.7 ms after the stimulus, dV/dt_max 259 mV/ms, APD30/50/80/90 249.5, 278.5, 301.8, 309.4 ms. 0D cell: activation 0.9 ms, APD90 310.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 235.5, 67.75, 36.23, 27.83, 13.99 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 716 | C_Na +0.92, D -0.40 | 0.490 |
| v1 | 317 | D +0.92, C_Na +0.40 | 0.144 |
| v2 | 141 | C_CaL -0.90, C_to +0.27, C_NaK +0.24 | 1.254 |
| v3 | 68.7 | C_K1 +0.62, C_NaCa -0.57, C_NaK +0.35 | 0.386 |
| v4 | 53.2 | C_to +0.78, C_Ks -0.38, C_K1 +0.35 | 0.359 |
| v5 | 30.7 | C_Ks +0.77, C_pK -0.39, C_to +0.36 | 0.463 |
| v6 | 21.3 | C_pK +0.61, C_NaK +0.49, C_K1 -0.38 | 0.159 |
| v7 | 16.1 | C_NaCa +0.57, C_pK +0.50, C_K1 +0.50 | 0.102 |
| v8 | 5.98 | C_NaK -0.56, C_NaCa -0.51, C_Kr +0.36 | 0.094 |
| v9 | 3.71 | C_Kr +0.82, C_Ks -0.37, C_NaK +0.28 | 0.030 |
| v10 | 1.87 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.29 | 0.048 |
| v11 | 0.0819 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.049 |
| v12 | 0.00833 | C_bNa +0.94, C_bCa -0.33 | 0.012 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.53 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.89 | 0.81 |
| C_pK | 0.46 | 0.43 |
| C_NaK | 0.47 | 0.45 |
| C_Kr | 0.24 | 0.24 |
| C_NaCa | 0.62 | 0.58 |
| C_K1 | 0.72 | 0.63 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 620 | C_Na +1.00 | 0.524 | 0.518 |
| v1 | 152 | C_CaL +0.79, C_to -0.54, C_NaK -0.19 | 1.102 | 1.046 |
| v2 | 81 | C_to -0.70, C_NaK +0.38, C_Ks +0.33 | 0.711 | 0.682 |
| v3 | 62.3 | C_K1 -0.69, C_NaCa +0.54, C_to -0.33 | 0.256 | 0.248 |
| v4 | 31.3 | C_Ks -0.78, C_pK +0.53, C_to -0.18 | 0.466 | 0.469 |
| v5 | 17 | C_K1 -0.62, C_NaCa -0.59, C_NaK +0.33 | 0.141 | 0.145 |
| v6 | 12 | C_pK -0.76, C_CaL -0.42, C_Ks -0.31 | 0.049 | 0.053 |
| v7 | 6.03 | C_NaK +0.66, C_NaCa +0.52, C_bCa -0.37 | 0.105 | 0.108 |
| v8 | 4.22 | C_Kr -0.85, C_Ks +0.34, C_NaK -0.25 | 0.021 | 0.026 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.36, C_pCa -0.35 | 0.040 | 0.043 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.049 | 0.050 |
| v11 | 0.00938 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.90 | 0.90 | 0.90 |
| C_CaL | 0.89 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.87 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.59 | 0.58 | 0.58 | 0.58 |
| C_NaK | 0.44 | 0.42 | 0.42 | 0.42 |
| C_Kr | 0.23 | 0.21 | 0.21 | 0.21 |
| C_NaCa | 0.61 | 0.29 | 0.29 | 0.29 |
| C_K1 | 0.73 | 0.23 | 0.23 | 0.23 |
| C_bCa | 0.12 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

