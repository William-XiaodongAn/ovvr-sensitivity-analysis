# 2D: test3(none) (BCL 500 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 284.0 ms after the stimulus, dV/dt_max 229 mV/ms, APD30/50/80/90 220.8, 244.2, 263.0, 269.6 ms. 0D cell: activation 0.9 ms, APD90 271.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.2, 62.75, 35.22, 28.2, 11.4 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 680 | C_Na +0.91, D -0.42 | 0.493 |
| v1 | 299 | D +0.90, C_Na +0.42 | 0.165 |
| v2 | 130 | C_CaL -0.91, C_NaK +0.26, C_to +0.23 | 1.424 |
| v3 | 75 | C_NaCa -0.65, C_K1 +0.61, C_NaK +0.31 | 0.302 |
| v4 | 44.5 | C_to +0.83, C_Ks -0.37, C_NaK -0.23 | 0.393 |
| v5 | 26.1 | C_Ks -0.62, C_Kr -0.49, C_to -0.42 | 0.346 |
| v6 | 20.4 | C_NaK -0.55, C_K1 +0.52, C_Kr +0.37 | 0.132 |
| v7 | 15.2 | C_pK +0.76, C_NaCa +0.38, C_Ks -0.28 | 0.057 |
| v8 | 7.22 | C_Kr -0.56, C_NaCa +0.47, C_K1 +0.46 | 0.129 |
| v9 | 3.81 | C_Ks +0.59, C_pK +0.44, C_Kr -0.41 | 0.045 |
| v10 | 1.73 | C_bCa -0.81, C_pCa -0.37, C_bNa -0.28 | 0.041 |
| v11 | 0.0819 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.054 |
| v12 | 0.00942 | C_bNa +0.94, C_bCa -0.33 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.86 |
| C_CaL | 0.96 | 0.91 |
| C_Ks | 0.74 | 0.39 |
| C_pK | 0.25 | 0.18 |
| C_NaK | 0.50 | 0.35 |
| C_Kr | 0.57 | 0.18 |
| C_NaCa | 0.71 | 0.16 |
| C_K1 | 0.65 | 0.22 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.43 | 0.43 |

