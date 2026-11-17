# 1D: test1(cisapride) (BCL 800 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl800_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.7 ms after the stimulus, dV/dt_max 276 mV/ms, APD30/50/80/90 259.5, 288.5, 311.3, 318.6 ms. 0D cell: activation 0.9 ms, APD90 319.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 241, 72.75, 38.07, 26.07, 15.79 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 739 | C_Na +0.92, D -0.39 | 0.487 |
| v1 | 329 | D +0.92, C_Na +0.39 | 0.140 |
| v2 | 153 | C_CaL -0.90, C_to +0.29, C_NaK +0.21 | 1.170 |
| v3 | 66.3 | C_to -0.62, C_K1 +0.42, C_NaK +0.37 | 0.495 |
| v4 | 56.1 | C_K1 +0.61, C_to +0.57, C_NaCa -0.43 | 0.227 |
| v5 | 34.6 | C_Ks +0.78, C_pK -0.48, C_to +0.29 | 0.557 |
| v6 | 22.2 | C_pK +0.65, C_NaK +0.45, C_CaL +0.36 | 0.113 |
| v7 | 16.4 | C_NaCa +0.60, C_K1 +0.52, C_pK +0.38 | 0.134 |
| v8 | 5.77 | C_NaK +0.58, C_NaCa +0.55, C_bCa -0.34 | 0.090 |
| v9 | 3.85 | C_Kr +0.86, C_Ks -0.32, C_NaK +0.25 | 0.026 |
| v10 | 1.85 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.33 | 0.048 |
| v11 | 0.0715 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.050 |
| v12 | 0.00797 | C_bNa -0.94, C_bCa +0.33 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.74 | 0.74 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.87 | 0.87 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.21 | 0.21 |
| C_NaCa | 0.38 | 0.38 |
| C_K1 | 0.43 | 0.43 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 648 | C_Na +1.00 | 0.524 | 0.510 |
| v1 | 163 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.059 | 1.000 |
| v2 | 85.1 | C_to -0.76, C_Ks +0.36, C_NaK +0.32 | 0.686 | 0.653 |
| v3 | 58.4 | C_K1 -0.74, C_NaCa +0.54, C_to -0.21 | 0.176 | 0.175 |
| v4 | 35.3 | C_Ks -0.78, C_pK +0.56, C_to -0.16 | 0.557 | 0.558 |
| v5 | 16.8 | C_NaCa -0.60, C_K1 -0.59, C_NaK +0.36 | 0.140 | 0.153 |
| v6 | 13.1 | C_pK -0.73, C_CaL -0.43, C_Ks -0.34 | 0.028 | 0.030 |
| v7 | 5.9 | C_NaK +0.65, C_NaCa +0.55, C_bCa -0.38 | 0.101 | 0.097 |
| v8 | 4.3 | C_Kr -0.87, C_Ks +0.30, C_K1 +0.23 | 0.020 | 0.027 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.39, C_pCa -0.34 | 0.046 | 0.045 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.046 | 0.052 |
| v11 | 0.00941 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.076 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.17 | 0.17 | 0.17 | 0.17 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

