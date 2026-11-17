# 1D: Terfenadine I (BCL 800 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl800_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.7 ms after the stimulus, dV/dt_max 275 mV/ms, APD30/50/80/90 257.0, 285.0, 306.8, 313.8 ms. 0D cell: activation 0.9 ms, APD90 314.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 240.8, 72.74, 37.87, 26.09, 15.48 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 739 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 329 | D +0.92, C_Na +0.39 | 0.142 |
| v2 | 153 | C_CaL -0.90, C_to +0.29, C_NaK +0.21 | 1.189 |
| v3 | 66.2 | C_to -0.61, C_K1 +0.42, C_NaCa -0.38 | 0.483 |
| v4 | 56 | C_K1 +0.59, C_to +0.58, C_NaCa -0.43 | 0.233 |
| v5 | 33.9 | C_Ks +0.78, C_pK -0.47, C_to +0.28 | 0.554 |
| v6 | 22 | C_pK +0.65, C_NaK +0.45, C_CaL +0.36 | 0.120 |
| v7 | 16.7 | C_NaCa +0.59, C_K1 +0.50, C_pK +0.39 | 0.132 |
| v8 | 5.93 | C_NaK +0.55, C_NaCa +0.55, C_Kr -0.37 | 0.094 |
| v9 | 4.27 | C_Kr +0.80, C_Ks -0.37, C_NaK +0.30 | 0.034 |
| v10 | 1.85 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.34 | 0.046 |
| v11 | 0.0709 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.049 |
| v12 | 0.00845 | C_bNa -0.94, C_bCa +0.33 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.73 | 0.73 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.52 | 0.52 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.25 | 0.25 |
| C_NaCa | 0.39 | 0.39 |
| C_K1 | 0.44 | 0.44 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 648 | C_Na +1.00 | 0.522 | 0.511 |
| v1 | 163 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.079 | 1.021 |
| v2 | 84.7 | C_to -0.76, C_Ks +0.35, C_CaL -0.32 | 0.684 | 0.647 |
| v3 | 58.4 | C_K1 -0.73, C_NaCa +0.55, C_to -0.21 | 0.171 | 0.167 |
| v4 | 34.6 | C_Ks -0.78, C_pK +0.56, C_Kr -0.17 | 0.550 | 0.557 |
| v5 | 17 | C_NaCa -0.60, C_K1 -0.57, C_NaK +0.35 | 0.136 | 0.151 |
| v6 | 13 | C_pK -0.72, C_CaL -0.43, C_Ks -0.32 | 0.034 | 0.036 |
| v7 | 6.01 | C_NaK +0.63, C_NaCa +0.55, C_bCa -0.38 | 0.099 | 0.103 |
| v8 | 4.79 | C_Kr -0.83, C_Ks +0.36, C_NaK -0.27 | 0.023 | 0.028 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.40, C_pCa -0.34 | 0.046 | 0.051 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.045 | 0.048 |
| v11 | 0.00971 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.087 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.20 | 0.20 | 0.20 | 0.20 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

