# 1D: test3(none) (BCL 700 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl700_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.8 ms after the stimulus, dV/dt_max 266 mV/ms, APD30/50/80/90 241.8, 266.0, 284.7, 291.0 ms. 0D cell: activation 0.9 ms, APD90 292.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.5, 70.92, 36.57, 27.67, 13.64 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 725 | C_Na +0.92, D -0.39 | 0.494 |
| v1 | 322 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 148 | C_CaL -0.91, C_to +0.27, C_NaK +0.22 | 1.337 |
| v3 | 68.3 | C_K1 +0.56, C_NaCa -0.54, C_NaK +0.36 | 0.385 |
| v4 | 54.6 | C_to +0.78, C_K1 +0.37, C_Ks -0.30 | 0.347 |
| v5 | 30.3 | C_Ks +0.73, C_Kr +0.37, C_pK -0.37 | 0.498 |
| v6 | 21 | C_pK +0.56, C_NaK +0.54, C_K1 -0.39 | 0.149 |
| v7 | 18.1 | C_pK +0.56, C_NaCa +0.50, C_Kr +0.47 | 0.067 |
| v8 | 7.2 | C_NaCa +0.53, C_Kr -0.51, C_K1 +0.44 | 0.100 |
| v9 | 4.97 | C_Ks +0.54, C_Kr -0.52, C_NaK -0.40 | 0.045 |
| v10 | 1.86 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.33 | 0.047 |
| v11 | 0.0729 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.052 |
| v12 | 0.011 | C_bNa -0.94, C_bCa +0.33 | 0.020 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.54 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.83 | 0.77 |
| C_pK | 0.44 | 0.40 |
| C_NaK | 0.44 | 0.43 |
| C_Kr | 0.48 | 0.48 |
| C_NaCa | 0.65 | 0.58 |
| C_K1 | 0.68 | 0.57 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 631 | C_Na +1.00 | 0.514 | 0.516 |
| v1 | 159 | C_CaL +0.80, C_to -0.53, C_NaK -0.18 | 1.213 | 1.158 |
| v2 | 81.8 | C_to -0.73, C_NaK +0.36, C_CaL -0.30 | 0.699 | 0.673 |
| v3 | 61.9 | C_K1 -0.65, C_NaCa +0.58, C_to -0.31 | 0.235 | 0.225 |
| v4 | 30.5 | C_Ks -0.73, C_pK +0.51, C_Kr -0.36 | 0.492 | 0.491 |
| v5 | 18.6 | C_NaCa -0.52, C_K1 -0.51, C_Kr -0.46 | 0.099 | 0.118 |
| v6 | 12.2 | C_pK -0.69, C_CaL -0.40, C_Kr -0.31 | 0.063 | 0.073 |
| v7 | 7.26 | C_NaCa +0.52, C_NaK +0.51, C_Kr -0.45 | 0.102 | 0.099 |
| v8 | 5.73 | C_Ks +0.53, C_Kr -0.52, C_NaK -0.45 | 0.038 | 0.051 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.38, C_pCa -0.35 | 0.045 | 0.046 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.051 |
| v11 | 0.0112 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.42 | 0.42 | 0.42 | 0.42 |
| C_NaCa | 0.28 | 0.28 | 0.28 | 0.28 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

