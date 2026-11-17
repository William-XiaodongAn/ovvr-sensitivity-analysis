# 1D: Terfenadine I (BCL 1200 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl1200_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.3 ms after the stimulus, dV/dt_max 299 mV/ms, APD30/50/80/90 264.8, 292.4, 313.3, 319.6 ms. 0D cell: activation 0.9 ms, APD90 319.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 250.7, 77.9, 40.04, 22.51, 17.41 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 774 | C_Na +0.92, D -0.38 | 0.478 |
| v1 | 345 | D +0.92, C_Na +0.38 | 0.141 |
| v2 | 165 | C_CaL -0.89, C_to +0.33, C_pK +0.18 | 1.017 |
| v3 | 70.3 | C_to -0.79, C_Ks +0.44, C_NaK +0.27 | 0.551 |
| v4 | 50 | C_K1 +0.77, C_NaCa -0.44, C_to +0.24 | 0.174 |
| v5 | 37.7 | C_Ks +0.76, C_pK -0.54, C_to +0.23 | 0.614 |
| v6 | 21.1 | C_pK +0.67, C_CaL +0.39, C_to +0.39 | 0.050 |
| v7 | 16.5 | C_NaCa +0.63, C_K1 +0.45, C_Kr +0.34 | 0.130 |
| v8 | 4.68 | C_Kr -0.76, C_NaCa +0.45, C_K1 +0.29 | 0.045 |
| v9 | 4.06 | C_NaK -0.58, C_Kr -0.47, C_NaCa -0.42 | 0.053 |
| v10 | 1.63 | C_bCa +0.79, C_NaK +0.38, C_pCa +0.35 | 0.049 |
| v11 | 0.0833 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.039 |
| v12 | 0.00739 | C_bNa -0.94, C_bCa +0.35 | 0.018 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.89 | 0.89 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.61 | 0.61 |
| C_NaK | 0.32 | 0.32 |
| C_Kr | 0.17 | 0.17 |
| C_NaCa | 0.15 | 0.15 |
| C_K1 | 0.22 | 0.22 |
| C_bCa | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 683 | C_Na +1.00 | 0.531 | 0.501 |
| v1 | 174 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.943 | 0.880 |
| v2 | 89.5 | C_to -0.77, C_Ks +0.38, C_CaL -0.35 | 0.664 | 0.618 |
| v3 | 50.4 | C_K1 +0.79, C_NaCa -0.44, C_NaK +0.24 | 0.237 | 0.234 |
| v4 | 38.9 | C_Ks -0.76, C_pK +0.57, C_K1 +0.20 | 0.610 | 0.610 |
| v5 | 16.5 | C_NaCa -0.64, C_K1 -0.46, C_NaK +0.35 | 0.125 | 0.142 |
| v6 | 14.8 | C_pK -0.68, C_CaL -0.45, C_Ks -0.35 | 0.026 | 0.033 |
| v7 | 4.92 | C_Kr +0.87, C_K1 -0.30, C_NaCa -0.25 | 0.043 | 0.028 |
| v8 | 4.23 | C_NaK -0.65, C_NaCa -0.56, C_bCa +0.35 | 0.081 | 0.081 |
| v9 | 1.05 | C_bCa -0.76, C_NaK -0.45, C_pCa -0.32 | 0.050 | 0.051 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.036 | 0.039 |
| v11 | 0.00863 | C_bNa -0.93, C_bCa +0.35 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.14 | 0.14 | 0.14 | 0.14 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.21 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

