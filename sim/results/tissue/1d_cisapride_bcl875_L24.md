# 1D: test1(cisapride) (BCL 875 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl875_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.6 ms after the stimulus, dV/dt_max 282 mV/ms, APD30/50/80/90 261.6, 290.5, 313.0, 320.1 ms. 0D cell: activation 0.9 ms, APD90 320.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 241.2, 74.07, 38.6, 25.21, 16.34 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 747 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 333 | D +0.92, C_Na +0.39 | 0.141 |
| v2 | 156 | C_CaL -0.90, C_to +0.29, C_NaK +0.20 | 1.135 |
| v3 | 66.8 | C_to -0.71, C_Ks +0.39, C_NaK +0.35 | 0.518 |
| v4 | 55.4 | C_K1 +0.69, C_NaCa -0.47, C_to +0.45 | 0.174 |
| v5 | 35.6 | C_Ks +0.78, C_pK -0.50, C_to +0.28 | 0.579 |
| v6 | 22.3 | C_pK +0.66, C_NaK +0.43, C_CaL +0.37 | 0.100 |
| v7 | 16.4 | C_NaCa +0.61, C_K1 +0.51, C_pK +0.35 | 0.142 |
| v8 | 5.52 | C_NaK +0.58, C_NaCa +0.56, C_bCa -0.34 | 0.086 |
| v9 | 3.88 | C_Kr +0.86, C_Ks -0.31, C_NaK +0.26 | 0.025 |
| v10 | 1.82 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.34 | 0.050 |
| v11 | 0.0699 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.051 |
| v12 | 0.00778 | C_bNa -0.94, C_bCa +0.33 | 0.021 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.81 | 0.81 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.20 | 0.20 |
| C_NaCa | 0.29 | 0.29 |
| C_K1 | 0.33 | 0.33 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 654 | C_Na +1.00 | 0.524 | 0.510 |
| v1 | 166 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.035 | 0.968 |
| v2 | 86.3 | C_to -0.76, C_Ks +0.37, C_CaL -0.32 | 0.676 | 0.650 |
| v3 | 56.4 | C_K1 +0.76, C_NaCa -0.52, C_NaK +0.21 | 0.168 | 0.170 |
| v4 | 36.6 | C_Ks -0.78, C_pK +0.57, C_to -0.16 | 0.580 | 0.582 |
| v5 | 16.7 | C_NaCa +0.62, C_K1 +0.57, C_NaK -0.36 | 0.137 | 0.147 |
| v6 | 13.3 | C_pK -0.72, C_CaL -0.44, C_Ks -0.35 | 0.024 | 0.024 |
| v7 | 5.58 | C_NaK +0.64, C_NaCa +0.57, C_bCa -0.38 | 0.097 | 0.099 |
| v8 | 4.28 | C_Kr -0.88, C_Ks +0.29, C_K1 +0.23 | 0.019 | 0.028 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.40, C_pCa -0.34 | 0.047 | 0.049 |
| v10 | 0.144 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.045 | 0.046 |
| v11 | 0.0092 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.16 | 0.16 | 0.16 | 0.16 |
| C_NaCa | 0.16 | 0.16 | 0.16 | 0.16 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

