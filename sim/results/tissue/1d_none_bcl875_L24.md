# 1D: test3(none) (BCL 875 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl875_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.8 ms after the stimulus, dV/dt_max 281 mV/ms, APD30/50/80/90 249.2, 273.3, 291.6, 297.6 ms. 0D cell: activation 0.9 ms, APD90 298.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 243.6, 74.54, 37.93, 25.57, 14.98 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 747 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 333 | D +0.92, C_Na +0.39 | 0.144 |
| v2 | 157 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.248 |
| v3 | 66.5 | C_to -0.66, C_K1 +0.36, C_NaK +0.35 | 0.503 |
| v4 | 55.5 | C_K1 +0.60, C_to +0.54, C_NaCa -0.47 | 0.204 |
| v5 | 32.8 | C_Ks +0.75, C_pK -0.46, C_Kr +0.31 | 0.559 |
| v6 | 21.2 | C_pK +0.66, C_NaK +0.46, C_CaL +0.35 | 0.098 |
| v7 | 18.5 | C_NaCa +0.55, C_Kr +0.50, C_K1 +0.42 | 0.106 |
| v8 | 6.72 | C_Kr -0.59, C_NaCa +0.51, C_K1 +0.44 | 0.083 |
| v9 | 5.06 | C_NaK -0.50, C_Ks +0.48, C_Kr -0.45 | 0.047 |
| v10 | 1.8 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.36 | 0.052 |
| v11 | 0.0697 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.046 |
| v12 | 0.0101 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.77 | 0.77 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.50 | 0.50 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.41 | 0.41 |
| C_NaCa | 0.37 | 0.37 |
| C_K1 | 0.38 | 0.38 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 656 | C_Na +1.00 | 0.517 | 0.509 |
| v1 | 167 | C_CaL +0.81, C_to -0.53, C_pK -0.16 | 1.141 | 1.093 |
| v2 | 84.8 | C_to -0.77, C_CaL -0.33, C_Ks +0.33 | 0.687 | 0.653 |
| v3 | 57.2 | C_K1 -0.70, C_NaCa +0.55, C_Kr -0.24 | 0.148 | 0.137 |
| v4 | 33.5 | C_Ks -0.74, C_pK +0.55, C_Kr -0.29 | 0.548 | 0.554 |
| v5 | 18.6 | C_NaCa -0.56, C_Kr -0.49, C_K1 -0.45 | 0.106 | 0.119 |
| v6 | 13.1 | C_pK -0.67, C_CaL -0.41, C_K1 +0.31 | 0.045 | 0.057 |
| v7 | 6.87 | C_Kr -0.62, C_NaCa +0.44, C_K1 +0.41 | 0.088 | 0.086 |
| v8 | 5.62 | C_NaK -0.60, C_Ks +0.42, C_NaCa -0.37 | 0.064 | 0.066 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.41, C_pCa -0.34 | 0.048 | 0.048 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.044 | 0.048 |
| v11 | 0.0107 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.82 | 0.82 | 0.82 | 0.82 |
| C_pK | 0.60 | 0.60 | 0.60 | 0.60 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.34 | 0.34 | 0.34 | 0.34 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

