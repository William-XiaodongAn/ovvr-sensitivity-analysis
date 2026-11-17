# 1D: Terfenadine I (BCL 975 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl975_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.5 ms after the stimulus, dV/dt_max 286 mV/ms, APD30/50/80/90 261.4, 289.2, 310.4, 317.1 ms. 0D cell: activation 0.9 ms, APD90 317.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.2, 75.48, 38.99, 24.22, 16.55 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 756 | C_Na +0.92, D -0.38 | 0.482 |
| v1 | 337 | D +0.92, C_Na +0.38 | 0.141 |
| v2 | 159 | C_CaL -0.90, C_to +0.31, C_NaK +0.18 | 1.109 |
| v3 | 67.6 | C_to -0.76, C_Ks +0.41, C_NaK +0.32 | 0.531 |
| v4 | 53.7 | C_K1 +0.73, C_NaCa -0.48, C_to +0.35 | 0.143 |
| v5 | 36 | C_Ks +0.78, C_pK -0.51, C_to +0.25 | 0.596 |
| v6 | 21.9 | C_pK +0.66, C_NaK +0.41, C_CaL +0.38 | 0.071 |
| v7 | 16.8 | C_NaCa +0.61, C_K1 +0.49, C_Kr +0.35 | 0.135 |
| v8 | 5.3 | C_NaCa +0.56, C_NaK +0.51, C_Kr -0.46 | 0.073 |
| v9 | 4.28 | C_Kr +0.76, C_NaK +0.38, C_Ks -0.36 | 0.043 |
| v10 | 1.77 | C_bCa -0.78, C_pCa -0.37, C_NaK -0.36 | 0.058 |
| v11 | 0.0711 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.049 |
| v12 | 0.00793 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.37 | 0.37 |
| C_Kr | 0.21 | 0.21 |
| C_NaCa | 0.22 | 0.22 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 664 | C_Na +1.00 | 0.525 | 0.503 |
| v1 | 169 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.017 | 0.967 |
| v2 | 87.2 | C_to -0.77, C_Ks +0.37, C_CaL -0.34 | 0.671 | 0.637 |
| v3 | 54.2 | C_K1 +0.76, C_NaCa -0.50, C_NaK +0.22 | 0.162 | 0.168 |
| v4 | 37 | C_Ks -0.77, C_pK +0.57, C_to -0.15 | 0.592 | 0.596 |
| v5 | 16.8 | C_NaCa +0.62, C_K1 +0.53, C_NaK -0.35 | 0.132 | 0.154 |
| v6 | 13.7 | C_pK -0.70, C_CaL -0.44, C_Ks -0.34 | 0.022 | 0.026 |
| v7 | 5.29 | C_NaCa +0.55, C_NaK +0.53, C_Kr -0.45 | 0.088 | 0.088 |
| v8 | 4.75 | C_Kr -0.75, C_NaK -0.41, C_Ks +0.35 | 0.034 | 0.043 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.42, C_pCa -0.33 | 0.049 | 0.058 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.042 | 0.045 |
| v11 | 0.00917 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.17 | 0.17 | 0.17 | 0.17 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

