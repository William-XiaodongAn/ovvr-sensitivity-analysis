# 1D: Sotalol I (BCL 700 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl700_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.4 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 239.3, 265.2, 285.6, 292.0 ms. 0D cell: activation 0.9 ms, APD90 293.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.7, 63.77, 33.31, 23.94, 12.1 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 757 | C_Na +0.92, D -0.39 | 0.487 |
| v1 | 334 | D +0.92, C_Na +0.39 | 0.134 |
| v2 | 126 | C_CaL -0.88, C_to +0.36, C_NaK +0.21 | 1.160 |
| v3 | 59.8 | C_K1 +0.55, C_to -0.48, C_NaCa -0.42 | 0.474 |
| v4 | 49.1 | C_to +0.67, C_K1 +0.53, C_NaCa -0.32 | 0.349 |
| v5 | 26.4 | C_Ks +0.77, C_pK -0.39, C_to +0.31 | 0.478 |
| v6 | 18.7 | C_K1 -0.54, C_NaK +0.48, C_NaCa -0.48 | 0.159 |
| v7 | 14.7 | C_pK +0.76, C_NaCa +0.39, C_Kr +0.28 | 0.035 |
| v8 | 4.89 | C_Kr +0.59, C_NaCa -0.52, C_NaK -0.44 | 0.084 |
| v9 | 3.67 | C_Kr -0.61, C_Ks +0.47, C_NaK -0.42 | 0.031 |
| v10 | 1.83 | C_bCa +0.80, C_pCa +0.36, C_NaK +0.31 | 0.048 |
| v11 | 0.0772 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.22 | 0.051 |
| v12 | 0.00821 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.67 |
| C_CaL | 0.93 | 0.91 |
| C_Ks | 0.88 | 0.83 |
| C_pK | 0.46 | 0.42 |
| C_NaK | 0.46 | 0.46 |
| C_Kr | 0.35 | 0.35 |
| C_NaCa | 0.55 | 0.45 |
| C_K1 | 0.77 | 0.55 |
| C_bCa | 0.15 | 0.14 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.05 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 663 | C_Na +1.00 | 0.550 | 0.512 |
| v1 | 143 | C_CaL +0.73, C_to -0.65 | 0.971 | 0.910 |
| v2 | 74.5 | C_to -0.67, C_CaL -0.43, C_NaK +0.37 | 0.776 | 0.752 |
| v3 | 53.6 | C_K1 +0.75, C_NaCa -0.48, C_CaL +0.25 | 0.202 | 0.189 |
| v4 | 27.1 | C_Ks -0.80, C_pK +0.45, C_Kr -0.26 | 0.481 | 0.489 |
| v5 | 17.5 | C_NaCa +0.61, C_K1 +0.55, C_NaK -0.36 | 0.115 | 0.125 |
| v6 | 13.4 | C_pK -0.80, C_CaL -0.40, C_NaK -0.23 | 0.041 | 0.047 |
| v7 | 5.02 | C_Kr -0.72, C_NaCa +0.44, C_NaK +0.32 | 0.083 | 0.078 |
| v8 | 4.18 | C_NaK -0.57, C_Kr -0.47, C_Ks +0.41 | 0.049 | 0.057 |
| v9 | 1.26 | C_bCa -0.77, C_NaK -0.40, C_pCa -0.34 | 0.049 | 0.049 |
| v10 | 0.154 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.046 | 0.045 |
| v11 | 0.00893 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.072 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.50 | 0.50 | 0.50 | 0.50 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.30 | 0.30 | 0.30 | 0.30 |
| C_NaCa | 0.24 | 0.24 | 0.24 | 0.24 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

