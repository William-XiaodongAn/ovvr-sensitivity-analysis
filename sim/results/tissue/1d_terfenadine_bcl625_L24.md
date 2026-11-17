# 1D: Terfenadine I (BCL 625 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl625_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.7 ms after the stimulus, dV/dt_max 257 mV/ms, APD30/50/80/90 246.9, 274.8, 297.1, 304.5 ms. 0D cell: activation 0.9 ms, APD90 306.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 235.5, 67.84, 36.1, 27.89, 13.69 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 716 | C_Na +0.92, D -0.40 | 0.491 |
| v1 | 317 | D +0.92, C_Na +0.40 | 0.145 |
| v2 | 141 | C_CaL -0.90, C_to +0.27, C_NaK +0.24 | 1.277 |
| v3 | 68.9 | C_K1 +0.62, C_NaCa -0.58, C_NaK +0.35 | 0.374 |
| v4 | 52.9 | C_to +0.79, C_Ks -0.37, C_K1 +0.34 | 0.361 |
| v5 | 30.2 | C_Ks +0.77, C_pK -0.38, C_to +0.35 | 0.456 |
| v6 | 21.1 | C_pK +0.59, C_NaK +0.50, C_K1 -0.39 | 0.162 |
| v7 | 16.4 | C_NaCa +0.55, C_pK +0.52, C_K1 +0.47 | 0.093 |
| v8 | 6.21 | C_NaK -0.53, C_NaCa -0.51, C_Kr +0.43 | 0.089 |
| v9 | 4.05 | C_Kr +0.76, C_Ks -0.43, C_NaK +0.32 | 0.035 |
| v10 | 1.87 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.30 | 0.042 |
| v11 | 0.0804 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.051 |
| v12 | 0.00882 | C_bNa +0.94, C_bCa -0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.44 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.88 | 0.79 |
| C_pK | 0.45 | 0.41 |
| C_NaK | 0.47 | 0.28 |
| C_Kr | 0.29 | 0.22 |
| C_NaCa | 0.63 | 0.12 |
| C_K1 | 0.71 | 0.10 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 620 | C_Na +1.00 | 0.523 | 0.515 |
| v1 | 152 | C_CaL +0.79, C_to -0.54, C_NaK -0.19 | 1.123 | 1.083 |
| v2 | 80.7 | C_to -0.70, C_NaK +0.38, C_Ks +0.32 | 0.709 | 0.672 |
| v3 | 62.4 | C_K1 -0.67, C_NaCa +0.55, C_to -0.34 | 0.266 | 0.254 |
| v4 | 30.6 | C_Ks -0.78, C_pK +0.53, C_Kr -0.21 | 0.460 | 0.463 |
| v5 | 17.2 | C_K1 -0.61, C_NaCa -0.58, C_NaK +0.33 | 0.136 | 0.143 |
| v6 | 11.9 | C_pK -0.75, C_CaL -0.41, C_Ks -0.28 | 0.053 | 0.061 |
| v7 | 6.24 | C_NaK +0.63, C_NaCa +0.53, C_bCa -0.37 | 0.105 | 0.102 |
| v8 | 4.65 | C_Kr -0.79, C_Ks +0.40, C_NaK -0.30 | 0.025 | 0.024 |
| v9 | 1.08 | C_bCa -0.79, C_NaK -0.36, C_pCa -0.35 | 0.041 | 0.042 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.049 | 0.050 |
| v11 | 0.0097 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.090 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.90 | 0.96 | 0.90 |
| C_CaL | 0.89 | 0.86 | 0.89 | 0.86 |
| C_Ks | 0.86 | 0.85 | 0.86 | 0.85 |
| C_pK | 0.58 | 0.57 | 0.58 | 0.57 |
| C_NaK | 0.44 | 0.42 | 0.44 | 0.42 |
| C_Kr | 0.28 | 0.25 | 0.28 | 0.25 |
| C_NaCa | 0.62 | 0.29 | 0.62 | 0.29 |
| C_K1 | 0.72 | 0.24 | 0.72 | 0.24 |
| C_bCa | 0.12 | 0.08 | 0.12 | 0.08 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

