# 1D: Chloropromazine I (BCL 400 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl400_L24.npz), 20 beats, beat 21; A has 12250 rows.

Measured cell: activation 208.5 ms after the stimulus, dV/dt_max 188 mV/ms, APD30/50/80/90 201.1, 223.6, 242.1, 248.7 ms. 0D cell: activation 1.0 ms, APD90 250.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 230.7, 54.75, 35.49, 25.22, 10.25 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 620 | C_Na +0.90, D -0.43 | 0.515 |
| v1 | 269 | D +0.90, C_Na +0.43 | 0.176 |
| v2 | 113 | C_CaL -0.90, C_NaK +0.31, C_to +0.19 | 1.441 |
| v3 | 78.2 | C_NaCa +0.67, C_K1 -0.61, C_NaK -0.27 | 0.362 |
| v4 | 35.6 | C_to +0.76, C_Ks -0.47, C_NaK -0.30 | 0.378 |
| v5 | 23.1 | C_to +0.53, C_Kr +0.51, C_Ks +0.50 | 0.238 |
| v6 | 19.9 | C_K1 +0.56, C_NaK -0.51, C_Kr +0.35 | 0.099 |
| v7 | 11.7 | C_pK -0.72, C_NaCa -0.39, C_NaK -0.36 | 0.081 |
| v8 | 6.18 | C_Kr +0.64, C_K1 -0.42, C_NaCa -0.37 | 0.143 |
| v9 | 2.89 | C_Ks +0.56, C_pK +0.53, C_NaK -0.45 | 0.059 |
| v10 | 1.48 | C_bCa -0.82, C_pCa -0.36, C_bNa -0.29 | 0.045 |
| v11 | 0.0703 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.21 | 0.065 |
| v12 | 0.00716 | C_bNa +0.94, C_bCa -0.34 | 0.014 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.90 | 0.90 |
| C_to | 0.79 | 0.78 |
| C_CaL | 0.93 | 0.90 |
| C_Ks | 0.49 | 0.49 |
| C_pK | 0.12 | 0.12 |
| C_NaK | 0.51 | 0.43 |
| C_Kr | 0.31 | 0.25 |
| C_NaCa | 0.68 | 0.15 |
| C_K1 | 0.65 | 0.22 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.09 | 0.07 |
| C_bNa | 0.04 | 0.01 |
| D | 0.43 | 0.43 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 525 | C_Na +1.00 | 0.527 | 0.559 |
| v1 | 122 | C_CaL -0.79, C_to +0.53, C_NaK +0.23 | 1.251 | 1.230 |
| v2 | 79.3 | C_NaCa -0.62, C_K1 +0.57, C_NaK +0.35 | 0.558 | 0.574 |
| v3 | 56.4 | C_to -0.72, C_CaL -0.37, C_Ks +0.32 | 0.600 | 0.612 |
| v4 | 22.9 | C_Kr -0.64, C_Ks -0.52, C_NaCa -0.37 | 0.247 | 0.261 |
| v5 | 16.4 | C_K1 +0.56, C_Ks -0.47, C_NaCa +0.41 | 0.074 | 0.088 |
| v6 | 7.66 | C_pK +0.73, C_Kr +0.48, C_K1 -0.31 | 0.117 | 0.120 |
| v7 | 5.78 | C_NaK -0.55, C_NaCa -0.43, C_Kr +0.41 | 0.076 | 0.084 |
| v8 | 3.89 | C_Ks -0.56, C_NaK +0.52, C_pK -0.48 | 0.041 | 0.062 |
| v9 | 1.05 | C_bCa +0.83, C_pCa +0.37, C_bNa +0.29 | 0.056 | 0.055 |
| v10 | 0.114 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.20 | 0.062 | 0.061 |
| v11 | 0.00749 | C_bNa +0.94, C_bCa -0.34 | 0.015 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.094 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.95 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.90 | 0.87 |
| C_Ks | 0.36 | 0.36 | 0.63 | 0.36 |
| C_pK | 0.14 | 0.14 | 0.26 | 0.14 |
| C_NaK | 0.48 | 0.48 | 0.50 | 0.48 |
| C_Kr | 0.25 | 0.25 | 0.68 | 0.25 |
| C_NaCa | 0.67 | 0.67 | 0.77 | 0.67 |
| C_K1 | 0.66 | 0.66 | 0.71 | 0.66 |
| C_bCa | 0.12 | 0.12 | 0.15 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

