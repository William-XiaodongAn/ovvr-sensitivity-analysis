# 1D: test1(cisapride) (BCL 575 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl575_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.1 ms after the stimulus, dV/dt_max 249 mV/ms, APD30/50/80/90 244.8, 273.7, 296.9, 304.6 ms. 0D cell: activation 0.9 ms, APD90 306.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.9, 65.63, 35.63, 28.18, 13.23 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 702 | C_Na +0.92, D -0.40 | 0.494 |
| v1 | 310 | D +0.92, C_Na +0.40 | 0.150 |
| v2 | 135 | C_CaL -0.90, C_to +0.26, C_NaK +0.25 | 1.271 |
| v3 | 70 | C_K1 +0.64, C_NaCa -0.60, C_NaK +0.34 | 0.378 |
| v4 | 50.7 | C_to +0.80, C_Ks -0.41, C_K1 +0.30 | 0.384 |
| v5 | 29.4 | C_Ks +0.76, C_to +0.39, C_pK -0.35 | 0.426 |
| v6 | 20.8 | C_pK +0.58, C_NaK +0.50, C_K1 -0.42 | 0.176 |
| v7 | 15.9 | C_NaCa +0.56, C_pK +0.56, C_K1 +0.47 | 0.081 |
| v8 | 5.78 | C_NaK -0.54, C_NaCa -0.49, C_Kr +0.42 | 0.101 |
| v9 | 3.58 | C_Kr -0.79, C_Ks +0.40, C_NaK -0.32 | 0.031 |
| v10 | 1.84 | C_bCa +0.80, C_pCa +0.38, C_bNa +0.28 | 0.040 |
| v11 | 0.0837 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.058 |
| v12 | 0.00817 | C_bNa +0.94, C_bCa -0.33 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.95 |
| C_CaL | 0.95 | 0.95 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.42 | 0.42 |
| C_NaK | 0.49 | 0.49 |
| C_Kr | 0.25 | 0.25 |
| C_NaCa | 0.63 | 0.63 |
| C_K1 | 0.71 | 0.71 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 610 | C_Na +1.00 | 0.528 | 0.524 |
| v1 | 147 | C_CaL +0.79, C_to -0.55, C_NaK -0.19 | 1.102 | 1.054 |
| v2 | 79.7 | C_to -0.66, C_NaK +0.40, C_NaCa -0.33 | 0.726 | 0.696 |
| v3 | 63 | C_K1 -0.66, C_NaCa +0.52, C_to -0.40 | 0.313 | 0.310 |
| v4 | 29.6 | C_Ks -0.79, C_pK +0.52, C_Kr -0.19 | 0.430 | 0.440 |
| v5 | 17 | C_K1 -0.63, C_NaCa -0.59, C_NaK +0.32 | 0.138 | 0.141 |
| v6 | 11.5 | C_pK -0.77, C_CaL -0.41, C_Ks -0.28 | 0.058 | 0.062 |
| v7 | 5.8 | C_NaK +0.65, C_NaCa +0.51, C_bCa -0.37 | 0.107 | 0.112 |
| v8 | 4.19 | C_Kr -0.82, C_Ks +0.36, C_NaK -0.29 | 0.024 | 0.026 |
| v9 | 1.06 | C_bCa -0.78, C_pCa -0.35, C_NaK -0.34 | 0.040 | 0.039 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.050 | 0.052 |
| v11 | 0.00919 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.084 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.88 | 0.96 | 0.88 |
| C_CaL | 0.89 | 0.85 | 0.89 | 0.85 |
| C_Ks | 0.87 | 0.86 | 0.87 | 0.86 |
| C_pK | 0.57 | 0.55 | 0.57 | 0.55 |
| C_NaK | 0.45 | 0.44 | 0.45 | 0.44 |
| C_Kr | 0.24 | 0.23 | 0.24 | 0.23 |
| C_NaCa | 0.62 | 0.35 | 0.62 | 0.35 |
| C_K1 | 0.72 | 0.30 | 0.72 | 0.30 |
| C_bCa | 0.12 | 0.08 | 0.12 | 0.08 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

