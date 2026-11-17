# 1D: Mexiletine I (BCL 625 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl625_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 198.6 ms after the stimulus, dV/dt_max 223 mV/ms, APD30/50/80/90 250.3, 276.2, 295.7, 302.0 ms. 0D cell: activation 1.0 ms, APD90 304.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 253.1, 63.24, 32.9, 25.35, 11.91 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 670 | C_Na +0.91, D -0.42 | 0.507 |
| v1 | 295 | D +0.91, C_Na +0.42 | 0.164 |
| v2 | 131 | C_CaL -0.91, C_NaK +0.24, C_to +0.24 | 1.389 |
| v3 | 63.8 | C_K1 +0.62, C_NaCa -0.56, C_NaK +0.35 | 0.342 |
| v4 | 45.8 | C_to +0.83, C_K1 +0.31, C_Ks -0.30 | 0.344 |
| v5 | 26.6 | C_Ks +0.69, C_Kr +0.43, C_to +0.33 | 0.466 |
| v6 | 21.3 | C_pK -0.53, C_NaK -0.50, C_K1 +0.43 | 0.196 |
| v7 | 17 | C_pK -0.65, C_NaCa -0.48, C_Kr -0.38 | 0.058 |
| v8 | 6.59 | C_Kr +0.61, C_NaCa -0.49, C_K1 -0.41 | 0.106 |
| v9 | 3.96 | C_Ks +0.59, C_NaK -0.44, C_Kr -0.41 | 0.048 |
| v10 | 1.82 | C_bCa +0.78, C_pCa +0.38, C_NaK +0.33 | 0.050 |
| v11 | 0.0758 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.059 |
| v12 | 0.00882 | C_bNa +0.94, C_bCa -0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.95 | 0.41 |
| C_CaL | 0.95 | 0.94 |
| C_Ks | 0.77 | 0.70 |
| C_pK | 0.37 | 0.31 |
| C_NaK | 0.50 | 0.31 |
| C_Kr | 0.52 | 0.44 |
| C_NaCa | 0.64 | 0.24 |
| C_K1 | 0.71 | 0.13 |
| C_bCa | 0.13 | 0.03 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.05 | 0.01 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 574 | C_Na +1.00 | 0.513 | 0.541 |
| v1 | 141 | C_CaL +0.80, C_to -0.53, C_NaK -0.19 | 1.233 | 1.180 |
| v2 | 73.6 | C_to -0.67, C_NaK +0.40, C_NaCa -0.31 | 0.702 | 0.687 |
| v3 | 56.7 | C_K1 -0.66, C_NaCa +0.49, C_to -0.41 | 0.309 | 0.313 |
| v4 | 26.6 | C_Ks -0.69, C_pK +0.50, C_Kr -0.43 | 0.466 | 0.472 |
| v5 | 17.9 | C_NaCa -0.55, C_K1 -0.53, C_Kr -0.37 | 0.096 | 0.109 |
| v6 | 10.5 | C_pK -0.68, C_Kr -0.41, C_CaL -0.39 | 0.092 | 0.091 |
| v7 | 6.32 | C_Kr -0.51, C_NaCa +0.47, C_NaK +0.46 | 0.090 | 0.093 |
| v8 | 4.67 | C_Ks +0.58, C_NaK -0.51, C_Kr -0.40 | 0.039 | 0.062 |
| v9 | 1.15 | C_bCa -0.79, C_NaK -0.37, C_pCa -0.36 | 0.051 | 0.049 |
| v10 | 0.141 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.21 | 0.053 | 0.056 |
| v11 | 0.00922 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.87 | 0.96 | 0.87 |
| C_CaL | 0.89 | 0.84 | 0.89 | 0.84 |
| C_Ks | 0.75 | 0.74 | 0.75 | 0.74 |
| C_pK | 0.57 | 0.54 | 0.57 | 0.54 |
| C_NaK | 0.45 | 0.44 | 0.45 | 0.44 |
| C_Kr | 0.51 | 0.49 | 0.51 | 0.49 |
| C_NaCa | 0.63 | 0.39 | 0.63 | 0.39 |
| C_K1 | 0.72 | 0.29 | 0.72 | 0.29 |
| C_bCa | 0.13 | 0.09 | 0.13 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.03 | 0.05 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

