# 1D: Mexiletine I (BCL 1125 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1125_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.8 ms after the stimulus, dV/dt_max 252 mV/ms, APD30/50/80/90 270.9, 297.0, 315.9, 321.6 ms. 0D cell: activation 1.0 ms, APD90 322.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 271, 72.37, 35.59, 21.79, 14.51 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 714 | C_Na +0.92, D -0.40 | 0.501 |
| v1 | 317 | D +0.91, C_Na +0.40 | 0.157 |
| v2 | 152 | C_CaL -0.91, C_to +0.29, C_pK +0.18 | 1.193 |
| v3 | 61.5 | C_to -0.77, C_Ks +0.34, C_NaK +0.32 | 0.513 |
| v4 | 48.2 | C_K1 +0.72, C_NaCa -0.40, C_to +0.37 | 0.139 |
| v5 | 31.5 | C_Ks +0.75, C_pK -0.49, C_Kr +0.26 | 0.597 |
| v6 | 22.4 | C_pK +0.69, C_to +0.38, C_NaK +0.37 | 0.049 |
| v7 | 17.3 | C_NaCa +0.62, C_Kr +0.45, C_K1 +0.37 | 0.133 |
| v8 | 5.95 | C_Kr +0.75, C_K1 -0.42, C_NaCa -0.37 | 0.052 |
| v9 | 3.73 | C_NaK -0.60, C_NaCa -0.51, C_Ks +0.40 | 0.065 |
| v10 | 1.64 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.35 | 0.059 |
| v11 | 0.0807 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.047 |
| v12 | 0.00724 | C_bNa -0.94, C_bCa +0.35 | 0.018 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.85 | 0.85 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.35 | 0.35 |
| C_NaCa | 0.23 | 0.23 |
| C_K1 | 0.31 | 0.31 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 622 | C_Na +1.00 | 0.515 | 0.528 |
| v1 | 162 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.096 | 1.048 |
| v2 | 79.6 | C_to -0.77, C_CaL -0.33, C_Ks +0.31 | 0.665 | 0.643 |
| v3 | 48.8 | C_K1 +0.77, C_NaCa -0.42, C_Kr +0.30 | 0.202 | 0.198 |
| v4 | 32.4 | C_Ks -0.74, C_pK +0.57, C_Kr -0.23 | 0.585 | 0.595 |
| v5 | 17.3 | C_NaCa -0.63, C_Kr -0.45, C_K1 -0.37 | 0.123 | 0.136 |
| v6 | 12.1 | C_pK +0.64, C_CaL +0.43, C_K1 -0.29 | 0.032 | 0.036 |
| v7 | 6.08 | C_Kr -0.72, C_Ks +0.41, C_K1 +0.37 | 0.054 | 0.047 |
| v8 | 3.95 | C_NaK -0.63, C_NaCa -0.55, C_bCa +0.36 | 0.061 | 0.067 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.46, C_pCa -0.33 | 0.063 | 0.066 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.21 | 0.043 | 0.044 |
| v11 | 0.00814 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.65 | 0.65 | 0.65 | 0.65 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.29 | 0.29 | 0.29 | 0.29 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.22 | 0.22 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

