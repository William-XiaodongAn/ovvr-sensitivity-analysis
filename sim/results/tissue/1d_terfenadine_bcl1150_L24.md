# 1D: Terfenadine I (BCL 1150 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1150_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.8 ms after the stimulus, dV/dt_max 297 mV/ms, APD30/50/80/90 264.1, 291.7, 312.6, 319.0 ms. 0D cell: activation 0.9 ms, APD90 319.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.8, 77.41, 39.83, 22.88, 17.21 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 770 | C_Na +0.92, D -0.38 | 0.481 |
| v1 | 343 | D +0.92, C_Na +0.38 | 0.137 |
| v2 | 164 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.033 |
| v3 | 69.7 | C_to -0.79, C_Ks +0.43, C_NaK +0.28 | 0.542 |
| v4 | 50.8 | C_K1 +0.77, C_NaCa -0.45, C_to +0.26 | 0.171 |
| v5 | 37.4 | C_Ks +0.77, C_pK -0.54, C_to +0.23 | 0.612 |
| v6 | 21.3 | C_pK +0.67, C_CaL +0.39, C_to +0.38 | 0.049 |
| v7 | 16.6 | C_NaCa +0.63, C_K1 +0.46, C_Kr +0.34 | 0.130 |
| v8 | 4.78 | C_Kr -0.69, C_NaCa +0.49, C_NaK +0.36 | 0.056 |
| v9 | 4.14 | C_Kr -0.56, C_NaK -0.53, C_Ks +0.36 | 0.051 |
| v10 | 1.66 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.36 | 0.051 |
| v11 | 0.08 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.042 |
| v12 | 0.00751 | C_bNa -0.94, C_bCa +0.35 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.18 | 0.18 |
| C_NaCa | 0.16 | 0.16 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 680 | C_Na +1.00 | 0.530 | 0.505 |
| v1 | 173 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.958 | 0.896 |
| v2 | 89.1 | C_to -0.77, C_Ks +0.38, C_CaL -0.34 | 0.668 | 0.623 |
| v3 | 51.2 | C_K1 +0.78, C_NaCa -0.45, C_NaK +0.24 | 0.216 | 0.209 |
| v4 | 38.5 | C_Ks -0.77, C_pK +0.57, C_K1 +0.18 | 0.606 | 0.611 |
| v5 | 16.6 | C_NaCa +0.64, C_K1 +0.48, C_NaK -0.36 | 0.127 | 0.139 |
| v6 | 14.5 | C_pK -0.69, C_CaL -0.45, C_Ks -0.35 | 0.025 | 0.025 |
| v7 | 4.95 | C_Kr -0.84, C_NaCa +0.31, C_K1 +0.30 | 0.051 | 0.048 |
| v8 | 4.41 | C_NaK -0.65, C_NaCa -0.52, C_bCa +0.33 | 0.080 | 0.074 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.32 | 0.050 | 0.054 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.036 | 0.037 |
| v11 | 0.00876 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.012 |
| v12 | -0 | D +1.00 | 0.000 | 0.070 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.15 | 0.15 | 0.15 | 0.15 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

