# 1D: test1(cisapride) (BCL 500 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl500_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 195.7 ms after the stimulus, dV/dt_max 226 mV/ms, APD30/50/80/90 234.3, 262.6, 285.7, 293.4 ms. 0D cell: activation 0.9 ms, APD90 294.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.8, 61.17, 34.76, 27.98, 11.86 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 675 | C_Na +0.91, D -0.41 | 0.496 |
| v1 | 297 | D +0.91, C_Na +0.41 | 0.146 |
| v2 | 126 | C_CaL -0.90, C_NaK +0.27, C_to +0.23 | 1.309 |
| v3 | 72.5 | C_K1 +0.65, C_NaCa -0.62, C_NaK +0.31 | 0.370 |
| v4 | 45.7 | C_to +0.79, C_Ks -0.45, C_K1 +0.25 | 0.374 |
| v5 | 26.9 | C_Ks +0.72, C_to +0.48, C_CaL +0.29 | 0.324 |
| v6 | 19.8 | C_K1 -0.51, C_NaK +0.47, C_pK +0.46 | 0.181 |
| v7 | 15.1 | C_pK -0.68, C_NaCa -0.50, C_K1 -0.39 | 0.051 |
| v8 | 5.26 | C_Kr +0.57, C_NaK -0.48, C_NaCa -0.45 | 0.103 |
| v9 | 3.31 | C_Kr -0.68, C_Ks +0.45, C_NaK -0.41 | 0.047 |
| v10 | 1.71 | C_bCa +0.81, C_pCa +0.37, C_bNa +0.28 | 0.048 |
| v11 | 0.0832 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.058 |
| v12 | 0.0075 | C_bNa +0.94, C_bCa -0.33 | 0.019 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.23 |
| C_CaL | 0.96 | 0.90 |
| C_Ks | 0.87 | 0.17 |
| C_pK | 0.32 | 0.13 |
| C_NaK | 0.52 | 0.27 |
| C_Kr | 0.26 | 0.06 |
| C_NaCa | 0.64 | 0.05 |
| C_K1 | 0.71 | 0.05 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 577 | C_Na +1.00 | 0.528 | 0.531 |
| v1 | 137 | C_CaL -0.78, C_to +0.55, C_NaK +0.21 | 1.118 | 1.087 |
| v2 | 77.7 | C_to -0.53, C_NaCa -0.47, C_K1 +0.45 | 0.717 | 0.692 |
| v3 | 62.6 | C_K1 -0.56, C_to -0.54, C_NaCa +0.42 | 0.408 | 0.394 |
| v4 | 26.5 | C_Ks -0.79, C_pK +0.47, C_Kr -0.23 | 0.356 | 0.357 |
| v5 | 17.1 | C_K1 -0.64, C_NaCa -0.59, C_NaK +0.28 | 0.130 | 0.133 |
| v6 | 10.1 | C_pK -0.79, C_CaL -0.39, C_Kr -0.26 | 0.080 | 0.085 |
| v7 | 5.12 | C_NaK +0.62, C_NaCa +0.48, C_Kr -0.40 | 0.099 | 0.102 |
| v8 | 4 | C_Kr -0.75, C_Ks +0.41, C_NaK -0.39 | 0.031 | 0.038 |
| v9 | 1.03 | C_bCa -0.79, C_pCa -0.36, C_NaK -0.30 | 0.044 | 0.043 |
| v10 | 0.137 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.20 | 0.054 | 0.057 |
| v11 | 0.00843 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.090 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.94 | 0.96 | 0.94 |
| C_CaL | 0.89 | 0.87 | 0.89 | 0.87 |
| C_Ks | 0.88 | 0.39 | 0.88 | 0.39 |
| C_pK | 0.52 | 0.21 | 0.52 | 0.21 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.27 | 0.15 | 0.27 | 0.15 |
| C_NaCa | 0.64 | 0.63 | 0.64 | 0.63 |
| C_K1 | 0.71 | 0.71 | 0.71 | 0.71 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

