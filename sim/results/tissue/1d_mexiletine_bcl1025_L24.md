# 1D: Mexiletine I (BCL 1025 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1025_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.8 ms after the stimulus, dV/dt_max 249 mV/ms, APD30/50/80/90 268.8, 295.0, 313.9, 319.7 ms. 0D cell: activation 1.0 ms, APD90 321.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 268.1, 71.3, 35.24, 22.38, 14.21 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 707 | C_Na +0.91, D -0.40 | 0.504 |
| v1 | 314 | D +0.91, C_Na +0.40 | 0.163 |
| v2 | 150 | C_CaL -0.91, C_to +0.28, C_NaK +0.18 | 1.236 |
| v3 | 60.6 | C_to -0.74, C_NaK +0.34, C_Ks +0.33 | 0.511 |
| v4 | 49.2 | C_K1 +0.69, C_to +0.45, C_NaCa -0.41 | 0.129 |
| v5 | 30.9 | C_Ks +0.75, C_pK -0.47, C_Kr +0.28 | 0.595 |
| v6 | 22.6 | C_pK +0.69, C_NaK +0.39, C_to +0.37 | 0.077 |
| v7 | 17.5 | C_NaCa +0.61, C_Kr +0.45, C_K1 +0.39 | 0.133 |
| v8 | 6.03 | C_Kr +0.73, C_K1 -0.42, C_NaCa -0.40 | 0.070 |
| v9 | 3.93 | C_NaK -0.58, C_NaCa -0.46, C_Ks +0.44 | 0.065 |
| v10 | 1.7 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.36 | 0.062 |
| v11 | 0.0735 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.23 | 0.050 |
| v12 | 0.0075 | C_bNa -0.94, C_bCa +0.35 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.81 | 0.81 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.38 | 0.38 |
| C_NaCa | 0.28 | 0.28 |
| C_K1 | 0.34 | 0.34 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 615 | C_Na +1.00 | 0.514 | 0.532 |
| v1 | 159 | C_CaL +0.81, C_to -0.52, C_pK -0.18 | 1.129 | 1.069 |
| v2 | 78.8 | C_to -0.77, C_CaL -0.33, C_Ks +0.31 | 0.673 | 0.652 |
| v3 | 50.1 | C_K1 +0.76, C_NaCa -0.45, C_Kr +0.28 | 0.168 | 0.175 |
| v4 | 31.8 | C_Ks -0.74, C_pK +0.56, C_Kr -0.26 | 0.580 | 0.588 |
| v5 | 17.5 | C_NaCa -0.62, C_Kr -0.44, C_K1 -0.40 | 0.127 | 0.141 |
| v6 | 11.8 | C_pK -0.64, C_CaL -0.43, C_Kr -0.32 | 0.040 | 0.045 |
| v7 | 6.08 | C_Kr +0.70, C_Ks -0.40, C_K1 -0.37 | 0.061 | 0.062 |
| v8 | 4.25 | C_NaK -0.64, C_NaCa -0.52, C_Ks +0.35 | 0.063 | 0.075 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.34 | 0.062 | 0.062 |
| v10 | 0.14 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.21 | 0.046 | 0.045 |
| v11 | 0.00834 | C_bNa -0.94, C_bCa +0.35 | 0.013 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.31 | 0.31 | 0.31 | 0.31 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

