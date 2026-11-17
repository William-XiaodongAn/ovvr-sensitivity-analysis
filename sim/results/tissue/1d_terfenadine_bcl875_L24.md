# 1D: Terfenadine I (BCL 875 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl875_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.6 ms after the stimulus, dV/dt_max 282 mV/ms, APD30/50/80/90 259.2, 287.0, 308.6, 315.4 ms. 0D cell: activation 0.9 ms, APD90 316.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242, 74.06, 38.39, 25.25, 15.99 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 748 | C_Na +0.92, D -0.39 | 0.487 |
| v1 | 333 | D +0.92, C_Na +0.39 | 0.146 |
| v2 | 156 | C_CaL -0.90, C_to +0.30, C_NaK +0.20 | 1.151 |
| v3 | 66.6 | C_to -0.70, C_Ks +0.38, C_NaK +0.35 | 0.512 |
| v4 | 55.3 | C_K1 +0.67, C_NaCa -0.47, C_to +0.46 | 0.176 |
| v5 | 34.9 | C_Ks +0.78, C_pK -0.49, C_to +0.27 | 0.573 |
| v6 | 22 | C_pK +0.66, C_NaK +0.44, C_CaL +0.37 | 0.104 |
| v7 | 16.8 | C_NaCa +0.60, C_K1 +0.50, C_Kr +0.36 | 0.139 |
| v8 | 5.68 | C_NaCa +0.56, C_NaK +0.54, C_Kr -0.40 | 0.090 |
| v9 | 4.3 | C_Kr +0.79, C_Ks -0.37, C_NaK +0.32 | 0.040 |
| v10 | 1.82 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.35 | 0.050 |
| v11 | 0.0698 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.053 |
| v12 | 0.00822 | C_bNa -0.94, C_bCa +0.33 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.81 | 0.81 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.23 | 0.23 |
| C_NaCa | 0.30 | 0.30 |
| C_K1 | 0.34 | 0.34 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 655 | C_Na +1.00 | 0.523 | 0.510 |
| v1 | 166 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.054 | 0.999 |
| v2 | 85.9 | C_to -0.76, C_Ks +0.36, C_CaL -0.33 | 0.678 | 0.642 |
| v3 | 56.5 | C_K1 +0.75, C_NaCa -0.53, C_NaK +0.21 | 0.162 | 0.161 |
| v4 | 35.8 | C_Ks -0.77, C_pK +0.56, C_to -0.16 | 0.572 | 0.577 |
| v5 | 17 | C_NaCa +0.61, C_K1 +0.56, C_NaK -0.35 | 0.134 | 0.141 |
| v6 | 13.3 | C_pK -0.71, C_CaL -0.44, C_Ks -0.33 | 0.028 | 0.030 |
| v7 | 5.72 | C_NaK +0.61, C_NaCa +0.56, C_bCa -0.38 | 0.097 | 0.093 |
| v8 | 4.79 | C_Kr -0.82, C_Ks +0.35, C_NaK -0.30 | 0.024 | 0.037 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.048 | 0.046 |
| v10 | 0.144 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.045 | 0.045 |
| v11 | 0.0095 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.19 | 0.19 | 0.19 | 0.19 |
| C_NaCa | 0.16 | 0.16 | 0.16 | 0.16 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

