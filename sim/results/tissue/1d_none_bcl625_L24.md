# 1D: test3(none) (BCL 625 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_none_bcl625_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.8 ms after the stimulus, dV/dt_max 255 mV/ms, APD30/50/80/90 236.2, 260.3, 279.1, 285.5 ms. 0D cell: activation 0.9 ms, APD90 287.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 235, 68.63, 35.95, 28.35, 12.91 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 714 | C_Na +0.92, D -0.40 | 0.488 |
| v1 | 316 | D +0.92, C_Na +0.40 | 0.156 |
| v2 | 143 | C_CaL -0.91, C_to +0.26, C_NaK +0.23 | 1.385 |
| v3 | 70.5 | C_NaCa -0.60, C_K1 +0.59, C_NaK +0.34 | 0.330 |
| v4 | 52.2 | C_to +0.82, C_Ks -0.33, C_K1 +0.29 | 0.371 |
| v5 | 28.8 | C_Ks +0.71, C_Kr +0.41, C_to +0.33 | 0.452 |
| v6 | 20.7 | C_NaK +0.57, C_K1 -0.45, C_pK +0.45 | 0.147 |
| v7 | 17.5 | C_pK +0.66, C_NaCa +0.45, C_Kr +0.41 | 0.062 |
| v8 | 7.32 | C_NaCa +0.52, C_Kr -0.51, C_K1 +0.45 | 0.099 |
| v9 | 4.72 | C_Ks +0.56, C_Kr -0.51, C_NaK -0.39 | 0.045 |
| v10 | 1.85 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.31 | 0.046 |
| v11 | 0.0766 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.051 |
| v12 | 0.011 | C_bNa -0.94, C_bCa +0.33 | 0.019 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.96 | 0.42 |
| C_CaL | 0.95 | 0.93 |
| C_Ks | 0.81 | 0.73 |
| C_pK | 0.38 | 0.34 |
| C_NaK | 0.46 | 0.26 |
| C_Kr | 0.51 | 0.42 |
| C_NaCa | 0.67 | 0.21 |
| C_K1 | 0.66 | 0.09 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.04 |
| C_bNa | 0.04 | 0.01 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 620 | C_Na +1.00 | 0.516 | 0.515 |
| v1 | 154 | C_CaL +0.80, C_to -0.53, C_NaK -0.18 | 1.227 | 1.188 |
| v2 | 80.4 | C_to -0.68, C_NaK +0.38, C_NaCa -0.30 | 0.705 | 0.678 |
| v3 | 63.4 | C_K1 -0.61, C_NaCa +0.56, C_to -0.40 | 0.316 | 0.300 |
| v4 | 28.9 | C_Ks -0.72, C_pK +0.48, C_Kr -0.40 | 0.450 | 0.454 |
| v5 | 18.5 | C_K1 -0.53, C_NaCa -0.51, C_Kr -0.44 | 0.090 | 0.102 |
| v6 | 11.7 | C_pK -0.71, C_CaL -0.39, C_Kr -0.33 | 0.074 | 0.081 |
| v7 | 7.34 | C_NaK +0.52, C_NaCa +0.52, C_Kr -0.43 | 0.108 | 0.103 |
| v8 | 5.54 | C_Ks +0.55, C_Kr -0.51, C_NaK -0.44 | 0.037 | 0.049 |
| v9 | 1.09 | C_bCa -0.80, C_NaK -0.36, C_pCa -0.36 | 0.042 | 0.049 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.049 | 0.054 |
| v11 | 0.011 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.091 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.88 | 0.97 | 0.88 |
| C_CaL | 0.90 | 0.86 | 0.90 | 0.86 |
| C_Ks | 0.79 | 0.78 | 0.79 | 0.78 |
| C_pK | 0.53 | 0.52 | 0.53 | 0.52 |
| C_NaK | 0.43 | 0.43 | 0.43 | 0.43 |
| C_Kr | 0.49 | 0.47 | 0.49 | 0.47 |
| C_NaCa | 0.66 | 0.36 | 0.66 | 0.36 |
| C_K1 | 0.67 | 0.27 | 0.67 | 0.27 |
| C_bCa | 0.12 | 0.09 | 0.12 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

