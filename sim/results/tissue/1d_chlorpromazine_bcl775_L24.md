# 1D: Chloropromazine I (BCL 775 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl775_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.3 ms after the stimulus, dV/dt_max 273 mV/ms, APD30/50/80/90 246.3, 270.9, 289.7, 295.9 ms. 0D cell: activation 0.9 ms, APD90 297.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 240.3, 72.57, 37.22, 26.63, 14.36 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 735 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 327 | D +0.92, C_Na +0.39 | 0.149 |
| v2 | 152 | C_CaL -0.91, C_to +0.29, C_NaK +0.21 | 1.286 |
| v3 | 66.6 | C_to -0.50, C_K1 +0.49, C_NaCa -0.45 | 0.441 |
| v4 | 55.6 | C_to +0.69, C_K1 +0.48, C_NaCa -0.39 | 0.299 |
| v5 | 31.5 | C_Ks +0.75, C_pK -0.42, C_Kr +0.33 | 0.527 |
| v6 | 21.2 | C_pK +0.62, C_NaK +0.50, C_K1 -0.34 | 0.121 |
| v7 | 18.2 | C_NaCa +0.53, C_Kr +0.49, C_pK +0.46 | 0.091 |
| v8 | 6.89 | C_Kr -0.53, C_NaCa +0.53, C_K1 +0.42 | 0.095 |
| v9 | 5.02 | C_Kr -0.53, C_Ks +0.51, C_NaK -0.43 | 0.051 |
| v10 | 1.84 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.34 | 0.050 |
| v11 | 0.0702 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.054 |
| v12 | 0.0105 | C_bNa -0.94, C_bCa +0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.64 |
| C_CaL | 0.94 | 0.92 |
| C_Ks | 0.85 | 0.80 |
| C_pK | 0.49 | 0.46 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.44 | 0.44 |
| C_NaCa | 0.62 | 0.49 |
| C_K1 | 0.69 | 0.50 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 645 | C_Na +1.00 | 0.517 | 0.513 |
| v1 | 162 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.168 | 1.119 |
| v2 | 83.3 | C_to -0.75, C_NaK +0.33, C_CaL -0.32 | 0.694 | 0.666 |
| v3 | 59.6 | C_K1 -0.68, C_NaCa +0.57, C_to -0.25 | 0.175 | 0.162 |
| v4 | 32.1 | C_Ks -0.74, C_pK +0.53, C_Kr -0.31 | 0.524 | 0.527 |
| v5 | 18.4 | C_NaCa -0.55, C_K1 -0.49, C_Kr -0.47 | 0.107 | 0.120 |
| v6 | 12.7 | C_pK -0.68, C_CaL -0.41, C_K1 +0.29 | 0.052 | 0.069 |
| v7 | 6.95 | C_Kr -0.53, C_NaCa +0.50, C_NaK +0.43 | 0.098 | 0.091 |
| v8 | 5.72 | C_NaK -0.52, C_Kr -0.49, C_Ks +0.48 | 0.046 | 0.055 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.40, C_pCa -0.35 | 0.046 | 0.049 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.047 | 0.052 |
| v11 | 0.0109 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.82 | 0.82 | 0.82 | 0.82 |
| C_pK | 0.58 | 0.58 | 0.58 | 0.58 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.36 | 0.36 | 0.36 | 0.36 |
| C_NaCa | 0.23 | 0.23 | 0.23 | 0.23 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

