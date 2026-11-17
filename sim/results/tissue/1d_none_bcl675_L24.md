# 1D: test3(none) (BCL 675 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl675_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 186.5 ms after the stimulus, dV/dt_max 261 mV/ms, APD30/50/80/90 240.0, 264.1, 282.9, 289.2 ms. 0D cell: activation 0.9 ms, APD90 290.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 237.9, 70.31, 36.41, 27.91, 13.42 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 720 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 320 | D +0.92, C_Na +0.39 | 0.150 |
| v2 | 147 | C_CaL -0.91, C_to +0.27, C_NaK +0.22 | 1.365 |
| v3 | 69 | C_K1 +0.57, C_NaCa -0.57, C_NaK +0.36 | 0.355 |
| v4 | 53.8 | C_to +0.80, C_K1 +0.34, C_Ks -0.31 | 0.358 |
| v5 | 29.8 | C_Ks +0.73, C_Kr +0.39, C_pK -0.35 | 0.488 |
| v6 | 20.9 | C_NaK +0.55, C_pK +0.52, C_K1 -0.41 | 0.142 |
| v7 | 17.9 | C_pK +0.59, C_NaCa +0.48, C_Kr +0.45 | 0.068 |
| v8 | 7.26 | C_NaCa +0.52, C_Kr -0.50, C_K1 +0.44 | 0.096 |
| v9 | 4.9 | C_Ks +0.55, C_Kr -0.52, C_NaK -0.39 | 0.047 |
| v10 | 1.86 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.32 | 0.046 |
| v11 | 0.0742 | C_pCa -0.92, C_bCa +0.31, C_NaK +0.22 | 0.053 |
| v12 | 0.011 | C_bNa -0.94, C_bCa +0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.41 |
| C_CaL | 0.95 | 0.93 |
| C_Ks | 0.82 | 0.74 |
| C_pK | 0.42 | 0.38 |
| C_NaK | 0.45 | 0.25 |
| C_Kr | 0.49 | 0.40 |
| C_NaCa | 0.66 | 0.20 |
| C_K1 | 0.67 | 0.10 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.07 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 631 | C_Na +1.00 | 0.515 | 0.513 |
| v1 | 157 | C_CaL +0.80, C_to -0.53, C_NaK -0.18 | 1.215 | 1.174 |
| v2 | 81.4 | C_to -0.72, C_NaK +0.37, C_CaL -0.30 | 0.705 | 0.671 |
| v3 | 62.5 | C_K1 -0.64, C_NaCa +0.57, C_to -0.33 | 0.255 | 0.237 |
| v4 | 30 | C_Ks -0.73, C_pK +0.50, C_Kr -0.37 | 0.479 | 0.490 |
| v5 | 18.5 | C_NaCa -0.52, C_K1 -0.52, C_Kr -0.46 | 0.097 | 0.112 |
| v6 | 12.1 | C_pK -0.70, C_CaL -0.40, C_Kr -0.31 | 0.066 | 0.072 |
| v7 | 7.29 | C_NaCa +0.52, C_NaK +0.51, C_Kr -0.45 | 0.106 | 0.096 |
| v8 | 5.7 | C_Ks +0.54, C_Kr -0.52, C_NaK -0.45 | 0.037 | 0.045 |
| v9 | 1.1 | C_bCa -0.79, C_NaK -0.37, C_pCa -0.35 | 0.044 | 0.050 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.049 | 0.052 |
| v11 | 0.0112 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.90 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.79 | 0.79 | 0.79 |
| C_pK | 0.56 | 0.54 | 0.54 | 0.54 |
| C_NaK | 0.43 | 0.41 | 0.41 | 0.41 |
| C_Kr | 0.47 | 0.43 | 0.43 | 0.43 |
| C_NaCa | 0.65 | 0.30 | 0.30 | 0.30 |
| C_K1 | 0.68 | 0.22 | 0.22 | 0.22 |
| C_bCa | 0.12 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

