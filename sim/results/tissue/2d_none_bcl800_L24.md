# 2D: test3(none) (BCL 800 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 268.5 ms after the stimulus, dV/dt_max 272 mV/ms, APD30/50/80/90 246.5, 270.7, 289.2, 295.4 ms. 0D cell: activation 0.9 ms, APD90 296.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 240.8, 73.24, 37.42, 26.45, 14.5 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 738 | C_Na +0.91, D -0.41 | 0.482 |
| v1 | 329 | D +0.91, C_Na +0.41 | 0.158 |
| v2 | 154 | C_CaL -0.91, C_to +0.28, C_NaK +0.20 | 1.298 |
| v3 | 66.3 | C_to -0.51, C_K1 +0.48, C_NaCa -0.44 | 0.437 |
| v4 | 55.5 | C_to +0.69, C_K1 +0.49, C_NaCa -0.39 | 0.295 |
| v5 | 31.8 | C_Ks +0.75, C_pK -0.42, C_Kr +0.33 | 0.544 |
| v6 | 21.5 | C_pK +0.64, C_NaK +0.49, C_CaL +0.33 | 0.110 |
| v7 | 18.5 | C_NaCa +0.53, C_Kr +0.49, C_pK +0.43 | 0.091 |
| v8 | 6.99 | C_Kr -0.55, C_NaCa +0.52, C_K1 +0.44 | 0.091 |
| v9 | 5.09 | C_Ks +0.51, C_Kr -0.49, C_NaK -0.45 | 0.048 |
| v10 | 1.83 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.35 | 0.055 |
| v11 | 0.0702 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.056 |
| v12 | 0.0106 | C_bNa -0.94, C_bCa +0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.94 | 0.65 |
| C_CaL | 0.94 | 0.92 |
| C_Ks | 0.84 | 0.80 |
| C_pK | 0.49 | 0.46 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.45 | 0.45 |
| C_NaCa | 0.62 | 0.48 |
| C_K1 | 0.69 | 0.49 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.41 | 0.41 |

