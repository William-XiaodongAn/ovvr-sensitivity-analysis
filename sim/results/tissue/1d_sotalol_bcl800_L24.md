# 1D: Sotalol I (BCL 800 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl800_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.0 ms after the stimulus, dV/dt_max 291 mV/ms, APD30/50/80/90 243.7, 269.6, 289.9, 296.2 ms. 0D cell: activation 0.9 ms, APD90 297.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 249.3, 65.78, 34.07, 23.23, 12.76 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 767 | C_Na +0.92, D -0.39 | 0.483 |
| v1 | 339 | D +0.92, C_Na +0.39 | 0.134 |
| v2 | 131 | C_CaL -0.88, C_to +0.37, C_NaK +0.20 | 1.121 |
| v3 | 59.6 | C_to -0.61, C_K1 +0.43, C_NaK +0.39 | 0.538 |
| v4 | 49.5 | C_K1 +0.65, C_to +0.54, C_NaCa -0.38 | 0.254 |
| v5 | 27.7 | C_Ks +0.78, C_pK -0.43, C_to +0.29 | 0.513 |
| v6 | 18.4 | C_K1 -0.52, C_NaK +0.49, C_NaCa -0.48 | 0.148 |
| v7 | 15.1 | C_pK -0.74, C_NaCa -0.40, C_Kr -0.30 | 0.035 |
| v8 | 4.71 | C_Kr -0.63, C_NaCa +0.52, C_NaK +0.41 | 0.071 |
| v9 | 3.73 | C_Kr -0.57, C_NaK -0.47, C_Ks +0.45 | 0.037 |
| v10 | 1.79 | C_bCa +0.80, C_pCa +0.35, C_NaK +0.32 | 0.054 |
| v11 | 0.0824 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.048 |
| v12 | 0.00802 | C_bNa -0.94, C_bCa +0.34 | 0.021 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.77 |
| C_CaL | 0.93 | 0.90 |
| C_Ks | 0.89 | 0.86 |
| C_pK | 0.50 | 0.47 |
| C_NaK | 0.45 | 0.44 |
| C_Kr | 0.33 | 0.32 |
| C_NaCa | 0.51 | 0.34 |
| C_K1 | 0.78 | 0.44 |
| C_bCa | 0.15 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 674 | C_Na +1.00 | 0.549 | 0.509 |
| v1 | 147 | C_CaL +0.73, C_to -0.64 | 0.954 | 0.890 |
| v2 | 76.2 | C_to -0.69, C_CaL -0.44, C_NaK +0.35 | 0.768 | 0.737 |
| v3 | 52 | C_K1 +0.77, C_NaCa -0.47, C_CaL +0.22 | 0.168 | 0.172 |
| v4 | 28.6 | C_Ks -0.80, C_pK +0.47, C_Kr -0.23 | 0.516 | 0.525 |
| v5 | 17.3 | C_NaCa +0.62, C_K1 +0.53, C_NaK -0.37 | 0.113 | 0.130 |
| v6 | 14.1 | C_pK -0.79, C_CaL -0.40, C_Ks -0.25 | 0.032 | 0.038 |
| v7 | 4.93 | C_Kr -0.79, C_NaCa +0.38, C_K1 +0.29 | 0.071 | 0.059 |
| v8 | 4.11 | C_NaK -0.61, C_NaCa -0.45, C_Ks +0.36 | 0.060 | 0.070 |
| v9 | 1.25 | C_bCa -0.77, C_NaK -0.42, C_pCa -0.34 | 0.050 | 0.050 |
| v10 | 0.153 | C_pCa +0.93, C_bCa -0.24, C_NaK -0.21 | 0.043 | 0.042 |
| v11 | 0.0088 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.071 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.53 | 0.53 | 0.53 | 0.53 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.27 | 0.27 | 0.27 | 0.27 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

