# 1D: test3(none) (BCL 975 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl975_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.6 ms after the stimulus, dV/dt_max 287 mV/ms, APD30/50/80/90 251.8, 276.0, 294.1, 299.9 ms. 0D cell: activation 0.9 ms, APD90 300.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.3, 75.9, 38.48, 24.48, 15.5 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 755 | C_Na +0.92, D -0.38 | 0.486 |
| v1 | 336 | D +0.92, C_Na +0.38 | 0.147 |
| v2 | 160 | C_CaL -0.90, C_to +0.31, C_NaK +0.18 | 1.194 |
| v3 | 67.1 | C_to -0.75, C_Ks +0.36, C_NaK +0.32 | 0.524 |
| v4 | 53.9 | C_K1 +0.67, C_NaCa -0.49, C_to +0.41 | 0.135 |
| v5 | 33.8 | C_Ks +0.75, C_pK -0.48, C_Kr +0.28 | 0.573 |
| v6 | 21.1 | C_pK +0.68, C_NaK +0.41, C_CaL +0.36 | 0.076 |
| v7 | 18.5 | C_NaCa +0.57, C_Kr +0.50, C_K1 +0.43 | 0.114 |
| v8 | 6.46 | C_Kr -0.65, C_NaCa +0.47, C_K1 +0.45 | 0.076 |
| v9 | 4.88 | C_NaK -0.56, C_Ks +0.44, C_NaCa -0.37 | 0.061 |
| v10 | 1.75 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.37 | 0.052 |
| v11 | 0.0719 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.048 |
| v12 | 0.00953 | C_bNa -0.94, C_bCa +0.34 | 0.022 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.84 | 0.84 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.85 | 0.85 |
| C_pK | 0.54 | 0.54 |
| C_NaK | 0.37 | 0.37 |
| C_Kr | 0.37 | 0.37 |
| C_NaCa | 0.27 | 0.27 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 664 | C_Na +1.00 | 0.519 | 0.509 |
| v1 | 170 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.104 | 1.048 |
| v2 | 86 | C_to -0.77, C_CaL -0.34, C_Ks +0.34 | 0.679 | 0.647 |
| v3 | 54.8 | C_K1 -0.72, C_NaCa +0.52, C_Kr -0.27 | 0.142 | 0.146 |
| v4 | 34.7 | C_Ks -0.75, C_pK +0.55, C_Kr -0.26 | 0.566 | 0.563 |
| v5 | 18.5 | C_NaCa +0.58, C_Kr +0.49, C_K1 +0.42 | 0.106 | 0.125 |
| v6 | 13.5 | C_pK -0.66, C_CaL -0.42, C_K1 +0.31 | 0.036 | 0.047 |
| v7 | 6.75 | C_Kr -0.69, C_K1 +0.43, C_NaCa +0.38 | 0.075 | 0.070 |
| v8 | 5.28 | C_NaK +0.64, C_NaCa +0.46, C_Ks -0.35 | 0.078 | 0.075 |
| v9 | 1.07 | C_bCa -0.78, C_NaK -0.43, C_pCa -0.33 | 0.050 | 0.056 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.042 | 0.041 |
| v11 | 0.0102 | C_bNa -0.94, C_bCa +0.35 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.31 | 0.31 | 0.31 | 0.31 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

