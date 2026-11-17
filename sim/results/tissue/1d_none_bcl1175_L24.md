# 1D: test3(none) (BCL 1175 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl1175_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.6 ms after the stimulus, dV/dt_max 297 mV/ms, APD30/50/80/90 255.0, 279.1, 296.9, 302.5 ms. 0D cell: activation 1.0 ms, APD90 303.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 251.8, 78.03, 39.36, 22.88, 16.2 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 773 | C_Na +0.92, D -0.38 | 0.479 |
| v1 | 344 | D +0.92, C_Na +0.38 | 0.146 |
| v2 | 165 | C_CaL -0.90, C_to +0.33, C_pK +0.17 | 1.117 |
| v3 | 69.2 | C_to -0.79, C_Ks +0.39, C_NaK +0.28 | 0.532 |
| v4 | 50.8 | C_K1 +0.72, C_NaCa -0.46, C_to +0.29 | 0.136 |
| v5 | 35.2 | C_Ks +0.75, C_pK -0.52, C_Kr +0.23 | 0.588 |
| v6 | 20.5 | C_pK +0.70, C_CaL +0.38, C_to +0.37 | 0.030 |
| v7 | 18.3 | C_NaCa +0.59, C_Kr +0.47, C_K1 +0.41 | 0.116 |
| v8 | 6.2 | C_Kr +0.72, C_K1 -0.46, C_NaCa -0.39 | 0.047 |
| v9 | 4.41 | C_NaK -0.61, C_NaCa -0.49, C_Ks +0.36 | 0.070 |
| v10 | 1.64 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.35 | 0.053 |
| v11 | 0.0822 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.041 |
| v12 | 0.00862 | C_bNa -0.94, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.32 | 0.32 |
| C_NaCa | 0.20 | 0.20 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 682 | C_Na +1.00 | 0.524 | 0.501 |
| v1 | 175 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.035 | 0.990 |
| v2 | 88 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.671 | 0.631 |
| v3 | 51.2 | C_K1 +0.74, C_NaCa -0.46, C_Kr +0.31 | 0.199 | 0.184 |
| v4 | 36.2 | C_Ks -0.74, C_pK +0.56, C_Kr -0.21 | 0.577 | 0.590 |
| v5 | 18.4 | C_NaCa -0.59, C_Kr -0.50, C_K1 -0.35 | 0.105 | 0.127 |
| v6 | 14.3 | C_pK +0.64, C_CaL +0.42, C_Ks +0.32 | 0.025 | 0.025 |
| v7 | 6.69 | C_Kr -0.74, C_K1 +0.44, C_Ks +0.36 | 0.059 | 0.037 |
| v8 | 4.55 | C_NaK -0.65, C_NaCa -0.55, C_bCa +0.37 | 0.077 | 0.064 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.46, C_pCa -0.31 | 0.050 | 0.060 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.033 | 0.041 |
| v11 | 0.00951 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

