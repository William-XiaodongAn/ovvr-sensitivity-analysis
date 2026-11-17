# 1D: Chloropromazine I (BCL 875 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl875_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.7 ms after the stimulus, dV/dt_max 280 mV/ms, APD30/50/80/90 249.9, 274.4, 292.9, 299.0 ms. 0D cell: activation 0.9 ms, APD90 300.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 243.5, 74.36, 37.91, 25.48, 15.02 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 748 | C_Na +0.92, D -0.39 | 0.483 |
| v1 | 333 | D +0.92, C_Na +0.39 | 0.149 |
| v2 | 156 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.247 |
| v3 | 66.4 | C_to -0.67, C_NaK +0.35, C_K1 +0.35 | 0.492 |
| v4 | 55.3 | C_K1 +0.61, C_to +0.53, C_NaCa -0.47 | 0.205 |
| v5 | 32.8 | C_Ks +0.76, C_pK -0.46, C_Kr +0.29 | 0.556 |
| v6 | 21.2 | C_pK +0.65, C_NaK +0.46, C_CaL +0.35 | 0.086 |
| v7 | 18.4 | C_NaCa +0.55, C_Kr +0.49, C_K1 +0.43 | 0.108 |
| v8 | 6.6 | C_Kr -0.60, C_NaCa +0.51, C_K1 +0.43 | 0.085 |
| v9 | 5.01 | C_NaK -0.50, C_Ks +0.48, C_Kr -0.46 | 0.052 |
| v10 | 1.81 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.35 | 0.049 |
| v11 | 0.0698 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.048 |
| v12 | 0.00994 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.77 | 0.77 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.51 | 0.51 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.40 | 0.40 |
| C_NaCa | 0.36 | 0.36 |
| C_K1 | 0.37 | 0.37 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 656 | C_Na +1.00 | 0.518 | 0.507 |
| v1 | 166 | C_CaL +0.80, C_to -0.53, C_pK -0.16 | 1.131 | 1.083 |
| v2 | 84.8 | C_to -0.77, C_CaL -0.33, C_Ks +0.33 | 0.687 | 0.659 |
| v3 | 57 | C_K1 -0.70, C_NaCa +0.55, C_Kr -0.24 | 0.149 | 0.135 |
| v4 | 33.6 | C_Ks -0.75, C_pK +0.55, C_Kr -0.27 | 0.550 | 0.551 |
| v5 | 18.4 | C_NaCa -0.57, C_Kr -0.48, C_K1 -0.46 | 0.109 | 0.129 |
| v6 | 13.1 | C_pK -0.67, C_CaL -0.42, C_K1 +0.29 | 0.044 | 0.049 |
| v7 | 6.74 | C_Kr -0.64, C_NaCa +0.44, C_K1 +0.40 | 0.087 | 0.074 |
| v8 | 5.57 | C_NaK -0.60, C_Ks +0.42, C_NaCa -0.37 | 0.064 | 0.061 |
| v9 | 1.09 | C_bCa -0.78, C_NaK -0.41, C_pCa -0.34 | 0.048 | 0.053 |
| v10 | 0.145 | C_pCa +0.94, C_bCa -0.25, C_NaK -0.20 | 0.044 | 0.045 |
| v11 | 0.0106 | C_bNa -0.94, C_bCa +0.34 | 0.015 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.087 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.60 | 0.60 | 0.60 | 0.60 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.33 | 0.33 | 0.33 | 0.33 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

