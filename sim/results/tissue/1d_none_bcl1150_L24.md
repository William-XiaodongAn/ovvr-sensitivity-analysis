# 1D: test3(none) (BCL 1150 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl1150_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.8 ms after the stimulus, dV/dt_max 295 mV/ms, APD30/50/80/90 254.8, 278.9, 296.8, 302.4 ms. 0D cell: activation 0.9 ms, APD90 303.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 249.9, 77.78, 39.25, 23.02, 16.14 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 770 | C_Na +0.92, D -0.38 | 0.479 |
| v1 | 343 | D +0.92, C_Na +0.38 | 0.134 |
| v2 | 164 | C_CaL -0.90, C_to +0.33, C_pK +0.17 | 1.122 |
| v3 | 69 | C_to -0.79, C_Ks +0.39, C_NaK +0.29 | 0.532 |
| v4 | 51.1 | C_K1 +0.71, C_NaCa -0.46, C_to +0.30 | 0.131 |
| v5 | 35.1 | C_Ks +0.75, C_pK -0.52, C_Kr +0.23 | 0.594 |
| v6 | 20.7 | C_pK +0.69, C_CaL +0.38, C_to +0.36 | 0.029 |
| v7 | 18.3 | C_NaCa +0.59, C_Kr +0.48, C_K1 +0.41 | 0.122 |
| v8 | 6.21 | C_Kr +0.72, C_K1 -0.46, C_NaCa -0.40 | 0.047 |
| v9 | 4.46 | C_NaK -0.61, C_NaCa -0.48, C_Ks +0.37 | 0.060 |
| v10 | 1.65 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.35 | 0.052 |
| v11 | 0.0808 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.042 |
| v12 | 0.00869 | C_bNa -0.94, C_bCa +0.35 | 0.018 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.32 | 0.32 |
| C_NaCa | 0.20 | 0.20 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 679 | C_Na +1.00 | 0.523 | 0.501 |
| v1 | 174 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.043 | 0.992 |
| v2 | 87.8 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.671 | 0.635 |
| v3 | 51.5 | C_K1 +0.74, C_NaCa -0.47, C_Kr +0.30 | 0.192 | 0.183 |
| v4 | 36.1 | C_Ks -0.74, C_pK +0.56, C_Kr -0.21 | 0.579 | 0.587 |
| v5 | 18.4 | C_NaCa -0.59, C_Kr -0.50, C_K1 -0.36 | 0.106 | 0.129 |
| v6 | 14.2 | C_pK +0.64, C_CaL +0.42, C_Ks +0.32 | 0.024 | 0.029 |
| v7 | 6.68 | C_Kr -0.73, C_K1 +0.44, C_Ks +0.36 | 0.060 | 0.038 |
| v8 | 4.62 | C_NaK -0.65, C_NaCa -0.54, C_bCa +0.37 | 0.079 | 0.066 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.32 | 0.050 | 0.053 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.036 | 0.044 |
| v11 | 0.00956 | C_bNa -0.93, C_bCa +0.35 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.087 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.27 | 0.27 | 0.27 | 0.27 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

