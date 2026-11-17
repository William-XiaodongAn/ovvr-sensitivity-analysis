# 1D: Terfenadine I (BCL 525 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl525_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 193.2 ms after the stimulus, dV/dt_max 235 mV/ms, APD30/50/80/90 235.8, 263.2, 285.4, 292.8 ms. 0D cell: activation 0.9 ms, APD90 294.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 234.5, 63.02, 34.94, 28.17, 12.14 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 687 | C_Na +0.91, D -0.41 | 0.494 |
| v1 | 303 | D +0.91, C_Na +0.41 | 0.147 |
| v2 | 130 | C_CaL -0.90, C_NaK +0.26, C_to +0.24 | 1.322 |
| v3 | 71.8 | C_K1 +0.64, C_NaCa -0.62, C_NaK +0.32 | 0.348 |
| v4 | 47.4 | C_to +0.81, C_Ks -0.42, C_K1 +0.26 | 0.376 |
| v5 | 27.3 | C_Ks +0.73, C_to +0.43, C_pK -0.28 | 0.362 |
| v6 | 20.1 | C_NaK +0.50, C_K1 -0.49, C_pK +0.47 | 0.174 |
| v7 | 15.6 | C_pK +0.66, C_NaCa +0.50, C_K1 +0.39 | 0.048 |
| v8 | 5.83 | C_Kr +0.57, C_NaCa -0.46, C_NaK -0.46 | 0.100 |
| v9 | 3.65 | C_Kr -0.65, C_Ks +0.48, C_NaK -0.41 | 0.039 |
| v10 | 1.77 | C_bCa +0.81, C_pCa +0.37, C_bNa +0.28 | 0.047 |
| v11 | 0.0827 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.058 |
| v12 | 0.00817 | C_bNa +0.94, C_bCa -0.33 | 0.020 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.84 |
| C_CaL | 0.96 | 0.91 |
| C_Ks | 0.86 | 0.45 |
| C_pK | 0.35 | 0.20 |
| C_NaK | 0.51 | 0.35 |
| C_Kr | 0.31 | 0.10 |
| C_NaCa | 0.65 | 0.15 |
| C_K1 | 0.70 | 0.26 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 591 | C_Na +1.00 | 0.529 | 0.525 |
| v1 | 141 | C_CaL -0.78, C_to +0.55, C_NaK +0.20 | 1.131 | 1.102 |
| v2 | 78.1 | C_to -0.58, C_NaCa -0.42, C_NaK +0.41 | 0.718 | 0.690 |
| v3 | 63 | C_K1 -0.58, C_to -0.50, C_NaCa +0.47 | 0.397 | 0.377 |
| v4 | 27.2 | C_Ks -0.78, C_pK +0.48, C_Kr -0.26 | 0.382 | 0.379 |
| v5 | 17.3 | C_K1 -0.63, C_NaCa -0.57, C_Kr -0.31 | 0.120 | 0.118 |
| v6 | 10.6 | C_pK -0.78, C_CaL -0.39, C_Kr -0.29 | 0.076 | 0.087 |
| v7 | 5.69 | C_NaK +0.58, C_NaCa +0.49, C_Kr -0.45 | 0.104 | 0.106 |
| v8 | 4.4 | C_Kr -0.69, C_Ks +0.45, C_NaK -0.43 | 0.033 | 0.039 |
| v9 | 1.05 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.32 | 0.043 | 0.048 |
| v10 | 0.142 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.052 | 0.056 |
| v11 | 0.00896 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.096 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.90 | 0.90 | 0.90 | 0.90 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.53 | 0.53 | 0.53 | 0.53 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.31 | 0.31 | 0.31 | 0.31 |
| C_NaCa | 0.64 | 0.64 | 0.64 | 0.64 |
| C_K1 | 0.70 | 0.70 | 0.70 | 0.70 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

