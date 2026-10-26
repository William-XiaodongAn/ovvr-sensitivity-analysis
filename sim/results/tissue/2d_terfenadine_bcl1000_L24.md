# 2D: Terfenadine I (BCL 1000 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 264.5 ms after the stimulus, dV/dt_max 276 mV/ms, APD30/50/80/90 262.0, 289.7, 311.0, 317.6 ms. 0D cell: activation 0.9 ms, APD90 318.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.9, 75.81, 39.14, 24, 16.66 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 758 | C_Na +0.92, D -0.40 | 0.458 |
| v1 | 338 | D +0.91, C_Na +0.40 | 0.146 |
| v2 | 160 | C_CaL -0.90, C_to +0.30, C_NaK +0.18 | 1.135 |
| v3 | 67.3 | C_to -0.76, C_Ks +0.42, C_NaK +0.31 | 0.493 |
| v4 | 53.2 | C_K1 +0.73, C_NaCa -0.48, C_to +0.34 | 0.138 |
| v5 | 36.2 | C_Ks +0.77, C_pK -0.51, C_to +0.26 | 0.637 |
| v6 | 22.3 | C_pK +0.67, C_NaK +0.40, C_CaL +0.37 | 0.087 |
| v7 | 16.8 | C_NaCa +0.62, C_K1 +0.49, C_Kr +0.35 | 0.144 |
| v8 | 5.21 | C_NaCa +0.55, C_Kr -0.52, C_NaK +0.49 | 0.068 |
| v9 | 4.27 | C_Kr -0.72, C_NaK -0.41, C_Ks +0.37 | 0.079 |
| v10 | 1.75 | C_bCa +0.78, C_pCa +0.37, C_NaK +0.36 | 0.070 |
| v11 | 0.0711 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.072 |
| v12 | 0.00785 | C_bNa -0.94, C_bCa +0.34 | 0.041 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.21 | 0.21 |
| C_NaCa | 0.21 | 0.21 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.40 | 0.40 |

