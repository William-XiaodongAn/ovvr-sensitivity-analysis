# 1D: test3(none) (BCL 575 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl575_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.0 ms after the stimulus, dV/dt_max 248 mV/ms, APD30/50/80/90 231.3, 255.2, 274.0, 280.5 ms. 0D cell: activation 0.9 ms, APD90 282.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 235, 66.68, 35.56, 28.62, 12.31 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 701 | C_Na +0.92, D -0.40 | 0.495 |
| v1 | 310 | D +0.92, C_Na +0.40 | 0.152 |
| v2 | 138 | C_CaL -0.91, C_to +0.26, C_NaK +0.24 | 1.396 |
| v3 | 72.1 | C_NaCa -0.62, C_K1 +0.60, C_NaK +0.33 | 0.320 |
| v4 | 49.9 | C_to +0.83, C_Ks -0.34, C_K1 +0.26 | 0.388 |
| v5 | 27.8 | C_Ks -0.69, C_Kr -0.44, C_to -0.35 | 0.417 |
| v6 | 20.5 | C_NaK -0.57, C_K1 +0.49, C_pK -0.36 | 0.154 |
| v7 | 16.8 | C_pK +0.72, C_NaCa +0.42, C_Kr +0.35 | 0.051 |
| v8 | 7.33 | C_Kr +0.52, C_NaCa -0.50, C_K1 -0.45 | 0.112 |
| v9 | 4.43 | C_Ks +0.57, C_Kr -0.48, C_NaK -0.39 | 0.043 |
| v10 | 1.83 | C_bCa +0.80, C_pCa +0.38, C_NaK +0.29 | 0.040 |
| v11 | 0.0787 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.057 |
| v12 | 0.0106 | C_bNa -0.94, C_bCa +0.33 | 0.016 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.94 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.79 | 0.78 |
| C_pK | 0.34 | 0.34 |
| C_NaK | 0.48 | 0.34 |
| C_Kr | 0.53 | 0.46 |
| C_NaCa | 0.69 | 0.30 |
| C_K1 | 0.66 | 0.27 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 609 | C_Na +1.00 | 0.518 | 0.522 |
| v1 | 149 | C_CaL +0.80, C_to -0.54, C_NaK -0.19 | 1.235 | 1.191 |
| v2 | 79.5 | C_to -0.63, C_NaK +0.40, C_NaCa -0.38 | 0.707 | 0.681 |
| v3 | 64 | C_K1 -0.57, C_NaCa +0.53, C_to -0.48 | 0.392 | 0.385 |
| v4 | 27.5 | C_Ks -0.71, C_Kr -0.45, C_pK +0.45 | 0.412 | 0.420 |
| v5 | 18.4 | C_K1 -0.55, C_NaCa -0.49, C_Kr -0.41 | 0.078 | 0.085 |
| v6 | 11.2 | C_pK -0.72, C_CaL -0.37, C_Kr -0.34 | 0.082 | 0.088 |
| v7 | 7.31 | C_NaK +0.52, C_NaCa +0.51, C_Kr -0.43 | 0.114 | 0.112 |
| v8 | 5.32 | C_Ks +0.57, C_Kr -0.49, C_NaK -0.45 | 0.037 | 0.044 |
| v9 | 1.08 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.35 | 0.043 | 0.041 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.051 | 0.049 |
| v11 | 0.0106 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.90 | 0.90 | 0.90 | 0.90 |
| C_Ks | 0.77 | 0.77 | 0.77 | 0.77 |
| C_pK | 0.50 | 0.50 | 0.50 | 0.50 |
| C_NaK | 0.44 | 0.44 | 0.44 | 0.44 |
| C_Kr | 0.53 | 0.53 | 0.53 | 0.53 |
| C_NaCa | 0.68 | 0.68 | 0.68 | 0.68 |
| C_K1 | 0.66 | 0.66 | 0.66 | 0.66 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

