# 1D: Mexiletine I (BCL 1150 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.5 ms after the stimulus, dV/dt_max 246 mV/ms, APD30/50/80/90 271.1, 297.3, 316.1, 321.8 ms. 0D cell: activation 1.0 ms, APD90 323.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 272, 72.57, 35.67, 21.71, 14.57 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 716 | C_Na +0.92, D -0.40 | 0.482 |
| v1 | 318 | D +0.91, C_Na +0.40 | 0.195 |
| v2 | 153 | C_CaL -0.91, C_to +0.30, C_pK +0.18 | 1.196 |
| v3 | 61.7 | C_to -0.78, C_Ks +0.34, C_NaK +0.31 | 0.498 |
| v4 | 48.1 | C_K1 +0.73, C_NaCa -0.40, C_to +0.36 | 0.126 |
| v5 | 31.6 | C_Ks +0.75, C_pK -0.50, C_Kr +0.25 | 0.629 |
| v6 | 22.4 | C_pK +0.69, C_to +0.38, C_NaK +0.37 | 0.065 |
| v7 | 17.3 | C_NaCa +0.62, C_Kr +0.45, C_K1 +0.37 | 0.163 |
| v8 | 5.95 | C_Kr +0.75, C_K1 -0.42, C_NaCa -0.37 | 0.068 |
| v9 | 3.7 | C_NaK -0.60, C_NaCa -0.51, C_Ks +0.39 | 0.063 |
| v10 | 1.63 | C_bCa +0.78, C_NaK +0.39, C_pCa +0.35 | 0.095 |
| v11 | 0.0822 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.062 |
| v12 | 0.00721 | C_bNa -0.93, C_bCa +0.35 | 0.030 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.85 | 0.85 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.35 | 0.35 |
| C_NaCa | 0.22 | 0.22 |
| C_K1 | 0.31 | 0.31 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 623 | C_Na +1.00 | 0.508 | 0.512 |
| v1 | 162 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.104 | 1.069 |
| v2 | 79.8 | C_to -0.77, C_CaL -0.34, C_Ks +0.31 | 0.677 | 0.651 |
| v3 | 48.6 | C_K1 +0.77, C_NaCa -0.41, C_Kr +0.30 | 0.195 | 0.176 |
| v4 | 32.6 | C_Ks -0.74, C_pK +0.57, C_Kr -0.23 | 0.599 | 0.629 |
| v5 | 17.2 | C_NaCa -0.63, C_Kr -0.45, C_K1 -0.37 | 0.123 | 0.175 |
| v6 | 12.2 | C_pK +0.64, C_CaL +0.43, C_K1 -0.29 | 0.034 | 0.054 |
| v7 | 6.09 | C_Kr -0.73, C_Ks +0.41, C_K1 +0.37 | 0.061 | 0.059 |
| v8 | 3.9 | C_NaK -0.63, C_NaCa -0.56, C_bCa +0.36 | 0.078 | 0.088 |
| v9 | 1.06 | C_bCa -0.76, C_NaK -0.46, C_pCa -0.32 | 0.057 | 0.083 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.21 | 0.042 | 0.068 |
| v11 | 0.00812 | C_bNa -0.93, C_bCa +0.35 | 0.015 | 0.030 |
| v12 | -0 | D +1.00 | 0.000 | 0.126 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.65 | 0.65 | 0.65 | 0.65 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.29 | 0.29 | 0.29 | 0.29 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.23 | 0.23 | 0.23 | 0.23 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

