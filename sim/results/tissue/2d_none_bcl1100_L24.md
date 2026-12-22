# 2D: test3(none) (BCL 1100 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 263.2 ms after the stimulus, dV/dt_max 292 mV/ms, APD30/50/80/90 254.1, 278.2, 296.1, 301.8 ms. 0D cell: activation 0.9 ms, APD90 302.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 249.6, 77.3, 39.05, 23.4, 15.96 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 766 | C_Na +0.92, D -0.40 | 0.480 |
| v1 | 342 | D +0.92, C_Na +0.40 | 0.150 |
| v2 | 163 | C_CaL -0.90, C_to +0.31, C_pK +0.17 | 1.143 |
| v3 | 67.8 | C_to -0.78, C_Ks +0.39, C_NaK +0.30 | 0.532 |
| v4 | 51.8 | C_K1 +0.70, C_NaCa -0.47, C_to +0.33 | 0.127 |
| v5 | 34.7 | C_Ks +0.75, C_pK -0.50, C_Kr +0.24 | 0.577 |
| v6 | 21.3 | C_pK +0.70, C_CaL +0.37, C_NaK +0.36 | 0.047 |
| v7 | 18.4 | C_NaCa +0.58, C_Kr +0.48, C_K1 +0.42 | 0.120 |
| v8 | 6.33 | C_Kr -0.71, C_K1 +0.46, C_NaCa +0.42 | 0.057 |
| v9 | 4.57 | C_NaK -0.60, C_NaCa -0.46, C_Ks +0.39 | 0.065 |
| v10 | 1.68 | C_bCa +0.79, C_NaK +0.38, C_pCa +0.36 | 0.055 |
| v11 | 0.0769 | C_pCa -0.93, C_bCa +0.26, C_NaK +0.22 | 0.040 |
| v12 | 0.00895 | C_bNa -0.94, C_bCa +0.34 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.87 | 0.87 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.34 | 0.34 |
| C_Kr | 0.34 | 0.34 |
| C_NaCa | 0.22 | 0.22 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

