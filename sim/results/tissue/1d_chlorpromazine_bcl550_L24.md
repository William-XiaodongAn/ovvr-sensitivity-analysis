# 1D: Chloropromazine I (BCL 550 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl550_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.2 ms after the stimulus, dV/dt_max 242 mV/ms, APD30/50/80/90 229.2, 253.3, 272.3, 279.0 ms. 0D cell: activation 0.9 ms, APD90 280.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 234.8, 65.32, 35.3, 28.5, 12.01 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 695 | C_Na +0.92, D -0.40 | 0.495 |
| v1 | 307 | D +0.91, C_Na +0.40 | 0.150 |
| v2 | 135 | C_CaL -0.91, C_to +0.25, C_NaK +0.25 | 1.397 |
| v3 | 72.5 | C_NaCa -0.63, C_K1 +0.61, C_NaK +0.33 | 0.317 |
| v4 | 48.5 | C_to +0.83, C_Ks -0.35, C_K1 +0.25 | 0.384 |
| v5 | 27.2 | C_Ks -0.69, C_Kr -0.44, C_to -0.37 | 0.392 |
| v6 | 20.4 | C_NaK -0.56, C_K1 +0.50, C_pK -0.33 | 0.148 |
| v7 | 16.3 | C_pK +0.74, C_NaCa +0.41, C_Kr +0.32 | 0.049 |
| v8 | 7.17 | C_Kr +0.54, C_NaCa -0.49, C_K1 -0.44 | 0.116 |
| v9 | 4.22 | C_Ks +0.57, C_Kr -0.48, C_NaK -0.40 | 0.047 |
| v10 | 1.81 | C_bCa +0.80, C_pCa +0.38, C_NaK +0.28 | 0.040 |
| v11 | 0.0791 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.049 |
| v12 | 0.0101 | C_bNa +0.94, C_bCa -0.33 | 0.016 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.95 |
| C_CaL | 0.96 | 0.95 |
| C_Ks | 0.79 | 0.78 |
| C_pK | 0.32 | 0.32 |
| C_NaK | 0.49 | 0.36 |
| C_Kr | 0.52 | 0.46 |
| C_NaCa | 0.69 | 0.28 |
| C_K1 | 0.66 | 0.26 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 603 | C_Na +1.00 | 0.520 | 0.524 |
| v1 | 146 | C_CaL +0.79, C_to -0.54, C_NaK -0.19 | 1.223 | 1.186 |
| v2 | 78.9 | C_to -0.59, C_NaCa -0.41, C_NaK +0.41 | 0.706 | 0.678 |
| v3 | 63.7 | C_K1 -0.55, C_to -0.51, C_NaCa +0.50 | 0.424 | 0.414 |
| v4 | 26.9 | C_Ks -0.71, C_Kr -0.46, C_pK +0.43 | 0.389 | 0.399 |
| v5 | 18.2 | C_K1 -0.56, C_NaCa -0.49, C_Kr -0.39 | 0.078 | 0.078 |
| v6 | 10.9 | C_pK -0.74, C_CaL -0.37, C_Kr -0.35 | 0.086 | 0.086 |
| v7 | 7.12 | C_NaK +0.52, C_NaCa +0.50, C_Kr -0.45 | 0.116 | 0.109 |
| v8 | 5.13 | C_Ks +0.56, C_Kr -0.48, C_NaK -0.47 | 0.037 | 0.044 |
| v9 | 1.07 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.34 | 0.043 | 0.045 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.051 | 0.051 |
| v11 | 0.0102 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.089 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.90 | 0.90 | 0.90 | 0.90 |
| C_Ks | 0.78 | 0.78 | 0.78 | 0.78 |
| C_pK | 0.48 | 0.48 | 0.48 | 0.48 |
| C_NaK | 0.45 | 0.45 | 0.45 | 0.45 |
| C_Kr | 0.53 | 0.53 | 0.53 | 0.53 |
| C_NaCa | 0.68 | 0.68 | 0.68 | 0.68 |
| C_K1 | 0.67 | 0.67 | 0.67 | 0.67 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

