# 2D: test3(none) (BCL 450 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 291.8 ms after the stimulus, dV/dt_max 211 mV/ms, APD30/50/80/90 211.7, 234.6, 253.2, 259.8 ms. 0D cell: activation 1.0 ms, APD90 262.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 232.7, 59.32, 35.36, 27.14, 10.87 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 655 | C_Na +0.90, D -0.43 | 0.498 |
| v1 | 286 | D +0.90, C_Na +0.43 | 0.172 |
| v2 | 122 | C_CaL -0.91, C_NaK +0.28, C_to +0.21 | 1.441 |
| v3 | 77.1 | C_NaCa +0.66, C_K1 -0.61, C_NaK -0.30 | 0.322 |
| v4 | 40.3 | C_to +0.81, C_Ks -0.40, C_NaK -0.26 | 0.381 |
| v5 | 24.9 | C_Ks +0.56, C_Kr +0.52, C_to +0.47 | 0.294 |
| v6 | 20.3 | C_K1 +0.54, C_NaK -0.54, C_Kr +0.38 | 0.104 |
| v7 | 13.6 | C_pK -0.76, C_NaCa -0.37, C_Ks +0.32 | 0.075 |
| v8 | 6.92 | C_Kr +0.59, C_K1 -0.46, C_NaCa -0.44 | 0.137 |
| v9 | 3.32 | C_Ks +0.59, C_pK +0.48, C_NaK -0.43 | 0.046 |
| v10 | 1.61 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.28 | 0.038 |
| v11 | 0.0795 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.057 |
| v12 | 0.00823 | C_bNa +0.94, C_bCa -0.33 | 0.016 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.97 | 0.84 |
| C_CaL | 0.97 | 0.91 |
| C_Ks | 0.71 | 0.43 |
| C_pK | 0.20 | 0.15 |
| C_NaK | 0.51 | 0.39 |
| C_Kr | 0.60 | 0.22 |
| C_NaCa | 0.73 | 0.14 |
| C_K1 | 0.64 | 0.21 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.01 |
| D | 0.43 | 0.43 |

