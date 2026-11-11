# 1D: Mexiletine I (BCL 675 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 197.0 ms after the stimulus, dV/dt_max 222 mV/ms, APD30/50/80/90 254.9, 280.9, 300.4, 306.6 ms. 0D cell: activation 1.0 ms, APD90 308.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 255, 64.92, 33.3, 25.06, 12.35 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 677 | C_Na +0.91, D -0.41 | 0.495 |
| v1 | 299 | D +0.91, C_Na +0.41 | 0.189 |
| v2 | 135 | C_CaL -0.91, C_to +0.25, C_NaK +0.23 | 1.402 |
| v3 | 62.4 | C_K1 +0.61, C_NaCa -0.53, C_NaK +0.36 | 0.357 |
| v4 | 47.5 | C_to +0.81, C_K1 +0.35, C_Ks -0.28 | 0.352 |
| v5 | 27.5 | C_Ks +0.71, C_Kr +0.40, C_pK -0.32 | 0.521 |
| v6 | 21.7 | C_pK +0.60, C_NaK +0.49, C_K1 -0.38 | 0.170 |
| v7 | 17.4 | C_pK +0.57, C_NaCa +0.52, C_Kr +0.42 | 0.100 |
| v8 | 6.54 | C_Kr +0.62, C_NaCa -0.49, C_K1 -0.41 | 0.102 |
| v9 | 4.12 | C_Ks +0.57, C_NaK -0.45, C_Kr -0.42 | 0.057 |
| v10 | 1.82 | C_bCa +0.78, C_pCa +0.38, C_NaK +0.34 | 0.065 |
| v11 | 0.0725 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.072 |
| v12 | 0.00871 | C_bNa -0.94, C_bCa +0.33 | 0.028 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.95 | 0.39 |
| C_CaL | 0.95 | 0.93 |
| C_Ks | 0.79 | 0.72 |
| C_pK | 0.42 | 0.35 |
| C_NaK | 0.48 | 0.29 |
| C_Kr | 0.50 | 0.41 |
| C_NaCa | 0.62 | 0.23 |
| C_K1 | 0.72 | 0.14 |
| C_bCa | 0.13 | 0.03 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.05 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 582 | C_Na +1.00 | 0.507 | 0.526 |
| v1 | 145 | C_CaL +0.80, C_to -0.53, C_NaK -0.18 | 1.238 | 1.202 |
| v2 | 74.5 | C_to -0.71, C_NaK +0.39, C_CaL -0.27 | 0.700 | 0.669 |
| v3 | 56.1 | C_K1 -0.68, C_NaCa +0.51, C_to -0.35 | 0.239 | 0.238 |
| v4 | 27.6 | C_Ks -0.71, C_pK +0.52, C_Kr -0.39 | 0.504 | 0.533 |
| v5 | 18 | C_NaCa -0.56, C_K1 -0.51, C_Kr -0.40 | 0.102 | 0.122 |
| v6 | 10.8 | C_pK -0.67, C_CaL -0.40, C_Kr -0.39 | 0.090 | 0.104 |
| v7 | 6.33 | C_Kr -0.52, C_NaCa +0.48, C_NaK +0.45 | 0.096 | 0.091 |
| v8 | 4.79 | C_Ks +0.57, C_NaK -0.51, C_Kr -0.41 | 0.046 | 0.067 |
| v9 | 1.15 | C_bCa -0.78, C_NaK -0.38, C_pCa -0.36 | 0.053 | 0.080 |
| v10 | 0.141 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.21 | 0.056 | 0.071 |
| v11 | 0.00924 | C_bNa +0.94, C_bCa -0.34 | 0.016 | 0.027 |
| v12 | -0 | D +1.00 | 0.000 | 0.113 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.89 | 0.89 | 0.89 | 0.89 |
| C_CaL | 0.85 | 0.85 | 0.85 | 0.85 |
| C_Ks | 0.76 | 0.76 | 0.76 | 0.76 |
| C_pK | 0.57 | 0.57 | 0.57 | 0.57 |
| C_NaK | 0.43 | 0.43 | 0.43 | 0.43 |
| C_Kr | 0.45 | 0.45 | 0.45 | 0.45 |
| C_NaCa | 0.34 | 0.34 | 0.34 | 0.34 |
| C_K1 | 0.24 | 0.24 | 0.24 | 0.24 |
| C_bCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

