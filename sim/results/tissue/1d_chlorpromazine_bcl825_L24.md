# 1D: Chloropromazine I (BCL 825 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl825_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.4 ms after the stimulus, dV/dt_max 278 mV/ms, APD30/50/80/90 248.3, 272.8, 291.4, 297.5 ms. 0D cell: activation 0.9 ms, APD90 298.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.8, 73.55, 37.59, 26.07, 14.69 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 742 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 330 | D +0.92, C_Na +0.39 | 0.151 |
| v2 | 154 | C_CaL -0.90, C_to +0.29, C_NaK +0.20 | 1.259 |
| v3 | 66.3 | C_to -0.60, C_K1 +0.42, C_NaCa -0.38 | 0.477 |
| v4 | 55.7 | C_to +0.61, C_K1 +0.55, C_NaCa -0.44 | 0.247 |
| v5 | 32.2 | C_Ks +0.75, C_pK -0.44, C_Kr +0.31 | 0.545 |
| v6 | 21.2 | C_pK +0.64, C_NaK +0.48, C_CaL +0.34 | 0.112 |
| v7 | 18.3 | C_NaCa +0.54, C_Kr +0.49, C_K1 +0.42 | 0.107 |
| v8 | 6.75 | C_Kr -0.56, C_NaCa +0.52, C_K1 +0.42 | 0.090 |
| v9 | 5.04 | C_Kr -0.50, C_Ks +0.50, C_NaK -0.46 | 0.046 |
| v10 | 1.83 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.35 | 0.050 |
| v11 | 0.0697 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.052 |
| v12 | 0.0102 | C_bNa -0.94, C_bCa +0.33 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.71 | 0.71 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.82 | 0.82 |
| C_pK | 0.49 | 0.49 |
| C_NaK | 0.42 | 0.42 |
| C_Kr | 0.42 | 0.42 |
| C_NaCa | 0.42 | 0.42 |
| C_K1 | 0.43 | 0.43 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 651 | C_Na +1.00 | 0.517 | 0.512 |
| v1 | 165 | C_CaL +0.80, C_to -0.53, C_NaK -0.16 | 1.151 | 1.097 |
| v2 | 84.1 | C_to -0.76, C_CaL -0.33, C_Ks +0.32 | 0.692 | 0.658 |
| v3 | 58.3 | C_K1 -0.69, C_NaCa +0.56, C_to -0.23 | 0.158 | 0.152 |
| v4 | 32.9 | C_Ks -0.75, C_pK +0.54, C_Kr -0.29 | 0.537 | 0.542 |
| v5 | 18.4 | C_NaCa -0.56, C_K1 -0.48, C_Kr -0.47 | 0.108 | 0.121 |
| v6 | 12.9 | C_pK -0.68, C_CaL -0.41, C_K1 +0.29 | 0.048 | 0.058 |
| v7 | 6.84 | C_Kr -0.58, C_NaCa +0.48, C_K1 +0.39 | 0.095 | 0.086 |
| v8 | 5.68 | C_NaK -0.56, C_Ks +0.46, C_Kr -0.43 | 0.055 | 0.061 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.40, C_pCa -0.34 | 0.048 | 0.055 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.046 | 0.048 |
| v11 | 0.0108 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.075 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.82 | 0.82 | 0.82 | 0.82 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.34 | 0.34 | 0.34 | 0.34 |
| C_NaCa | 0.21 | 0.21 | 0.21 | 0.21 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

