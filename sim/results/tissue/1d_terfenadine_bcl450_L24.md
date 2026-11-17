# 1D: Terfenadine I (BCL 450 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl450_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 201.8 ms after the stimulus, dV/dt_max 206 mV/ms, APD30/50/80/90 222.2, 248.9, 270.7, 278.0 ms. 0D cell: activation 1.0 ms, APD90 279.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 234, 57.68, 34.74, 27.04, 10.7 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 647 | C_Na +0.91, D -0.42 | 0.506 |
| v1 | 283 | D +0.91, C_Na +0.42 | 0.160 |
| v2 | 118 | C_CaL -0.90, C_NaK +0.29, C_to +0.21 | 1.349 |
| v3 | 74.8 | C_K1 -0.65, C_NaCa +0.64, C_NaK -0.29 | 0.379 |
| v4 | 41 | C_to +0.77, C_Ks -0.49, C_NaK -0.27 | 0.378 |
| v5 | 24.8 | C_Ks +0.65, C_to +0.55, C_CaL +0.32 | 0.257 |
| v6 | 19.4 | C_K1 +0.57, C_NaK -0.43, C_NaCa +0.42 | 0.178 |
| v7 | 13.9 | C_pK +0.76, C_NaCa +0.42, C_K1 +0.27 | 0.052 |
| v8 | 5.27 | C_Kr +0.70, C_NaCa -0.40, C_NaK -0.36 | 0.112 |
| v9 | 3.13 | C_Ks +0.50, C_NaK -0.49, C_Kr -0.49 | 0.055 |
| v10 | 1.59 | C_bCa -0.83, C_pCa -0.37, C_bNa -0.29 | 0.049 |
| v11 | 0.078 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.21 | 0.057 |
| v12 | 0.007 | C_bNa +0.94, C_bCa -0.33 | 0.011 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.98 | 0.81 |
| C_CaL | 0.97 | 0.92 |
| C_Ks | 0.83 | 0.52 |
| C_pK | 0.24 | 0.16 |
| C_NaK | 0.55 | 0.49 |
| C_Kr | 0.32 | 0.19 |
| C_NaCa | 0.66 | 0.65 |
| C_K1 | 0.70 | 0.69 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.09 | 0.08 |
| C_bNa | 0.04 | 0.04 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 552 | C_Na +1.00 | 0.533 | 0.544 |
| v1 | 129 | C_CaL -0.78, C_to +0.55, C_NaK +0.22 | 1.136 | 1.119 |
| v2 | 77.6 | C_NaCa -0.56, C_K1 +0.54, C_to -0.41 | 0.671 | 0.659 |
| v3 | 60.5 | C_to -0.64, C_K1 -0.44, C_CaL -0.37 | 0.473 | 0.474 |
| v4 | 23.9 | C_Ks -0.76, C_pK +0.40, C_Kr -0.34 | 0.303 | 0.313 |
| v5 | 17.2 | C_K1 -0.63, C_NaCa -0.56, C_Kr -0.27 | 0.116 | 0.118 |
| v6 | 8.97 | C_pK -0.80, C_CaL -0.36, C_Kr -0.32 | 0.096 | 0.104 |
| v7 | 4.97 | C_Kr +0.60, C_NaK -0.49, C_NaCa -0.43 | 0.104 | 0.094 |
| v8 | 4 | C_NaK -0.57, C_Kr -0.52, C_Ks +0.46 | 0.044 | 0.061 |
| v9 | 1.02 | C_bCa +0.81, C_pCa +0.36, C_bNa +0.28 | 0.050 | 0.044 |
| v10 | 0.126 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.20 | 0.057 | 0.051 |
| v11 | 0.00779 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.097 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.94 | 0.96 | 0.94 |
| C_CaL | 0.90 | 0.87 | 0.90 | 0.87 |
| C_Ks | 0.86 | 0.40 | 0.86 | 0.40 |
| C_pK | 0.44 | 0.18 | 0.44 | 0.18 |
| C_NaK | 0.47 | 0.47 | 0.47 | 0.47 |
| C_Kr | 0.38 | 0.17 | 0.38 | 0.17 |
| C_NaCa | 0.67 | 0.64 | 0.67 | 0.64 |
| C_K1 | 0.71 | 0.70 | 0.71 | 0.70 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

