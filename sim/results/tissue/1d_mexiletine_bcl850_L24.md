# 1D: Mexiletine I (BCL 850 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl850_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 193.9 ms after the stimulus, dV/dt_max 240 mV/ms, APD30/50/80/90 263.8, 290.0, 309.2, 315.2 ms. 0D cell: activation 1.0 ms, APD90 317.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 261.9, 68.9, 34.46, 23.64, 13.51 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 694 | C_Na +0.91, D -0.41 | 0.506 |
| v1 | 307 | D +0.91, C_Na +0.41 | 0.166 |
| v2 | 144 | C_CaL -0.91, C_to +0.26, C_NaK +0.20 | 1.306 |
| v3 | 60 | C_to -0.55, C_K1 +0.47, C_NaK +0.38 | 0.467 |
| v4 | 50.1 | C_to +0.67, C_K1 +0.55, C_NaCa -0.36 | 0.226 |
| v5 | 29.5 | C_Ks +0.75, C_pK -0.42, C_Kr +0.33 | 0.570 |
| v6 | 22.5 | C_pK +0.67, C_NaK +0.44, C_to +0.35 | 0.129 |
| v7 | 17.7 | C_NaCa +0.58, C_Kr +0.45, C_K1 +0.41 | 0.118 |
| v8 | 6.26 | C_Kr +0.67, C_NaCa -0.46, C_K1 -0.41 | 0.088 |
| v9 | 4.22 | C_NaK -0.52, C_Ks +0.51, C_NaCa -0.36 | 0.055 |
| v10 | 1.79 | C_bCa +0.78, C_pCa +0.37, C_NaK +0.37 | 0.058 |
| v11 | 0.0671 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.23 | 0.056 |
| v12 | 0.00808 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.66 | 0.66 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.80 | 0.80 |
| C_pK | 0.47 | 0.47 |
| C_NaK | 0.44 | 0.44 |
| C_Kr | 0.45 | 0.45 |
| C_NaCa | 0.43 | 0.43 |
| C_K1 | 0.50 | 0.50 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 601 | C_Na +1.00 | 0.512 | 0.533 |
| v1 | 154 | C_CaL +0.81, C_to -0.52, C_pK -0.17 | 1.186 | 1.135 |
| v2 | 77.1 | C_to -0.76, C_NaK +0.34, C_CaL -0.31 | 0.689 | 0.668 |
| v3 | 52.9 | C_K1 -0.73, C_NaCa +0.49, C_to -0.24 | 0.152 | 0.154 |
| v4 | 30.2 | C_Ks -0.73, C_pK +0.55, C_Kr -0.31 | 0.558 | 0.564 |
| v5 | 17.8 | C_NaCa -0.60, C_K1 -0.46, C_Kr -0.43 | 0.129 | 0.139 |
| v6 | 11.3 | C_pK -0.65, C_CaL -0.42, C_Kr -0.36 | 0.059 | 0.070 |
| v7 | 6.14 | C_Kr -0.64, C_NaCa +0.41, C_K1 +0.35 | 0.079 | 0.072 |
| v8 | 4.73 | C_NaK -0.60, C_Ks +0.46, C_NaCa -0.41 | 0.058 | 0.077 |
| v9 | 1.11 | C_bCa -0.77, C_NaK -0.42, C_pCa -0.35 | 0.059 | 0.056 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.051 | 0.050 |
| v11 | 0.00883 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.087 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.79 | 0.79 | 0.79 | 0.79 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.38 | 0.38 | 0.38 | 0.38 |
| C_Kr | 0.36 | 0.36 | 0.36 | 0.36 |
| C_NaCa | 0.24 | 0.24 | 0.24 | 0.24 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

