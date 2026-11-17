# 1D: Terfenadine I (BCL 550 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl550_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.6 ms after the stimulus, dV/dt_max 242 mV/ms, APD30/50/80/90 239.3, 267.0, 289.2, 296.6 ms. 0D cell: activation 0.9 ms, APD90 298.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.3, 64.49, 35.24, 28.28, 12.55 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 693 | C_Na +0.91, D -0.40 | 0.499 |
| v1 | 306 | D +0.91, C_Na +0.40 | 0.154 |
| v2 | 133 | C_CaL -0.90, C_NaK +0.26, C_to +0.25 | 1.294 |
| v3 | 70.9 | C_K1 +0.64, C_NaCa -0.61, C_NaK +0.33 | 0.358 |
| v4 | 49 | C_to +0.81, C_Ks -0.41, C_K1 +0.27 | 0.385 |
| v5 | 28.1 | C_Ks +0.75, C_to +0.41, C_pK -0.31 | 0.399 |
| v6 | 20.4 | C_pK +0.52, C_NaK +0.50, C_K1 -0.46 | 0.183 |
| v7 | 15.9 | C_pK +0.62, C_NaCa +0.52, C_K1 +0.42 | 0.052 |
| v8 | 5.95 | C_Kr +0.52, C_NaK -0.49, C_NaCa -0.48 | 0.103 |
| v9 | 3.76 | C_Kr -0.69, C_Ks +0.46, C_NaK -0.38 | 0.037 |
| v10 | 1.81 | C_bCa +0.80, C_pCa +0.38, C_bNa +0.28 | 0.039 |
| v11 | 0.0826 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.052 |
| v12 | 0.00842 | C_bNa +0.94, C_bCa -0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.94 |
| C_CaL | 0.95 | 0.94 |
| C_Ks | 0.87 | 0.86 |
| C_pK | 0.38 | 0.38 |
| C_NaK | 0.50 | 0.38 |
| C_Kr | 0.30 | 0.25 |
| C_NaCa | 0.64 | 0.20 |
| C_K1 | 0.70 | 0.29 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 602 | C_Na +1.00 | 0.527 | 0.527 |
| v1 | 144 | C_CaL +0.79, C_to -0.55, C_NaK -0.19 | 1.128 | 1.083 |
| v2 | 78.8 | C_to -0.62, C_NaK +0.41, C_NaCa -0.38 | 0.721 | 0.696 |
| v3 | 63.3 | C_K1 -0.62, C_NaCa +0.50, C_to -0.45 | 0.363 | 0.353 |
| v4 | 28.1 | C_Ks -0.78, C_pK +0.50, C_Kr -0.25 | 0.404 | 0.411 |
| v5 | 17.3 | C_K1 -0.62, C_NaCa -0.57, C_Kr -0.31 | 0.128 | 0.127 |
| v6 | 11.1 | C_pK -0.77, C_CaL -0.40, C_Kr -0.28 | 0.068 | 0.071 |
| v7 | 5.9 | C_NaK +0.60, C_NaCa +0.50, C_Kr -0.40 | 0.107 | 0.106 |
| v8 | 4.5 | C_Kr -0.73, C_Ks +0.44, C_NaK -0.38 | 0.031 | 0.039 |
| v9 | 1.06 | C_bCa -0.79, C_pCa -0.36, C_NaK -0.33 | 0.041 | 0.044 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.051 | 0.054 |
| v11 | 0.00926 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.85 | 0.96 | 0.85 |
| C_CaL | 0.90 | 0.84 | 0.90 | 0.84 |
| C_Ks | 0.86 | 0.84 | 0.86 | 0.84 |
| C_pK | 0.55 | 0.53 | 0.55 | 0.53 |
| C_NaK | 0.45 | 0.45 | 0.45 | 0.45 |
| C_Kr | 0.30 | 0.29 | 0.30 | 0.29 |
| C_NaCa | 0.64 | 0.40 | 0.64 | 0.40 |
| C_K1 | 0.71 | 0.35 | 0.71 | 0.35 |
| C_bCa | 0.12 | 0.09 | 0.12 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

