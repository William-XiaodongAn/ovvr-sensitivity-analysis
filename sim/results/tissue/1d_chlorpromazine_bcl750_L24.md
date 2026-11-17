# 1D: Chloropromazine I (BCL 750 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl750_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.8 ms after the stimulus, dV/dt_max 269 mV/ms, APD30/50/80/90 245.4, 269.9, 288.8, 295.0 ms. 0D cell: activation 0.9 ms, APD90 296.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239, 72.01, 37.02, 26.92, 14.17 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 731 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 325 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 151 | C_CaL -0.91, C_to +0.28, C_NaK +0.21 | 1.303 |
| v3 | 66.9 | C_K1 +0.51, C_NaCa -0.49, C_to -0.46 | 0.423 |
| v4 | 55.3 | C_to +0.73, C_K1 +0.45, C_NaCa -0.36 | 0.319 |
| v5 | 31.2 | C_Ks +0.75, C_pK -0.41, C_Kr +0.33 | 0.518 |
| v6 | 21.2 | C_pK +0.61, C_NaK +0.51, C_K1 -0.36 | 0.122 |
| v7 | 18.2 | C_NaCa +0.52, C_pK +0.49, C_Kr +0.48 | 0.088 |
| v8 | 6.94 | C_NaCa +0.53, C_Kr -0.52, C_NaK +0.42 | 0.089 |
| v9 | 4.99 | C_Kr -0.53, C_Ks +0.51, C_NaK -0.42 | 0.045 |
| v10 | 1.84 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.34 | 0.054 |
| v11 | 0.0707 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.050 |
| v12 | 0.0106 | C_bNa -0.94, C_bCa +0.33 | 0.017 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.61 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.84 | 0.80 |
| C_pK | 0.48 | 0.44 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.44 | 0.44 |
| C_NaCa | 0.63 | 0.52 |
| C_K1 | 0.69 | 0.52 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 641 | C_Na +1.00 | 0.516 | 0.514 |
| v1 | 161 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.177 | 1.132 |
| v2 | 82.8 | C_to -0.75, C_NaK +0.34, C_CaL -0.32 | 0.694 | 0.665 |
| v3 | 60.2 | C_K1 -0.68, C_NaCa +0.57, C_to -0.27 | 0.191 | 0.182 |
| v4 | 31.7 | C_Ks -0.74, C_pK +0.53, C_Kr -0.31 | 0.514 | 0.515 |
| v5 | 18.4 | C_NaCa -0.54, C_K1 -0.50, C_Kr -0.46 | 0.108 | 0.116 |
| v6 | 12.6 | C_pK -0.69, C_CaL -0.41, C_K1 +0.29 | 0.056 | 0.062 |
| v7 | 7.01 | C_NaCa +0.51, C_Kr -0.51, C_NaK +0.46 | 0.098 | 0.094 |
| v8 | 5.72 | C_Kr -0.50, C_NaK -0.50, C_Ks +0.50 | 0.042 | 0.051 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.39, C_pCa -0.35 | 0.046 | 0.053 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.046 | 0.048 |
| v11 | 0.011 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.089 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.58 | 0.58 | 0.58 | 0.58 |
| C_NaK | 0.38 | 0.38 | 0.38 | 0.38 |
| C_Kr | 0.37 | 0.37 | 0.37 | 0.37 |
| C_NaCa | 0.24 | 0.24 | 0.24 | 0.24 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

