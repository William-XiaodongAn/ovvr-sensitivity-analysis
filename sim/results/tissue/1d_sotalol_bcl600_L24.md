# 1D: Sotalol I (BCL 600 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl600_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.6 ms after the stimulus, dV/dt_max 273 mV/ms, APD30/50/80/90 232.3, 258.1, 278.5, 285.0 ms. 0D cell: activation 0.9 ms, APD90 286.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.1, 60.91, 32.32, 24.56, 11.25 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 743 | C_Na +0.92, D -0.39 | 0.487 |
| v1 | 327 | D +0.92, C_Na +0.39 | 0.138 |
| v2 | 119 | C_CaL -0.88, C_to +0.34, C_NaK +0.23 | 1.196 |
| v3 | 61 | C_K1 +0.63, C_NaCa -0.50, C_NaK +0.38 | 0.402 |
| v4 | 46.9 | C_to +0.75, C_K1 +0.40, C_Ks -0.35 | 0.396 |
| v5 | 24.7 | C_Ks +0.76, C_to +0.34, C_pK -0.33 | 0.421 |
| v6 | 19 | C_K1 -0.56, C_NaCa -0.49, C_NaK +0.46 | 0.159 |
| v7 | 13.8 | C_pK +0.78, C_NaCa +0.36, C_CaL +0.26 | 0.046 |
| v8 | 4.95 | C_Kr +0.60, C_NaCa -0.50, C_NaK -0.43 | 0.081 |
| v9 | 3.48 | C_Kr -0.59, C_Ks +0.50, C_NaK -0.42 | 0.037 |
| v10 | 1.82 | C_bCa +0.80, C_pCa +0.36, C_bNa +0.28 | 0.045 |
| v11 | 0.0741 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.22 | 0.047 |
| v12 | 0.00812 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.95 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.40 | 0.40 |
| C_NaK | 0.49 | 0.49 |
| C_Kr | 0.37 | 0.37 |
| C_NaCa | 0.58 | 0.58 |
| C_K1 | 0.75 | 0.75 |
| C_bCa | 0.15 | 0.15 |
| C_pCa | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 648 | C_Na +1.00 | 0.552 | 0.514 |
| v1 | 136 | C_CaL +0.72, C_to -0.66, C_NaK -0.15 | 0.970 | 0.918 |
| v2 | 72.3 | C_to -0.63, C_NaK +0.41, C_CaL -0.40 | 0.789 | 0.749 |
| v3 | 54.9 | C_K1 -0.71, C_NaCa +0.48, C_CaL -0.31 | 0.294 | 0.282 |
| v4 | 25.2 | C_Ks -0.79, C_pK +0.41, C_Kr -0.31 | 0.426 | 0.440 |
| v5 | 17.6 | C_NaCa -0.59, C_K1 -0.57, C_NaK +0.34 | 0.109 | 0.117 |
| v6 | 12.5 | C_pK -0.82, C_CaL -0.38, C_NaK -0.24 | 0.053 | 0.053 |
| v7 | 5.04 | C_Kr -0.69, C_NaCa +0.45, C_NaK +0.35 | 0.093 | 0.083 |
| v8 | 4.04 | C_NaK -0.56, C_Kr -0.48, C_Ks +0.44 | 0.044 | 0.052 |
| v9 | 1.24 | C_bCa -0.78, C_NaK -0.38, C_pCa -0.35 | 0.047 | 0.044 |
| v10 | 0.154 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.047 | 0.045 |
| v11 | 0.00879 | C_bNa +0.94, C_bCa -0.35 | 0.014 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.98 | 0.93 | 0.98 | 0.93 |
| C_CaL | 0.90 | 0.85 | 0.90 | 0.85 |
| C_Ks | 0.86 | 0.85 | 0.86 | 0.85 |
| C_pK | 0.47 | 0.45 | 0.47 | 0.45 |
| C_NaK | 0.45 | 0.44 | 0.45 | 0.44 |
| C_Kr | 0.37 | 0.35 | 0.37 | 0.35 |
| C_NaCa | 0.58 | 0.31 | 0.58 | 0.31 |
| C_K1 | 0.76 | 0.25 | 0.76 | 0.25 |
| C_bCa | 0.15 | 0.10 | 0.15 | 0.10 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.03 | 0.05 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

