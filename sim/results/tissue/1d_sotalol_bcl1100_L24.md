# 1D: Sotalol I (BCL 1100 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl1100_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 178.1 ms after the stimulus, dV/dt_max 307 mV/ms, APD30/50/80/90 250.4, 276.4, 296.5, 302.6 ms. 0D cell: activation 1.0 ms, APD90 302.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 259.9, 69.62, 35.62, 21.52, 14.03 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 790 | C_Na +0.92, D -0.38 | 0.480 |
| v1 | 350 | D +0.92, C_Na +0.38 | 0.126 |
| v2 | 141 | C_CaL -0.88, C_to +0.40, C_NaK +0.16 | 0.927 |
| v3 | 61.7 | C_to -0.74, C_Ks +0.42, C_NaK +0.33 | 0.599 |
| v4 | 47.1 | C_K1 +0.79, C_NaCa -0.39, C_to +0.30 | 0.142 |
| v5 | 30.2 | C_Ks +0.77, C_pK -0.50, C_to +0.25 | 0.550 |
| v6 | 17.1 | C_NaCa -0.53, C_NaK +0.49, C_K1 -0.46 | 0.121 |
| v7 | 15.1 | C_pK -0.71, C_NaCa -0.36, C_CaL -0.33 | 0.046 |
| v8 | 4.31 | C_Kr -0.82, C_NaCa +0.37, C_K1 +0.30 | 0.040 |
| v9 | 3.51 | C_NaK -0.61, C_NaCa -0.51, C_Ks +0.35 | 0.058 |
| v10 | 1.57 | C_bCa +0.80, C_NaK +0.36, C_pCa +0.32 | 0.053 |
| v11 | 0.0964 | C_pCa -0.94, C_bCa +0.21, C_NaK +0.21 | 0.034 |
| v12 | 0.00737 | C_bNa -0.93, C_bCa +0.35 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.90 | 0.90 |
| C_Ks | 0.89 | 0.89 |
| C_pK | 0.57 | 0.57 |
| C_NaK | 0.37 | 0.37 |
| C_Kr | 0.26 | 0.26 |
| C_NaCa | 0.16 | 0.16 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 701 | C_Na +1.00 | 0.554 | 0.505 |
| v1 | 156 | C_CaL +0.74, C_to -0.63 | 0.878 | 0.811 |
| v2 | 79.6 | C_to -0.71, C_CaL -0.46, C_Ks +0.36 | 0.739 | 0.693 |
| v3 | 48.1 | C_K1 +0.81, C_NaCa -0.40, C_NaK +0.23 | 0.186 | 0.184 |
| v4 | 31.4 | C_Ks -0.80, C_pK +0.49, C_Kr -0.18 | 0.563 | 0.574 |
| v5 | 16.7 | C_NaCa +0.56, C_K1 +0.46, C_NaK -0.45 | 0.098 | 0.108 |
| v6 | 16.2 | C_pK -0.75, C_CaL -0.36, C_NaCa -0.32 | 0.048 | 0.049 |
| v7 | 4.85 | C_Kr -0.87, C_K1 +0.31, C_Ks +0.27 | 0.045 | 0.035 |
| v8 | 3.49 | C_NaK -0.63, C_NaCa -0.59, C_bCa +0.35 | 0.060 | 0.055 |
| v9 | 1.18 | C_bCa -0.76, C_NaK -0.46, C_pCa -0.31 | 0.052 | 0.052 |
| v10 | 0.144 | C_pCa +0.95, C_NaK -0.20, C_bCa -0.20 | 0.031 | 0.033 |
| v11 | 0.00845 | C_bNa -0.93, C_bCa +0.35 | 0.011 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.077 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.96 | 0.96 | 0.96 |
| C_CaL | 0.89 | 0.89 | 0.89 | 0.89 |
| C_Ks | 0.88 | 0.88 | 0.88 | 0.88 |
| C_pK | 0.56 | 0.56 | 0.56 | 0.56 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.22 | 0.22 | 0.22 | 0.22 |
| C_NaCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

