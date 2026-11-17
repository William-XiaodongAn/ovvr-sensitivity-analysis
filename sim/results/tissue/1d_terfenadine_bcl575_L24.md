# 1D: Terfenadine I (BCL 575 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl575_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.0 ms after the stimulus, dV/dt_max 248 mV/ms, APD30/50/80/90 242.3, 270.1, 292.3, 299.7 ms. 0D cell: activation 0.9 ms, APD90 301.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.6, 65.75, 35.53, 28.22, 12.96 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 702 | C_Na +0.92, D -0.40 | 0.495 |
| v1 | 310 | D +0.92, C_Na +0.40 | 0.152 |
| v2 | 136 | C_CaL -0.90, C_to +0.26, C_NaK +0.25 | 1.294 |
| v3 | 70.1 | C_K1 +0.63, C_NaCa -0.60, C_NaK +0.34 | 0.359 |
| v4 | 50.5 | C_to +0.81, C_Ks -0.39, C_K1 +0.29 | 0.380 |
| v5 | 28.9 | C_Ks +0.76, C_to +0.39, C_pK -0.34 | 0.425 |
| v6 | 20.7 | C_pK +0.55, C_NaK +0.51, C_K1 -0.43 | 0.170 |
| v7 | 16.1 | C_pK +0.58, C_NaCa +0.54, C_K1 +0.44 | 0.068 |
| v8 | 6.06 | C_NaK -0.50, C_NaCa -0.49, C_Kr +0.49 | 0.100 |
| v9 | 3.87 | C_Kr -0.72, C_Ks +0.45, C_NaK -0.35 | 0.035 |
| v10 | 1.84 | C_bCa +0.80, C_pCa +0.38, C_NaK +0.28 | 0.039 |
| v11 | 0.0821 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.055 |
| v12 | 0.0086 | C_bNa +0.94, C_bCa -0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.93 |
| C_CaL | 0.95 | 0.94 |
| C_Ks | 0.88 | 0.87 |
| C_pK | 0.41 | 0.41 |
| C_NaK | 0.49 | 0.36 |
| C_Kr | 0.30 | 0.24 |
| C_NaCa | 0.64 | 0.22 |
| C_K1 | 0.70 | 0.31 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 610 | C_Na +1.00 | 0.526 | 0.524 |
| v1 | 147 | C_CaL +0.79, C_to -0.55, C_NaK -0.19 | 1.126 | 1.084 |
| v2 | 79.5 | C_to -0.65, C_NaK +0.40, C_NaCa -0.34 | 0.722 | 0.691 |
| v3 | 63.1 | C_K1 -0.64, C_NaCa +0.52, C_to -0.41 | 0.327 | 0.322 |
| v4 | 29 | C_Ks -0.78, C_pK +0.51, C_Kr -0.23 | 0.424 | 0.430 |
| v5 | 17.3 | C_K1 -0.62, C_NaCa -0.57, C_NaK +0.31 | 0.133 | 0.134 |
| v6 | 11.4 | C_pK -0.76, C_CaL -0.40, C_Kr -0.27 | 0.063 | 0.064 |
| v7 | 6.05 | C_NaK +0.62, C_NaCa +0.51, C_Kr -0.36 | 0.109 | 0.104 |
| v8 | 4.58 | C_Kr -0.75, C_Ks +0.42, C_NaK -0.35 | 0.029 | 0.033 |
| v9 | 1.07 | C_bCa -0.79, C_pCa -0.35, C_NaK -0.34 | 0.041 | 0.044 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.049 | 0.050 |
| v11 | 0.00947 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.87 | 0.96 | 0.87 |
| C_CaL | 0.89 | 0.85 | 0.89 | 0.85 |
| C_Ks | 0.86 | 0.85 | 0.86 | 0.85 |
| C_pK | 0.56 | 0.55 | 0.56 | 0.55 |
| C_NaK | 0.45 | 0.44 | 0.45 | 0.44 |
| C_Kr | 0.29 | 0.28 | 0.29 | 0.28 |
| C_NaCa | 0.63 | 0.36 | 0.63 | 0.36 |
| C_K1 | 0.71 | 0.30 | 0.71 | 0.30 |
| C_bCa | 0.12 | 0.09 | 0.12 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

