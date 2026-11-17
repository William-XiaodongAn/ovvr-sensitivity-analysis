# 1D: test3(none) (BCL 450 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl450_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 200.0 ms after the stimulus, dV/dt_max 214 mV/ms, APD30/50/80/90 211.5, 234.4, 253.0, 259.6 ms. 0D cell: activation 1.0 ms, APD90 262.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 232.7, 59.32, 35.36, 27.14, 10.87 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 655 | C_Na +0.91, D -0.42 | 0.505 |
| v1 | 287 | D +0.91, C_Na +0.42 | 0.166 |
| v2 | 122 | C_CaL -0.91, C_NaK +0.28, C_to +0.22 | 1.439 |
| v3 | 77.2 | C_NaCa +0.66, C_K1 -0.61, C_NaK -0.30 | 0.323 |
| v4 | 40.9 | C_to +0.82, C_Ks -0.39, C_NaK -0.26 | 0.384 |
| v5 | 24.8 | C_Ks +0.57, C_Kr +0.53, C_to +0.45 | 0.304 |
| v6 | 20.2 | C_K1 +0.55, C_NaK -0.54, C_Kr +0.37 | 0.108 |
| v7 | 13.5 | C_pK -0.76, C_NaCa -0.37, C_Ks +0.32 | 0.072 |
| v8 | 6.89 | C_Kr +0.59, C_K1 -0.46, C_NaCa -0.44 | 0.142 |
| v9 | 3.34 | C_Ks +0.59, C_pK +0.48, C_NaK -0.42 | 0.047 |
| v10 | 1.62 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.28 | 0.041 |
| v11 | 0.0775 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.058 |
| v12 | 0.0082 | C_bNa +0.94, C_bCa -0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.85 |
| C_CaL | 0.97 | 0.91 |
| C_Ks | 0.71 | 0.42 |
| C_pK | 0.20 | 0.15 |
| C_NaK | 0.51 | 0.38 |
| C_Kr | 0.60 | 0.21 |
| C_NaCa | 0.73 | 0.14 |
| C_K1 | 0.64 | 0.21 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.01 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 558 | C_Na +1.00 | 0.523 | 0.541 |
| v1 | 133 | C_CaL -0.79, C_to +0.54, C_NaK +0.21 | 1.238 | 1.217 |
| v2 | 79 | C_NaCa -0.58, C_K1 +0.53, C_NaK +0.38 | 0.618 | 0.616 |
| v3 | 60.7 | C_to -0.68, C_K1 -0.39, C_CaL -0.38 | 0.568 | 0.564 |
| v4 | 24.3 | C_Kr -0.61, C_Ks -0.59, C_NaCa -0.31 | 0.286 | 0.304 |
| v5 | 17.3 | C_K1 -0.57, C_NaCa -0.43, C_Ks +0.41 | 0.045 | 0.052 |
| v6 | 9.05 | C_pK -0.75, C_Kr -0.41, C_K1 +0.32 | 0.117 | 0.115 |
| v7 | 6.55 | C_NaK -0.52, C_NaCa -0.46, C_Kr +0.43 | 0.097 | 0.098 |
| v8 | 4.35 | C_Ks +0.57, C_NaK -0.52, C_pK +0.42 | 0.040 | 0.060 |
| v9 | 1.03 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.28 | 0.049 | 0.045 |
| v10 | 0.131 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.20 | 0.057 | 0.061 |
| v11 | 0.00845 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.089 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.90 | 0.88 | 0.90 | 0.88 |
| C_Ks | 0.67 | 0.33 | 0.67 | 0.33 |
| C_pK | 0.34 | 0.17 | 0.34 | 0.17 |
| C_NaK | 0.48 | 0.47 | 0.48 | 0.47 |
| C_Kr | 0.66 | 0.26 | 0.66 | 0.26 |
| C_NaCa | 0.74 | 0.67 | 0.74 | 0.67 |
| C_K1 | 0.67 | 0.65 | 0.67 | 0.65 |
| C_bCa | 0.14 | 0.12 | 0.14 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

