# 2D: test1(cisapride) (BCL 1000 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 264.5 ms after the stimulus, dV/dt_max 287 mV/ms, APD30/50/80/90 264.4, 293.1, 315.3, 322.1 ms. 0D cell: activation 0.9 ms, APD90 322.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.7, 75.86, 39.36, 23.99, 16.99 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 757 | C_Na +0.92, D -0.40 | 0.478 |
| v1 | 338 | D +0.91, C_Na +0.40 | 0.152 |
| v2 | 160 | C_CaL -0.90, C_to +0.30, C_NaK +0.18 | 1.071 |
| v3 | 67.6 | C_to -0.77, C_Ks +0.43, C_NaK +0.31 | 0.536 |
| v4 | 53.2 | C_K1 +0.74, C_NaCa -0.47, C_to +0.33 | 0.152 |
| v5 | 36.9 | C_Ks +0.77, C_pK -0.52, C_to +0.26 | 0.604 |
| v6 | 22.5 | C_pK +0.67, C_NaK +0.40, C_CaL +0.38 | 0.082 |
| v7 | 16.4 | C_NaCa +0.63, C_K1 +0.50, C_pK +0.30 | 0.138 |
| v8 | 5.01 | C_NaCa +0.57, C_NaK +0.56, C_Kr -0.35 | 0.078 |
| v9 | 3.89 | C_Kr +0.84, C_Ks -0.31, C_NaK +0.31 | 0.030 |
| v10 | 1.75 | C_bCa -0.78, C_pCa -0.37, C_NaK -0.36 | 0.057 |
| v11 | 0.0708 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.043 |
| v12 | 0.00749 | C_bNa -0.94, C_bCa +0.34 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.17 | 0.17 |
| C_NaCa | 0.20 | 0.20 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.40 | 0.40 |

