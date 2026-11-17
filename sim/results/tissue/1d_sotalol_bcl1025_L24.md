# 1D: Sotalol I (BCL 1025 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1025_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.8 ms after the stimulus, dV/dt_max 302 mV/ms, APD30/50/80/90 249.1, 275.0, 295.2, 301.2 ms. 0D cell: activation 1.0 ms, APD90 301.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255.8, 68.77, 35.25, 21.88, 13.75 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 786 | C_Na +0.92, D -0.38 | 0.477 |
| v1 | 348 | D +0.92, C_Na +0.38 | 0.123 |
| v2 | 139 | C_CaL -0.88, C_to +0.39, C_NaK +0.17 | 0.986 |
| v3 | 61.1 | C_to -0.73, C_Ks +0.41, C_NaK +0.35 | 0.588 |
| v4 | 47.8 | C_K1 +0.77, C_NaCa -0.40, C_to +0.34 | 0.143 |
| v5 | 29.6 | C_Ks +0.77, C_pK -0.49, C_to +0.26 | 0.552 |
| v6 | 17.5 | C_NaCa -0.52, C_NaK +0.49, C_K1 -0.48 | 0.119 |
| v7 | 15.2 | C_pK -0.71, C_NaCa -0.38, C_CaL -0.32 | 0.032 |
| v8 | 4.38 | C_Kr -0.79, C_NaCa +0.42, C_K1 +0.30 | 0.038 |
| v9 | 3.61 | C_NaK -0.59, C_NaCa -0.46, C_Ks +0.38 | 0.052 |
| v10 | 1.64 | C_bCa +0.80, C_NaK +0.35, C_pCa +0.33 | 0.057 |
| v11 | 0.0949 | C_pCa -0.94, C_bCa +0.22, C_NaK +0.21 | 0.041 |
| v12 | 0.0075 | C_bNa -0.93, C_bCa +0.35 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.27 | 0.27 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.27 | 0.27 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 693 | C_Na +1.00 | 0.552 | 0.501 |
| v1 | 154 | C_CaL +0.74, C_to -0.63 | 0.898 | 0.841 |
| v2 | 78.8 | C_to -0.71, C_CaL -0.45, C_Ks +0.36 | 0.746 | 0.711 |
| v3 | 48.9 | C_K1 +0.81, C_NaCa -0.42, C_NaK +0.22 | 0.167 | 0.167 |
| v4 | 30.8 | C_Ks -0.80, C_pK +0.49, C_Kr -0.19 | 0.555 | 0.569 |
| v5 | 16.8 | C_NaCa +0.63, C_K1 +0.48, C_NaK -0.41 | 0.104 | 0.122 |
| v6 | 15.6 | C_pK -0.78, C_CaL -0.40, C_Ks -0.28 | 0.027 | 0.030 |
| v7 | 4.84 | C_Kr -0.86, C_K1 +0.31, C_Ks +0.27 | 0.052 | 0.026 |
| v8 | 3.65 | C_NaK -0.63, C_NaCa -0.57, C_bCa +0.35 | 0.064 | 0.053 |
| v9 | 1.21 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.32 | 0.051 | 0.050 |
| v10 | 0.148 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.034 | 0.043 |
| v11 | 0.00847 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.55 | 0.55 | 0.55 | 0.55 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.23 | 0.23 | 0.23 | 0.23 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

