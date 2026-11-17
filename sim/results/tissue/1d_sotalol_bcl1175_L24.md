# 1D: Sotalol I (BCL 1175 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1175_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 177.5 ms after the stimulus, dV/dt_max 310 mV/ms, APD30/50/80/90 251.4, 277.5, 297.5, 303.5 ms. 0D cell: activation 1.0 ms, APD90 303.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 261.5, 70.34, 35.93, 21.22, 14.3 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 797 | C_Na +0.92, D -0.38 | 0.475 |
| v1 | 353 | D +0.92, C_Na +0.38 | 0.128 |
| v2 | 143 | C_CaL -0.87, C_to +0.41, C_pK +0.16 | 0.908 |
| v3 | 62.3 | C_to -0.74, C_Ks +0.43, C_NaK +0.32 | 0.607 |
| v4 | 46.5 | C_K1 +0.80, C_NaCa -0.38, C_to +0.28 | 0.138 |
| v5 | 30.6 | C_Ks +0.77, C_pK -0.51, C_to +0.25 | 0.562 |
| v6 | 16.8 | C_NaCa -0.55, C_NaK +0.49, C_K1 -0.45 | 0.119 |
| v7 | 14.8 | C_pK -0.71, C_CaL -0.35, C_to -0.33 | 0.039 |
| v8 | 4.28 | C_Kr -0.84, C_NaCa +0.34, C_K1 +0.31 | 0.036 |
| v9 | 3.43 | C_NaK -0.62, C_NaCa -0.54, C_Ks +0.33 | 0.058 |
| v10 | 1.52 | C_bCa +0.80, C_NaK +0.37, C_pCa +0.30 | 0.055 |
| v11 | 0.0957 | C_pCa -0.95, C_NaK +0.20, C_bCa +0.19 | 0.034 |
| v12 | 0.0073 | C_bNa -0.93, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.25 | 0.25 |
| C_NaCa | 0.14 | 0.14 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 706 | C_Na +1.00 | 0.555 | 0.499 |
| v1 | 157 | C_CaL +0.74, C_to -0.63 | 0.827 | 0.779 |
| v2 | 80.3 | C_to -0.71, C_CaL -0.46, C_Ks +0.36 | 0.736 | 0.697 |
| v3 | 47.5 | C_K1 +0.82, C_NaCa -0.38, C_NaK +0.23 | 0.205 | 0.195 |
| v4 | 32 | C_Ks -0.80, C_pK +0.49, C_K1 +0.18 | 0.571 | 0.587 |
| v5 | 16.9 | C_pK -0.69, C_CaL -0.42, C_NaK -0.35 | 0.044 | 0.051 |
| v6 | 16.3 | C_NaCa -0.64, C_K1 -0.37, C_pK -0.35 | 0.097 | 0.116 |
| v7 | 4.84 | C_Kr -0.88, C_K1 +0.31, C_Ks +0.27 | 0.040 | 0.024 |
| v8 | 3.35 | C_NaK -0.62, C_NaCa -0.61, C_bCa +0.36 | 0.057 | 0.048 |
| v9 | 1.15 | C_bCa -0.76, C_NaK -0.47, C_pCa -0.30 | 0.051 | 0.059 |
| v10 | 0.138 | C_pCa +0.95, C_NaK -0.19, C_bCa -0.19 | 0.028 | 0.035 |
| v11 | 0.00846 | C_bNa -0.93, C_bCa +0.35 | 0.011 | 0.012 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.21 | 0.21 | 0.21 | 0.21 |
| C_NaCa | 0.11 | 0.11 | 0.11 | 0.11 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.04 | 0.04 | 0.04 | 0.04 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

