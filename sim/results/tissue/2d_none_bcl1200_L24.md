# 2D: test3(none) (BCL 1200 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 261.9 ms after the stimulus, dV/dt_max 296 mV/ms, APD30/50/80/90 255.5, 279.7, 297.5, 303.1 ms. 0D cell: activation 0.9 ms, APD90 303.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 251.4, 78.25, 39.46, 22.7, 16.29 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 773 | C_Na +0.92, D -0.40 | 0.475 |
| v1 | 346 | D +0.92, C_Na +0.40 | 0.149 |
| v2 | 165 | C_CaL -0.90, C_to +0.32, C_pK +0.17 | 1.113 |
| v3 | 68.9 | C_to -0.79, C_Ks +0.40, C_NaK +0.28 | 0.535 |
| v4 | 50.4 | C_K1 +0.72, C_NaCa -0.45, C_to +0.29 | 0.140 |
| v5 | 35.4 | C_Ks +0.75, C_pK -0.52, C_Kr +0.22 | 0.591 |
| v6 | 21 | C_pK +0.70, C_CaL +0.38, C_to +0.37 | 0.028 |
| v7 | 18.2 | C_NaCa +0.59, C_Kr +0.47, C_K1 +0.40 | 0.113 |
| v8 | 6.23 | C_Kr +0.73, C_K1 -0.46, C_NaCa -0.38 | 0.045 |
| v9 | 4.32 | C_NaK -0.62, C_NaCa -0.51, C_Ks +0.35 | 0.067 |
| v10 | 1.62 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.35 | 0.051 |
| v11 | 0.0822 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.036 |
| v12 | 0.00856 | C_bNa -0.94, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.31 | 0.31 |
| C_NaCa | 0.20 | 0.20 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

