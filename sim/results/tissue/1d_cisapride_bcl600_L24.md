# 1D: test1(cisapride) (BCL 600 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl600_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 188.7 ms after the stimulus, dV/dt_max 254 mV/ms, APD30/50/80/90 247.3, 276.2, 299.5, 307.2 ms. 0D cell: activation 0.9 ms, APD90 308.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.6, 66.67, 35.86, 27.96, 13.63 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 710 | C_Na +0.92, D -0.40 | 0.494 |
| v1 | 314 | D +0.92, C_Na +0.40 | 0.148 |
| v2 | 138 | C_CaL -0.90, C_to +0.26, C_NaK +0.24 | 1.262 |
| v3 | 69.3 | C_K1 +0.63, C_NaCa -0.58, C_NaK +0.34 | 0.382 |
| v4 | 52.1 | C_to +0.79, C_Ks -0.39, C_K1 +0.32 | 0.376 |
| v5 | 30.1 | C_Ks +0.77, C_pK -0.38, C_to +0.37 | 0.445 |
| v6 | 21.1 | C_pK +0.59, C_NaK +0.50, C_K1 -0.40 | 0.167 |
| v7 | 16 | C_NaCa +0.56, C_pK +0.53, C_K1 +0.49 | 0.093 |
| v8 | 5.9 | C_NaK -0.55, C_NaCa -0.50, C_Kr +0.38 | 0.101 |
| v9 | 3.65 | C_Kr +0.81, C_Ks -0.38, C_NaK +0.30 | 0.031 |
| v10 | 1.86 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.28 | 0.043 |
| v11 | 0.0829 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.058 |
| v12 | 0.00827 | C_bNa +0.94, C_bCa -0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.95 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.44 | 0.44 |
| C_NaK | 0.48 | 0.48 |
| C_Kr | 0.24 | 0.24 |
| C_NaCa | 0.63 | 0.63 |
| C_K1 | 0.72 | 0.72 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 612 | C_Na +1.00 | 0.525 | 0.523 |
| v1 | 149 | C_CaL +0.79, C_to -0.55, C_NaK -0.19 | 1.106 | 1.056 |
| v2 | 80.2 | C_to -0.68, C_NaK +0.39, C_Ks +0.33 | 0.718 | 0.690 |
| v3 | 62.6 | C_K1 -0.67, C_NaCa +0.53, C_to -0.36 | 0.283 | 0.278 |
| v4 | 30.5 | C_Ks -0.79, C_pK +0.53, C_to -0.18 | 0.448 | 0.461 |
| v5 | 17 | C_K1 -0.63, C_NaCa -0.59, C_NaK +0.32 | 0.138 | 0.145 |
| v6 | 11.7 | C_pK -0.76, C_CaL -0.41, C_Ks -0.30 | 0.054 | 0.057 |
| v7 | 5.93 | C_NaK +0.66, C_NaCa +0.52, C_bCa -0.37 | 0.107 | 0.107 |
| v8 | 4.17 | C_Kr -0.84, C_Ks +0.35, C_NaK -0.27 | 0.021 | 0.027 |
| v9 | 1.07 | C_bCa +0.78, C_pCa +0.35, C_NaK +0.35 | 0.040 | 0.039 |
| v10 | 0.146 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.20 | 0.050 | 0.048 |
| v11 | 0.00927 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.89 | 0.96 | 0.89 |
| C_CaL | 0.89 | 0.85 | 0.89 | 0.85 |
| C_Ks | 0.87 | 0.86 | 0.87 | 0.86 |
| C_pK | 0.58 | 0.57 | 0.58 | 0.57 |
| C_NaK | 0.44 | 0.43 | 0.44 | 0.43 |
| C_Kr | 0.24 | 0.22 | 0.24 | 0.22 |
| C_NaCa | 0.62 | 0.31 | 0.62 | 0.31 |
| C_K1 | 0.72 | 0.26 | 0.72 | 0.26 |
| C_bCa | 0.12 | 0.08 | 0.12 | 0.08 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

