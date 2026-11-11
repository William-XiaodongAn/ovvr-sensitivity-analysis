# 1D: test3(none) (BCL 850 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.2 ms after the stimulus, dV/dt_max 268 mV/ms, APD30/50/80/90 248.3, 272.5, 290.9, 296.9 ms. 0D cell: activation 0.9 ms, APD90 298.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.4, 74.13, 37.76, 25.86, 14.82 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 744 | C_Na +0.92, D -0.39 | 0.470 |
| v1 | 331 | D +0.92, C_Na +0.39 | 0.179 |
| v2 | 156 | C_CaL -0.90, C_to +0.29, C_NaK +0.19 | 1.310 |
| v3 | 66.4 | C_to -0.63, C_K1 +0.39, C_NaK +0.36 | 0.478 |
| v4 | 55.7 | C_to +0.59, C_K1 +0.57, C_NaCa -0.45 | 0.269 |
| v5 | 32.5 | C_Ks +0.75, C_pK -0.45, C_Kr +0.32 | 0.583 |
| v6 | 21.2 | C_pK +0.65, C_NaK +0.47, C_CaL +0.34 | 0.109 |
| v7 | 18.5 | C_NaCa +0.54, C_Kr +0.50, C_K1 +0.42 | 0.135 |
| v8 | 6.79 | C_Kr -0.57, C_NaCa +0.52, C_K1 +0.44 | 0.085 |
| v9 | 5.08 | C_Ks +0.49, C_NaK -0.48, C_Kr -0.47 | 0.089 |
| v10 | 1.81 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.35 | 0.075 |
| v11 | 0.0695 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.091 |
| v12 | 0.0103 | C_bNa -0.94, C_bCa +0.34 | 0.056 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.74 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.85 | 0.82 |
| C_pK | 0.52 | 0.49 |
| C_NaK | 0.42 | 0.41 |
| C_Kr | 0.44 | 0.43 |
| C_NaCa | 0.60 | 0.40 |
| C_K1 | 0.70 | 0.41 |
| C_bCa | 0.13 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 652 | C_Na +1.00 | 0.516 | 0.490 |
| v1 | 166 | C_CaL +0.81, C_to -0.53, C_pK -0.16 | 1.153 | 1.141 |
| v2 | 84.4 | C_to -0.76, C_CaL -0.33, C_Ks +0.32 | 0.703 | 0.665 |
| v3 | 57.9 | C_K1 -0.69, C_NaCa +0.55, C_Kr -0.24 | 0.151 | 0.127 |
| v4 | 33.2 | C_Ks -0.74, C_pK +0.54, C_Kr -0.29 | 0.543 | 0.588 |
| v5 | 18.6 | C_NaCa -0.56, C_Kr -0.49, C_K1 -0.46 | 0.105 | 0.150 |
| v6 | 13 | C_pK -0.67, C_CaL -0.41, C_K1 +0.31 | 0.047 | 0.055 |
| v7 | 6.9 | C_Kr -0.60, C_NaCa +0.46, C_K1 +0.41 | 0.116 | 0.091 |
| v8 | 5.68 | C_NaK -0.58, C_Ks +0.44, C_Kr -0.39 | 0.060 | 0.072 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.41, C_pCa -0.34 | 0.048 | 0.089 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.045 | 0.065 |
| v11 | 0.0108 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.050 |
| v12 | -0 | D +1.00 | 0.000 | 0.129 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.82 | 0.82 | 0.82 | 0.82 |
| C_pK | 0.60 | 0.60 | 0.60 | 0.60 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.35 | 0.35 | 0.35 | 0.35 |
| C_NaCa | 0.21 | 0.21 | 0.21 | 0.21 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

