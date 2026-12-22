# 2D: Mexiletine I (BCL 1000 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 280.2 ms after the stimulus, dV/dt_max 245 mV/ms, APD30/50/80/90 268.3, 294.5, 313.5, 319.3 ms. 0D cell: activation 1.0 ms, APD90 320.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 267.9, 71.02, 35.15, 22.54, 14.12 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 705 | C_Na +0.91, D -0.42 | 0.495 |
| v1 | 313 | D +0.91, C_Na +0.42 | 0.168 |
| v2 | 149 | C_CaL -0.91, C_to +0.27, C_NaK +0.19 | 1.250 |
| v3 | 59.9 | C_to -0.71, C_NaK +0.35, C_Ks +0.32 | 0.499 |
| v4 | 49.3 | C_K1 +0.67, C_to +0.49, C_NaCa -0.40 | 0.127 |
| v5 | 30.8 | C_Ks +0.75, C_pK -0.46, C_Kr +0.29 | 0.592 |
| v6 | 23 | C_pK +0.70, C_NaK +0.40, C_to +0.36 | 0.083 |
| v7 | 17.6 | C_NaCa +0.61, C_Kr +0.45, C_K1 +0.40 | 0.129 |
| v8 | 6.1 | C_Kr +0.73, C_K1 -0.42, C_NaCa -0.41 | 0.061 |
| v9 | 3.96 | C_NaK -0.58, C_NaCa -0.45, C_Ks +0.44 | 0.057 |
| v10 | 1.71 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.37 | 0.066 |
| v11 | 0.0716 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.23 | 0.054 |
| v12 | 0.00761 | C_bNa -0.94, C_bCa +0.34 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.79 | 0.79 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.40 | 0.40 |
| C_NaCa | 0.30 | 0.30 |
| C_K1 | 0.38 | 0.38 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.42 | 0.42 |

