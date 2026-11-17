# 1D: Sotalol I (BCL 1000 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1000_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.9 ms after the stimulus, dV/dt_max 302 mV/ms, APD30/50/80/90 248.7, 274.7, 294.8, 300.9 ms. 0D cell: activation 1.0 ms, APD90 301.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 254.4, 68.52, 35.15, 21.97, 13.69 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 784 | C_Na +0.92, D -0.38 | 0.479 |
| v1 | 347 | D +0.92, C_Na +0.38 | 0.133 |
| v2 | 138 | C_CaL -0.88, C_to +0.39, C_NaK +0.17 | 1.039 |
| v3 | 60.9 | C_to -0.72, C_Ks +0.40, C_NaK +0.35 | 0.588 |
| v4 | 48 | C_K1 +0.77, C_NaCa -0.40, C_to +0.35 | 0.147 |
| v5 | 29.5 | C_Ks +0.77, C_pK -0.48, C_to +0.26 | 0.547 |
| v6 | 17.5 | C_NaCa -0.51, C_NaK +0.49, C_K1 -0.48 | 0.126 |
| v7 | 15.2 | C_pK -0.72, C_NaCa -0.38, C_CaL -0.32 | 0.039 |
| v8 | 4.39 | C_Kr -0.78, C_NaCa +0.43, C_K1 +0.30 | 0.051 |
| v9 | 3.62 | C_NaK -0.59, C_NaCa -0.44, C_Ks +0.39 | 0.056 |
| v10 | 1.65 | C_bCa +0.80, C_NaK +0.35, C_pCa +0.33 | 0.053 |
| v11 | 0.0941 | C_pCa -0.94, C_bCa +0.23, C_NaK +0.21 | 0.038 |
| v12 | 0.00754 | C_bNa -0.93, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.54 | 0.54 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.28 | 0.28 |
| C_NaCa | 0.20 | 0.20 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 691 | C_Na +1.00 | 0.551 | 0.503 |
| v1 | 153 | C_CaL +0.74, C_to -0.63 | 0.903 | 0.844 |
| v2 | 78.6 | C_to -0.71, C_CaL -0.45, C_Ks +0.36 | 0.749 | 0.703 |
| v3 | 49.1 | C_K1 +0.80, C_NaCa -0.42, C_NaK +0.22 | 0.164 | 0.169 |
| v4 | 30.6 | C_Ks -0.80, C_pK +0.49, C_Kr -0.19 | 0.554 | 0.566 |
| v5 | 16.9 | C_NaCa +0.63, C_K1 +0.48, C_NaK -0.41 | 0.103 | 0.121 |
| v6 | 15.5 | C_pK -0.78, C_CaL -0.41, C_Ks -0.28 | 0.026 | 0.022 |
| v7 | 4.84 | C_Kr -0.86, C_K1 +0.31, C_Ks +0.26 | 0.051 | 0.030 |
| v8 | 3.68 | C_NaK -0.63, C_NaCa -0.56, C_bCa +0.34 | 0.066 | 0.060 |
| v9 | 1.21 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.32 | 0.051 | 0.054 |
| v10 | 0.149 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.035 | 0.038 |
| v11 | 0.00847 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.074 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.55 | 0.55 | 0.55 | 0.55 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.23 | 0.23 | 0.23 | 0.23 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

