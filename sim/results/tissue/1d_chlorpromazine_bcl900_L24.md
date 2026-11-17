# 1D: Chloropromazine I (BCL 900 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl900_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.4 ms after the stimulus, dV/dt_max 284 mV/ms, APD30/50/80/90 250.6, 275.1, 293.6, 299.5 ms. 0D cell: activation 0.9 ms, APD90 300.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.3, 74.74, 38.06, 25.18, 15.16 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 751 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 334 | D +0.92, C_Na +0.39 | 0.145 |
| v2 | 157 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.225 |
| v3 | 66.5 | C_to -0.70, C_NaK +0.35, C_Ks +0.34 | 0.516 |
| v4 | 55 | C_K1 +0.63, C_to +0.49, C_NaCa -0.48 | 0.182 |
| v5 | 33.1 | C_Ks +0.76, C_pK -0.47, C_Kr +0.29 | 0.562 |
| v6 | 21.1 | C_pK +0.66, C_NaK +0.45, C_CaL +0.35 | 0.088 |
| v7 | 18.4 | C_NaCa +0.56, C_Kr +0.49, C_K1 +0.43 | 0.113 |
| v8 | 6.53 | C_Kr -0.61, C_NaCa +0.50, C_K1 +0.43 | 0.080 |
| v9 | 4.98 | C_NaK -0.51, C_Ks +0.47, C_Kr -0.44 | 0.061 |
| v10 | 1.79 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.36 | 0.055 |
| v11 | 0.0702 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.22 | 0.050 |
| v12 | 0.00979 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.80 | 0.80 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.52 | 0.52 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.39 | 0.39 |
| C_NaCa | 0.33 | 0.33 |
| C_K1 | 0.34 | 0.34 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 659 | C_Na +1.00 | 0.519 | 0.510 |
| v1 | 167 | C_CaL +0.80, C_to -0.53, C_pK -0.16 | 1.122 | 1.068 |
| v2 | 85.1 | C_to -0.77, C_CaL -0.34, C_Ks +0.33 | 0.685 | 0.657 |
| v3 | 56.3 | C_K1 -0.71, C_NaCa +0.54, C_Kr -0.24 | 0.146 | 0.142 |
| v4 | 33.9 | C_Ks -0.75, C_pK +0.55, C_Kr -0.27 | 0.555 | 0.557 |
| v5 | 18.4 | C_NaCa -0.57, C_Kr -0.48, C_K1 -0.46 | 0.108 | 0.127 |
| v6 | 13.2 | C_pK -0.67, C_CaL -0.42, C_K1 +0.29 | 0.042 | 0.062 |
| v7 | 6.7 | C_Kr -0.66, C_NaCa +0.42, C_K1 +0.41 | 0.083 | 0.081 |
| v8 | 5.49 | C_NaK -0.62, C_NaCa -0.40, C_Ks +0.40 | 0.069 | 0.074 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.42, C_pCa -0.34 | 0.049 | 0.058 |
| v10 | 0.144 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.043 | 0.043 |
| v11 | 0.0105 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.32 | 0.32 | 0.32 | 0.32 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

