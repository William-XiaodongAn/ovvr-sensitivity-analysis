# 1D: Sotalol I (BCL 350 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl350_L24.npz), 20 beats, beat 21; A has 11000 rows.

Measured cell: activation 210.5 ms after the stimulus, dV/dt_max 186 mV/ms, APD30/50/80/90 186.5, 210.0, 229.4, 235.9 ms. 0D cell: activation 1.0 ms, APD90 237.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.8, 44.53, 30.07, 21.16, 8.641 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 625 | C_Na +0.90, D -0.44 | 0.522 |
| v1 | 269 | D +0.90, C_Na +0.44 | 0.177 |
| v2 | 86.1 | C_CaL -0.85, C_NaK +0.35, C_to +0.21 | 1.242 |
| v3 | 64.8 | C_K1 -0.69, C_NaCa +0.57, C_CaL -0.33 | 0.398 |
| v4 | 29.6 | C_to -0.66, C_Ks +0.57, C_NaK +0.36 | 0.390 |
| v5 | 18.9 | C_NaCa -0.60, C_K1 -0.50, C_Kr -0.43 | 0.229 |
| v6 | 17.6 | C_to -0.69, C_CaL -0.38, C_Ks -0.38 | 0.062 |
| v7 | 7.71 | C_pK -0.64, C_NaK -0.51, C_NaCa -0.38 | 0.069 |
| v8 | 3.66 | C_Kr -0.83, C_Ks +0.32, C_K1 +0.27 | 0.087 |
| v9 | 1.95 | C_pK -0.67, C_NaK +0.47, C_Ks -0.42 | 0.061 |
| v10 | 1.17 | C_bCa -0.83, C_pCa -0.34, C_bNa -0.29 | 0.057 |
| v11 | 0.0523 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.21 | 0.062 |
| v12 | 0.00535 | C_bNa -0.93, C_bCa +0.35 | 0.018 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.70 | 0.70 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.59 | 0.59 |
| C_pK | 0.09 | 0.09 |
| C_NaK | 0.55 | 0.55 |
| C_Kr | 0.23 | 0.23 |
| C_NaCa | 0.59 | 0.59 |
| C_K1 | 0.75 | 0.75 |
| C_bCa | 0.14 | 0.14 |
| C_pCa | 0.09 | 0.09 |
| C_bNa | 0.05 | 0.05 |
| D | 0.44 | 0.44 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 526 | C_Na +1.00 | 0.581 | 0.575 |
| v1 | 99.6 | C_CaL -0.71, C_to +0.65, C_NaK +0.21 | 0.948 | 0.932 |
| v2 | 67.1 | C_K1 +0.65, C_NaCa -0.55, C_NaK +0.36 | 0.695 | 0.680 |
| v3 | 47.3 | C_to -0.61, C_CaL -0.45, C_K1 -0.39 | 0.604 | 0.616 |
| v4 | 19.3 | C_NaCa -0.55, C_Ks -0.50, C_Kr -0.46 | 0.230 | 0.244 |
| v5 | 15 | C_Ks -0.54, C_K1 +0.45, C_CaL -0.42 | 0.092 | 0.094 |
| v6 | 6.17 | C_pK -0.85, C_NaK -0.33, C_CaL -0.25 | 0.058 | 0.052 |
| v7 | 3.62 | C_Kr -0.79, C_NaCa +0.29, C_Ks +0.29 | 0.068 | 0.072 |
| v8 | 2.72 | C_NaK -0.66, C_pK +0.47, C_Ks +0.41 | 0.050 | 0.077 |
| v9 | 1.01 | C_bCa +0.83, C_pCa +0.38, C_bNa +0.29 | 0.066 | 0.062 |
| v10 | 0.116 | C_pCa -0.91, C_bCa +0.29, C_NaK +0.21 | 0.060 | 0.063 |
| v11 | 0.00588 | C_bNa -0.93, C_bCa +0.35 | 0.017 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.096 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.84 | 0.84 | 0.84 | 0.84 |
| C_Ks | 0.42 | 0.42 | 0.42 | 0.42 |
| C_pK | 0.10 | 0.10 | 0.10 | 0.10 |
| C_NaK | 0.50 | 0.50 | 0.50 | 0.50 |
| C_Kr | 0.19 | 0.19 | 0.19 | 0.19 |
| C_NaCa | 0.58 | 0.58 | 0.58 | 0.58 |
| C_K1 | 0.76 | 0.76 | 0.76 | 0.76 |
| C_bCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

