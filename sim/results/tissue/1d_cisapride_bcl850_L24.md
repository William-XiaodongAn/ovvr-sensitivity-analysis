# 1D: test1(cisapride) (BCL 850 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl850_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.9 ms after the stimulus, dV/dt_max 281 mV/ms, APD30/50/80/90 260.9, 289.8, 312.4, 319.6 ms. 0D cell: activation 0.9 ms, APD90 320.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.1, 73.7, 38.46, 25.48, 16.17 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 746 | C_Na +0.92, D -0.39 | 0.486 |
| v1 | 332 | D +0.92, C_Na +0.39 | 0.140 |
| v2 | 155 | C_CaL -0.90, C_to +0.29, C_NaK +0.20 | 1.148 |
| v3 | 66.6 | C_to -0.68, C_Ks +0.38, C_NaK +0.35 | 0.513 |
| v4 | 55.7 | C_K1 +0.67, C_to +0.48, C_NaCa -0.46 | 0.186 |
| v5 | 35.2 | C_Ks +0.78, C_pK -0.49, C_to +0.28 | 0.576 |
| v6 | 22.2 | C_pK +0.66, C_NaK +0.44, C_CaL +0.37 | 0.104 |
| v7 | 16.4 | C_NaCa +0.60, C_K1 +0.51, C_pK +0.36 | 0.140 |
| v8 | 5.62 | C_NaK +0.58, C_NaCa +0.56, C_bCa -0.34 | 0.090 |
| v9 | 3.88 | C_Kr +0.86, C_Ks -0.31, C_NaK +0.26 | 0.029 |
| v10 | 1.83 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.34 | 0.050 |
| v11 | 0.0704 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.049 |
| v12 | 0.00785 | C_bNa -0.94, C_bCa +0.33 | 0.021 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.79 | 0.79 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.41 | 0.41 |
| C_Kr | 0.20 | 0.20 |
| C_NaCa | 0.32 | 0.32 |
| C_K1 | 0.36 | 0.36 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 653 | C_Na +1.00 | 0.525 | 0.510 |
| v1 | 165 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.042 | 0.988 |
| v2 | 86 | C_to -0.76, C_Ks +0.37, C_CaL -0.32 | 0.681 | 0.644 |
| v3 | 57 | C_K1 +0.75, C_NaCa -0.53, C_NaK +0.21 | 0.170 | 0.176 |
| v4 | 36.2 | C_Ks -0.78, C_pK +0.56, C_to -0.16 | 0.574 | 0.578 |
| v5 | 16.7 | C_NaCa +0.61, C_K1 +0.58, C_NaK -0.36 | 0.138 | 0.154 |
| v6 | 13.3 | C_pK -0.73, C_CaL -0.44, C_Ks -0.35 | 0.025 | 0.026 |
| v7 | 5.68 | C_NaK +0.65, C_NaCa +0.56, C_bCa -0.38 | 0.100 | 0.105 |
| v8 | 4.3 | C_Kr -0.88, C_Ks +0.29, C_K1 +0.23 | 0.019 | 0.026 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.40, C_pCa -0.34 | 0.047 | 0.049 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.046 | 0.047 |
| v11 | 0.00928 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.076 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.16 | 0.16 | 0.16 | 0.16 |
| C_NaCa | 0.16 | 0.16 | 0.16 | 0.16 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

