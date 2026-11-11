# 1D: Terfenadine I (BCL 900 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.3 ms after the stimulus, dV/dt_max 278 mV/ms, APD30/50/80/90 259.8, 287.6, 309.1, 315.9 ms. 0D cell: activation 0.9 ms, APD90 316.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 243.2, 74.47, 38.57, 24.97, 16.14 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 751 | C_Na +0.92, D -0.39 | 0.478 |
| v1 | 334 | D +0.92, C_Na +0.39 | 0.154 |
| v2 | 157 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.164 |
| v3 | 66.8 | C_to -0.72, C_Ks +0.39, C_NaK +0.34 | 0.510 |
| v4 | 54.9 | C_K1 +0.69, C_NaCa -0.48, C_to +0.42 | 0.152 |
| v5 | 35.2 | C_Ks +0.78, C_pK -0.50, C_to +0.26 | 0.590 |
| v6 | 21.9 | C_pK +0.66, C_NaK +0.43, C_CaL +0.37 | 0.080 |
| v7 | 16.8 | C_NaCa +0.60, C_K1 +0.49, C_Kr +0.36 | 0.155 |
| v8 | 5.57 | C_NaCa +0.56, C_NaK +0.54, C_Kr -0.41 | 0.076 |
| v9 | 4.3 | C_Kr +0.79, C_Ks -0.37, C_NaK +0.34 | 0.052 |
| v10 | 1.81 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.35 | 0.061 |
| v11 | 0.0699 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.066 |
| v12 | 0.00814 | C_bNa -0.94, C_bCa +0.33 | 0.031 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.83 | 0.83 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.23 | 0.23 |
| C_NaCa | 0.27 | 0.27 |
| C_K1 | 0.31 | 0.31 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 658 | C_Na +1.00 | 0.524 | 0.503 |
| v1 | 167 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.044 | 1.009 |
| v2 | 86.2 | C_to -0.77, C_Ks +0.36, C_CaL -0.33 | 0.691 | 0.641 |
| v3 | 55.9 | C_K1 +0.75, C_NaCa -0.52, C_NaK +0.21 | 0.161 | 0.158 |
| v4 | 36.1 | C_Ks -0.77, C_pK +0.56, C_to -0.15 | 0.578 | 0.583 |
| v5 | 16.9 | C_NaCa +0.61, C_K1 +0.55, C_NaK -0.35 | 0.133 | 0.167 |
| v6 | 13.4 | C_pK -0.71, C_CaL -0.44, C_Ks -0.34 | 0.026 | 0.049 |
| v7 | 5.6 | C_NaK +0.60, C_NaCa +0.56, C_bCa -0.38 | 0.115 | 0.082 |
| v8 | 4.79 | C_Kr -0.81, C_Ks +0.35, C_NaK -0.32 | 0.026 | 0.050 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.41, C_pCa -0.34 | 0.048 | 0.047 |
| v10 | 0.144 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.044 | 0.051 |
| v11 | 0.00942 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.025 |
| v12 | -0 | D +1.00 | 0.000 | 0.095 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.19 | 0.19 | 0.19 | 0.19 |
| C_NaCa | 0.15 | 0.15 | 0.15 | 0.15 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

