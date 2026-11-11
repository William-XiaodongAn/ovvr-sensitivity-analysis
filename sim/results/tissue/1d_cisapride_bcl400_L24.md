# 1D: test1(cisapride) (BCL 400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12250 rows.

Measured cell: activation 212.3 ms after the stimulus, dV/dt_max 177 mV/ms, APD30/50/80/90 212.1, 238.9, 261.1, 268.6 ms. 0D cell: activation 1.0 ms, APD90 270.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 230.2, 52.55, 34.78, 25.2, 9.769 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 607 | C_Na +0.90, D -0.44 | 0.517 |
| v1 | 262 | D +0.90, C_Na +0.44 | 0.173 |
| v2 | 109 | C_CaL -0.88, C_NaK +0.32, C_Ks +0.19 | 1.345 |
| v3 | 76.2 | C_K1 -0.66, C_NaCa +0.63, C_CaL -0.25 | 0.445 |
| v4 | 36 | C_to +0.67, C_Ks -0.60, C_NaK -0.32 | 0.366 |
| v5 | 22.6 | C_to +0.70, C_Ks +0.54, C_CaL +0.33 | 0.164 |
| v6 | 18.8 | C_K1 +0.61, C_NaCa +0.50, C_NaK -0.35 | 0.239 |
| v7 | 12 | C_pK -0.77, C_NaCa -0.38, C_NaK -0.33 | 0.072 |
| v8 | 4.31 | C_Kr +0.77, C_NaCa -0.33, C_NaK -0.30 | 0.108 |
| v9 | 2.69 | C_NaK +0.53, C_pK -0.47, C_Ks -0.46 | 0.072 |
| v10 | 1.43 | C_bCa -0.83, C_pCa -0.36, C_bNa -0.29 | 0.043 |
| v11 | 0.0688 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.21 | 0.056 |
| v12 | 0.00627 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.70 | 0.20 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.63 | 0.19 |
| C_pK | 0.13 | 0.10 |
| C_NaK | 0.52 | 0.41 |
| C_Kr | 0.17 | 0.13 |
| C_NaCa | 0.65 | 0.65 |
| C_K1 | 0.71 | 0.67 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.09 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.44 | 0.44 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 511 | C_Na +1.00 | 0.533 | 0.566 |
| v1 | 117 | C_CaL -0.78, C_to +0.53, C_NaK +0.24 | 1.117 | 1.138 |
| v2 | 77.7 | C_K1 +0.61, C_NaCa -0.60, C_NaK +0.34 | 0.620 | 0.642 |
| v3 | 56.3 | C_to -0.69, C_Ks +0.40, C_K1 -0.36 | 0.512 | 0.496 |
| v4 | 21.8 | C_Ks +0.74, C_pK -0.34, C_Kr +0.33 | 0.253 | 0.260 |
| v5 | 16.7 | C_K1 -0.62, C_NaCa -0.56, C_Ks +0.23 | 0.150 | 0.149 |
| v6 | 7.34 | C_pK -0.82, C_CaL -0.34, C_Kr -0.32 | 0.098 | 0.111 |
| v7 | 4.11 | C_NaK -0.58, C_Kr +0.56, C_NaCa -0.41 | 0.104 | 0.100 |
| v8 | 3.54 | C_Kr +0.60, C_NaK +0.50, C_Ks -0.44 | 0.035 | 0.052 |
| v9 | 1.07 | C_bCa +0.82, C_pCa +0.36, C_bNa +0.29 | 0.060 | 0.060 |
| v10 | 0.104 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.20 | 0.063 | 0.059 |
| v11 | 0.00682 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.022 |
| v12 | -0 | D +1.00 | 0.000 | 0.110 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.93 | 0.95 | 0.93 |
| C_CaL | 0.89 | 0.85 | 0.89 | 0.85 |
| C_Ks | 0.86 | 0.45 | 0.86 | 0.45 |
| C_pK | 0.37 | 0.16 | 0.37 | 0.16 |
| C_NaK | 0.48 | 0.48 | 0.48 | 0.48 |
| C_Kr | 0.36 | 0.14 | 0.36 | 0.14 |
| C_NaCa | 0.70 | 0.64 | 0.70 | 0.64 |
| C_K1 | 0.74 | 0.71 | 0.74 | 0.71 |
| C_bCa | 0.13 | 0.12 | 0.13 | 0.12 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

