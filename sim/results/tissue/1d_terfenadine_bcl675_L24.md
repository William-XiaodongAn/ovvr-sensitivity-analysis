# 1D: Terfenadine I (BCL 675 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl675_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 186.3 ms after the stimulus, dV/dt_max 265 mV/ms, APD30/50/80/90 250.6, 278.7, 300.8, 308.1 ms. 0D cell: activation 0.9 ms, APD90 309.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 239.3, 69.66, 36.73, 27.49, 14.29 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 723 | C_Na +0.92, D -0.39 | 0.491 |
| v1 | 321 | D +0.92, C_Na +0.39 | 0.145 |
| v2 | 145 | C_CaL -0.90, C_to +0.27, C_NaK +0.23 | 1.255 |
| v3 | 67.6 | C_K1 +0.59, C_NaCa -0.54, C_NaK +0.36 | 0.400 |
| v4 | 54.5 | C_to +0.76, C_K1 +0.40, C_Ks -0.35 | 0.345 |
| v5 | 31.4 | C_Ks +0.78, C_pK -0.42, C_to +0.33 | 0.496 |
| v6 | 21.5 | C_pK +0.62, C_NaK +0.49, C_K1 -0.36 | 0.158 |
| v7 | 16.5 | C_NaCa +0.57, C_K1 +0.49, C_pK +0.47 | 0.109 |
| v8 | 6.22 | C_NaK +0.54, C_NaCa +0.52, C_Kr -0.39 | 0.092 |
| v9 | 4.14 | C_Kr +0.79, C_Ks -0.40, C_NaK +0.30 | 0.030 |
| v10 | 1.88 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.31 | 0.043 |
| v11 | 0.0774 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.059 |
| v12 | 0.00883 | C_bNa -0.94, C_bCa +0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.55 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.89 | 0.82 |
| C_pK | 0.49 | 0.45 |
| C_NaK | 0.46 | 0.45 |
| C_Kr | 0.28 | 0.28 |
| C_NaCa | 0.62 | 0.55 |
| C_K1 | 0.72 | 0.60 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 633 | C_Na +1.00 | 0.523 | 0.517 |
| v1 | 156 | C_CaL +0.79, C_to -0.54, C_NaK -0.18 | 1.111 | 1.062 |
| v2 | 82.1 | C_to -0.72, C_NaK +0.36, C_Ks +0.33 | 0.703 | 0.677 |
| v3 | 61.5 | C_K1 -0.70, C_NaCa +0.56, C_to -0.29 | 0.219 | 0.212 |
| v4 | 32 | C_Ks -0.78, C_pK +0.54, C_Kr -0.19 | 0.491 | 0.495 |
| v5 | 17.2 | C_K1 -0.60, C_NaCa -0.58, C_NaK +0.34 | 0.139 | 0.151 |
| v6 | 12.4 | C_pK -0.74, C_CaL -0.42, C_Ks -0.30 | 0.045 | 0.050 |
| v7 | 6.3 | C_NaK +0.64, C_NaCa +0.54, C_bCa -0.37 | 0.104 | 0.104 |
| v8 | 4.74 | C_Kr -0.81, C_Ks +0.38, C_NaK -0.28 | 0.024 | 0.028 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.37, C_pCa -0.35 | 0.042 | 0.042 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.048 | 0.048 |
| v11 | 0.00985 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.92 | 0.92 | 0.92 | 0.92 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.40 | 0.40 | 0.40 | 0.40 |
| C_Kr | 0.24 | 0.24 | 0.24 | 0.24 |
| C_NaCa | 0.25 | 0.25 | 0.25 | 0.25 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

