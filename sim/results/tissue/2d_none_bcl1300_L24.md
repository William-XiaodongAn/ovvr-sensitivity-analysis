# 2D: test3(none) (BCL 1300 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 260.7 ms after the stimulus, dV/dt_max 299 mV/ms, APD30/50/80/90 256.8, 281.0, 298.8, 304.3 ms. 0D cell: activation 1.0 ms, APD90 304.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255.3, 79.13, 39.85, 22.21, 16.57 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 779 | C_Na +0.92, D -0.40 | 0.470 |
| v1 | 349 | D +0.92, C_Na +0.40 | 0.152 |
| v2 | 167 | C_CaL -0.90, C_to +0.33, C_pK +0.18 | 1.059 |
| v3 | 69.9 | C_to -0.80, C_Ks +0.41, C_NaK +0.27 | 0.545 |
| v4 | 49.2 | C_K1 +0.73, C_NaCa -0.42, C_Kr +0.30 | 0.171 |
| v5 | 36 | C_Ks +0.74, C_pK -0.53, C_K1 -0.23 | 0.596 |
| v6 | 20.7 | C_pK +0.70, C_CaL +0.38, C_to +0.38 | 0.033 |
| v7 | 18 | C_NaCa +0.59, C_Kr +0.46, C_NaK -0.41 | 0.120 |
| v8 | 6.16 | C_Kr +0.74, C_K1 -0.46, C_NaCa -0.35 | 0.039 |
| v9 | 4.09 | C_NaK -0.62, C_NaCa -0.54, C_bCa +0.32 | 0.079 |
| v10 | 1.55 | C_bCa +0.79, C_NaK +0.40, C_pCa +0.33 | 0.062 |
| v11 | 0.0864 | C_pCa -0.94, C_bCa +0.23, C_NaK +0.21 | 0.043 |
| v12 | 0.00824 | C_bNa -0.93, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.31 | 0.31 |
| C_Kr | 0.29 | 0.29 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.26 | 0.26 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

