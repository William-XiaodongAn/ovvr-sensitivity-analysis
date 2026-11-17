# 1D: test3(none) (BCL 825 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl825_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.5 ms after the stimulus, dV/dt_max 278 mV/ms, APD30/50/80/90 247.5, 271.7, 290.1, 296.2 ms. 0D cell: activation 0.9 ms, APD90 297.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.7, 73.73, 37.61, 26.17, 14.66 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 741 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 330 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 155 | C_CaL -0.91, C_to +0.29, C_NaK +0.20 | 1.271 |
| v3 | 66.5 | C_to -0.59, C_K1 +0.42, C_NaCa -0.39 | 0.475 |
| v4 | 55.8 | C_to +0.63, C_K1 +0.54, C_NaCa -0.43 | 0.255 |
| v5 | 32.2 | C_Ks +0.75, C_pK -0.44, C_Kr +0.32 | 0.544 |
| v6 | 21.2 | C_pK +0.64, C_NaK +0.48, C_CaL +0.34 | 0.106 |
| v7 | 18.5 | C_NaCa +0.54, C_Kr +0.50, C_K1 +0.42 | 0.095 |
| v8 | 6.86 | C_Kr -0.56, C_NaCa +0.52, C_K1 +0.44 | 0.089 |
| v9 | 5.09 | C_Ks +0.50, C_Kr -0.48, C_NaK -0.47 | 0.053 |
| v10 | 1.82 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.35 | 0.050 |
| v11 | 0.0696 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.054 |
| v12 | 0.0104 | C_bNa -0.94, C_bCa +0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.70 |
| C_CaL | 0.94 | 0.92 |
| C_Ks | 0.84 | 0.81 |
| C_pK | 0.51 | 0.48 |
| C_NaK | 0.42 | 0.42 |
| C_Kr | 0.45 | 0.44 |
| C_NaCa | 0.61 | 0.43 |
| C_K1 | 0.70 | 0.44 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 651 | C_Na +1.00 | 0.516 | 0.512 |
| v1 | 165 | C_CaL +0.81, C_to -0.53, C_NaK -0.16 | 1.161 | 1.109 |
| v2 | 84.1 | C_to -0.76, C_CaL -0.33, C_Ks +0.32 | 0.692 | 0.660 |
| v3 | 58.6 | C_K1 -0.69, C_NaCa +0.56, C_Kr -0.23 | 0.158 | 0.153 |
| v4 | 32.8 | C_Ks -0.74, C_pK +0.54, C_Kr -0.30 | 0.536 | 0.535 |
| v5 | 18.6 | C_NaCa -0.55, C_Kr -0.48, C_K1 -0.47 | 0.105 | 0.127 |
| v6 | 12.9 | C_pK -0.67, C_CaL -0.41, C_K1 +0.31 | 0.050 | 0.062 |
| v7 | 6.96 | C_Kr -0.57, C_NaCa +0.48, C_K1 +0.40 | 0.096 | 0.088 |
| v8 | 5.73 | C_NaK -0.56, C_Ks +0.46, C_Kr -0.42 | 0.055 | 0.065 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.40, C_pCa -0.34 | 0.048 | 0.053 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.045 | 0.050 |
| v11 | 0.0109 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.82 | 0.82 | 0.82 | 0.82 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.36 | 0.36 | 0.36 | 0.36 |
| C_NaCa | 0.22 | 0.22 | 0.22 | 0.22 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

