# 2D: Sotalol I (BCL 1000 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 261.4 ms after the stimulus, dV/dt_max 300 mV/ms, APD30/50/80/90 248.8, 274.8, 294.9, 301.1 ms. 0D cell: activation 1.0 ms, APD90 301.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 254.4, 68.52, 35.15, 21.97, 13.69 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 783 | C_Na +0.92, D -0.40 | 0.476 |
| v1 | 348 | D +0.92, C_Na +0.40 | 0.140 |
| v2 | 138 | C_CaL -0.88, C_to +0.38, C_NaK +0.17 | 0.982 |
| v3 | 60.4 | C_to -0.72, C_Ks +0.41, C_NaK +0.35 | 0.594 |
| v4 | 48 | C_K1 +0.76, C_NaCa -0.40, C_to +0.36 | 0.155 |
| v5 | 29.5 | C_Ks +0.78, C_pK -0.48, C_to +0.27 | 0.541 |
| v6 | 17.7 | C_NaK +0.50, C_NaCa -0.47, C_K1 -0.47 | 0.135 |
| v7 | 15.5 | C_pK -0.70, C_NaCa -0.43, C_Kr -0.32 | 0.050 |
| v8 | 4.44 | C_Kr -0.79, C_NaCa +0.42, C_K1 +0.30 | 0.046 |
| v9 | 3.61 | C_NaK -0.59, C_NaCa -0.45, C_Ks +0.39 | 0.053 |
| v10 | 1.66 | C_bCa +0.80, C_NaK +0.35, C_pCa +0.33 | 0.054 |
| v11 | 0.0924 | C_pCa -0.94, C_bCa +0.23, C_NaK +0.21 | 0.042 |
| v12 | 0.00761 | C_bNa -0.93, C_bCa +0.35 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.54 | 0.54 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.28 | 0.28 |
| C_NaCa | 0.20 | 0.20 |
| C_K1 | 0.29 | 0.29 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

