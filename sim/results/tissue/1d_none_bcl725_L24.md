# 1D: test3(none) (BCL 725 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl725_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.2 ms after the stimulus, dV/dt_max 269 mV/ms, APD30/50/80/90 243.3, 267.6, 286.2, 292.5 ms. 0D cell: activation 0.9 ms, APD90 293.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 237.2, 71.58, 36.81, 27.32, 13.92 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 728 | C_Na +0.92, D -0.39 | 0.492 |
| v1 | 324 | D +0.92, C_Na +0.39 | 0.155 |
| v2 | 150 | C_CaL -0.91, C_to +0.28, C_NaK +0.21 | 1.326 |
| v3 | 67.7 | C_K1 +0.54, C_NaCa -0.52, C_to -0.40 | 0.401 |
| v4 | 55.1 | C_to +0.76, C_K1 +0.40, C_NaCa -0.33 | 0.331 |
| v5 | 30.7 | C_Ks +0.74, C_pK -0.39, C_Kr +0.36 | 0.508 |
| v6 | 21.1 | C_pK +0.58, C_NaK +0.53, C_K1 -0.37 | 0.135 |
| v7 | 18.2 | C_pK +0.52, C_NaCa +0.51, C_Kr +0.48 | 0.073 |
| v8 | 7.13 | C_NaCa +0.53, C_Kr -0.51, C_K1 +0.43 | 0.099 |
| v9 | 5.02 | C_Ks +0.53, C_Kr -0.52, C_NaK -0.42 | 0.042 |
| v10 | 1.85 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.33 | 0.050 |
| v11 | 0.0716 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.052 |
| v12 | 0.0109 | C_bNa -0.94, C_bCa +0.33 | 0.021 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.57 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.83 | 0.78 |
| C_pK | 0.46 | 0.42 |
| C_NaK | 0.44 | 0.43 |
| C_Kr | 0.47 | 0.47 |
| C_NaCa | 0.64 | 0.55 |
| C_K1 | 0.68 | 0.55 |
| C_bCa | 0.13 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 636 | C_Na +1.00 | 0.514 | 0.516 |
| v1 | 160 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.198 | 1.138 |
| v2 | 82.3 | C_to -0.74, C_NaK +0.35, C_CaL -0.31 | 0.696 | 0.671 |
| v3 | 61.1 | C_K1 -0.66, C_NaCa +0.57, C_to -0.29 | 0.211 | 0.205 |
| v4 | 31.1 | C_Ks -0.74, C_pK +0.52, C_Kr -0.34 | 0.504 | 0.506 |
| v5 | 18.6 | C_NaCa -0.53, C_K1 -0.50, C_Kr -0.47 | 0.101 | 0.115 |
| v6 | 12.4 | C_pK -0.69, C_CaL -0.40, C_K1 +0.30 | 0.060 | 0.074 |
| v7 | 7.18 | C_NaCa +0.52, C_NaK +0.48, C_Kr -0.48 | 0.101 | 0.100 |
| v8 | 5.76 | C_Ks +0.52, C_Kr -0.51, C_NaK -0.48 | 0.039 | 0.053 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.39, C_pCa -0.35 | 0.046 | 0.048 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.054 |
| v11 | 0.0112 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.023 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.57 | 0.57 | 0.57 | 0.57 |
| C_NaK | 0.39 | 0.39 | 0.39 | 0.39 |
| C_Kr | 0.40 | 0.40 | 0.40 | 0.40 |
| C_NaCa | 0.26 | 0.26 | 0.26 | 0.26 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

