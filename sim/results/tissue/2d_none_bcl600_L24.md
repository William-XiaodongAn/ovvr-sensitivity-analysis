# 2D: test3(none) (BCL 600 ms, activation window, currents every 0.04 ms)

2D tissue of 1024 x 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 2 isolated stimulated cells per side at the corner; prepace 1000 s (saved steady state steady_states/2d_none_bcl600_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 275.4 ms after the stimulus, dV/dt_max 249 mV/ms, APD30/50/80/90 234.0, 258.0, 276.8, 283.3 ms. 0D cell: activation 0.9 ms, APD90 284.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.9, 67.67, 35.71, 28.5, 12.6 ...

## 2D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 709 | C_Na +0.91, D -0.41 | 0.485 |
| v1 | 314 | D +0.91, C_Na +0.41 | 0.157 |
| v2 | 141 | C_CaL -0.91, C_to +0.25, C_NaK +0.24 | 1.387 |
| v3 | 71.2 | C_NaCa -0.61, C_K1 +0.60, C_NaK +0.34 | 0.314 |
| v4 | 50.5 | C_to +0.83, C_Ks -0.34, C_K1 +0.27 | 0.376 |
| v5 | 28.4 | C_Ks -0.70, C_Kr -0.43, C_to -0.35 | 0.436 |
| v6 | 20.8 | C_NaK +0.57, C_K1 -0.46, C_pK +0.43 | 0.156 |
| v7 | 17.3 | C_pK +0.68, C_NaCa +0.44, C_Kr +0.39 | 0.059 |
| v8 | 7.37 | C_Kr +0.52, C_NaCa -0.51, C_K1 -0.45 | 0.100 |
| v9 | 4.58 | C_Ks +0.57, C_Kr -0.49, C_NaK -0.39 | 0.046 |
| v10 | 1.84 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.30 | 0.048 |
| v11 | 0.0792 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.057 |
| v12 | 0.0108 | C_bNa -0.94, C_bCa +0.33 | 0.021 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.94 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.80 | 0.79 |
| C_pK | 0.35 | 0.35 |
| C_NaK | 0.47 | 0.33 |
| C_Kr | 0.51 | 0.44 |
| C_NaCa | 0.68 | 0.30 |
| C_K1 | 0.66 | 0.28 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.05 |
| C_bNa | 0.04 | 0.01 |
| D | 0.42 | 0.42 |

