# 1D: test1(cisapride) (BCL 1400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 177.8 ms after the stimulus, dV/dt_max 307 mV/ms, APD30/50/80/90 269.0, 297.6, 319.2, 325.6 ms. 0D cell: activation 1.0 ms, APD90 325.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 254.9, 79.63, 41.01, 21.7, 18.3 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 787 | C_Na +0.93, D -0.38 | 0.477 |
| v1 | 350 | D +0.92, C_Na +0.38 | 0.132 |
| v2 | 169 | C_CaL -0.89, C_to +0.34, C_pK +0.19 | 0.924 |
| v3 | 72.8 | C_to -0.79, C_Ks +0.46, C_NaK +0.25 | 0.566 |
| v4 | 48.1 | C_K1 +0.79, C_NaCa -0.39, C_NaK +0.23 | 0.252 |
| v5 | 39.6 | C_Ks +0.74, C_pK -0.55, C_K1 -0.26 | 0.613 |
| v6 | 20.6 | C_pK +0.66, C_CaL +0.41, C_to +0.40 | 0.028 |
| v7 | 15.7 | C_NaCa +0.65, C_K1 +0.43, C_NaK -0.37 | 0.134 |
| v8 | 4.04 | C_Kr -0.81, C_NaCa +0.41, C_K1 +0.25 | 0.033 |
| v9 | 3.67 | C_NaK -0.60, C_NaCa -0.49, C_Kr -0.43 | 0.067 |
| v10 | 1.5 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.33 | 0.055 |
| v11 | 0.0918 | C_pCa -0.94, C_bCa +0.22, C_NaK +0.21 | 0.033 |
| v12 | 0.00691 | C_bNa -0.93, C_bCa +0.35 | 0.011 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.93 | 0.93 |
| C_to | 0.91 | 0.89 |
| C_CaL | 0.91 | 0.90 |
| C_Ks | 0.90 | 0.89 |
| C_pK | 0.66 | 0.63 |
| C_NaK | 0.37 | 0.30 |
| C_Kr | 0.22 | 0.12 |
| C_NaCa | 0.41 | 0.14 |
| C_K1 | 0.84 | 0.28 |
| C_bCa | 0.15 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.05 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 697 | C_Na +1.00 | 0.538 | 0.499 |
| v1 | 178 | C_CaL +0.80, C_to -0.53, C_pK -0.19 | 0.875 | 0.821 |
| v2 | 91.7 | C_to -0.77, C_Ks +0.40, C_CaL -0.35 | 0.658 | 0.618 |
| v3 | 48.5 | C_K1 +0.78, C_NaCa -0.37, C_NaK +0.23 | 0.332 | 0.327 |
| v4 | 40.9 | C_Ks -0.74, C_pK +0.55, C_K1 +0.32 | 0.603 | 0.615 |
| v5 | 16 | C_pK -0.69, C_CaL -0.41, C_Ks -0.38 | 0.079 | 0.083 |
| v6 | 15.6 | C_NaCa +0.59, C_K1 +0.46, C_NaK -0.45 | 0.093 | 0.104 |
| v7 | 4.32 | C_Kr +0.91, C_K1 -0.26, C_Ks -0.20 | 0.033 | 0.017 |
| v8 | 3.68 | C_NaK -0.63, C_NaCa -0.61, C_bCa +0.36 | 0.075 | 0.066 |
| v9 | 1.01 | C_bCa -0.76, C_NaK -0.48, C_pCa -0.30 | 0.049 | 0.058 |
| v10 | 0.137 | C_pCa +0.95, C_NaK -0.19, C_bCa -0.19 | 0.029 | 0.030 |
| v11 | 0.00835 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.011 |
| v12 | -0 | D +1.00 | 0.000 | 0.081 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.89 | 0.88 | 0.89 | 0.88 |
| C_Ks | 0.88 | 0.85 | 0.88 | 0.85 |
| C_pK | 0.67 | 0.63 | 0.67 | 0.63 |
| C_NaK | 0.36 | 0.27 | 0.36 | 0.27 |
| C_Kr | 0.22 | 0.09 | 0.22 | 0.09 |
| C_NaCa | 0.40 | 0.15 | 0.40 | 0.15 |
| C_K1 | 0.85 | 0.32 | 0.85 | 0.32 |
| C_bCa | 0.15 | 0.06 | 0.15 | 0.06 |
| C_pCa | 0.05 | 0.04 | 0.05 | 0.04 |
| C_bNa | 0.05 | 0.02 | 0.05 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

