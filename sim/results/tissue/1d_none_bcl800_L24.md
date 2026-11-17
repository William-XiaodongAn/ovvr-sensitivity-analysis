# 1D: test3(none) (BCL 800 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl800_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.0 ms after the stimulus, dV/dt_max 276 mV/ms, APD30/50/80/90 246.5, 270.7, 289.2, 295.3 ms. 0D cell: activation 0.9 ms, APD90 296.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 240.8, 73.24, 37.42, 26.45, 14.5 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 738 | C_Na +0.92, D -0.39 | 0.490 |
| v1 | 328 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 154 | C_CaL -0.91, C_to +0.29, C_NaK +0.20 | 1.287 |
| v3 | 66.7 | C_to -0.54, C_K1 +0.46, C_NaCa -0.43 | 0.458 |
| v4 | 55.8 | C_to +0.67, C_K1 +0.50, C_NaCa -0.41 | 0.281 |
| v5 | 31.8 | C_Ks +0.75, C_pK -0.43, C_Kr +0.33 | 0.535 |
| v6 | 21.2 | C_pK +0.63, C_NaK +0.50, C_CaL +0.33 | 0.114 |
| v7 | 18.4 | C_NaCa +0.53, C_Kr +0.50, C_pK +0.44 | 0.090 |
| v8 | 6.94 | C_Kr -0.54, C_NaCa +0.53, C_K1 +0.44 | 0.098 |
| v9 | 5.09 | C_Ks +0.51, C_Kr -0.50, C_NaK -0.45 | 0.049 |
| v10 | 1.83 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.34 | 0.052 |
| v11 | 0.0699 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.049 |
| v12 | 0.0106 | C_bNa -0.94, C_bCa +0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.67 |
| C_CaL | 0.94 | 0.92 |
| C_Ks | 0.84 | 0.81 |
| C_pK | 0.50 | 0.46 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.45 | 0.45 |
| C_NaCa | 0.62 | 0.47 |
| C_K1 | 0.69 | 0.47 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 647 | C_Na +1.00 | 0.516 | 0.513 |
| v1 | 164 | C_CaL +0.81, C_to -0.53, C_NaK -0.16 | 1.171 | 1.114 |
| v2 | 83.7 | C_to -0.76, C_NaK +0.33, C_CaL -0.32 | 0.692 | 0.666 |
| v3 | 59.2 | C_K1 -0.68, C_NaCa +0.57, C_to -0.24 | 0.163 | 0.153 |
| v4 | 32.4 | C_Ks -0.74, C_pK +0.53, C_Kr -0.31 | 0.530 | 0.533 |
| v5 | 18.6 | C_NaCa -0.55, C_Kr -0.48, C_K1 -0.48 | 0.104 | 0.121 |
| v6 | 12.8 | C_pK -0.68, C_CaL -0.41, C_K1 +0.31 | 0.051 | 0.063 |
| v7 | 7.01 | C_Kr -0.55, C_NaCa +0.49, C_NaK +0.41 | 0.097 | 0.091 |
| v8 | 5.76 | C_NaK -0.54, C_Ks +0.48, C_Kr -0.45 | 0.050 | 0.069 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.40, C_pCa -0.34 | 0.048 | 0.048 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.046 | 0.047 |
| v11 | 0.011 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.37 | 0.37 | 0.37 | 0.37 |
| C_NaCa | 0.23 | 0.23 | 0.23 | 0.23 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

