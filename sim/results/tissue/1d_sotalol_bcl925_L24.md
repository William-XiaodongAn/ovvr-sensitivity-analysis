# 1D: Sotalol I (BCL 925 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl925_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.6 ms after the stimulus, dV/dt_max 298 mV/ms, APD30/50/80/90 247.2, 273.1, 293.3, 299.5 ms. 0D cell: activation 1.0 ms, APD90 300.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 252.8, 67.64, 34.79, 22.39, 13.38 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 778 | C_Na +0.92, D -0.38 | 0.480 |
| v1 | 344 | D +0.92, C_Na +0.38 | 0.125 |
| v2 | 136 | C_CaL -0.88, C_to +0.38, C_NaK +0.18 | 1.072 |
| v3 | 60.3 | C_to -0.70, C_Ks +0.39, C_NaK +0.37 | 0.583 |
| v4 | 48.7 | C_K1 +0.74, C_NaCa -0.41, C_to +0.41 | 0.166 |
| v5 | 28.9 | C_Ks +0.78, C_pK -0.47, C_to +0.27 | 0.539 |
| v6 | 17.9 | C_NaCa -0.50, C_NaK +0.49, C_K1 -0.49 | 0.135 |
| v7 | 15.2 | C_pK -0.72, C_NaCa -0.39, C_Kr -0.31 | 0.040 |
| v8 | 4.48 | C_Kr -0.73, C_NaCa +0.47, C_NaK +0.31 | 0.056 |
| v9 | 3.69 | C_NaK -0.55, C_Kr -0.45, C_Ks +0.42 | 0.050 |
| v10 | 1.71 | C_bCa +0.80, C_pCa +0.34, C_NaK +0.34 | 0.051 |
| v11 | 0.0902 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.044 |
| v12 | 0.0077 | C_bNa -0.94, C_bCa +0.35 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.84 | 0.84 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.52 | 0.52 |
| C_NaK | 0.41 | 0.41 |
| C_Kr | 0.29 | 0.29 |
| C_NaCa | 0.24 | 0.24 |
| C_K1 | 0.32 | 0.32 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 685 | C_Na +1.00 | 0.550 | 0.504 |
| v1 | 151 | C_CaL +0.74, C_to -0.64 | 0.923 | 0.863 |
| v2 | 77.8 | C_to -0.70, C_CaL -0.45, C_Ks +0.35 | 0.756 | 0.725 |
| v3 | 50.1 | C_K1 +0.79, C_NaCa -0.44, C_NaK +0.21 | 0.160 | 0.154 |
| v4 | 29.9 | C_Ks -0.80, C_pK +0.49, C_Kr -0.21 | 0.543 | 0.555 |
| v5 | 17 | C_NaCa +0.63, C_K1 +0.50, C_NaK -0.39 | 0.106 | 0.117 |
| v6 | 15 | C_pK -0.78, C_CaL -0.41, C_Ks -0.27 | 0.024 | 0.023 |
| v7 | 4.86 | C_Kr -0.85, C_K1 +0.30, C_NaCa +0.29 | 0.057 | 0.039 |
| v8 | 3.85 | C_NaK -0.63, C_NaCa -0.53, C_bCa +0.33 | 0.066 | 0.066 |
| v9 | 1.23 | C_bCa -0.77, C_NaK -0.43, C_pCa -0.33 | 0.051 | 0.054 |
| v10 | 0.151 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.21 | 0.038 | 0.037 |
| v11 | 0.00856 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.086 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.55 | 0.55 | 0.55 | 0.55 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.25 | 0.25 | 0.25 | 0.25 |
| C_NaCa | 0.15 | 0.15 | 0.15 | 0.15 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

