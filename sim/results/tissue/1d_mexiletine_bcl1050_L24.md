# 1D: Mexiletine I (BCL 1050 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1050_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.5 ms after the stimulus, dV/dt_max 249 mV/ms, APD30/50/80/90 269.4, 295.5, 314.5, 320.2 ms. 0D cell: activation 1.0 ms, APD90 321.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 269.1, 71.6, 35.34, 22.2, 14.29 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 708 | C_Na +0.91, D -0.40 | 0.500 |
| v1 | 314 | D +0.91, C_Na +0.40 | 0.159 |
| v2 | 150 | C_CaL -0.91, C_to +0.29, C_pK +0.18 | 1.230 |
| v3 | 60.8 | C_to -0.75, C_Ks +0.33, C_NaK +0.33 | 0.514 |
| v4 | 48.9 | C_K1 +0.70, C_to +0.43, C_NaCa -0.41 | 0.127 |
| v5 | 31.1 | C_Ks +0.75, C_pK -0.48, C_Kr +0.28 | 0.598 |
| v6 | 22.5 | C_pK +0.69, C_NaK +0.39, C_to +0.37 | 0.065 |
| v7 | 17.5 | C_NaCa +0.61, C_Kr +0.45, C_K1 +0.39 | 0.128 |
| v8 | 6 | C_Kr +0.74, C_K1 -0.42, C_NaCa -0.40 | 0.056 |
| v9 | 3.87 | C_NaK -0.59, C_NaCa -0.48, C_Ks +0.43 | 0.059 |
| v10 | 1.69 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.36 | 0.063 |
| v11 | 0.0753 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.23 | 0.047 |
| v12 | 0.00743 | C_bNa -0.94, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.82 | 0.82 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.38 | 0.38 |
| C_Kr | 0.38 | 0.38 |
| C_NaCa | 0.26 | 0.26 |
| C_K1 | 0.33 | 0.33 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 617 | C_Na +1.00 | 0.514 | 0.528 |
| v1 | 160 | C_CaL +0.81, C_to -0.52, C_pK -0.18 | 1.121 | 1.067 |
| v2 | 79 | C_to -0.77, C_CaL -0.33, C_Ks +0.31 | 0.671 | 0.643 |
| v3 | 49.7 | C_K1 +0.76, C_NaCa -0.44, C_Kr +0.28 | 0.175 | 0.178 |
| v4 | 32 | C_Ks -0.74, C_pK +0.57, C_Kr -0.25 | 0.582 | 0.596 |
| v5 | 17.4 | C_NaCa -0.62, C_Kr -0.44, C_K1 -0.40 | 0.125 | 0.144 |
| v6 | 11.9 | C_pK +0.64, C_CaL +0.43, C_Kr +0.31 | 0.038 | 0.040 |
| v7 | 6.07 | C_Kr -0.71, C_Ks +0.41, C_K1 +0.37 | 0.059 | 0.046 |
| v8 | 4.16 | C_NaK -0.64, C_NaCa -0.53, C_bCa +0.35 | 0.063 | 0.070 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.33 | 0.063 | 0.065 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.21 | 0.045 | 0.050 |
| v11 | 0.00828 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.092 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.31 | 0.31 | 0.31 | 0.31 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

