# 2D: test3(none) (BCL 1000 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 264.6 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 252.4, 276.6, 294.7, 300.5 ms. 0D cell: activation 0.9 ms, APD90 301.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.4, 76.21, 38.6, 24.23, 15.59 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 757 | C_Na +0.92, D -0.40 | 0.475 |
| v1 | 338 | D +0.91, C_Na +0.40 | 0.159 |
| v2 | 161 | C_CaL -0.90, C_to +0.30, C_NaK +0.18 | 1.168 |
| v3 | 66.8 | C_to -0.75, C_Ks +0.37, C_NaK +0.32 | 0.543 |
| v4 | 53.4 | C_K1 +0.67, C_NaCa -0.48, C_to +0.40 | 0.155 |
| v5 | 34.1 | C_Ks +0.75, C_pK -0.49, C_Kr +0.27 | 0.576 |
| v6 | 21.5 | C_pK +0.69, C_NaK +0.40, C_CaL +0.36 | 0.084 |
| v7 | 18.5 | C_NaCa +0.57, C_Kr +0.49, C_K1 +0.43 | 0.122 |
| v8 | 6.47 | C_Kr -0.67, C_K1 +0.46, C_NaCa +0.46 | 0.058 |
| v9 | 4.8 | C_NaK -0.57, C_Ks +0.43, C_NaCa -0.40 | 0.059 |
| v10 | 1.73 | C_bCa +0.78, C_NaK +0.37, C_pCa +0.37 | 0.055 |
| v11 | 0.0721 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.22 | 0.066 |
| v12 | 0.00938 | C_bNa -0.94, C_bCa +0.34 | 0.029 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.84 | 0.84 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.85 | 0.85 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.37 | 0.37 |
| C_NaCa | 0.26 | 0.26 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

