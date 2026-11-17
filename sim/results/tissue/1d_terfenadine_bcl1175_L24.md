# 1D: Terfenadine I (BCL 1175 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1175_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.5 ms after the stimulus, dV/dt_max 298 mV/ms, APD30/50/80/90 264.5, 292.1, 313.0, 319.3 ms. 0D cell: activation 0.9 ms, APD90 319.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.3, 77.67, 39.94, 22.66, 17.32 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 772 | C_Na +0.92, D -0.38 | 0.479 |
| v1 | 344 | D +0.92, C_Na +0.38 | 0.134 |
| v2 | 164 | C_CaL -0.90, C_to +0.33, C_pK +0.18 | 1.016 |
| v3 | 70 | C_to -0.79, C_Ks +0.44, C_NaK +0.28 | 0.546 |
| v4 | 50.4 | C_K1 +0.77, C_NaCa -0.44, C_to +0.25 | 0.172 |
| v5 | 37.5 | C_Ks +0.76, C_pK -0.54, C_to +0.23 | 0.609 |
| v6 | 21.2 | C_pK +0.67, C_CaL +0.39, C_to +0.38 | 0.054 |
| v7 | 16.5 | C_NaCa +0.63, C_K1 +0.46, C_Kr +0.34 | 0.133 |
| v8 | 4.72 | C_Kr -0.73, C_NaCa +0.47, C_NaK +0.32 | 0.050 |
| v9 | 4.1 | C_NaK -0.56, C_Kr -0.51, C_NaCa -0.39 | 0.057 |
| v10 | 1.64 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.35 | 0.058 |
| v11 | 0.0818 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.041 |
| v12 | 0.00744 | C_bNa -0.94, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.18 | 0.18 |
| C_NaCa | 0.15 | 0.15 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 682 | C_Na +1.00 | 0.531 | 0.503 |
| v1 | 174 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.950 | 0.893 |
| v2 | 89.3 | C_to -0.77, C_Ks +0.38, C_CaL -0.35 | 0.665 | 0.620 |
| v3 | 50.7 | C_K1 +0.78, C_NaCa -0.44, C_NaK +0.24 | 0.227 | 0.224 |
| v4 | 38.8 | C_Ks -0.76, C_pK +0.57, C_K1 +0.19 | 0.608 | 0.615 |
| v5 | 16.5 | C_NaCa -0.64, C_K1 -0.47, C_NaK +0.35 | 0.126 | 0.144 |
| v6 | 14.6 | C_pK -0.69, C_CaL -0.45, C_Ks -0.35 | 0.025 | 0.029 |
| v7 | 4.93 | C_Kr +0.86, C_K1 -0.30, C_NaCa -0.27 | 0.045 | 0.034 |
| v8 | 4.3 | C_NaK -0.65, C_NaCa -0.55, C_bCa +0.34 | 0.081 | 0.075 |
| v9 | 1.05 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.32 | 0.050 | 0.054 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.035 | 0.035 |
| v11 | 0.00868 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.15 | 0.15 | 0.15 | 0.15 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

