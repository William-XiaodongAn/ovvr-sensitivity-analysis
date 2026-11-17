# 1D: Chloropromazine I (BCL 600 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl600_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 188.7 ms after the stimulus, dV/dt_max 254 mV/ms, APD30/50/80/90 234.7, 258.9, 278.0, 284.6 ms. 0D cell: activation 0.9 ms, APD90 286.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 234, 67.47, 35.64, 28.38, 12.61 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 709 | C_Na +0.92, D -0.40 | 0.494 |
| v1 | 314 | D +0.92, C_Na +0.40 | 0.149 |
| v2 | 140 | C_CaL -0.91, C_to +0.26, C_NaK +0.24 | 1.371 |
| v3 | 70.9 | C_NaCa -0.61, C_K1 +0.60, C_NaK +0.34 | 0.331 |
| v4 | 51.1 | C_to +0.83, C_Ks -0.34, C_K1 +0.28 | 0.384 |
| v5 | 28.3 | C_Ks +0.71, C_Kr +0.41, C_to +0.34 | 0.434 |
| v6 | 20.6 | C_NaK +0.56, C_K1 -0.47, C_pK +0.42 | 0.164 |
| v7 | 17.1 | C_pK +0.68, C_NaCa +0.45, C_Kr +0.39 | 0.048 |
| v8 | 7.22 | C_Kr +0.52, C_NaCa -0.51, C_K1 -0.44 | 0.109 |
| v9 | 4.55 | C_Ks +0.56, C_Kr -0.51, C_NaK -0.39 | 0.046 |
| v10 | 1.85 | C_bCa +0.80, C_pCa +0.38, C_NaK +0.30 | 0.040 |
| v11 | 0.0777 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.059 |
| v12 | 0.0106 | C_bNa -0.94, C_bCa +0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.93 |
| C_CaL | 0.95 | 0.94 |
| C_Ks | 0.81 | 0.80 |
| C_pK | 0.37 | 0.37 |
| C_NaK | 0.47 | 0.33 |
| C_Kr | 0.50 | 0.43 |
| C_NaCa | 0.68 | 0.29 |
| C_K1 | 0.66 | 0.29 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.05 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 614 | C_Na +1.00 | 0.517 | 0.520 |
| v1 | 151 | C_CaL +0.80, C_to -0.54, C_NaK -0.19 | 1.222 | 1.175 |
| v2 | 79.7 | C_to -0.66, C_NaK +0.39, C_NaCa -0.33 | 0.708 | 0.683 |
| v3 | 63.5 | C_K1 -0.60, C_NaCa +0.55, C_to -0.43 | 0.346 | 0.337 |
| v4 | 28.2 | C_Ks -0.72, C_pK +0.47, C_Kr -0.41 | 0.433 | 0.435 |
| v5 | 18.3 | C_K1 -0.55, C_NaCa -0.51, C_Kr -0.42 | 0.090 | 0.108 |
| v6 | 11.5 | C_pK -0.72, C_CaL -0.38, C_Kr -0.33 | 0.077 | 0.078 |
| v7 | 7.21 | C_NaK +0.53, C_NaCa +0.52, C_Kr -0.44 | 0.109 | 0.112 |
| v8 | 5.39 | C_Ks +0.55, C_Kr -0.52, C_NaK -0.44 | 0.037 | 0.045 |
| v9 | 1.09 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.36 | 0.042 | 0.045 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.050 | 0.048 |
| v11 | 0.0107 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.87 | 0.97 | 0.87 |
| C_CaL | 0.90 | 0.85 | 0.90 | 0.85 |
| C_Ks | 0.79 | 0.78 | 0.79 | 0.78 |
| C_pK | 0.52 | 0.51 | 0.52 | 0.51 |
| C_NaK | 0.44 | 0.44 | 0.44 | 0.44 |
| C_Kr | 0.48 | 0.47 | 0.48 | 0.47 |
| C_NaCa | 0.67 | 0.38 | 0.67 | 0.38 |
| C_K1 | 0.67 | 0.29 | 0.67 | 0.29 |
| C_bCa | 0.12 | 0.09 | 0.12 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

