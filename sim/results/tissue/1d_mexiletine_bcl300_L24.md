# 1D: Mexiletine I (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl300_L24.npz), 20 beats, beat 21; A has 9750 rows.

Measured cell: activation 262.6 ms after the stimulus, dV/dt_max 98 mV/ms, APD30/50/80/90 176.8, 198.7, 216.6, 223.0 ms. 0D cell: activation 1.0 ms, APD90 224.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 171.6, 39.26, 32.63, 15.65, 9.622 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 479 | C_Na +0.87, D -0.50 | 0.619 |
| v1 | 196 | D +0.87, C_Na +0.50 | 0.276 |
| v2 | 88.6 | C_CaL -0.65, C_K1 +0.43, C_NaK +0.38 | inf |
| v3 | 73.8 | C_CaL +0.65, C_K1 +0.60, C_NaCa -0.42 | 0.458 |
| v4 | 24.3 | C_Ks -0.62, C_NaK -0.51, C_K1 +0.37 | 0.353 |
| v5 | 21.4 | C_NaCa -0.69, C_Kr -0.50, C_K1 -0.41 | 0.306 |
| v6 | 11.6 | C_to +0.95, C_NaK +0.22, C_CaL +0.18 | 0.028 |
| v7 | 7.23 | C_Kr -0.56, C_pK +0.48, C_NaK +0.43 | 0.108 |
| v8 | 4.36 | C_Ks +0.62, C_Kr -0.53, C_pK -0.46 | 0.092 |
| v9 | 1.45 | C_pK -0.57, C_bCa -0.49, C_NaK +0.43 | 0.125 |
| v10 | 0.764 | C_bCa +0.71, C_pK -0.47, C_pCa +0.35 | 0.046 |
| v11 | 0.0473 | C_pCa +0.91, C_bCa -0.29, C_NaK -0.22 | 0.091 |
| v12 | 0.00733 | C_bNa -0.93, C_bCa +0.36 | 0.028 |

S (δ = 0.25) = [6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 1.00 | 0.87 |
| C_to | 0.22 | 0.10 |
| C_CaL | 0.98 | 0.92 |
| C_Ks | 0.68 | 0.18 |
| C_pK | 0.09 | 0.05 |
| C_NaK | 0.65 | 0.38 |
| C_Kr | 0.63 | 0.28 |
| C_NaCa | 0.89 | 0.56 |
| C_K1 | 0.93 | 0.74 |
| C_bCa | 0.16 | 0.10 |
| C_pCa | 0.11 | 0.06 |
| C_bNa | 0.06 | 0.04 |
| D | 1.00 | 0.50 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 382 | C_Na +1.00 | 0.538 | 0.714 |
| v1 | 87.7 | C_CaL -0.67, C_K1 +0.37, C_NaK +0.36 | inf | inf |
| v2 | 73 | C_K1 -0.64, C_CaL -0.52, C_NaCa +0.44 | 0.411 | 0.461 |
| v3 | 35 | C_to -0.75, C_Ks +0.43, C_NaK +0.37 | 0.493 | 0.527 |
| v4 | 21.5 | C_NaCa -0.69, C_Kr -0.53, C_K1 -0.35 | 0.264 | 0.300 |
| v5 | 13.1 | C_to +0.49, C_CaL +0.44, C_Ks +0.44 | 0.123 | 0.147 |
| v6 | 6.02 | C_Kr +0.66, C_NaK -0.44, C_Ks -0.35 | 0.085 | 0.110 |
| v7 | 4.21 | C_NaK +0.55, C_pK +0.52, C_Ks -0.50 | 0.053 | 0.043 |
| v8 | 1.84 | C_pK +0.81, C_NaK -0.38, C_Ks +0.37 | 0.079 | 0.115 |
| v9 | 0.934 | C_bCa -0.87, C_pCa -0.31, C_bNa -0.31 | 0.089 | 0.101 |
| v10 | 0.0657 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.076 | 0.088 |
| v11 | 0.00595 | C_bNa -0.93, C_bCa +0.36 | 0.022 | 0.026 |
| v12 | -0 | D +1.00 | 0.000 | 0.101 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.85 | 0.85 | 0.85 | 0.85 |
| C_CaL | 0.85 | 0.85 | 0.85 | 0.85 |
| C_Ks | 0.54 | 0.47 | 0.54 | 0.47 |
| C_pK | 0.09 | 0.08 | 0.09 | 0.08 |
| C_NaK | 0.54 | 0.52 | 0.54 | 0.52 |
| C_Kr | 0.62 | 0.31 | 0.62 | 0.31 |
| C_NaCa | 0.88 | 0.54 | 0.88 | 0.54 |
| C_K1 | 0.88 | 0.80 | 0.88 | 0.80 |
| C_bCa | 0.16 | 0.11 | 0.16 | 0.11 |
| C_pCa | 0.10 | 0.09 | 0.10 | 0.09 |
| C_bNa | 0.06 | 0.04 | 0.06 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

