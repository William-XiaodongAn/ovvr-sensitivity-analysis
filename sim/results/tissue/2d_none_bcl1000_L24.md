# 2D: test3(none) (BCL 1000 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 264.6 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 252.4, 276.6, 294.7, 300.5 ms. 0D cell: activation 0.9 ms, APD90 301.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.4, 76.21, 38.6, 24.23, 15.59 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 757 | C_Na +0.92, D -0.40 | 0.475 |
| v1 | 338 | D +0.91, C_Na +0.40 | 0.159 |
| v2 | 161 | C_CaL -0.90, C_to +0.30, C_NaK +0.18 | 1.168 |
| v3 | 66.8 | C_to -0.75, C_Ks +0.37, C_NaK +0.32 | 0.543 |
| v4 | 53.4 | C_K1 +0.67, C_NaCa -0.48, C_to +0.40 | 0.155 |
| v5 | 34.1 | C_Ks +0.75, C_pK -0.49, C_Kr +0.27 | 0.576 |
| v6 | 21.5 | C_pK +0.69, C_NaK +0.40, C_CaL +0.36 | 0.084 |
| v7 | 18.5 | C_NaCa +0.57, C_Kr +0.49, C_K1 +0.43 | 0.122 |
| v8 | 6.47 | C_Kr -0.67, C_K1 +0.46, C_NaCa +0.46 | 0.058 |
| v9 | 4.8 | C_NaK -0.57, C_Ks +0.43, C_NaCa -0.40 | 0.059 |
| v10 | 1.73 | C_bCa +0.78, C_NaK +0.37, C_pCa +0.37 | 0.055 |
| v11 | 0.0721 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.22 | 0.066 |
| v12 | 0.00938 | C_bNa -0.94, C_bCa +0.34 | 0.029 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.84 | 0.84 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.85 | 0.85 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.37 | 0.37 |
| C_NaCa | 0.26 | 0.26 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 2D tissue

| v | sigma | main components | H | H 2D tissue |
|---|---|---|---|---|
| v0 | 667 | C_Na +1.00 | 0.520 | 0.509 |
| v1 | 170 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.095 | 1.033 |
| v2 | 86.3 | C_to -0.77, C_CaL -0.34, C_Ks +0.34 | 0.688 | 0.661 |
| v3 | 54.2 | C_K1 -0.72, C_NaCa +0.51, C_Kr -0.27 | 0.145 | 0.160 |
| v4 | 34.9 | C_Ks -0.75, C_pK +0.56, C_Kr -0.25 | 0.568 | 0.579 |
| v5 | 18.5 | C_NaCa +0.58, C_Kr +0.50, C_K1 +0.41 | 0.106 | 0.123 |
| v6 | 13.6 | C_pK -0.66, C_CaL -0.42, C_K1 +0.31 | 0.034 | 0.043 |
| v7 | 6.73 | C_Kr +0.70, C_K1 -0.43, C_NaCa -0.36 | 0.092 | 0.059 |
| v8 | 5.19 | C_NaK -0.65, C_NaCa -0.48, C_bCa +0.35 | 0.079 | 0.064 |
| v9 | 1.07 | C_bCa -0.78, C_NaK -0.43, C_pCa -0.33 | 0.050 | 0.067 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.041 | 0.065 |
| v11 | 0.0101 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.041 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

2D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (2D tissue) | index δ = 0.375 (2D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.30 | 0.30 | 0.30 | 0.30 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

