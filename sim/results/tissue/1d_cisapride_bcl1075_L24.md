# 1D: test1(cisapride) (BCL 1075 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1075_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.4 ms after the stimulus, dV/dt_max 293 mV/ms, APD30/50/80/90 265.6, 294.2, 316.1, 322.8 ms. 0D cell: activation 0.9 ms, APD90 323.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 247.3, 76.72, 39.74, 23.35, 17.32 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 764 | C_Na +0.92, D -0.38 | 0.484 |
| v1 | 340 | D +0.92, C_Na +0.38 | 0.143 |
| v2 | 162 | C_CaL -0.90, C_to +0.32, C_pK +0.18 | 1.043 |
| v3 | 69.2 | C_to -0.78, C_Ks +0.44, C_NaK +0.29 | 0.548 |
| v4 | 51.9 | C_K1 +0.77, C_NaCa -0.46, C_to +0.28 | 0.157 |
| v5 | 37.6 | C_Ks +0.77, C_pK -0.53, C_to +0.25 | 0.611 |
| v6 | 21.8 | C_pK +0.66, C_CaL +0.39, C_NaK +0.39 | 0.070 |
| v7 | 16.3 | C_NaCa +0.63, C_K1 +0.48, C_NaK -0.31 | 0.143 |
| v8 | 4.72 | C_NaCa +0.58, C_NaK +0.55, C_Kr -0.38 | 0.075 |
| v9 | 3.86 | C_Kr +0.83, C_NaK +0.33, C_Ks -0.31 | 0.033 |
| v10 | 1.71 | C_bCa -0.78, C_pCa -0.36, C_NaK -0.36 | 0.050 |
| v11 | 0.0752 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.22 | 0.047 |
| v12 | 0.00735 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.60 | 0.60 |
| C_NaK | 0.34 | 0.34 |
| C_Kr | 0.16 | 0.16 |
| C_NaCa | 0.17 | 0.17 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 674 | C_Na +1.00 | 0.530 | 0.505 |
| v1 | 172 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.962 | 0.908 |
| v2 | 88.9 | C_to -0.77, C_Ks +0.39, C_CaL -0.34 | 0.669 | 0.628 |
| v3 | 52.2 | C_K1 +0.79, C_NaCa -0.47, C_NaK +0.23 | 0.203 | 0.197 |
| v4 | 38.7 | C_Ks -0.77, C_pK +0.57, C_K1 +0.15 | 0.612 | 0.619 |
| v5 | 16.4 | C_NaCa +0.64, C_K1 +0.52, C_NaK -0.37 | 0.131 | 0.147 |
| v6 | 14.2 | C_pK -0.71, C_CaL -0.45, C_Ks -0.36 | 0.027 | 0.028 |
| v7 | 4.71 | C_NaCa +0.58, C_NaK +0.58, C_bCa -0.39 | 0.088 | 0.088 |
| v8 | 4.27 | C_Kr -0.84, C_NaK -0.33, C_Ks +0.29 | 0.025 | 0.035 |
| v9 | 1.06 | C_bCa -0.76, C_NaK -0.43, C_pCa -0.33 | 0.049 | 0.052 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.039 | 0.042 |
| v11 | 0.00868 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.13 | 0.13 | 0.13 | 0.13 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.17 | 0.17 | 0.17 | 0.17 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

