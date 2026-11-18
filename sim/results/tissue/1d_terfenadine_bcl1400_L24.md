# 1D: Terfenadine I (BCL 1400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 177.8 ms after the stimulus, dV/dt_max 306 mV/ms, APD30/50/80/90 266.8, 294.5, 315.2, 321.3 ms. 0D cell: activation 1.0 ms, APD90 321.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255, 79.55, 40.76, 21.66, 17.96 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 787 | C_Na +0.93, D -0.38 | 0.473 |
| v1 | 350 | D +0.92, C_Na +0.38 | 0.139 |
| v2 | 169 | C_CaL -0.89, C_to +0.35, C_pK +0.19 | 0.947 |
| v3 | 72.4 | C_to -0.79, C_Ks +0.45, C_NaK +0.25 | 0.557 |
| v4 | 48 | C_K1 +0.78, C_NaCa -0.39, C_NaK +0.23 | 0.237 |
| v5 | 38.9 | C_Ks +0.74, C_pK -0.55, C_K1 -0.26 | 0.613 |
| v6 | 20.4 | C_pK +0.66, C_CaL +0.40, C_to +0.40 | 0.032 |
| v7 | 16 | C_NaCa +0.64, C_K1 +0.42, C_NaK -0.38 | 0.135 |
| v8 | 4.51 | C_Kr -0.87, C_K1 +0.31, C_NaCa +0.30 | 0.028 |
| v9 | 3.75 | C_NaK -0.63, C_NaCa -0.57, C_bCa +0.28 | 0.068 |
| v10 | 1.5 | C_bCa +0.79, C_NaK +0.40, C_pCa +0.33 | 0.059 |
| v11 | 0.0914 | C_pCa -0.94, C_bCa +0.22, C_NaK +0.21 | 0.040 |
| v12 | 0.00709 | C_bNa -0.93, C_bCa +0.35 | 0.017 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.93 | 0.93 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.63 | 0.63 |
| C_NaK | 0.30 | 0.30 |
| C_Kr | 0.15 | 0.15 |
| C_NaCa | 0.14 | 0.14 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 697 | C_Na +1.00 | 0.536 | 0.496 |
| v1 | 178 | C_CaL +0.80, C_to -0.53, C_pK -0.19 | 0.893 | 0.840 |
| v2 | 91.1 | C_to -0.77, C_Ks +0.39, C_CaL -0.35 | 0.657 | 0.604 |
| v3 | 48.5 | C_K1 +0.78, C_NaCa -0.38, C_NaK +0.23 | 0.313 | 0.307 |
| v4 | 40.2 | C_Ks -0.74, C_pK +0.55, C_K1 +0.30 | 0.600 | 0.613 |
| v5 | 16.2 | C_pK -0.54, C_NaCa -0.52, C_Kr -0.34 | 0.113 | 0.129 |
| v6 | 15.7 | C_pK -0.47, C_NaK -0.42, C_NaCa +0.39 | 0.057 | 0.068 |
| v7 | 4.89 | C_Kr +0.89, C_K1 -0.30, C_Ks -0.23 | 0.034 | 0.018 |
| v8 | 3.74 | C_NaK -0.63, C_NaCa -0.61, C_bCa +0.37 | 0.074 | 0.066 |
| v9 | 1.01 | C_bCa -0.76, C_NaK -0.48, C_pCa -0.29 | 0.049 | 0.064 |
| v10 | 0.137 | C_pCa +0.95, C_NaK -0.19, C_bCa -0.19 | 0.028 | 0.029 |
| v11 | 0.00849 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.089 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.89 | 0.88 | 0.89 | 0.88 |
| C_Ks | 0.87 | 0.85 | 0.87 | 0.85 |
| C_pK | 0.66 | 0.63 | 0.66 | 0.63 |
| C_NaK | 0.36 | 0.27 | 0.36 | 0.27 |
| C_Kr | 0.25 | 0.12 | 0.25 | 0.12 |
| C_NaCa | 0.41 | 0.15 | 0.41 | 0.15 |
| C_K1 | 0.84 | 0.30 | 0.84 | 0.30 |
| C_bCa | 0.15 | 0.06 | 0.15 | 0.06 |
| C_pCa | 0.05 | 0.04 | 0.05 | 0.04 |
| C_bNa | 0.06 | 0.02 | 0.06 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

