# 1D: Sotalol I (BCL 650 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl650_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.4 ms after the stimulus, dV/dt_max 279 mV/ms, APD30/50/80/90 236.4, 262.2, 282.7, 289.1 ms. 0D cell: activation 0.9 ms, APD90 290.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245.6, 62.49, 32.85, 24.27, 11.71 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 750 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 331 | D +0.92, C_Na +0.39 | 0.135 |
| v2 | 123 | C_CaL -0.88, C_to +0.35, C_NaK +0.22 | 1.175 |
| v3 | 60.2 | C_K1 +0.60, C_NaCa -0.46, C_to -0.40 | 0.442 |
| v4 | 48.3 | C_to +0.72, C_K1 +0.46, C_Ks -0.33 | 0.378 |
| v5 | 25.7 | C_Ks +0.77, C_pK -0.36, C_to +0.32 | 0.452 |
| v6 | 18.8 | C_K1 -0.55, C_NaCa -0.48, C_NaK +0.47 | 0.154 |
| v7 | 14.3 | C_pK +0.77, C_NaCa +0.38, C_CaL +0.27 | 0.037 |
| v8 | 4.93 | C_Kr +0.59, C_NaCa -0.51, C_NaK -0.44 | 0.081 |
| v9 | 3.59 | C_Kr -0.60, C_Ks +0.48, C_NaK -0.42 | 0.041 |
| v10 | 1.83 | C_bCa +0.80, C_pCa +0.36, C_NaK +0.30 | 0.051 |
| v11 | 0.0754 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.22 | 0.049 |
| v12 | 0.0082 | C_bNa -0.94, C_bCa +0.34 | 0.016 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.95 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.87 | 0.87 |
| C_pK | 0.43 | 0.43 |
| C_NaK | 0.47 | 0.47 |
| C_Kr | 0.36 | 0.36 |
| C_NaCa | 0.56 | 0.56 |
| C_K1 | 0.76 | 0.76 |
| C_bCa | 0.15 | 0.15 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.05 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 657 | C_Na +1.00 | 0.551 | 0.515 |
| v1 | 140 | C_CaL +0.72, C_to -0.65, C_NaK -0.15 | 0.972 | 0.907 |
| v2 | 73.5 | C_to -0.65, C_CaL -0.42, C_NaK +0.39 | 0.781 | 0.749 |
| v3 | 54.3 | C_K1 -0.74, C_NaCa +0.49, C_CaL -0.28 | 0.243 | 0.238 |
| v4 | 26.2 | C_Ks -0.79, C_pK +0.44, C_Kr -0.28 | 0.456 | 0.467 |
| v5 | 17.6 | C_NaCa -0.60, C_K1 -0.56, C_NaK +0.35 | 0.114 | 0.123 |
| v6 | 13 | C_pK -0.81, C_CaL -0.39, C_NaK -0.23 | 0.046 | 0.050 |
| v7 | 5.05 | C_Kr -0.70, C_NaCa +0.45, C_NaK +0.35 | 0.088 | 0.079 |
| v8 | 4.14 | C_NaK -0.56, C_Kr -0.49, C_Ks +0.43 | 0.045 | 0.057 |
| v9 | 1.25 | C_bCa -0.78, C_NaK -0.39, C_pCa -0.35 | 0.047 | 0.049 |
| v10 | 0.154 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.046 | 0.047 |
| v11 | 0.00891 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.077 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.48 | 0.48 | 0.48 | 0.48 |
| C_NaK | 0.42 | 0.42 | 0.42 | 0.42 |
| C_Kr | 0.33 | 0.33 | 0.33 | 0.33 |
| C_NaCa | 0.27 | 0.27 | 0.27 | 0.27 |
| C_K1 | 0.21 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

