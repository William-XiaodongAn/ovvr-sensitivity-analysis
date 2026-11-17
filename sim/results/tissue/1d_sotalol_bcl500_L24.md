# 1D: Sotalol I (BCL 500 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl500_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 189.1 ms after the stimulus, dV/dt_max 253 mV/ms, APD30/50/80/90 220.7, 246.1, 266.4, 272.9 ms. 0D cell: activation 0.9 ms, APD90 274.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 243.8, 56.55, 31.24, 24.67, 10.18 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 718 | C_Na +0.92, D -0.40 | 0.489 |
| v1 | 315 | D +0.91, C_Na +0.40 | 0.136 |
| v2 | 109 | C_CaL -0.88, C_to +0.32, C_NaK +0.27 | 1.211 |
| v3 | 63 | C_K1 +0.67, C_NaCa -0.55, C_NaK +0.34 | 0.345 |
| v4 | 42.5 | C_to +0.79, C_Ks -0.39, C_K1 +0.31 | 0.411 |
| v5 | 22.6 | C_Ks +0.72, C_to +0.39, C_Kr +0.36 | 0.344 |
| v6 | 19.1 | C_K1 +0.59, C_NaCa +0.49, C_NaK -0.44 | 0.132 |
| v7 | 12.2 | C_pK -0.79, C_NaCa -0.34, C_NaK -0.32 | 0.058 |
| v8 | 4.74 | C_Kr +0.68, C_NaCa -0.45, C_NaK -0.37 | 0.083 |
| v9 | 3.08 | C_Ks +0.52, C_Kr -0.47, C_pK +0.47 | 0.037 |
| v10 | 1.69 | C_bCa +0.82, C_pCa +0.35, C_bNa +0.29 | 0.052 |
| v11 | 0.0708 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.22 | 0.051 |
| v12 | 0.00734 | C_bNa +0.94, C_bCa -0.34 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.85 |
| C_CaL | 0.95 | 0.89 |
| C_Ks | 0.84 | 0.42 |
| C_pK | 0.30 | 0.18 |
| C_NaK | 0.51 | 0.36 |
| C_Kr | 0.42 | 0.11 |
| C_NaCa | 0.62 | 0.16 |
| C_K1 | 0.74 | 0.31 |
| C_bCa | 0.15 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.05 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 622 | C_Na +1.00 | 0.559 | 0.521 |
| v1 | 126 | C_CaL -0.70, C_to +0.68, C_NaK +0.16 | 0.946 | 0.896 |
| v2 | 69.9 | C_to -0.53, C_NaK +0.44, C_K1 +0.40 | 0.784 | 0.738 |
| v3 | 55.2 | C_K1 -0.63, C_to -0.43, C_NaCa +0.42 | 0.439 | 0.430 |
| v4 | 22.8 | C_Ks +0.76, C_Kr +0.39, C_pK -0.32 | 0.345 | 0.360 |
| v5 | 17.6 | C_K1 -0.58, C_NaCa -0.55, C_NaK +0.32 | 0.083 | 0.078 |
| v6 | 11 | C_pK -0.85, C_CaL -0.35, C_NaK -0.25 | 0.063 | 0.070 |
| v7 | 4.81 | C_Kr -0.74, C_NaCa +0.40, C_NaK +0.30 | 0.089 | 0.079 |
| v8 | 3.62 | C_NaK +0.61, C_Ks -0.44, C_Kr +0.37 | 0.046 | 0.063 |
| v9 | 1.18 | C_bCa -0.79, C_pCa -0.36, C_NaK -0.33 | 0.047 | 0.048 |
| v10 | 0.15 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.21 | 0.049 | 0.045 |
| v11 | 0.00802 | C_bNa +0.94, C_bCa -0.35 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.090 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.96 | 0.97 | 0.96 |
| C_CaL | 0.90 | 0.87 | 0.90 | 0.87 |
| C_Ks | 0.83 | 0.35 | 0.83 | 0.35 |
| C_pK | 0.37 | 0.19 | 0.37 | 0.19 |
| C_NaK | 0.47 | 0.47 | 0.47 | 0.47 |
| C_Kr | 0.44 | 0.19 | 0.44 | 0.19 |
| C_NaCa | 0.63 | 0.57 | 0.63 | 0.57 |
| C_K1 | 0.75 | 0.75 | 0.75 | 0.75 |
| C_bCa | 0.15 | 0.14 | 0.15 | 0.14 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.06 | 0.05 | 0.06 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

