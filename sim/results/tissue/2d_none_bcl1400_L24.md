# 2D: test3(none) (BCL 1400 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 259.7 ms after the stimulus, dV/dt_max 306 mV/ms, APD30/50/80/90 257.6, 281.9, 299.6, 305.1 ms. 0D cell: activation 1.0 ms, APD90 305.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 254.4, 79.85, 40.12, 21.82, 16.82 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 786 | C_Na +0.92, D -0.40 | 0.477 |
| v1 | 352 | D +0.92, C_Na +0.40 | 0.147 |
| v2 | 169 | C_CaL -0.90, C_to +0.34, C_pK +0.18 | 1.009 |
| v3 | 70.8 | C_to -0.80, C_Ks +0.41, C_NaK +0.26 | 0.550 |
| v4 | 48.4 | C_K1 +0.73, C_NaCa -0.40, C_Kr +0.32 | 0.207 |
| v5 | 36.4 | C_Ks +0.74, C_pK -0.54, C_K1 -0.26 | 0.583 |
| v6 | 20.4 | C_pK +0.69, C_CaL +0.38, C_to +0.38 | 0.029 |
| v7 | 17.8 | C_NaCa +0.59, C_Kr +0.45, C_NaK -0.43 | 0.114 |
| v8 | 6.13 | C_Kr +0.74, C_K1 -0.46, C_NaCa -0.34 | 0.042 |
| v9 | 3.94 | C_NaK -0.62, C_NaCa -0.57, C_bCa +0.32 | 0.074 |
| v10 | 1.5 | C_bCa +0.78, C_NaK +0.42, C_pCa +0.32 | 0.049 |
| v11 | 0.0881 | C_pCa -0.94, C_bCa +0.21, C_NaK +0.21 | 0.032 |
| v12 | 0.00808 | C_bNa -0.93, C_bCa +0.35 | 0.012 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.30 | 0.30 |
| C_Kr | 0.27 | 0.27 |
| C_NaCa | 0.18 | 0.18 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

