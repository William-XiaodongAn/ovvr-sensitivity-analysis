# 1D: Sotalol I (BCL 950 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl950_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.4 ms after the stimulus, dV/dt_max 300 mV/ms, APD30/50/80/90 247.6, 273.6, 293.8, 299.9 ms. 0D cell: activation 1.0 ms, APD90 300.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 253.2, 67.91, 34.91, 22.27, 13.48 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 780 | C_Na +0.92, D -0.38 | 0.481 |
| v1 | 345 | D +0.92, C_Na +0.38 | 0.133 |
| v2 | 137 | C_CaL -0.88, C_to +0.38, C_NaK +0.18 | 1.060 |
| v3 | 60.5 | C_to -0.71, C_Ks +0.39, C_NaK +0.36 | 0.583 |
| v4 | 48.5 | C_K1 +0.75, C_NaCa -0.41, C_to +0.39 | 0.159 |
| v5 | 29.1 | C_Ks +0.78, C_pK -0.47, C_to +0.27 | 0.538 |
| v6 | 17.8 | C_NaCa -0.50, C_NaK +0.49, C_K1 -0.49 | 0.131 |
| v7 | 15.2 | C_pK -0.72, C_NaCa -0.39, C_CaL -0.31 | 0.038 |
| v8 | 4.46 | C_Kr -0.75, C_NaCa +0.46, C_NaK +0.29 | 0.052 |
| v9 | 3.68 | C_NaK -0.56, C_Kr -0.42, C_Ks +0.41 | 0.049 |
| v10 | 1.69 | C_bCa +0.80, C_NaK +0.34, C_pCa +0.34 | 0.060 |
| v11 | 0.0914 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.043 |
| v12 | 0.00766 | C_bNa -0.94, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.85 | 0.85 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.29 | 0.29 |
| C_NaCa | 0.23 | 0.23 |
| C_K1 | 0.31 | 0.31 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 686 | C_Na +1.00 | 0.551 | 0.506 |
| v1 | 152 | C_CaL +0.74, C_to -0.63 | 0.917 | 0.852 |
| v2 | 78.1 | C_to -0.70, C_CaL -0.45, C_Ks +0.35 | 0.754 | 0.715 |
| v3 | 49.8 | C_K1 +0.80, C_NaCa -0.43, C_NaK +0.22 | 0.159 | 0.158 |
| v4 | 30.2 | C_Ks -0.80, C_pK +0.49, C_Kr -0.20 | 0.546 | 0.555 |
| v5 | 17 | C_NaCa +0.63, C_K1 +0.49, C_NaK -0.39 | 0.106 | 0.128 |
| v6 | 15.1 | C_pK -0.78, C_CaL -0.41, C_Ks -0.27 | 0.024 | 0.025 |
| v7 | 4.85 | C_Kr -0.85, C_K1 +0.31, C_NaCa +0.28 | 0.055 | 0.046 |
| v8 | 3.81 | C_NaK -0.63, C_NaCa -0.54, C_bCa +0.34 | 0.067 | 0.066 |
| v9 | 1.23 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.33 | 0.051 | 0.051 |
| v10 | 0.151 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.21 | 0.037 | 0.042 |
| v11 | 0.00854 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.077 |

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
| C_Kr | 0.24 | 0.24 | 0.24 | 0.24 |
| C_NaCa | 0.15 | 0.15 | 0.15 | 0.15 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

