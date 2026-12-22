# 2D: test3(none) (BCL 300 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 9750 rows.

Measured cell: activation 53.6 ms after the stimulus, dV/dt_max 119 mV/ms, APD30/50/80/90 169.7, 190.1, 207.7, 214.1 ms. 0D cell: activation 1.0 ms, APD90 214.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 194.9, 43.96, 36.95, 18.37, 10.06 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 518 | C_Na +0.87, D -0.49 | 0.573 |
| v1 | 215 | D +0.87, C_Na +0.49 | 0.249 |
| v2 | 96.7 | C_CaL -0.74, C_NaK +0.37, C_K1 +0.34 | inf |
| v3 | 81.8 | C_K1 +0.61, C_CaL +0.56, C_NaCa -0.53 | 0.476 |
| v4 | 26.2 | C_Ks +0.68, C_NaK +0.45, C_to -0.30 | 0.391 |
| v5 | 21.9 | C_NaCa -0.64, C_K1 -0.51, C_Kr -0.48 | 0.242 |
| v6 | 14.7 | C_to -0.93, C_NaK -0.24, C_CaL -0.23 | 0.033 |
| v7 | 8.11 | C_Kr -0.50, C_NaK +0.49, C_pK +0.46 | 0.121 |
| v8 | 4.6 | C_Kr +0.60, C_Ks -0.57, C_pK +0.42 | 0.088 |
| v9 | 1.74 | C_pK -0.64, C_bCa -0.44, C_NaK +0.41 | 0.110 |
| v10 | 0.86 | C_bCa -0.75, C_pK +0.44, C_pCa -0.34 | 0.043 |
| v11 | 0.0449 | C_pCa +0.91, C_bCa -0.29, C_NaK -0.21 | 0.083 |
| v12 | 0.00738 | C_bNa -0.93, C_bCa +0.35 | 0.025 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.87 | 0.87 |
| C_to | 0.32 | 0.32 |
| C_CaL | 0.97 | 0.97 |
| C_Ks | 0.70 | 0.70 |
| C_pK | 0.06 | 0.06 |
| C_NaK | 0.58 | 0.58 |
| C_Kr | 0.40 | 0.40 |
| C_NaCa | 0.62 | 0.62 |
| C_K1 | 0.75 | 0.75 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.10 | 0.10 |
| C_bNa | 0.03 | 0.03 |
| D | 0.49 | 0.49 |

