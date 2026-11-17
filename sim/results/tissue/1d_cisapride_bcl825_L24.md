# 1D: test1(cisapride) (BCL 825 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl825_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.3 ms after the stimulus, dV/dt_max 279 mV/ms, APD30/50/80/90 260.1, 289.0, 311.8, 319.0 ms. 0D cell: activation 0.9 ms, APD90 319.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 241.3, 73.24, 38.27, 25.77, 15.99 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 743 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 331 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 154 | C_CaL -0.90, C_to +0.29, C_NaK +0.20 | 1.159 |
| v3 | 66.5 | C_to -0.65, C_K1 +0.38, C_Ks +0.37 | 0.503 |
| v4 | 56 | C_K1 +0.64, C_to +0.53, C_NaCa -0.45 | 0.207 |
| v5 | 34.8 | C_Ks +0.78, C_pK -0.49, C_to +0.29 | 0.564 |
| v6 | 22.2 | C_pK +0.65, C_NaK +0.44, C_CaL +0.36 | 0.116 |
| v7 | 16.4 | C_NaCa +0.60, C_K1 +0.52, C_pK +0.37 | 0.134 |
| v8 | 5.72 | C_NaK +0.58, C_NaCa +0.55, C_bCa -0.34 | 0.087 |
| v9 | 3.88 | C_Kr +0.86, C_Ks -0.32, C_NaK +0.25 | 0.027 |
| v10 | 1.85 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.34 | 0.052 |
| v11 | 0.0711 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.055 |
| v12 | 0.00793 | C_bNa -0.94, C_bCa +0.33 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.77 | 0.77 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.54 | 0.54 |
| C_NaK | 0.42 | 0.42 |
| C_Kr | 0.21 | 0.21 |
| C_NaCa | 0.35 | 0.35 |
| C_K1 | 0.40 | 0.40 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 651 | C_Na +1.00 | 0.524 | 0.510 |
| v1 | 164 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.051 | 0.993 |
| v2 | 85.6 | C_to -0.76, C_Ks +0.37, C_CaL -0.32 | 0.683 | 0.656 |
| v3 | 57.7 | C_K1 -0.75, C_NaCa +0.53, C_NaK -0.20 | 0.173 | 0.173 |
| v4 | 35.8 | C_Ks -0.78, C_pK +0.56, C_to -0.16 | 0.566 | 0.564 |
| v5 | 16.7 | C_NaCa -0.61, C_K1 -0.58, C_NaK +0.36 | 0.139 | 0.149 |
| v6 | 13.2 | C_pK -0.73, C_CaL -0.44, C_Ks -0.34 | 0.027 | 0.027 |
| v7 | 5.79 | C_NaK +0.65, C_NaCa +0.56, C_bCa -0.38 | 0.100 | 0.103 |
| v8 | 4.3 | C_Kr -0.88, C_Ks +0.30, C_K1 +0.23 | 0.020 | 0.021 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.40, C_pCa -0.34 | 0.047 | 0.047 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.046 | 0.048 |
| v11 | 0.00934 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.084 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.16 | 0.16 | 0.16 | 0.16 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

