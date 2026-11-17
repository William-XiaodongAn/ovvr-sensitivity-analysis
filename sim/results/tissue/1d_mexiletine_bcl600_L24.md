# 1D: Mexiletine I (BCL 600 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl600_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 199.5 ms after the stimulus, dV/dt_max 220 mV/ms, APD30/50/80/90 247.9, 273.7, 293.2, 299.5 ms. 0D cell: activation 1.0 ms, APD90 302.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 251.8, 62.27, 32.68, 25.41, 11.67 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 666 | C_Na +0.91, D -0.42 | 0.508 |
| v1 | 293 | D +0.91, C_Na +0.42 | 0.165 |
| v2 | 129 | C_CaL -0.91, C_NaK +0.25, C_to +0.24 | 1.399 |
| v3 | 64.4 | C_K1 +0.63, C_NaCa -0.57, C_NaK +0.34 | 0.333 |
| v4 | 44.8 | C_to +0.83, C_Ks -0.31, C_K1 +0.30 | 0.347 |
| v5 | 26.2 | C_Ks +0.68, C_Kr +0.44, C_to +0.35 | 0.445 |
| v6 | 21.2 | C_NaK -0.50, C_pK -0.49, C_K1 +0.45 | 0.188 |
| v7 | 16.8 | C_pK -0.68, C_NaCa -0.46, C_Kr -0.35 | 0.053 |
| v8 | 6.58 | C_Kr +0.61, C_NaCa -0.48, C_K1 -0.41 | 0.107 |
| v9 | 3.84 | C_Ks +0.60, C_NaK -0.44, C_Kr -0.40 | 0.049 |
| v10 | 1.81 | C_bCa +0.78, C_pCa +0.38, C_NaK +0.32 | 0.050 |
| v11 | 0.0769 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.056 |
| v12 | 0.00877 | C_bNa +0.94, C_bCa -0.34 | 0.014 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.42 |
| C_CaL | 0.96 | 0.94 |
| C_Ks | 0.76 | 0.69 |
| C_pK | 0.35 | 0.29 |
| C_NaK | 0.51 | 0.32 |
| C_Kr | 0.53 | 0.45 |
| C_NaCa | 0.64 | 0.25 |
| C_K1 | 0.71 | 0.12 |
| C_bCa | 0.13 | 0.04 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.05 | 0.01 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 569 | C_Na +1.00 | 0.513 | 0.541 |
| v1 | 139 | C_CaL +0.80, C_to -0.54, C_NaK -0.19 | 1.234 | 1.189 |
| v2 | 73.1 | C_to -0.65, C_NaK +0.41, C_NaCa -0.34 | 0.700 | 0.683 |
| v3 | 56.9 | C_K1 -0.64, C_NaCa +0.48, C_to -0.44 | 0.343 | 0.347 |
| v4 | 26.1 | C_Ks -0.68, C_pK +0.48, C_Kr -0.45 | 0.450 | 0.455 |
| v5 | 17.9 | C_NaCa -0.54, C_K1 -0.53, C_Kr -0.36 | 0.085 | 0.102 |
| v6 | 10.3 | C_pK -0.68, C_Kr -0.41, C_CaL -0.39 | 0.100 | 0.099 |
| v7 | 6.28 | C_Kr -0.50, C_NaCa +0.47, C_NaK +0.47 | 0.088 | 0.097 |
| v8 | 4.58 | C_Ks +0.59, C_NaK -0.51, C_Kr -0.39 | 0.039 | 0.058 |
| v9 | 1.15 | C_bCa -0.79, C_pCa -0.36, C_NaK -0.36 | 0.050 | 0.050 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.21 | 0.054 | 0.057 |
| v11 | 0.00915 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.093 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.85 | 0.96 | 0.85 |
| C_CaL | 0.89 | 0.84 | 0.89 | 0.84 |
| C_Ks | 0.75 | 0.73 | 0.75 | 0.73 |
| C_pK | 0.55 | 0.53 | 0.55 | 0.53 |
| C_NaK | 0.45 | 0.45 | 0.45 | 0.45 |
| C_Kr | 0.52 | 0.51 | 0.52 | 0.51 |
| C_NaCa | 0.64 | 0.42 | 0.64 | 0.42 |
| C_K1 | 0.71 | 0.32 | 0.71 | 0.32 |
| C_bCa | 0.13 | 0.10 | 0.13 | 0.10 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.03 | 0.05 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

