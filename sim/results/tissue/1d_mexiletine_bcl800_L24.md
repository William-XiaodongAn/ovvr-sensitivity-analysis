# 1D: Mexiletine I (BCL 800 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl800_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 194.7 ms after the stimulus, dV/dt_max 236 mV/ms, APD30/50/80/90 262.1, 288.3, 307.6, 313.7 ms. 0D cell: activation 1.0 ms, APD90 315.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 259.3, 67.97, 34.17, 24.05, 13.25 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 688 | C_Na +0.91, D -0.41 | 0.505 |
| v1 | 304 | D +0.91, C_Na +0.41 | 0.164 |
| v2 | 142 | C_CaL -0.91, C_to +0.26, C_NaK +0.21 | 1.334 |
| v3 | 60.3 | C_K1 +0.52, C_to -0.48, C_NaCa -0.43 | 0.441 |
| v4 | 49.8 | C_to +0.72, C_K1 +0.49, C_NaCa -0.32 | 0.265 |
| v5 | 29.1 | C_Ks +0.74, C_pK -0.40, C_Kr +0.35 | 0.560 |
| v6 | 22.4 | C_pK +0.67, C_NaK +0.45, C_to +0.34 | 0.140 |
| v7 | 17.7 | C_NaCa +0.57, C_Kr +0.45, C_pK +0.43 | 0.106 |
| v8 | 6.33 | C_Kr +0.65, C_NaCa -0.48, C_K1 -0.41 | 0.087 |
| v9 | 4.24 | C_Ks +0.53, C_NaK -0.50, C_Kr -0.38 | 0.053 |
| v10 | 1.8 | C_bCa +0.77, C_pCa +0.38, C_NaK +0.36 | 0.057 |
| v11 | 0.0673 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.23 | 0.057 |
| v12 | 0.00824 | C_bNa -0.94, C_bCa +0.34 | 0.021 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.94 | 0.60 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.82 | 0.79 |
| C_pK | 0.50 | 0.45 |
| C_NaK | 0.45 | 0.45 |
| C_Kr | 0.47 | 0.46 |
| C_NaCa | 0.57 | 0.48 |
| C_K1 | 0.74 | 0.55 |
| C_bCa | 0.14 | 0.12 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 596 | C_Na +1.00 | 0.513 | 0.534 |
| v1 | 152 | C_CaL +0.81, C_to -0.53, C_NaK -0.17 | 1.199 | 1.151 |
| v2 | 76.4 | C_to -0.75, C_NaK +0.35, C_CaL -0.30 | 0.694 | 0.668 |
| v3 | 53.8 | C_K1 -0.72, C_NaCa +0.50, C_to -0.26 | 0.160 | 0.165 |
| v4 | 29.6 | C_Ks -0.72, C_pK +0.55, C_Kr -0.32 | 0.547 | 0.552 |
| v5 | 17.8 | C_NaCa -0.59, C_K1 -0.47, C_Kr -0.42 | 0.129 | 0.137 |
| v6 | 11.2 | C_pK -0.65, C_CaL -0.42, C_Kr -0.37 | 0.065 | 0.072 |
| v7 | 6.2 | C_Kr -0.60, C_NaCa +0.43, C_NaK +0.34 | 0.086 | 0.078 |
| v8 | 4.81 | C_NaK -0.58, C_Ks +0.50, C_NaCa -0.37 | 0.054 | 0.069 |
| v9 | 1.12 | C_bCa -0.78, C_NaK -0.41, C_pCa -0.35 | 0.058 | 0.057 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.051 | 0.053 |
| v11 | 0.00897 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.78 | 0.78 | 0.78 | 0.78 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.39 | 0.39 | 0.39 | 0.39 |
| C_Kr | 0.38 | 0.38 | 0.38 | 0.38 |
| C_NaCa | 0.26 | 0.26 | 0.26 | 0.26 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

