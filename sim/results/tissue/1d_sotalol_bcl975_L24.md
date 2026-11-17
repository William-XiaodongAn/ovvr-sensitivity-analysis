# 1D: Sotalol I (BCL 975 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl975_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.2 ms after the stimulus, dV/dt_max 301 mV/ms, APD30/50/80/90 248.2, 274.1, 294.3, 300.4 ms. 0D cell: activation 0.9 ms, APD90 301.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 253.2, 68.2, 35.02, 22.12, 13.58 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 782 | C_Na +0.92, D -0.38 | 0.480 |
| v1 | 346 | D +0.92, C_Na +0.38 | 0.128 |
| v2 | 138 | C_CaL -0.88, C_to +0.39, C_NaK +0.17 | 1.047 |
| v3 | 60.7 | C_to -0.72, C_Ks +0.40, C_NaK +0.36 | 0.590 |
| v4 | 48.3 | C_K1 +0.76, C_NaCa -0.41, C_to +0.37 | 0.150 |
| v5 | 29.3 | C_Ks +0.78, C_pK -0.48, C_to +0.26 | 0.539 |
| v6 | 17.7 | C_NaCa -0.51, C_NaK +0.49, C_K1 -0.48 | 0.133 |
| v7 | 15.2 | C_pK -0.72, C_NaCa -0.39, C_CaL -0.31 | 0.038 |
| v8 | 4.43 | C_Kr -0.76, C_NaCa +0.44, C_K1 +0.29 | 0.049 |
| v9 | 3.65 | C_NaK -0.57, C_NaCa -0.42, C_Ks +0.40 | 0.052 |
| v10 | 1.67 | C_bCa +0.80, C_NaK +0.34, C_pCa +0.33 | 0.060 |
| v11 | 0.0928 | C_pCa -0.93, C_bCa +0.23, C_NaK +0.21 | 0.038 |
| v12 | 0.0076 | C_bNa -0.93, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.28 | 0.28 |
| C_NaCa | 0.21 | 0.21 |
| C_K1 | 0.29 | 0.29 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 688 | C_Na +1.00 | 0.551 | 0.507 |
| v1 | 153 | C_CaL +0.74, C_to -0.63 | 0.910 | 0.851 |
| v2 | 78.3 | C_to -0.70, C_CaL -0.45, C_Ks +0.35 | 0.751 | 0.705 |
| v3 | 49.5 | C_K1 +0.80, C_NaCa -0.43, C_NaK +0.22 | 0.159 | 0.160 |
| v4 | 30.4 | C_Ks -0.80, C_pK +0.49, C_Kr -0.20 | 0.551 | 0.554 |
| v5 | 16.9 | C_NaCa +0.63, C_K1 +0.49, C_NaK -0.40 | 0.104 | 0.119 |
| v6 | 15.3 | C_pK -0.78, C_CaL -0.41, C_Ks -0.27 | 0.025 | 0.020 |
| v7 | 4.84 | C_Kr -0.86, C_K1 +0.31, C_NaCa +0.27 | 0.052 | 0.037 |
| v8 | 3.75 | C_NaK -0.63, C_NaCa -0.55, C_bCa +0.34 | 0.067 | 0.064 |
| v9 | 1.22 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.32 | 0.051 | 0.051 |
| v10 | 0.15 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.21 | 0.036 | 0.038 |
| v11 | 0.0085 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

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
| C_Kr | 0.24 | 0.24 | 0.24 | 0.24 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

