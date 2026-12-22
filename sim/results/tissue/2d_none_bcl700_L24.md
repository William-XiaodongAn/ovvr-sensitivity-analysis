# 2D: test3(none) (BCL 700 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 271.1 ms after the stimulus, dV/dt_max 262 mV/ms, APD30/50/80/90 241.9, 266.1, 284.8, 291.2 ms. 0D cell: activation 0.9 ms, APD90 292.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.5, 70.92, 36.57, 27.67, 13.64 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 725 | C_Na +0.91, D -0.41 | 0.483 |
| v1 | 323 | D +0.91, C_Na +0.41 | 0.162 |
| v2 | 148 | C_CaL -0.91, C_to +0.27, C_NaK +0.22 | 1.348 |
| v3 | 68.1 | C_K1 +0.56, C_NaCa -0.55, C_NaK +0.36 | 0.366 |
| v4 | 54 | C_to +0.79, C_K1 +0.36, C_Ks -0.31 | 0.356 |
| v5 | 30.3 | C_Ks +0.73, C_Kr +0.37, C_pK -0.36 | 0.499 |
| v6 | 21.3 | C_pK +0.58, C_NaK +0.54, C_K1 -0.38 | 0.141 |
| v7 | 18.1 | C_pK +0.54, C_NaCa +0.50, C_Kr +0.47 | 0.074 |
| v8 | 7.23 | C_NaCa +0.52, C_Kr -0.52, C_K1 +0.44 | 0.092 |
| v9 | 4.97 | C_Ks +0.54, C_Kr -0.51, C_NaK -0.41 | 0.044 |
| v10 | 1.85 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.33 | 0.052 |
| v11 | 0.0738 | C_pCa -0.92, C_bCa +0.31, C_NaK +0.22 | 0.055 |
| v12 | 0.0109 | C_bNa -0.94, C_bCa +0.33 | 0.017 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.95 | 0.41 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.83 | 0.75 |
| C_pK | 0.44 | 0.39 |
| C_NaK | 0.44 | 0.24 |
| C_Kr | 0.48 | 0.38 |
| C_NaCa | 0.65 | 0.20 |
| C_K1 | 0.68 | 0.10 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.07 | 0.03 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

