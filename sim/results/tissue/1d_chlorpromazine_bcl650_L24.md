# 1D: Chloropromazine I (BCL 650 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl650_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.2 ms after the stimulus, dV/dt_max 258 mV/ms, APD30/50/80/90 239.0, 263.5, 282.5, 289.0 ms. 0D cell: activation 0.9 ms, APD90 290.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 237.4, 69.34, 36.15, 28.06, 13.18 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 716 | C_Na +0.92, D -0.39 | 0.490 |
| v1 | 318 | D +0.92, C_Na +0.39 | 0.151 |
| v2 | 144 | C_CaL -0.91, C_to +0.27, C_NaK +0.23 | 1.364 |
| v3 | 69.3 | C_K1 +0.58, C_NaCa -0.58, C_NaK +0.35 | 0.346 |
| v4 | 53 | C_to +0.81, C_Ks -0.32, C_K1 +0.32 | 0.366 |
| v5 | 29.3 | C_Ks +0.73, C_Kr +0.38, C_pK -0.34 | 0.468 |
| v6 | 20.8 | C_NaK +0.56, C_pK +0.50, C_K1 -0.43 | 0.148 |
| v7 | 17.6 | C_pK +0.62, C_NaCa +0.48, C_Kr +0.44 | 0.059 |
| v8 | 7.17 | C_NaCa +0.52, C_Kr -0.51, C_NaK +0.43 | 0.100 |
| v9 | 4.77 | C_Ks +0.54, C_Kr -0.54, C_NaK -0.39 | 0.045 |
| v10 | 1.86 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.31 | 0.042 |
| v11 | 0.0753 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.054 |
| v12 | 0.0108 | C_bNa -0.94, C_bCa +0.33 | 0.019 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.42 |
| C_CaL | 0.95 | 0.93 |
| C_Ks | 0.82 | 0.74 |
| C_pK | 0.41 | 0.37 |
| C_NaK | 0.46 | 0.26 |
| C_Kr | 0.47 | 0.39 |
| C_NaCa | 0.66 | 0.20 |
| C_K1 | 0.67 | 0.09 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.07 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 627 | C_Na +1.00 | 0.516 | 0.515 |
| v1 | 155 | C_CaL +0.80, C_to -0.54, C_NaK -0.18 | 1.207 | 1.160 |
| v2 | 80.9 | C_to -0.70, C_NaK +0.38, C_CaL -0.29 | 0.707 | 0.678 |
| v3 | 62.8 | C_K1 -0.64, C_NaCa +0.57, C_to -0.36 | 0.279 | 0.265 |
| v4 | 29.5 | C_Ks -0.73, C_pK +0.50, C_Kr -0.37 | 0.464 | 0.465 |
| v5 | 18.4 | C_K1 -0.53, C_NaCa -0.52, C_Kr -0.44 | 0.099 | 0.110 |
| v6 | 12 | C_pK -0.71, C_CaL -0.39, C_Kr -0.31 | 0.068 | 0.072 |
| v7 | 7.21 | C_NaCa +0.52, C_NaK +0.52, C_Kr -0.45 | 0.107 | 0.105 |
| v8 | 5.59 | C_Ks +0.54, C_Kr -0.53, C_NaK -0.44 | 0.036 | 0.043 |
| v9 | 1.1 | C_bCa -0.80, C_NaK -0.37, C_pCa -0.35 | 0.043 | 0.046 |
| v10 | 0.148 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.049 | 0.051 |
| v11 | 0.011 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.90 | 0.97 | 0.90 |
| C_CaL | 0.90 | 0.86 | 0.90 | 0.86 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.55 | 0.54 | 0.55 | 0.54 |
| C_NaK | 0.43 | 0.42 | 0.43 | 0.42 |
| C_Kr | 0.46 | 0.43 | 0.46 | 0.43 |
| C_NaCa | 0.65 | 0.32 | 0.65 | 0.32 |
| C_K1 | 0.68 | 0.24 | 0.68 | 0.24 |
| C_bCa | 0.12 | 0.08 | 0.12 | 0.08 |
| C_pCa | 0.08 | 0.07 | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

