# 1D: test3(none) (BCL 1275 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.7 ms after the stimulus, dV/dt_max 300 mV/ms, APD30/50/80/90 256.4, 280.6, 298.4, 303.8 ms. 0D cell: activation 1.0 ms, APD90 304.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 253.5, 78.93, 39.75, 22.3, 16.52 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 779 | C_Na +0.92, D -0.38 | 0.477 |
| v1 | 347 | D +0.92, C_Na +0.38 | 0.142 |
| v2 | 167 | C_CaL -0.90, C_to +0.34, C_pK +0.18 | 1.090 |
| v3 | 70.2 | C_to -0.80, C_Ks +0.40, C_NaK +0.27 | 0.545 |
| v4 | 49.5 | C_K1 +0.73, C_NaCa -0.43, C_Kr +0.30 | 0.172 |
| v5 | 35.8 | C_Ks +0.74, C_pK -0.53, C_K1 -0.22 | 0.598 |
| v6 | 20.3 | C_pK +0.70, C_CaL +0.38, C_to +0.37 | 0.034 |
| v7 | 18.1 | C_NaCa +0.59, C_Kr +0.46, C_NaK -0.41 | 0.125 |
| v8 | 6.11 | C_Kr +0.74, C_K1 -0.46, C_NaCa -0.36 | 0.038 |
| v9 | 4.17 | C_NaK -0.62, C_NaCa -0.53, C_Ks +0.32 | 0.072 |
| v10 | 1.57 | C_bCa +0.79, C_NaK +0.40, C_pCa +0.34 | 0.063 |
| v11 | 0.0869 | C_pCa -0.93, C_bCa +0.23, C_NaK +0.21 | 0.039 |
| v12 | 0.00825 | C_bNa -0.93, C_bCa +0.35 | 0.021 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.31 | 0.31 |
| C_Kr | 0.29 | 0.29 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 689 | C_Na +1.00 | 0.527 | 0.497 |
| v1 | 177 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.005 | 0.961 |
| v2 | 88.9 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.666 | 0.629 |
| v3 | 49.9 | C_K1 +0.74, C_NaCa -0.43, C_Kr +0.33 | 0.238 | 0.219 |
| v4 | 37 | C_Ks -0.74, C_pK +0.56, C_K1 +0.23 | 0.578 | 0.588 |
| v5 | 18.2 | C_NaCa -0.59, C_Kr -0.51, C_pK -0.34 | 0.107 | 0.129 |
| v6 | 14.8 | C_pK +0.62, C_CaL +0.42, C_Ks +0.33 | 0.025 | 0.037 |
| v7 | 6.68 | C_Kr -0.75, C_K1 +0.44, C_Ks +0.36 | 0.053 | 0.039 |
| v8 | 4.23 | C_NaK -0.64, C_NaCa -0.57, C_bCa +0.38 | 0.075 | 0.063 |
| v9 | 1.04 | C_bCa -0.77, C_NaK -0.47, C_pCa -0.30 | 0.050 | 0.064 |
| v10 | 0.139 | C_pCa +0.95, C_bCa -0.20, C_NaK -0.19 | 0.031 | 0.043 |
| v11 | 0.00927 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.28 | 0.28 | 0.28 | 0.28 |
| C_Kr | 0.24 | 0.24 | 0.24 | 0.24 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.24 | 0.24 | 0.24 | 0.24 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

