# 2D: test3(none) (BCL 350 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 11000 rows.

Measured cell: activation 322.1 ms after the stimulus, dV/dt_max 157 mV/ms, APD30/50/80/90 185.8, 207.2, 225.1, 231.6 ms. 0D cell: activation 1.0 ms, APD90 234.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 221, 49.57, 35.08, 22.4, 9.702 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 578 | C_Na +0.89, D -0.46 | 0.530 |
| v1 | 246 | D +0.89, C_Na +0.46 | 0.213 |
| v2 | 105 | C_CaL -0.88, C_NaK +0.33, C_Kr +0.16 | 1.524 |
| v3 | 79 | C_NaCa +0.67, C_K1 -0.61, C_CaL -0.29 | 0.410 |
| v4 | 29.9 | C_to -0.58, C_Ks +0.58, C_NaK +0.37 | 0.390 |
| v5 | 20.7 | C_to +0.56, C_Kr +0.53, C_NaCa +0.42 | 0.182 |
| v6 | 18.9 | C_to +0.56, C_NaK +0.48, C_K1 -0.47 | 0.093 |
| v7 | 9.83 | C_pK -0.60, C_NaK -0.45, C_NaCa -0.42 | 0.105 |
| v8 | 5.42 | C_Kr +0.65, C_Ks -0.42, C_pK +0.41 | 0.132 |
| v9 | 2.31 | C_pK +0.60, C_Ks +0.51, C_NaK -0.43 | 0.071 |
| v10 | 1.21 | C_bCa -0.81, C_pCa -0.35, C_pK +0.30 | 0.043 |
| v11 | 0.0612 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.21 | 0.071 |
| v12 | 0.00668 | C_bNa -0.94, C_bCa +0.34 | 0.017 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.60 | 0.60 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.60 | 0.60 |
| C_pK | 0.09 | 0.09 |
| C_NaK | 0.55 | 0.55 |
| C_Kr | 0.38 | 0.38 |
| C_NaCa | 0.69 | 0.69 |
| C_K1 | 0.66 | 0.66 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 |
| D | 0.46 | 0.46 |

