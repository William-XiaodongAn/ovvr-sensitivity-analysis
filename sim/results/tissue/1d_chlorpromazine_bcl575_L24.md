# 1D: Chloropromazine I (BCL 575 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl575_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 189.9 ms after the stimulus, dV/dt_max 249 mV/ms, APD30/50/80/90 232.1, 256.3, 275.4, 282.0 ms. 0D cell: activation 0.9 ms, APD90 283.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 235.2, 66.48, 35.48, 28.5, 12.32 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 702 | C_Na +0.92, D -0.40 | 0.496 |
| v1 | 311 | D +0.92, C_Na +0.40 | 0.151 |
| v2 | 138 | C_CaL -0.91, C_to +0.26, C_NaK +0.24 | 1.386 |
| v3 | 71.7 | C_NaCa -0.62, C_K1 +0.60, C_NaK +0.33 | 0.323 |
| v4 | 49.9 | C_to +0.83, C_Ks -0.34, C_K1 +0.26 | 0.385 |
| v5 | 27.7 | C_Ks -0.70, C_Kr -0.42, C_to -0.36 | 0.415 |
| v6 | 20.5 | C_NaK -0.56, C_K1 +0.49, C_pK -0.38 | 0.165 |
| v7 | 16.8 | C_pK +0.71, C_NaCa +0.43, C_Kr +0.36 | 0.047 |
| v8 | 7.2 | C_Kr +0.53, C_NaCa -0.50, C_K1 -0.44 | 0.119 |
| v9 | 4.4 | C_Ks +0.57, C_Kr -0.50, C_NaK -0.39 | 0.039 |
| v10 | 1.83 | C_bCa +0.80, C_pCa +0.38, C_NaK +0.29 | 0.040 |
| v11 | 0.0786 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.060 |
| v12 | 0.0104 | C_bNa -0.94, C_bCa +0.33 | 0.019 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.94 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.80 | 0.79 |
| C_pK | 0.34 | 0.34 |
| C_NaK | 0.48 | 0.34 |
| C_Kr | 0.51 | 0.44 |
| C_NaCa | 0.68 | 0.29 |
| C_K1 | 0.66 | 0.27 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 610 | C_Na +1.00 | 0.519 | 0.523 |
| v1 | 149 | C_CaL +0.80, C_to -0.54, C_NaK -0.19 | 1.222 | 1.173 |
| v2 | 79.3 | C_to -0.63, C_NaK +0.40, C_NaCa -0.37 | 0.709 | 0.685 |
| v3 | 63.8 | C_K1 -0.58, C_NaCa +0.53, C_to -0.47 | 0.384 | 0.376 |
| v4 | 27.6 | C_Ks -0.72, C_pK +0.45, C_Kr -0.43 | 0.412 | 0.417 |
| v5 | 18.3 | C_K1 -0.55, C_NaCa -0.50, C_Kr -0.41 | 0.085 | 0.096 |
| v6 | 11.2 | C_pK -0.73, C_CaL -0.38, C_Kr -0.34 | 0.081 | 0.084 |
| v7 | 7.18 | C_NaK +0.52, C_NaCa +0.51, C_Kr -0.45 | 0.113 | 0.114 |
| v8 | 5.28 | C_Ks +0.56, C_Kr -0.50, C_NaK -0.45 | 0.037 | 0.047 |
| v9 | 1.08 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.35 | 0.043 | 0.039 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.051 | 0.052 |
| v11 | 0.0105 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.90 | 0.90 | 0.90 | 0.90 |
| C_Ks | 0.79 | 0.79 | 0.79 | 0.79 |
| C_pK | 0.50 | 0.50 | 0.50 | 0.50 |
| C_NaK | 0.44 | 0.44 | 0.44 | 0.44 |
| C_Kr | 0.50 | 0.50 | 0.50 | 0.50 |
| C_NaCa | 0.67 | 0.67 | 0.67 | 0.67 |
| C_K1 | 0.67 | 0.67 | 0.67 | 0.67 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

