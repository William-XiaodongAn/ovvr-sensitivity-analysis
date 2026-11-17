# 1D: Sotalol I (BCL 875 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl875_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.2 ms after the stimulus, dV/dt_max 293 mV/ms, APD30/50/80/90 245.9, 271.8, 292.1, 298.3 ms. 0D cell: activation 0.9 ms, APD90 299.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 251.4, 66.95, 34.52, 22.72, 13.15 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 773 | C_Na +0.92, D -0.39 | 0.478 |
| v1 | 342 | D +0.92, C_Na +0.39 | 0.128 |
| v2 | 134 | C_CaL -0.88, C_to +0.38, C_NaK +0.19 | 1.102 |
| v3 | 60 | C_to -0.67, C_NaK +0.38, C_Ks +0.37 | 0.555 |
| v4 | 49.1 | C_K1 +0.71, C_to +0.45, C_NaCa -0.40 | 0.197 |
| v5 | 28.5 | C_Ks +0.78, C_pK -0.45, C_to +0.28 | 0.536 |
| v6 | 18.1 | C_K1 -0.50, C_NaK +0.49, C_NaCa -0.49 | 0.139 |
| v7 | 15.2 | C_pK -0.73, C_NaCa -0.40, C_Kr -0.30 | 0.046 |
| v8 | 4.57 | C_Kr -0.69, C_NaCa +0.50, C_NaK +0.36 | 0.056 |
| v9 | 3.72 | C_NaK -0.51, C_Kr -0.51, C_Ks +0.43 | 0.048 |
| v10 | 1.75 | C_bCa +0.80, C_pCa +0.34, C_NaK +0.33 | 0.060 |
| v11 | 0.087 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.047 |
| v12 | 0.00783 | C_bNa -0.94, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.82 | 0.82 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.87 | 0.87 |
| C_pK | 0.50 | 0.50 |
| C_NaK | 0.42 | 0.42 |
| C_Kr | 0.30 | 0.30 |
| C_NaCa | 0.28 | 0.28 |
| C_K1 | 0.36 | 0.36 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 681 | C_Na +1.00 | 0.550 | 0.502 |
| v1 | 150 | C_CaL +0.74, C_to -0.64 | 0.936 | 0.879 |
| v2 | 77.2 | C_to -0.70, C_CaL -0.45, C_Ks +0.35 | 0.760 | 0.740 |
| v3 | 50.8 | C_K1 +0.79, C_NaCa -0.45, C_NaK +0.21 | 0.161 | 0.152 |
| v4 | 29.4 | C_Ks -0.80, C_pK +0.48, C_Kr -0.22 | 0.534 | 0.545 |
| v5 | 17.2 | C_NaCa +0.63, C_K1 +0.51, C_NaK -0.38 | 0.109 | 0.133 |
| v6 | 14.6 | C_pK -0.78, C_CaL -0.41, C_Ks -0.26 | 0.026 | 0.032 |
| v7 | 4.88 | C_Kr -0.83, C_NaCa +0.33, C_K1 +0.30 | 0.062 | 0.039 |
| v8 | 3.97 | C_NaK -0.63, C_NaCa -0.50, C_Ks +0.32 | 0.066 | 0.056 |
| v9 | 1.24 | C_bCa -0.77, C_NaK -0.43, C_pCa -0.33 | 0.051 | 0.060 |
| v10 | 0.152 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.21 | 0.040 | 0.046 |
| v11 | 0.00866 | C_bNa -0.93, C_bCa +0.35 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.092 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.54 | 0.54 | 0.54 | 0.54 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

