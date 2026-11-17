# 1D: Chloropromazine I (BCL 625 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl625_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.8 ms after the stimulus, dV/dt_max 257 mV/ms, APD30/50/80/90 236.9, 261.2, 280.3, 286.8 ms. 0D cell: activation 0.9 ms, APD90 288.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 235.5, 68.44, 35.89, 28.25, 12.91 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 714 | C_Na +0.92, D -0.40 | 0.492 |
| v1 | 317 | D +0.92, C_Na +0.40 | 0.148 |
| v2 | 142 | C_CaL -0.91, C_to +0.27, C_NaK +0.23 | 1.373 |
| v3 | 70.2 | C_NaCa -0.60, C_K1 +0.59, C_NaK +0.35 | 0.335 |
| v4 | 52.2 | C_to +0.82, C_Ks -0.33, C_K1 +0.30 | 0.371 |
| v5 | 28.8 | C_Ks +0.72, C_Kr +0.40, C_to +0.33 | 0.452 |
| v6 | 20.7 | C_NaK +0.56, C_pK +0.46, C_K1 -0.45 | 0.160 |
| v7 | 17.4 | C_pK +0.65, C_NaCa +0.46, C_Kr +0.41 | 0.058 |
| v8 | 7.21 | C_NaCa +0.51, C_Kr -0.51, C_K1 +0.43 | 0.101 |
| v9 | 4.68 | C_Ks +0.55, C_Kr -0.52, C_NaK -0.39 | 0.039 |
| v10 | 1.86 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.31 | 0.044 |
| v11 | 0.0767 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.052 |
| v12 | 0.0108 | C_bNa -0.94, C_bCa +0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.42 |
| C_CaL | 0.95 | 0.93 |
| C_Ks | 0.82 | 0.73 |
| C_pK | 0.39 | 0.35 |
| C_NaK | 0.46 | 0.27 |
| C_Kr | 0.49 | 0.41 |
| C_NaCa | 0.67 | 0.20 |
| C_K1 | 0.67 | 0.09 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 621 | C_Na +1.00 | 0.517 | 0.517 |
| v1 | 153 | C_CaL +0.80, C_to -0.54, C_NaK -0.18 | 1.216 | 1.171 |
| v2 | 80.3 | C_to -0.68, C_NaK +0.38, C_NaCa -0.30 | 0.707 | 0.682 |
| v3 | 63.2 | C_K1 -0.62, C_NaCa +0.56, C_to -0.39 | 0.311 | 0.297 |
| v4 | 28.9 | C_Ks -0.73, C_pK +0.49, C_Kr -0.39 | 0.450 | 0.453 |
| v5 | 18.4 | C_K1 -0.54, C_NaCa -0.52, C_Kr -0.43 | 0.095 | 0.105 |
| v6 | 11.7 | C_pK -0.71, C_CaL -0.39, C_Kr -0.32 | 0.072 | 0.077 |
| v7 | 7.23 | C_NaK +0.52, C_NaCa +0.52, C_Kr -0.44 | 0.108 | 0.102 |
| v8 | 5.5 | C_Ks +0.54, C_Kr -0.53, C_NaK -0.44 | 0.037 | 0.048 |
| v9 | 1.09 | C_bCa -0.80, C_NaK -0.36, C_pCa -0.36 | 0.042 | 0.045 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.049 | 0.048 |
| v11 | 0.0109 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.089 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.88 | 0.97 | 0.88 |
| C_CaL | 0.90 | 0.86 | 0.90 | 0.86 |
| C_Ks | 0.80 | 0.79 | 0.80 | 0.79 |
| C_pK | 0.54 | 0.52 | 0.54 | 0.52 |
| C_NaK | 0.44 | 0.43 | 0.44 | 0.43 |
| C_Kr | 0.47 | 0.45 | 0.47 | 0.45 |
| C_NaCa | 0.66 | 0.35 | 0.66 | 0.35 |
| C_K1 | 0.67 | 0.26 | 0.67 | 0.26 |
| C_bCa | 0.12 | 0.08 | 0.12 | 0.08 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

