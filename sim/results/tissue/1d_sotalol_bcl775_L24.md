# 1D: Sotalol I (BCL 775 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl775_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.3 ms after the stimulus, dV/dt_max 290 mV/ms, APD30/50/80/90 242.7, 268.7, 289.0, 295.3 ms. 0D cell: activation 0.9 ms, APD90 296.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 248.6, 65.34, 33.9, 23.4, 12.62 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 765 | C_Na +0.92, D -0.39 | 0.484 |
| v1 | 338 | D +0.92, C_Na +0.39 | 0.139 |
| v2 | 130 | C_CaL -0.88, C_to +0.37, C_NaK +0.20 | 1.130 |
| v3 | 59.6 | C_to -0.58, C_K1 +0.46, C_NaK +0.40 | 0.532 |
| v4 | 49.5 | C_K1 +0.62, C_to +0.57, C_NaCa -0.37 | 0.279 |
| v5 | 27.4 | C_Ks +0.78, C_pK -0.42, C_to +0.29 | 0.503 |
| v6 | 18.4 | C_K1 -0.52, C_NaK +0.49, C_NaCa -0.48 | 0.150 |
| v7 | 15 | C_pK -0.74, C_NaCa -0.40, C_Kr -0.29 | 0.032 |
| v8 | 4.75 | C_Kr -0.62, C_NaCa +0.52, C_NaK +0.42 | 0.070 |
| v9 | 3.73 | C_Kr -0.59, C_Ks +0.46, C_NaK -0.46 | 0.038 |
| v10 | 1.8 | C_bCa +0.80, C_pCa +0.35, C_NaK +0.32 | 0.050 |
| v11 | 0.0811 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.044 |
| v12 | 0.00808 | C_bNa -0.94, C_bCa +0.34 | 0.022 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.75 |
| C_CaL | 0.93 | 0.91 |
| C_Ks | 0.88 | 0.85 |
| C_pK | 0.49 | 0.46 |
| C_NaK | 0.45 | 0.45 |
| C_Kr | 0.33 | 0.33 |
| C_NaCa | 0.52 | 0.36 |
| C_K1 | 0.78 | 0.47 |
| C_bCa | 0.15 | 0.13 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 671 | C_Na +1.00 | 0.549 | 0.509 |
| v1 | 146 | C_CaL +0.73, C_to -0.64 | 0.958 | 0.898 |
| v2 | 75.8 | C_to -0.69, C_CaL -0.44, C_NaK +0.35 | 0.770 | 0.744 |
| v3 | 52.3 | C_K1 +0.77, C_NaCa -0.47, C_CaL +0.22 | 0.172 | 0.173 |
| v4 | 28.2 | C_Ks -0.80, C_pK +0.47, C_Kr -0.24 | 0.509 | 0.515 |
| v5 | 17.4 | C_NaCa +0.62, C_K1 +0.53, C_NaK -0.37 | 0.114 | 0.133 |
| v6 | 14 | C_pK -0.79, C_CaL -0.40, C_Ks -0.24 | 0.034 | 0.042 |
| v7 | 4.95 | C_Kr -0.77, C_NaCa +0.40, C_K1 +0.29 | 0.074 | 0.066 |
| v8 | 4.14 | C_NaK -0.60, C_NaCa -0.43, C_Kr -0.38 | 0.058 | 0.062 |
| v9 | 1.25 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.050 | 0.058 |
| v10 | 0.153 | C_pCa +0.93, C_bCa -0.24, C_NaK -0.21 | 0.043 | 0.046 |
| v11 | 0.00884 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.52 | 0.52 | 0.52 | 0.52 |
| C_NaK | 0.38 | 0.38 | 0.38 | 0.38 |
| C_Kr | 0.28 | 0.28 | 0.28 | 0.28 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

