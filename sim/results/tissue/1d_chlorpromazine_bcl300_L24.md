# 1D: Chloropromazine I (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl300_L24.npz), 20 beats, beat 21; A has 9750 rows.

Measured cell: activation 243.0 ms after the stimulus, dV/dt_max 120 mV/ms, APD30/50/80/90 170.1, 190.7, 208.4, 214.8 ms. 0D cell: activation 1.0 ms, APD90 215.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 194.6, 43.69, 36.76, 18.35, 9.96 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 516 | C_Na +0.88, D -0.48 | 0.581 |
| v1 | 215 | D +0.88, C_Na +0.48 | 0.240 |
| v2 | 96.1 | C_CaL -0.73, C_NaK +0.37, C_K1 +0.35 | inf |
| v3 | 81.4 | C_K1 +0.61, C_CaL +0.56, C_NaCa -0.52 | 0.474 |
| v4 | 26.3 | C_Ks +0.67, C_NaK +0.45, C_to -0.31 | 0.385 |
| v5 | 21.7 | C_NaCa -0.65, C_K1 -0.51, C_Kr -0.48 | 0.255 |
| v6 | 14.9 | C_to -0.93, C_NaK -0.25, C_CaL -0.23 | 0.034 |
| v7 | 8 | C_Kr -0.49, C_NaK +0.49, C_pK +0.47 | 0.125 |
| v8 | 4.53 | C_Kr +0.62, C_Ks -0.56, C_pK +0.41 | 0.088 |
| v9 | 1.72 | C_pK -0.65, C_bCa -0.43, C_NaK +0.41 | 0.111 |
| v10 | 0.868 | C_bCa -0.76, C_pK +0.43, C_pCa -0.34 | 0.044 |
| v11 | 0.0432 | C_pCa +0.92, C_bCa -0.29, C_NaK -0.21 | 0.083 |
| v12 | 0.00733 | C_bNa -0.93, C_bCa +0.35 | 0.024 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.88 | 0.88 |
| C_to | 0.34 | 0.34 |
| C_CaL | 0.97 | 0.97 |
| C_Ks | 0.71 | 0.70 |
| C_pK | 0.08 | 0.06 |
| C_NaK | 0.63 | 0.59 |
| C_Kr | 0.61 | 0.37 |
| C_NaCa | 0.89 | 0.61 |
| C_K1 | 0.91 | 0.75 |
| C_bCa | 0.15 | 0.10 |
| C_pCa | 0.11 | 0.10 |
| C_bNa | 0.05 | 0.03 |
| D | 0.48 | 0.48 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 416 | C_Na +1.00 | 0.535 | 0.656 |
| v1 | 97.6 | C_CaL -0.74, C_to +0.34, C_NaK +0.34 | inf | inf |
| v2 | 82.1 | C_K1 +0.64, C_NaCa -0.56, C_CaL +0.39 | 0.395 | 0.482 |
| v3 | 41 | C_to -0.77, C_Ks +0.42, C_NaK +0.35 | 0.549 | 0.570 |
| v4 | 22.2 | C_NaCa +0.64, C_Kr +0.53, C_K1 +0.43 | 0.253 | 0.280 |
| v5 | 14 | C_Ks +0.54, C_to +0.41, C_CaL +0.41 | 0.141 | 0.163 |
| v6 | 5.99 | C_Kr -0.66, C_NaK +0.47, C_NaCa +0.32 | 0.095 | 0.105 |
| v7 | 4.38 | C_NaK +0.59, C_Ks -0.47, C_pK +0.45 | 0.046 | 0.049 |
| v8 | 2.14 | C_pK -0.86, C_Ks -0.36, C_NaK +0.29 | 0.069 | 0.084 |
| v9 | 1.04 | C_bCa -0.88, C_pCa -0.31, C_bNa -0.31 | 0.083 | 0.092 |
| v10 | 0.0673 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.19 | 0.075 | 0.082 |
| v11 | 0.00631 | C_bNa -0.93, C_bCa +0.36 | 0.021 | 0.024 |
| v12 | -0 | D +1.00 | 0.000 | 0.102 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.88 | 0.88 | 0.88 | 0.88 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.53 | 0.45 | 0.53 | 0.45 |
| C_pK | 0.08 | 0.07 | 0.08 | 0.07 |
| C_NaK | 0.53 | 0.50 | 0.53 | 0.50 |
| C_Kr | 0.60 | 0.29 | 0.60 | 0.29 |
| C_NaCa | 0.88 | 0.61 | 0.88 | 0.61 |
| C_K1 | 0.86 | 0.74 | 0.86 | 0.74 |
| C_bCa | 0.15 | 0.10 | 0.15 | 0.10 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.05 | 0.03 | 0.05 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

