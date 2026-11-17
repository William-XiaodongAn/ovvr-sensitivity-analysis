# 1D: Mexiletine I (BCL 775 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl775_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 195.0 ms after the stimulus, dV/dt_max 234 mV/ms, APD30/50/80/90 261.0, 287.2, 306.5, 312.6 ms. 0D cell: activation 1.0 ms, APD90 314.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 258.2, 67.46, 34.02, 24.25, 13.11 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 686 | C_Na +0.91, D -0.41 | 0.503 |
| v1 | 303 | D +0.91, C_Na +0.41 | 0.156 |
| v2 | 141 | C_CaL -0.91, C_to +0.26, C_NaK +0.21 | 1.347 |
| v3 | 60.6 | C_K1 +0.55, C_NaCa -0.45, C_to -0.44 | 0.419 |
| v4 | 49.5 | C_to +0.75, C_K1 +0.46, C_NaCa -0.30 | 0.284 |
| v5 | 28.8 | C_Ks +0.74, C_pK -0.39, C_Kr +0.36 | 0.554 |
| v6 | 22.3 | C_pK +0.66, C_NaK +0.46, C_to +0.33 | 0.148 |
| v7 | 17.7 | C_NaCa +0.56, C_pK +0.45, C_Kr +0.45 | 0.097 |
| v8 | 6.38 | C_Kr +0.65, C_NaCa -0.48, C_K1 -0.41 | 0.087 |
| v9 | 4.24 | C_Ks +0.54, C_NaK -0.49, C_Kr -0.39 | 0.046 |
| v10 | 1.81 | C_bCa +0.77, C_pCa +0.38, C_NaK +0.36 | 0.062 |
| v11 | 0.0679 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.23 | 0.057 |
| v12 | 0.00834 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.94 | 0.57 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.81 | 0.78 |
| C_pK | 0.48 | 0.43 |
| C_NaK | 0.46 | 0.45 |
| C_Kr | 0.47 | 0.47 |
| C_NaCa | 0.58 | 0.50 |
| C_K1 | 0.73 | 0.57 |
| C_bCa | 0.14 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 593 | C_Na +1.00 | 0.512 | 0.533 |
| v1 | 151 | C_CaL +0.81, C_to -0.53, C_NaK -0.17 | 1.205 | 1.163 |
| v2 | 76.1 | C_to -0.74, C_NaK +0.35, C_CaL -0.30 | 0.697 | 0.672 |
| v3 | 54.3 | C_K1 -0.72, C_NaCa +0.50, C_to -0.27 | 0.167 | 0.164 |
| v4 | 29.3 | C_Ks -0.72, C_pK +0.55, C_Kr -0.33 | 0.540 | 0.545 |
| v5 | 17.9 | C_NaCa -0.59, C_K1 -0.48, C_Kr -0.42 | 0.127 | 0.131 |
| v6 | 11.1 | C_pK -0.65, C_CaL -0.41, C_Kr -0.37 | 0.069 | 0.072 |
| v7 | 6.22 | C_Kr -0.59, C_NaCa +0.45, C_NaK +0.36 | 0.088 | 0.076 |
| v8 | 4.83 | C_NaK -0.56, C_Ks +0.51, C_Kr -0.35 | 0.051 | 0.059 |
| v9 | 1.13 | C_bCa -0.78, C_NaK -0.40, C_pCa -0.35 | 0.057 | 0.061 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.052 | 0.054 |
| v11 | 0.00903 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.094 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.78 | 0.78 | 0.78 | 0.78 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.39 | 0.39 | 0.39 | 0.39 |
| C_NaCa | 0.27 | 0.27 | 0.27 | 0.27 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

