# 1D: Mexiletine I (BCL 1175 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1175_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.3 ms after the stimulus, dV/dt_max 254 mV/ms, APD30/50/80/90 271.7, 297.9, 316.7, 322.4 ms. 0D cell: activation 1.0 ms, APD90 323.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 272.2, 72.87, 35.76, 21.54, 14.65 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 717 | C_Na +0.92, D -0.40 | 0.498 |
| v1 | 319 | D +0.91, C_Na +0.40 | 0.152 |
| v2 | 153 | C_CaL -0.91, C_to +0.30, C_pK +0.18 | 1.144 |
| v3 | 62 | C_to -0.78, C_Ks +0.35, C_NaK +0.31 | 0.519 |
| v4 | 47.7 | C_K1 +0.73, C_NaCa -0.39, C_to +0.35 | 0.155 |
| v5 | 31.8 | C_Ks +0.75, C_pK -0.50, C_Kr +0.24 | 0.609 |
| v6 | 22.3 | C_pK +0.69, C_to +0.38, C_CaL +0.37 | 0.045 |
| v7 | 17.2 | C_NaCa +0.62, C_Kr +0.45, C_K1 +0.36 | 0.132 |
| v8 | 5.92 | C_Kr +0.75, C_K1 -0.42, C_NaCa -0.36 | 0.048 |
| v9 | 3.64 | C_NaK -0.61, C_NaCa -0.53, C_Ks +0.38 | 0.072 |
| v10 | 1.61 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.35 | 0.064 |
| v11 | 0.0842 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.048 |
| v12 | 0.00713 | C_bNa -0.93, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.34 | 0.34 |
| C_NaCa | 0.21 | 0.21 |
| C_K1 | 0.30 | 0.30 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 625 | C_Na +1.00 | 0.516 | 0.524 |
| v1 | 163 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.079 | 1.036 |
| v2 | 80 | C_to -0.77, C_CaL -0.34, C_Ks +0.32 | 0.661 | 0.636 |
| v3 | 48.2 | C_K1 +0.77, C_NaCa -0.40, C_Kr +0.31 | 0.221 | 0.223 |
| v4 | 32.8 | C_Ks -0.74, C_pK +0.57, C_K1 +0.22 | 0.586 | 0.598 |
| v5 | 17.1 | C_NaCa -0.63, C_Kr -0.45, C_NaK +0.36 | 0.121 | 0.140 |
| v6 | 12.3 | C_pK +0.64, C_CaL +0.43, C_K1 -0.29 | 0.029 | 0.028 |
| v7 | 6.09 | C_Kr -0.73, C_Ks +0.42, C_K1 +0.38 | 0.052 | 0.037 |
| v8 | 3.8 | C_NaK -0.63, C_NaCa -0.57, C_bCa +0.36 | 0.058 | 0.062 |
| v9 | 1.05 | C_bCa -0.76, C_NaK -0.46, C_pCa -0.32 | 0.063 | 0.061 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.040 | 0.039 |
| v11 | 0.00808 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.092 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.65 | 0.65 | 0.65 | 0.65 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.28 | 0.28 | 0.28 | 0.28 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.24 | 0.24 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

