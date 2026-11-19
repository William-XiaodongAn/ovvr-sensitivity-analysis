# 1D: test3(none) (BCL 1250 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.0 ms after the stimulus, dV/dt_max 302 mV/ms, APD30/50/80/90 256.0, 280.1, 297.9, 303.4 ms. 0D cell: activation 1.0 ms, APD90 303.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 253.2, 78.68, 39.64, 22.45, 16.43 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 778 | C_Na +0.92, D -0.38 | 0.482 |
| v1 | 346 | D +0.92, C_Na +0.38 | 0.138 |
| v2 | 167 | C_CaL -0.90, C_to +0.33, C_pK +0.17 | 1.089 |
| v3 | 70 | C_to -0.80, C_Ks +0.40, C_NaK +0.27 | 0.544 |
| v4 | 49.8 | C_K1 +0.73, C_NaCa -0.44, C_Kr +0.29 | 0.159 |
| v5 | 35.6 | C_Ks +0.74, C_pK -0.53, C_K1 -0.21 | 0.577 |
| v6 | 20.3 | C_pK +0.70, C_CaL +0.38, C_to +0.37 | 0.029 |
| v7 | 18.2 | C_NaCa +0.59, C_Kr +0.46, C_NaK -0.41 | 0.115 |
| v8 | 6.14 | C_Kr +0.73, C_K1 -0.46, C_NaCa -0.37 | 0.051 |
| v9 | 4.24 | C_NaK -0.62, C_NaCa -0.52, C_Ks +0.33 | 0.067 |
| v10 | 1.59 | C_bCa +0.79, C_NaK +0.40, C_pCa +0.34 | 0.056 |
| v11 | 0.0858 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.21 | 0.042 |
| v12 | 0.00836 | C_bNa -0.93, C_bCa +0.35 | 0.011 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.30 | 0.30 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 687 | C_Na +1.00 | 0.526 | 0.502 |
| v1 | 176 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.013 | 0.961 |
| v2 | 88.6 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.666 | 0.627 |
| v3 | 50.2 | C_K1 +0.74, C_NaCa -0.44, C_Kr +0.32 | 0.226 | 0.218 |
| v4 | 36.7 | C_Ks -0.74, C_pK +0.56, C_K1 +0.22 | 0.578 | 0.578 |
| v5 | 18.2 | C_NaCa -0.59, C_Kr -0.51, C_pK -0.33 | 0.106 | 0.121 |
| v6 | 14.7 | C_pK +0.63, C_CaL +0.42, C_Ks +0.33 | 0.025 | 0.031 |
| v7 | 6.68 | C_Kr -0.74, C_K1 +0.44, C_Ks +0.36 | 0.054 | 0.038 |
| v8 | 4.32 | C_NaK -0.64, C_NaCa -0.56, C_bCa +0.38 | 0.075 | 0.071 |
| v9 | 1.05 | C_bCa -0.77, C_NaK -0.47, C_pCa -0.31 | 0.050 | 0.056 |
| v10 | 0.14 | C_pCa +0.95, C_bCa -0.20, C_NaK -0.19 | 0.031 | 0.036 |
| v11 | 0.00933 | C_bNa -0.93, C_bCa +0.35 | 0.011 | 0.011 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.25 | 0.25 | 0.25 | 0.25 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.23 | 0.23 | 0.23 | 0.23 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

