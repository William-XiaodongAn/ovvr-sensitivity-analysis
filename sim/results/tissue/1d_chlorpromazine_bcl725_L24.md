# 1D: Chloropromazine I (BCL 725 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl725_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.1 ms after the stimulus, dV/dt_max 268 mV/ms, APD30/50/80/90 244.2, 268.7, 287.6, 293.9 ms. 0D cell: activation 0.9 ms, APD90 295.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 237.4, 71.4, 36.79, 27.2, 13.95 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 730 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 324 | D +0.92, C_Na +0.39 | 0.150 |
| v2 | 149 | C_CaL -0.91, C_to +0.28, C_NaK +0.21 | 1.315 |
| v3 | 67.4 | C_K1 +0.54, C_NaCa -0.51, C_to -0.41 | 0.401 |
| v4 | 55.1 | C_to +0.75, C_K1 +0.41, C_NaCa -0.33 | 0.328 |
| v5 | 30.8 | C_Ks +0.75, C_pK -0.40, C_Kr +0.34 | 0.514 |
| v6 | 21 | C_pK +0.59, C_NaK +0.52, C_K1 -0.37 | 0.138 |
| v7 | 18.1 | C_NaCa +0.52, C_pK +0.51, C_Kr +0.48 | 0.083 |
| v8 | 7.01 | C_NaCa +0.53, C_Kr -0.52, C_NaK +0.43 | 0.093 |
| v9 | 4.97 | C_Kr -0.53, C_Ks +0.52, C_NaK -0.41 | 0.042 |
| v10 | 1.85 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.33 | 0.047 |
| v11 | 0.0717 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.053 |
| v12 | 0.0106 | C_bNa -0.94, C_bCa +0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.58 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.84 | 0.79 |
| C_pK | 0.47 | 0.43 |
| C_NaK | 0.44 | 0.43 |
| C_Kr | 0.45 | 0.45 |
| C_NaCa | 0.64 | 0.54 |
| C_K1 | 0.69 | 0.55 |
| C_bCa | 0.13 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 637 | C_Na +1.00 | 0.515 | 0.512 |
| v1 | 160 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.186 | 1.133 |
| v2 | 82.3 | C_to -0.74, C_NaK +0.35, C_CaL -0.31 | 0.697 | 0.664 |
| v3 | 60.9 | C_K1 -0.67, C_NaCa +0.57, C_to -0.28 | 0.209 | 0.196 |
| v4 | 31.2 | C_Ks -0.74, C_pK +0.52, C_Kr -0.33 | 0.505 | 0.507 |
| v5 | 18.4 | C_NaCa -0.54, C_K1 -0.51, C_Kr -0.46 | 0.105 | 0.118 |
| v6 | 12.4 | C_pK -0.69, C_CaL -0.41, C_Kr -0.29 | 0.058 | 0.064 |
| v7 | 7.06 | C_NaCa +0.52, C_NaK +0.48, C_Kr -0.48 | 0.100 | 0.097 |
| v8 | 5.7 | C_Kr -0.52, C_Ks +0.51, C_NaK -0.48 | 0.039 | 0.048 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.39, C_pCa -0.35 | 0.045 | 0.049 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.050 |
| v11 | 0.011 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.57 | 0.57 | 0.57 | 0.57 |
| C_NaK | 0.39 | 0.39 | 0.39 | 0.39 |
| C_Kr | 0.38 | 0.38 | 0.38 | 0.38 |
| C_NaCa | 0.26 | 0.26 | 0.26 | 0.26 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

