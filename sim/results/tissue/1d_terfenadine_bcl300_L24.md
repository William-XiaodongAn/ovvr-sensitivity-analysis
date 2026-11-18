# 1D: Terfenadine I (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 8644 rows.

Measured cell: activation -44.3 ms after the stimulus, dV/dt_max 103 mV/ms, APD30/50/80/90 174.9, 198.3, 218.5, 225.5 ms. 0D cell: activation 1.0 ms, APD90 227.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 181.4, 41.77, 35.19, 18.09, 8.878 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 484 | C_Na +0.87, D -0.49 | 0.720 |
| v1 | 200 | D +0.87, C_Na +0.49 | 0.384 |
| v2 | 90.5 | C_CaL -0.85, C_NaK +0.36, C_Ks +0.23 | inf |
| v3 | 67.8 | C_K1 -0.68, C_NaCa +0.60, C_CaL -0.35 | inf |
| v4 | 26.9 | C_Ks +0.74, C_NaK +0.43, C_CaL +0.33 | 0.337 |
| v5 | 16.4 | C_NaCa -0.63, C_K1 -0.57, C_Kr -0.37 | 0.424 |
| v6 | 13.1 | C_to -0.94, C_NaK -0.21, C_CaL -0.20 | 0.022 |
| v7 | 6.8 | C_pK -0.60, C_NaK -0.49, C_NaCa -0.35 | 0.131 |
| v8 | 3.73 | C_Kr +0.83, C_Ks -0.41, C_K1 -0.25 | 0.073 |
| v9 | 1.43 | C_pK +0.66, C_NaK -0.47, C_bCa +0.39 | 0.140 |
| v10 | 0.78 | C_bCa +0.78, C_pK -0.38, C_pCa +0.35 | 0.057 |
| v11 | 0.0426 | C_pCa -0.91, C_bCa +0.30, C_NaK +0.21 | 0.096 |
| v12 | 0.00721 | C_bNa -0.94, C_bCa +0.34 | 0.023 |

S (δ = 0.25) = [6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 1.00 | 1.00 |
| C_to | 0.26 | 0.13 |
| C_CaL | 0.98 | 0.92 |
| C_Ks | 0.81 | 0.34 |
| C_pK | 0.10 | 0.09 |
| C_NaK | 0.62 | 0.45 |
| C_Kr | 0.44 | 0.41 |
| C_NaCa | 0.89 | 0.89 |
| C_K1 | 0.95 | 0.91 |
| C_bCa | 0.15 | 0.15 |
| C_pCa | 0.11 | 0.08 |
| C_bNa | 0.05 | 0.05 |
| D | 1.00 | 1.00 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 393 | C_Na +1.00 | 0.539 | 0.799 |
| v1 | 93.4 | C_CaL -0.71, C_NaK +0.36, C_K1 +0.33 | inf | inf |
| v2 | 78.7 | C_K1 -0.67, C_NaCa +0.48, C_CaL -0.45 | 0.446 | 0.684 |
| v3 | 40.4 | C_to -0.74, C_Ks +0.50, C_NaK +0.33 | 0.522 | 0.595 |
| v4 | 19.9 | C_NaCa +0.68, C_K1 +0.45, C_Ks +0.39 | 0.279 | 0.308 |
| v5 | 14.5 | C_Ks -0.53, C_to -0.50, C_CaL -0.46 | 0.159 | 0.216 |
| v6 | 5.11 | C_Kr -0.66, C_NaK +0.55, C_NaCa +0.31 | 0.068 | 0.091 |
| v7 | 4.44 | C_Kr +0.57, C_NaK +0.47, C_pK +0.44 | 0.051 | 0.037 |
| v8 | 2.13 | C_pK -0.84, C_NaK +0.38, C_Ks -0.30 | 0.090 | 0.127 |
| v9 | 0.922 | C_bCa -0.88, C_pCa -0.31, C_bNa -0.31 | 0.095 | 0.105 |
| v10 | 0.0584 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.19 | 0.080 | 0.092 |
| v11 | 0.00617 | C_bNa -0.93, C_bCa +0.36 | 0.022 | 0.027 |
| v12 | -0 | D +1.00 | 0.000 | 0.223 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.85 | 0.85 | 0.85 | 0.85 |
| C_CaL | 0.85 | 0.84 | 0.85 | 0.84 |
| C_Ks | 0.67 | 0.55 | 0.67 | 0.55 |
| C_pK | 0.09 | 0.07 | 0.09 | 0.07 |
| C_NaK | 0.51 | 0.50 | 0.51 | 0.50 |
| C_Kr | 0.44 | 0.21 | 0.44 | 0.21 |
| C_NaCa | 0.88 | 0.56 | 0.88 | 0.56 |
| C_K1 | 0.91 | 0.80 | 0.91 | 0.80 |
| C_bCa | 0.15 | 0.10 | 0.15 | 0.10 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

