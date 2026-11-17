# 1D: Chloropromazine I (BCL 850 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl850_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.1 ms after the stimulus, dV/dt_max 278 mV/ms, APD30/50/80/90 249.1, 273.6, 292.2, 298.3 ms. 0D cell: activation 0.9 ms, APD90 299.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 242.3, 73.95, 37.73, 25.75, 14.86 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 744 | C_Na +0.92, D -0.39 | 0.486 |
| v1 | 331 | D +0.92, C_Na +0.39 | 0.142 |
| v2 | 155 | C_CaL -0.90, C_to +0.29, C_NaK +0.19 | 1.251 |
| v3 | 66.3 | C_to -0.63, C_K1 +0.39, C_NaK +0.36 | 0.482 |
| v4 | 55.5 | C_K1 +0.58, C_to +0.57, C_NaCa -0.45 | 0.218 |
| v5 | 32.5 | C_Ks +0.75, C_pK -0.45, C_Kr +0.30 | 0.554 |
| v6 | 21.2 | C_pK +0.65, C_NaK +0.47, C_CaL +0.35 | 0.099 |
| v7 | 18.3 | C_NaCa +0.55, C_Kr +0.49, C_K1 +0.43 | 0.099 |
| v8 | 6.67 | C_Kr -0.58, C_NaCa +0.52, C_K1 +0.43 | 0.086 |
| v9 | 5.03 | C_Ks +0.49, C_Kr -0.48, C_NaK -0.48 | 0.051 |
| v10 | 1.82 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.35 | 0.057 |
| v11 | 0.0695 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.054 |
| v12 | 0.0101 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.74 | 0.74 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.50 | 0.50 |
| C_NaK | 0.41 | 0.41 |
| C_Kr | 0.41 | 0.41 |
| C_NaCa | 0.39 | 0.39 |
| C_K1 | 0.40 | 0.40 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 653 | C_Na +1.00 | 0.517 | 0.507 |
| v1 | 165 | C_CaL +0.80, C_to -0.53, C_pK -0.16 | 1.142 | 1.090 |
| v2 | 84.4 | C_to -0.76, C_CaL -0.33, C_Ks +0.33 | 0.688 | 0.658 |
| v3 | 57.6 | C_K1 -0.70, C_NaCa +0.55, C_Kr -0.23 | 0.152 | 0.145 |
| v4 | 33.2 | C_Ks -0.75, C_pK +0.54, C_Kr -0.28 | 0.544 | 0.544 |
| v5 | 18.4 | C_NaCa -0.56, C_Kr -0.47, C_K1 -0.47 | 0.109 | 0.123 |
| v6 | 13 | C_pK -0.67, C_CaL -0.42, C_K1 +0.29 | 0.046 | 0.055 |
| v7 | 6.78 | C_Kr -0.61, C_NaCa +0.46, C_K1 +0.40 | 0.090 | 0.078 |
| v8 | 5.62 | C_NaK -0.58, C_Ks +0.44, C_Kr -0.40 | 0.060 | 0.066 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.41, C_pCa -0.34 | 0.048 | 0.051 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.045 | 0.052 |
| v11 | 0.0107 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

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
| C_Kr | 0.33 | 0.33 | 0.33 | 0.33 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

