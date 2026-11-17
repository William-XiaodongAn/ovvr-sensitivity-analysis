# 1D: Sotalol I (BCL 725 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl725_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.0 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 240.6, 266.5, 286.9, 293.3 ms. 0D cell: activation 0.9 ms, APD90 294.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 247.5, 64.34, 33.52, 23.76, 12.29 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 760 | C_Na +0.92, D -0.39 | 0.483 |
| v1 | 336 | D +0.92, C_Na +0.39 | 0.137 |
| v2 | 128 | C_CaL -0.88, C_to +0.36, C_NaK +0.21 | 1.156 |
| v3 | 59.7 | C_K1 +0.52, C_to -0.52, C_NaK +0.40 | 0.487 |
| v4 | 49.3 | C_to +0.64, C_K1 +0.56, C_NaCa -0.34 | 0.331 |
| v5 | 26.8 | C_Ks +0.78, C_pK -0.40, C_to +0.30 | 0.493 |
| v6 | 18.6 | C_K1 -0.53, C_NaK +0.48, C_NaCa -0.48 | 0.143 |
| v7 | 14.8 | C_pK -0.75, C_NaCa -0.39, C_Kr -0.28 | 0.044 |
| v8 | 4.85 | C_Kr +0.60, C_NaCa -0.52, C_NaK -0.43 | 0.071 |
| v9 | 3.7 | C_Kr +0.61, C_Ks -0.47, C_NaK +0.43 | 0.036 |
| v10 | 1.82 | C_bCa +0.80, C_pCa +0.35, C_NaK +0.31 | 0.054 |
| v11 | 0.0785 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.22 | 0.050 |
| v12 | 0.00817 | C_bNa -0.94, C_bCa +0.34 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.70 |
| C_CaL | 0.93 | 0.91 |
| C_Ks | 0.88 | 0.84 |
| C_pK | 0.47 | 0.44 |
| C_NaK | 0.46 | 0.46 |
| C_Kr | 0.34 | 0.34 |
| C_NaCa | 0.54 | 0.42 |
| C_K1 | 0.77 | 0.53 |
| C_bCa | 0.15 | 0.13 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.05 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 666 | C_Na +1.00 | 0.549 | 0.507 |
| v1 | 144 | C_CaL +0.73, C_to -0.65 | 0.967 | 0.914 |
| v2 | 75 | C_to -0.68, C_CaL -0.43, C_NaK +0.37 | 0.772 | 0.753 |
| v3 | 53.2 | C_K1 +0.76, C_NaCa -0.48, C_CaL +0.24 | 0.186 | 0.177 |
| v4 | 27.5 | C_Ks -0.80, C_pK +0.46, C_Kr -0.26 | 0.491 | 0.505 |
| v5 | 17.5 | C_NaCa +0.61, C_K1 +0.54, C_NaK -0.36 | 0.116 | 0.119 |
| v6 | 13.6 | C_pK -0.80, C_CaL -0.40, C_Ks -0.23 | 0.039 | 0.042 |
| v7 | 5 | C_Kr -0.73, C_NaCa +0.43, C_NaK +0.30 | 0.080 | 0.063 |
| v8 | 4.18 | C_NaK -0.58, C_Kr -0.44, C_Ks +0.40 | 0.051 | 0.056 |
| v9 | 1.26 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.049 | 0.048 |
| v10 | 0.154 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.044 | 0.046 |
| v11 | 0.00891 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.51 | 0.51 | 0.51 | 0.51 |
| C_NaK | 0.39 | 0.39 | 0.39 | 0.39 |
| C_Kr | 0.30 | 0.30 | 0.30 | 0.30 |
| C_NaCa | 0.22 | 0.22 | 0.22 | 0.22 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

