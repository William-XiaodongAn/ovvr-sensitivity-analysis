# 1D: Sotalol I (BCL 900 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl900_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.9 ms after the stimulus, dV/dt_max 297 mV/ms, APD30/50/80/90 246.6, 272.5, 292.7, 298.9 ms. 0D cell: activation 1.0 ms, APD90 299.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 252.7, 67.33, 34.67, 22.54, 13.27 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 775 | C_Na +0.92, D -0.38 | 0.483 |
| v1 | 343 | D +0.92, C_Na +0.39 | 0.130 |
| v2 | 135 | C_CaL -0.88, C_to +0.38, C_NaK +0.18 | 1.079 |
| v3 | 60.1 | C_to -0.69, C_Ks +0.38, C_NaK +0.37 | 0.574 |
| v4 | 48.9 | C_K1 +0.72, C_to +0.43, C_NaCa -0.41 | 0.182 |
| v5 | 28.7 | C_Ks +0.78, C_pK -0.46, C_to +0.27 | 0.528 |
| v6 | 18 | C_K1 -0.50, C_NaCa -0.49, C_NaK +0.49 | 0.143 |
| v7 | 15.2 | C_pK -0.72, C_NaCa -0.40, C_Kr -0.30 | 0.032 |
| v8 | 4.52 | C_Kr -0.71, C_NaCa +0.48, C_NaK +0.33 | 0.061 |
| v9 | 3.7 | C_NaK -0.53, C_Kr -0.48, C_Ks +0.43 | 0.047 |
| v10 | 1.73 | C_bCa +0.80, C_pCa +0.34, C_NaK +0.33 | 0.056 |
| v11 | 0.0887 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.039 |
| v12 | 0.00776 | C_bNa -0.94, C_bCa +0.35 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.83 | 0.83 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.51 | 0.51 |
| C_NaK | 0.42 | 0.42 |
| C_Kr | 0.30 | 0.30 |
| C_NaCa | 0.25 | 0.25 |
| C_K1 | 0.34 | 0.34 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 683 | C_Na +1.00 | 0.550 | 0.506 |
| v1 | 151 | C_CaL +0.74, C_to -0.64 | 0.929 | 0.862 |
| v2 | 77.5 | C_to -0.70, C_CaL -0.45, C_Ks +0.35 | 0.757 | 0.725 |
| v3 | 50.4 | C_K1 +0.79, C_NaCa -0.44, C_NaK +0.21 | 0.161 | 0.159 |
| v4 | 29.7 | C_Ks -0.80, C_pK +0.48, C_Kr -0.21 | 0.538 | 0.544 |
| v5 | 17.1 | C_NaCa +0.63, C_K1 +0.50, C_NaK -0.39 | 0.108 | 0.121 |
| v6 | 14.8 | C_pK -0.78, C_CaL -0.41, C_Ks -0.26 | 0.025 | 0.024 |
| v7 | 4.87 | C_Kr -0.84, C_NaCa +0.31, C_K1 +0.30 | 0.060 | 0.046 |
| v8 | 3.91 | C_NaK -0.63, C_NaCa -0.52, C_bCa +0.33 | 0.066 | 0.068 |
| v9 | 1.24 | C_bCa -0.77, C_NaK -0.43, C_pCa -0.33 | 0.051 | 0.059 |
| v10 | 0.152 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.21 | 0.038 | 0.045 |
| v11 | 0.00861 | C_bNa -0.93, C_bCa +0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.54 | 0.54 | 0.54 | 0.54 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.25 | 0.25 | 0.25 | 0.25 |
| C_NaCa | 0.16 | 0.16 | 0.16 | 0.16 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

