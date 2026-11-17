# 1D: Terfenadine I (BCL 1025 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1025_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.0 ms after the stimulus, dV/dt_max 288 mV/ms, APD30/50/80/90 262.3, 290.0, 311.2, 317.7 ms. 0D cell: activation 0.9 ms, APD90 318.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.5, 76.1, 39.26, 23.78, 16.77 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 760 | C_Na +0.92, D -0.38 | 0.479 |
| v1 | 338 | D +0.92, C_Na +0.38 | 0.147 |
| v2 | 161 | C_CaL -0.90, C_to +0.31, C_pK +0.18 | 1.095 |
| v3 | 68.2 | C_to -0.78, C_Ks +0.42, C_NaK +0.31 | 0.524 |
| v4 | 52.8 | C_K1 +0.74, C_NaCa -0.48, C_to +0.31 | 0.144 |
| v5 | 36.4 | C_Ks +0.77, C_pK -0.52, C_to +0.25 | 0.599 |
| v6 | 21.8 | C_pK +0.66, C_NaK +0.40, C_CaL +0.38 | 0.063 |
| v7 | 16.7 | C_NaCa +0.62, C_K1 +0.48, C_Kr +0.35 | 0.139 |
| v8 | 5.12 | C_NaCa +0.55, C_Kr -0.52, C_NaK +0.49 | 0.068 |
| v9 | 4.25 | C_Kr -0.72, C_NaK -0.42, C_Ks +0.36 | 0.047 |
| v10 | 1.74 | C_bCa +0.78, C_pCa +0.37, C_NaK +0.36 | 0.061 |
| v11 | 0.0729 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.051 |
| v12 | 0.0078 | C_bNa -0.94, C_bCa +0.34 | 0.022 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.20 | 0.20 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.23 | 0.23 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 669 | C_Na +1.00 | 0.527 | 0.503 |
| v1 | 170 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.999 | 0.953 |
| v2 | 87.8 | C_to -0.77, C_Ks +0.37, C_CaL -0.34 | 0.670 | 0.623 |
| v3 | 53.2 | C_K1 +0.77, C_NaCa -0.49, C_NaK +0.23 | 0.174 | 0.169 |
| v4 | 37.5 | C_Ks -0.77, C_pK +0.57, C_to -0.15 | 0.598 | 0.607 |
| v5 | 16.8 | C_NaCa +0.63, C_K1 +0.51, C_NaK -0.35 | 0.131 | 0.154 |
| v6 | 13.9 | C_pK -0.70, C_CaL -0.44, C_Ks -0.35 | 0.023 | 0.033 |
| v7 | 5.13 | C_Kr -0.60, C_NaCa +0.51, C_NaK +0.43 | 0.080 | 0.073 |
| v8 | 4.7 | C_Kr -0.65, C_NaK -0.51, C_Ks +0.34 | 0.048 | 0.047 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.43, C_pCa -0.33 | 0.049 | 0.058 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.040 | 0.046 |
| v11 | 0.00904 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.090 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.17 | 0.17 | 0.17 | 0.17 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

