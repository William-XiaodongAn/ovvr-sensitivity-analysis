# 1D: Mexiletine I (BCL 825 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl825_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 194.2 ms after the stimulus, dV/dt_max 238 mV/ms, APD30/50/80/90 263.0, 289.3, 308.5, 314.5 ms. 0D cell: activation 1.0 ms, APD90 316.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 261, 68.46, 34.32, 23.85, 13.38 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 691 | C_Na +0.91, D -0.41 | 0.506 |
| v1 | 306 | D +0.91, C_Na +0.41 | 0.163 |
| v2 | 143 | C_CaL -0.91, C_to +0.26, C_NaK +0.21 | 1.321 |
| v3 | 60.1 | C_to -0.52, C_K1 +0.50, C_NaCa -0.40 | 0.458 |
| v4 | 50 | C_to +0.69, C_K1 +0.52, C_NaCa -0.34 | 0.240 |
| v5 | 29.3 | C_Ks +0.74, C_pK -0.41, C_Kr +0.34 | 0.561 |
| v6 | 22.4 | C_pK +0.67, C_NaK +0.44, C_to +0.34 | 0.132 |
| v7 | 17.7 | C_NaCa +0.58, C_Kr +0.45, C_pK +0.41 | 0.116 |
| v8 | 6.3 | C_Kr +0.66, C_NaCa -0.47, C_K1 -0.41 | 0.084 |
| v9 | 4.23 | C_Ks +0.52, C_NaK -0.51, C_Kr -0.36 | 0.061 |
| v10 | 1.79 | C_bCa +0.77, C_pCa +0.37, C_NaK +0.37 | 0.059 |
| v11 | 0.067 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.23 | 0.055 |
| v12 | 0.00816 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.63 | 0.63 |
| C_CaL | 0.93 | 0.93 |
| C_Ks | 0.79 | 0.79 |
| C_pK | 0.46 | 0.46 |
| C_NaK | 0.45 | 0.45 |
| C_Kr | 0.46 | 0.46 |
| C_NaCa | 0.45 | 0.45 |
| C_K1 | 0.52 | 0.52 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 599 | C_Na +1.00 | 0.512 | 0.534 |
| v1 | 153 | C_CaL +0.81, C_to -0.52, C_pK -0.17 | 1.194 | 1.138 |
| v2 | 76.8 | C_to -0.75, C_NaK +0.34, C_CaL -0.31 | 0.691 | 0.673 |
| v3 | 53.4 | C_K1 -0.73, C_NaCa +0.50, C_to -0.25 | 0.155 | 0.156 |
| v4 | 29.9 | C_Ks -0.73, C_pK +0.55, C_Kr -0.32 | 0.553 | 0.560 |
| v5 | 17.8 | C_NaCa -0.59, C_K1 -0.47, C_Kr -0.43 | 0.129 | 0.139 |
| v6 | 11.3 | C_pK -0.65, C_CaL -0.42, C_Kr -0.36 | 0.062 | 0.066 |
| v7 | 6.17 | C_Kr -0.62, C_NaCa +0.42, C_K1 +0.34 | 0.082 | 0.074 |
| v8 | 4.78 | C_NaK -0.59, C_Ks +0.48, C_NaCa -0.39 | 0.055 | 0.072 |
| v9 | 1.12 | C_bCa -0.78, C_NaK -0.41, C_pCa -0.35 | 0.059 | 0.058 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.051 | 0.056 |
| v11 | 0.00891 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.79 | 0.79 | 0.79 | 0.79 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.38 | 0.38 | 0.38 | 0.38 |
| C_Kr | 0.37 | 0.37 | 0.37 | 0.37 |
| C_NaCa | 0.25 | 0.25 | 0.25 | 0.25 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

