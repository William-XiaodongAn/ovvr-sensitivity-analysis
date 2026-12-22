# 2D: test3(none) (BCL 400 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s (saved steady state steady_states/2d_none_bcl400_L24.npz), 20 beats, beat 21; A has 12250 rows.

Measured cell: activation 303.9 ms after the stimulus, dV/dt_max 186 mV/ms, APD30/50/80/90 200.3, 222.5, 240.8, 247.4 ms. 0D cell: activation 1.0 ms, APD90 249.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 229.6, 54.96, 35.59, 25.23, 10.36 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 621 | C_Na +0.90, D -0.45 | 0.509 |
| v1 | 268 | D +0.89, C_Na +0.45 | 0.190 |
| v2 | 114 | C_CaL -0.90, C_NaK +0.31, C_to +0.18 | 1.461 |
| v3 | 78.7 | C_NaCa +0.67, C_K1 -0.61, C_NaK -0.27 | 0.356 |
| v4 | 35.2 | C_to +0.75, C_Ks -0.47, C_NaK -0.30 | 0.382 |
| v5 | 23.3 | C_to +0.55, C_Kr +0.53, C_Ks +0.47 | 0.235 |
| v6 | 20 | C_K1 +0.55, C_NaK -0.52, C_Kr +0.35 | 0.094 |
| v7 | 11.7 | C_pK -0.71, C_NaCa -0.39, C_NaK -0.35 | 0.080 |
| v8 | 6.33 | C_Kr -0.63, C_K1 +0.43, C_NaCa +0.37 | 0.143 |
| v9 | 2.88 | C_Ks +0.57, C_pK +0.52, C_NaK -0.44 | 0.056 |
| v10 | 1.47 | C_bCa -0.82, C_pCa -0.36, C_bNa -0.28 | 0.041 |
| v11 | 0.0728 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.21 | 0.065 |
| v12 | 0.00733 | C_bNa +0.94, C_bCa -0.34 | 0.018 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.77 | 0.77 |
| C_CaL | 0.93 | 0.90 |
| C_Ks | 0.49 | 0.49 |
| C_pK | 0.12 | 0.12 |
| C_NaK | 0.51 | 0.43 |
| C_Kr | 0.33 | 0.27 |
| C_NaCa | 0.68 | 0.15 |
| C_K1 | 0.65 | 0.22 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.09 | 0.07 |
| C_bNa | 0.04 | 0.01 |
| D | 0.45 | 0.45 |

