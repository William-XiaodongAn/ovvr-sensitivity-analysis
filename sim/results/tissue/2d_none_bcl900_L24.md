# 2D: test3(none) (BCL 900 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 266.3 ms after the stimulus, dV/dt_max 281 mV/ms, APD30/50/80/90 250.0, 274.2, 292.5, 298.4 ms. 0D cell: activation 0.9 ms, APD90 299.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.4, 74.93, 38.09, 25.27, 15.13 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 749 | C_Na +0.92, D -0.40 | 0.483 |
| v1 | 334 | D +0.91, C_Na +0.40 | 0.156 |
| v2 | 157 | C_CaL -0.91, C_to +0.29, C_NaK +0.19 | 1.231 |
| v3 | 66.1 | C_to -0.68, C_NaK +0.35, C_K1 +0.34 | 0.502 |
| v4 | 54.9 | C_K1 +0.61, C_to +0.52, C_NaCa -0.47 | 0.196 |
| v5 | 33.1 | C_Ks +0.75, C_pK -0.46, C_Kr +0.30 | 0.556 |
| v6 | 21.6 | C_pK +0.68, C_NaK +0.44, C_CaL +0.35 | 0.088 |
| v7 | 18.6 | C_NaCa +0.56, C_Kr +0.50, C_K1 +0.43 | 0.115 |
| v8 | 6.69 | C_Kr -0.62, C_NaCa +0.50, C_K1 +0.45 | 0.087 |
| v9 | 5 | C_NaK -0.52, C_Ks +0.47, C_Kr -0.42 | 0.052 |
| v10 | 1.79 | C_bCa +0.78, C_pCa +0.37, C_NaK +0.36 | 0.055 |
| v11 | 0.0695 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.046 |
| v12 | 0.00994 | C_bNa -0.94, C_bCa +0.34 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.78 | 0.78 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.51 | 0.51 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.41 | 0.41 |
| C_NaCa | 0.35 | 0.35 |
| C_K1 | 0.36 | 0.36 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.41 | 0.41 |

