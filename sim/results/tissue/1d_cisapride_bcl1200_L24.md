# 1D: test1(cisapride) (BCL 1200 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl1200_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.3 ms after the stimulus, dV/dt_max 299 mV/ms, APD30/50/80/90 267.1, 295.7, 317.4, 323.9 ms. 0D cell: activation 0.9 ms, APD90 324.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.6, 77.95, 40.26, 22.54, 17.74 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 774 | C_Na +0.92, D -0.38 | 0.479 |
| v1 | 345 | D +0.92, C_Na +0.38 | 0.135 |
| v2 | 165 | C_CaL -0.89, C_to +0.33, C_pK +0.19 | 0.992 |
| v3 | 70.7 | C_to -0.79, C_Ks +0.45, C_NaK +0.27 | 0.555 |
| v4 | 50.1 | C_K1 +0.78, C_NaCa -0.43, C_to +0.24 | 0.183 |
| v5 | 38.4 | C_Ks +0.76, C_pK -0.54, C_to +0.23 | 0.612 |
| v6 | 21.4 | C_pK +0.67, C_CaL +0.40, C_to +0.39 | 0.042 |
| v7 | 16.1 | C_NaCa +0.64, C_K1 +0.47, C_NaK -0.33 | 0.144 |
| v8 | 4.36 | C_NaCa +0.57, C_Kr -0.51, C_NaK +0.49 | 0.066 |
| v9 | 3.83 | C_Kr -0.76, C_NaK -0.42, C_Ks +0.32 | 0.036 |
| v10 | 1.63 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.35 | 0.054 |
| v11 | 0.0827 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.042 |
| v12 | 0.00715 | C_bNa -0.94, C_bCa +0.35 | 0.015 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.62 | 0.62 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.14 | 0.14 |
| C_NaCa | 0.14 | 0.14 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 684 | C_Na +1.00 | 0.533 | 0.501 |
| v1 | 174 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.925 | 0.873 |
| v2 | 90 | C_to -0.77, C_Ks +0.39, C_CaL -0.34 | 0.665 | 0.620 |
| v3 | 50.4 | C_K1 +0.79, C_NaCa -0.43, C_NaK +0.24 | 0.248 | 0.237 |
| v4 | 39.7 | C_Ks -0.76, C_pK +0.57, C_K1 +0.20 | 0.618 | 0.621 |
| v5 | 16.1 | C_NaCa +0.65, C_K1 +0.48, C_NaK -0.37 | 0.127 | 0.134 |
| v6 | 14.8 | C_pK -0.70, C_CaL -0.45, C_Ks -0.36 | 0.030 | 0.032 |
| v7 | 4.38 | C_Kr -0.78, C_NaCa +0.41, C_bCa -0.28 | 0.057 | 0.054 |
| v8 | 4.15 | C_NaK -0.60, C_Kr -0.47, C_NaCa -0.46 | 0.067 | 0.063 |
| v9 | 1.04 | C_bCa -0.76, C_NaK -0.45, C_pCa -0.32 | 0.049 | 0.048 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.035 | 0.038 |
| v11 | 0.00847 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.12 | 0.12 | 0.12 | 0.12 |
| C_NaCa | 0.13 | 0.13 | 0.13 | 0.13 |
| C_K1 | 0.21 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

