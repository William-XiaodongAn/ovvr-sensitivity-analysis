# 2D: Chloropromazine I (BCL 1000 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 264.5 ms after the stimulus, dV/dt_max 285 mV/ms, APD30/50/80/90 253.1, 277.6, 295.9, 301.7 ms. 0D cell: activation 0.9 ms, APD90 302.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.3, 76.03, 38.57, 24.16, 15.62 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 757 | C_Na +0.92, D -0.40 | 0.475 |
| v1 | 338 | D +0.91, C_Na +0.40 | 0.149 |
| v2 | 160 | C_CaL -0.90, C_to +0.30, C_NaK +0.18 | 1.176 |
| v3 | 66.7 | C_to -0.75, C_Ks +0.37, C_NaK +0.32 | 0.523 |
| v4 | 53.2 | C_K1 +0.68, C_NaCa -0.48, C_to +0.39 | 0.122 |
| v5 | 34.1 | C_Ks +0.76, C_pK -0.49, C_Kr +0.26 | 0.582 |
| v6 | 21.5 | C_pK +0.69, C_NaK +0.40, C_CaL +0.36 | 0.061 |
| v7 | 18.4 | C_NaCa +0.58, C_Kr +0.48, C_K1 +0.43 | 0.116 |
| v8 | 6.35 | C_Kr -0.68, C_NaCa +0.46, C_K1 +0.45 | 0.065 |
| v9 | 4.76 | C_NaK -0.57, C_Ks +0.42, C_NaCa -0.40 | 0.054 |
| v10 | 1.73 | C_bCa +0.78, C_NaK +0.37, C_pCa +0.37 | 0.058 |
| v11 | 0.0723 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.22 | 0.052 |
| v12 | 0.00923 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.85 | 0.85 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.35 | 0.35 |
| C_NaCa | 0.26 | 0.26 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

