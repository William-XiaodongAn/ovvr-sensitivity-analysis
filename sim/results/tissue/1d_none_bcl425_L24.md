# 1D: test3(none) (BCL 425 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 204.0 ms after the stimulus, dV/dt_max 201 mV/ms, APD30/50/80/90 206.2, 228.8, 247.3, 253.8 ms. 0D cell: activation 1.0 ms, APD90 256.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 230.9, 57.23, 35.5, 26.28, 10.63 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 637 | C_Na +0.91, D -0.42 | 0.510 |
| v1 | 278 | D +0.90, C_Na +0.42 | 0.168 |
| v2 | 118 | C_CaL -0.90, C_NaK +0.29, C_to +0.20 | 1.438 |
| v3 | 78.1 | C_NaCa +0.67, C_K1 -0.61, C_NaK -0.29 | 0.334 |
| v4 | 38.3 | C_to +0.80, C_Ks -0.42, C_NaK -0.28 | 0.382 |
| v5 | 24.1 | C_Kr +0.53, C_Ks +0.53, C_to +0.48 | 0.273 |
| v6 | 20.2 | C_K1 +0.55, C_NaK -0.53, C_Kr +0.36 | 0.090 |
| v7 | 12.6 | C_pK -0.74, C_NaCa -0.38, C_Ks +0.33 | 0.077 |
| v8 | 6.64 | C_Kr -0.60, C_K1 +0.45, C_NaCa +0.41 | 0.144 |
| v9 | 3.12 | C_Ks +0.58, C_pK +0.50, C_NaK -0.43 | 0.056 |
| v10 | 1.56 | C_bCa +0.82, C_pCa +0.36, C_bNa +0.28 | 0.046 |
| v11 | 0.0747 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.21 | 0.063 |
| v12 | 0.0077 | C_bNa +0.94, C_bCa -0.34 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.82 |
| C_CaL | 0.97 | 0.90 |
| C_Ks | 0.69 | 0.44 |
| C_pK | 0.18 | 0.14 |
| C_NaK | 0.52 | 0.40 |
| C_Kr | 0.62 | 0.24 |
| C_NaCa | 0.74 | 0.14 |
| C_K1 | 0.65 | 0.21 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.09 | 0.07 |
| C_bNa | 0.04 | 0.01 |
| D | 0.43 | 0.43 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 542 | C_Na +1.00 | 0.527 | 0.549 |
| v1 | 128 | C_CaL -0.79, C_to +0.53, C_NaK +0.22 | 1.241 | 1.227 |
| v2 | 79.3 | C_NaCa -0.61, C_K1 +0.55, C_NaK +0.37 | 0.586 | 0.590 |
| v3 | 58.8 | C_to -0.70, C_CaL -0.38, C_K1 -0.35 | 0.587 | 0.599 |
| v4 | 23.8 | C_Kr -0.64, C_Ks -0.55, C_NaCa -0.34 | 0.264 | 0.278 |
| v5 | 16.9 | C_K1 -0.57, C_Ks +0.45, C_NaCa -0.42 | 0.057 | 0.069 |
| v6 | 8.41 | C_pK -0.74, C_Kr -0.44, C_K1 +0.32 | 0.121 | 0.115 |
| v7 | 6.24 | C_NaK -0.53, C_NaCa -0.45, C_Kr +0.41 | 0.093 | 0.096 |
| v8 | 4.13 | C_Ks +0.57, C_NaK -0.52, C_pK +0.44 | 0.039 | 0.062 |
| v9 | 1.04 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.29 | 0.052 | 0.045 |
| v10 | 0.123 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.20 | 0.057 | 0.061 |
| v11 | 0.00797 | C_bNa +0.94, C_bCa -0.34 | 0.015 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.093 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.94 | 0.96 | 0.94 |
| C_CaL | 0.90 | 0.88 | 0.90 | 0.88 |
| C_Ks | 0.64 | 0.34 | 0.64 | 0.34 |
| C_pK | 0.30 | 0.16 | 0.30 | 0.16 |
| C_NaK | 0.49 | 0.48 | 0.49 | 0.48 |
| C_Kr | 0.69 | 0.25 | 0.69 | 0.25 |
| C_NaCa | 0.75 | 0.67 | 0.75 | 0.67 |
| C_K1 | 0.69 | 0.65 | 0.69 | 0.65 |
| C_bCa | 0.14 | 0.12 | 0.14 | 0.12 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

