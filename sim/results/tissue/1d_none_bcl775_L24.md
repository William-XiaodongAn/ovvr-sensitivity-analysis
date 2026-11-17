# 1D: test3(none) (BCL 775 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl775_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.4 ms after the stimulus, dV/dt_max 272 mV/ms, APD30/50/80/90 245.7, 269.9, 288.5, 294.6 ms. 0D cell: activation 0.9 ms, APD90 296.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239.6, 72.74, 37.25, 26.7, 14.35 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 734 | C_Na +0.92, D -0.39 | 0.491 |
| v1 | 327 | D +0.92, C_Na +0.39 | 0.152 |
| v2 | 152 | C_CaL -0.91, C_to +0.28, C_NaK +0.20 | 1.301 |
| v3 | 66.8 | C_to -0.50, C_K1 +0.49, C_NaCa -0.46 | 0.436 |
| v4 | 55.7 | C_to +0.70, C_K1 +0.47, C_NaCa -0.38 | 0.292 |
| v5 | 31.5 | C_Ks +0.75, C_pK -0.42, C_Kr +0.34 | 0.526 |
| v6 | 21.2 | C_pK +0.62, C_NaK +0.50, C_K1 -0.34 | 0.119 |
| v7 | 18.4 | C_NaCa +0.52, C_Kr +0.49, C_pK +0.46 | 0.085 |
| v8 | 6.99 | C_Kr -0.53, C_NaCa +0.53, C_K1 +0.43 | 0.096 |
| v9 | 5.07 | C_Ks +0.52, C_Kr -0.51, C_NaK -0.44 | 0.043 |
| v10 | 1.84 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.34 | 0.047 |
| v11 | 0.0701 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.050 |
| v12 | 0.0107 | C_bNa -0.94, C_bCa +0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.63 |
| C_CaL | 0.94 | 0.92 |
| C_Ks | 0.84 | 0.80 |
| C_pK | 0.49 | 0.45 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.46 | 0.45 |
| C_NaCa | 0.63 | 0.50 |
| C_K1 | 0.69 | 0.50 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 644 | C_Na +1.00 | 0.515 | 0.513 |
| v1 | 163 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.178 | 1.127 |
| v2 | 83.3 | C_to -0.75, C_NaK +0.33, C_CaL -0.32 | 0.693 | 0.662 |
| v3 | 59.7 | C_K1 -0.68, C_NaCa +0.57, C_to -0.25 | 0.176 | 0.169 |
| v4 | 32.1 | C_Ks -0.74, C_pK +0.53, C_Kr -0.32 | 0.523 | 0.525 |
| v5 | 18.6 | C_NaCa -0.54, C_K1 -0.48, C_Kr -0.48 | 0.104 | 0.116 |
| v6 | 12.7 | C_pK -0.68, C_CaL -0.41, C_K1 +0.30 | 0.054 | 0.066 |
| v7 | 7.06 | C_Kr -0.53, C_NaCa +0.50, C_NaK +0.43 | 0.098 | 0.093 |
| v8 | 5.77 | C_NaK -0.52, C_Ks +0.49, C_Kr -0.46 | 0.047 | 0.063 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.40, C_pCa -0.35 | 0.046 | 0.047 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.047 | 0.048 |
| v11 | 0.0111 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.084 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.58 | 0.58 | 0.58 | 0.58 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.37 | 0.37 | 0.37 | 0.37 |
| C_NaCa | 0.24 | 0.24 | 0.24 | 0.24 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

