# 1D: Mexiletine I (BCL 1075 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1075_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.3 ms after the stimulus, dV/dt_max 251 mV/ms, APD30/50/80/90 269.8, 296.0, 314.9, 320.6 ms. 0D cell: activation 1.0 ms, APD90 322.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 271.5, 71.89, 35.45, 22.07, 14.36 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 710 | C_Na +0.92, D -0.40 | 0.501 |
| v1 | 315 | D +0.91, C_Na +0.40 | 0.160 |
| v2 | 151 | C_CaL -0.91, C_to +0.29, C_pK +0.18 | 1.213 |
| v3 | 61 | C_to -0.76, C_Ks +0.34, C_NaK +0.33 | 0.511 |
| v4 | 48.7 | C_K1 +0.71, C_NaCa -0.41, C_to +0.41 | 0.136 |
| v5 | 31.2 | C_Ks +0.75, C_pK -0.48, C_Kr +0.27 | 0.603 |
| v6 | 22.5 | C_pK +0.69, C_NaK +0.38, C_to +0.37 | 0.066 |
| v7 | 17.4 | C_NaCa +0.62, C_Kr +0.45, C_K1 +0.38 | 0.132 |
| v8 | 5.98 | C_Kr +0.74, C_K1 -0.42, C_NaCa -0.39 | 0.056 |
| v9 | 3.83 | C_NaK -0.59, C_NaCa -0.49, C_Ks +0.42 | 0.055 |
| v10 | 1.67 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.36 | 0.064 |
| v11 | 0.0772 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.23 | 0.049 |
| v12 | 0.00737 | C_bNa -0.94, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.83 | 0.83 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.56 | 0.56 |
| C_NaK | 0.38 | 0.38 |
| C_Kr | 0.37 | 0.37 |
| C_NaCa | 0.25 | 0.25 |
| C_K1 | 0.32 | 0.32 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 619 | C_Na +1.00 | 0.514 | 0.529 |
| v1 | 161 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.115 | 1.056 |
| v2 | 79.3 | C_to -0.77, C_CaL -0.33, C_Ks +0.31 | 0.671 | 0.644 |
| v3 | 49.4 | C_K1 +0.76, C_NaCa -0.43, C_Kr +0.29 | 0.181 | 0.186 |
| v4 | 32.1 | C_Ks -0.74, C_pK +0.57, C_Kr -0.24 | 0.584 | 0.589 |
| v5 | 17.4 | C_NaCa -0.62, C_Kr -0.44, C_K1 -0.39 | 0.125 | 0.140 |
| v6 | 12 | C_pK +0.64, C_CaL +0.43, C_Kr +0.30 | 0.034 | 0.039 |
| v7 | 6.09 | C_Kr -0.71, C_Ks +0.41, C_K1 +0.37 | 0.056 | 0.047 |
| v8 | 4.09 | C_NaK -0.64, C_NaCa -0.54, C_bCa +0.36 | 0.061 | 0.076 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.33 | 0.063 | 0.064 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.21 | 0.044 | 0.047 |
| v11 | 0.00824 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.30 | 0.30 | 0.30 | 0.30 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.21 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

