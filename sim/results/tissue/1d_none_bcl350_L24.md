# 1D: test3(none) (BCL 350 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl350_L24.npz), 20 beats, beat 21; A has 11000 rows.

Measured cell: activation 221.0 ms after the stimulus, dV/dt_max 158 mV/ms, APD30/50/80/90 185.7, 207.1, 225.0, 231.5 ms. 0D cell: activation 1.0 ms, APD90 234.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 221, 49.57, 35.08, 22.4, 9.702 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 577 | C_Na +0.89, D -0.45 | 0.536 |
| v1 | 247 | D +0.89, C_Na +0.45 | 0.195 |
| v2 | 105 | C_CaL -0.88, C_NaK +0.33, C_Kr +0.16 | 1.525 |
| v3 | 79 | C_NaCa +0.67, C_K1 -0.61, C_CaL -0.29 | 0.409 |
| v4 | 30.2 | C_to -0.61, C_Ks +0.57, C_NaK +0.37 | 0.388 |
| v5 | 20.8 | C_to +0.56, C_Kr +0.53, C_NaCa +0.41 | 0.184 |
| v6 | 18.9 | C_to +0.53, C_K1 -0.49, C_NaK +0.48 | 0.098 |
| v7 | 9.8 | C_pK -0.60, C_NaK -0.45, C_NaCa -0.42 | 0.105 |
| v8 | 5.39 | C_Kr +0.65, C_Ks -0.42, C_pK +0.42 | 0.130 |
| v9 | 2.33 | C_pK +0.60, C_Ks +0.51, C_NaK -0.43 | 0.071 |
| v10 | 1.22 | C_bCa -0.81, C_pCa -0.35, C_pK +0.30 | 0.045 |
| v11 | 0.0595 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.21 | 0.067 |
| v12 | 0.00661 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.63 | 0.63 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.59 | 0.59 |
| C_pK | 0.09 | 0.09 |
| C_NaK | 0.54 | 0.54 |
| C_Kr | 0.38 | 0.38 |
| C_NaCa | 0.69 | 0.69 |
| C_K1 | 0.66 | 0.66 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 |
| D | 0.45 | 0.45 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 479 | C_Na +1.00 | 0.530 | 0.591 |
| v1 | 111 | C_CaL -0.80, C_to +0.48, C_NaK +0.26 | 1.308 | 1.343 |
| v2 | 78.3 | C_NaCa -0.64, C_K1 +0.60, C_NaK +0.29 | 0.483 | 0.530 |
| v3 | 50.1 | C_to -0.75, C_Ks +0.36, C_CaL -0.31 | 0.576 | 0.615 |
| v4 | 21.7 | C_Kr -0.65, C_NaCa -0.45, C_Ks -0.42 | 0.219 | 0.234 |
| v5 | 14.9 | C_K1 +0.54, C_Ks -0.51, C_NaCa +0.40 | 0.116 | 0.137 |
| v6 | 6.25 | C_Kr +0.62, C_pK +0.55, C_K1 -0.36 | 0.131 | 0.138 |
| v7 | 5.11 | C_NaK -0.66, C_pK -0.44, C_NaCa -0.35 | 0.040 | 0.054 |
| v8 | 3.24 | C_pK +0.63, C_Ks +0.53, C_NaK -0.45 | 0.046 | 0.076 |
| v9 | 1.1 | C_bCa +0.85, C_pCa +0.35, C_bNa +0.30 | 0.068 | 0.068 |
| v10 | 0.0911 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.20 | 0.065 | 0.065 |
| v11 | 0.00673 | C_bNa -0.94, C_bCa +0.35 | 0.017 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.102 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.39 | 0.39 | 0.39 | 0.39 |
| C_pK | 0.11 | 0.11 | 0.11 | 0.11 |
| C_NaK | 0.49 | 0.49 | 0.49 | 0.49 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.67 | 0.67 | 0.67 | 0.67 |
| C_K1 | 0.67 | 0.67 | 0.67 | 0.67 |
| C_bCa | 0.11 | 0.11 | 0.11 | 0.11 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

