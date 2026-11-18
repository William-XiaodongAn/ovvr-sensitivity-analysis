# 1D: Mexiletine I (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 8822 rows.

Measured cell: activation -37.1 ms after the stimulus, dV/dt_max 98 mV/ms, APD30/50/80/90 176.8, 198.7, 216.7, 223.0 ms. 0D cell: activation 1.0 ms, APD90 224.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 171.6, 39.26, 32.63, 15.65, 9.622 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 478 | C_Na +0.87, D -0.50 | 0.721 |
| v1 | 196 | D +0.87, C_Na +0.50 | 0.390 |
| v2 | 85 | C_CaL -0.83, C_NaK +0.37, C_NaCa -0.22 | inf |
| v3 | 64 | C_K1 -0.66, C_NaCa +0.57, C_CaL -0.41 | 0.605 |
| v4 | 23.5 | C_Ks -0.65, C_NaK -0.48, C_CaL -0.32 | 0.395 |
| v5 | 18.1 | C_NaCa -0.63, C_K1 -0.51, C_Kr -0.50 | 0.361 |
| v6 | 11.5 | C_to -0.95, C_NaK -0.22, C_CaL -0.18 | 0.019 |
| v7 | 6.83 | C_pK -0.52, C_Kr +0.49, C_NaK -0.43 | 0.119 |
| v8 | 4.09 | C_Ks -0.60, C_Kr +0.59, C_pK +0.42 | 0.093 |
| v9 | 1.36 | C_pK +0.58, C_bCa +0.46, C_NaK -0.44 | 0.125 |
| v10 | 0.755 | C_bCa +0.73, C_pK -0.45, C_pCa +0.35 | 0.044 |
| v11 | 0.0467 | C_pCa -0.91, C_bCa +0.29, C_NaK +0.22 | 0.088 |
| v12 | 0.00702 | C_bNa -0.93, C_bCa +0.36 | 0.026 |

S (δ = 0.25) = [6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 1.00 | 1.00 |
| C_to | 0.23 | 0.22 |
| C_CaL | 0.98 | 0.98 |
| C_Ks | 0.69 | 0.67 |
| C_pK | 0.10 | 0.07 |
| C_NaK | 0.66 | 0.62 |
| C_Kr | 0.64 | 0.39 |
| C_NaCa | 0.88 | 0.62 |
| C_K1 | 0.92 | 0.76 |
| C_bCa | 0.16 | 0.12 |
| C_pCa | 0.12 | 0.10 |
| C_bNa | 0.06 | 0.04 |
| D | 1.00 | 1.00 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 382 | C_Na +1.00 | 0.538 | 0.810 |
| v1 | 87.7 | C_CaL -0.67, C_K1 +0.37, C_NaK +0.36 | inf | inf |
| v2 | 73 | C_K1 -0.64, C_CaL -0.52, C_NaCa +0.44 | 0.411 | 0.452 |
| v3 | 35 | C_to -0.75, C_Ks +0.43, C_NaK +0.37 | 0.493 | 0.585 |
| v4 | 21.5 | C_NaCa -0.69, C_Kr -0.53, C_K1 -0.35 | 0.264 | 0.300 |
| v5 | 13.1 | C_to +0.49, C_CaL +0.44, C_Ks +0.44 | 0.123 | 0.153 |
| v6 | 6.02 | C_Kr +0.66, C_NaK -0.44, C_Ks -0.35 | 0.085 | 0.109 |
| v7 | 4.21 | C_NaK +0.55, C_pK +0.52, C_Ks -0.50 | 0.053 | 0.040 |
| v8 | 1.84 | C_pK +0.81, C_NaK -0.38, C_Ks +0.37 | 0.079 | 0.111 |
| v9 | 0.934 | C_bCa -0.87, C_pCa -0.31, C_bNa -0.31 | 0.089 | 0.096 |
| v10 | 0.0657 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.076 | 0.086 |
| v11 | 0.00595 | C_bNa -0.93, C_bCa +0.36 | 0.022 | 0.025 |
| v12 | -0 | D +1.00 | 0.000 | 0.221 |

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

