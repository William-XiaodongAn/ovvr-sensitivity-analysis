# 1D: Terfenadine I (BCL 350 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl350_L24.npz), 20 beats, beat 21; A has 11000 rows.

Measured cell: activation 226.7 ms after the stimulus, dV/dt_max 147 mV/ms, APD30/50/80/90 194.1, 218.7, 239.5, 246.6 ms. 0D cell: activation 1.0 ms, APD90 248.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 217.3, 47.25, 34.67, 22.34, 8.805 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 559 | C_Na +0.89, D -0.46 | 0.551 |
| v1 | 238 | D +0.89, C_Na +0.46 | 0.206 |
| v2 | 100 | C_CaL -0.86, C_NaK +0.35, C_Ks +0.20 | 1.475 |
| v3 | 77.2 | C_K1 -0.66, C_NaCa +0.63, C_CaL -0.33 | 0.479 |
| v4 | 30.8 | C_Ks -0.68, C_to +0.50, C_NaK -0.39 | 0.378 |
| v5 | 19.1 | C_to -0.83, C_Ks -0.35, C_CaL -0.29 | 0.085 |
| v6 | 18.1 | C_K1 -0.60, C_NaCa -0.55, C_Kr -0.36 | 0.255 |
| v7 | 9.52 | C_pK -0.71, C_NaK -0.44, C_NaCa -0.36 | 0.097 |
| v8 | 4.22 | C_Kr +0.84, C_K1 -0.28, C_pK +0.27 | 0.107 |
| v9 | 2.26 | C_pK +0.58, C_NaK -0.53, C_Ks +0.44 | 0.090 |
| v10 | 1.19 | C_bCa -0.82, C_pCa -0.36, C_bNa -0.29 | 0.052 |
| v11 | 0.0555 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.21 | 0.073 |
| v12 | 0.00676 | C_bNa -0.94, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 5, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.55 | 0.52 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.73 | 0.71 |
| C_pK | 0.15 | 0.09 |
| C_NaK | 0.64 | 0.55 |
| C_Kr | 0.43 | 0.23 |
| C_NaCa | 0.85 | 0.65 |
| C_K1 | 0.94 | 0.72 |
| C_bCa | 0.17 | 0.11 |
| C_pCa | 0.11 | 0.09 |
| C_bNa | 0.06 | 0.04 |
| D | 0.46 | 0.46 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 464 | C_Na +1.00 | 0.534 | 0.607 |
| v1 | 106 | C_CaL -0.79, C_to +0.48, C_NaK +0.27 | 1.243 | 1.302 |
| v2 | 77.2 | C_K1 +0.66, C_NaCa -0.61, C_NaK +0.27 | 0.539 | 0.615 |
| v3 | 49.9 | C_to -0.73, C_Ks +0.45, C_K1 -0.29 | 0.545 | 0.556 |
| v4 | 19.7 | C_Ks -0.60, C_NaCa -0.44, C_Kr -0.43 | 0.244 | 0.253 |
| v5 | 15.4 | C_K1 +0.52, C_NaCa +0.48, C_Ks -0.42 | 0.158 | 0.181 |
| v6 | 5.56 | C_pK +0.75, C_Kr +0.45, C_NaK +0.31 | 0.088 | 0.091 |
| v7 | 4.27 | C_Kr +0.64, C_NaK -0.55, C_NaCa -0.36 | 0.079 | 0.091 |
| v8 | 3.15 | C_pK -0.56, C_NaK +0.52, C_Ks -0.46 | 0.057 | 0.083 |
| v9 | 1.1 | C_bCa +0.86, C_pCa +0.34, C_bNa +0.30 | 0.077 | 0.079 |
| v10 | 0.0836 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.068 | 0.070 |
| v11 | 0.00652 | C_bNa -0.93, C_bCa +0.35 | 0.018 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.105 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.93 | 0.91 |
| C_CaL | 0.85 | 0.85 | 0.88 | 0.85 |
| C_Ks | 0.48 | 0.48 | 0.77 | 0.48 |
| C_pK | 0.12 | 0.12 | 0.23 | 0.12 |
| C_NaK | 0.48 | 0.48 | 0.49 | 0.48 |
| C_Kr | 0.18 | 0.18 | 0.47 | 0.18 |
| C_NaCa | 0.63 | 0.63 | 0.77 | 0.63 |
| C_K1 | 0.72 | 0.72 | 0.80 | 0.72 |
| C_bCa | 0.11 | 0.11 | 0.13 | 0.11 |
| C_pCa | 0.08 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

