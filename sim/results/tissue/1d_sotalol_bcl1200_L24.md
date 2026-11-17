# 1D: Sotalol I (BCL 1200 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1200_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 177.3 ms after the stimulus, dV/dt_max 312 mV/ms, APD30/50/80/90 251.7, 277.8, 297.9, 303.9 ms. 0D cell: activation 1.0 ms, APD90 304.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 261.6, 70.54, 36.03, 21.15, 14.4 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 798 | C_Na +0.92, D -0.38 | 0.477 |
| v1 | 353 | D +0.92, C_Na +0.38 | 0.127 |
| v2 | 144 | C_CaL -0.87, C_to +0.41, C_pK +0.16 | 0.902 |
| v3 | 62.4 | C_to -0.74, C_Ks +0.44, C_NaK +0.32 | 0.607 |
| v4 | 46.3 | C_K1 +0.81, C_NaCa -0.37, C_to +0.27 | 0.141 |
| v5 | 30.8 | C_Ks +0.77, C_pK -0.52, C_to +0.25 | 0.554 |
| v6 | 16.7 | C_NaCa -0.56, C_NaK +0.49, C_K1 -0.45 | 0.115 |
| v7 | 14.8 | C_pK -0.71, C_CaL -0.35, C_to -0.33 | 0.037 |
| v8 | 4.27 | C_Kr -0.84, C_NaCa +0.33, C_K1 +0.31 | 0.032 |
| v9 | 3.4 | C_NaK -0.62, C_NaCa -0.55, C_pK +0.32 | 0.068 |
| v10 | 1.5 | C_bCa +0.80, C_NaK +0.38, C_pCa +0.30 | 0.057 |
| v11 | 0.0948 | C_pCa -0.95, C_NaK +0.20, C_bCa +0.19 | 0.033 |
| v12 | 0.00728 | C_bNa -0.93, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.25 | 0.25 |
| C_NaCa | 0.14 | 0.14 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 708 | C_Na +1.00 | 0.556 | 0.501 |
| v1 | 158 | C_CaL +0.74, C_to -0.63 | 0.812 | 0.760 |
| v2 | 80.6 | C_to -0.71, C_CaL -0.46, C_Ks +0.36 | 0.737 | 0.687 |
| v3 | 47.3 | C_K1 +0.82, C_NaCa -0.37, C_NaK +0.23 | 0.211 | 0.206 |
| v4 | 32.2 | C_Ks -0.80, C_pK +0.49, C_K1 +0.18 | 0.573 | 0.583 |
| v5 | 17 | C_pK -0.73, C_CaL -0.42, C_NaK -0.32 | 0.035 | 0.045 |
| v6 | 16.2 | C_NaCa -0.65, C_K1 -0.39, C_Kr -0.34 | 0.098 | 0.115 |
| v7 | 4.85 | C_Kr -0.88, C_K1 +0.31, C_Ks +0.27 | 0.040 | 0.029 |
| v8 | 3.3 | C_NaK -0.61, C_NaCa -0.61, C_bCa +0.36 | 0.057 | 0.053 |
| v9 | 1.14 | C_bCa -0.76, C_NaK -0.48, C_pCa -0.29 | 0.050 | 0.055 |
| v10 | 0.136 | C_pCa +0.95, C_NaK -0.19, C_bCa -0.18 | 0.026 | 0.030 |
| v11 | 0.00847 | C_bNa -0.93, C_bCa +0.35 | 0.011 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.97 | 0.97 | 0.97 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.20 | 0.20 | 0.20 | 0.20 |
| C_NaCa | 0.11 | 0.11 | 0.11 | 0.11 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.04 | 0.04 | 0.04 | 0.04 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

