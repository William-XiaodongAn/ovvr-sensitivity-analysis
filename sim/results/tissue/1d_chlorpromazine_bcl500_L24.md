# 1D: Chloropromazine I (BCL 500 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl500_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 194.6 ms after the stimulus, dV/dt_max 231 mV/ms, APD30/50/80/90 221.8, 245.4, 264.4, 271.1 ms. 0D cell: activation 0.9 ms, APD90 273.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233, 62.51, 35.07, 28.09, 11.38 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 680 | C_Na +0.91, D -0.41 | 0.497 |
| v1 | 299 | D +0.91, C_Na +0.41 | 0.153 |
| v2 | 129 | C_CaL -0.91, C_NaK +0.26, C_to +0.24 | 1.410 |
| v3 | 74.5 | C_NaCa -0.65, C_K1 +0.61, C_NaK +0.32 | 0.308 |
| v4 | 45.2 | C_to +0.83, C_Ks -0.37, C_NaK -0.23 | 0.384 |
| v5 | 26 | C_Ks -0.64, C_Kr -0.47, C_to -0.41 | 0.343 |
| v6 | 20.2 | C_NaK -0.54, C_K1 +0.53, C_Kr +0.36 | 0.136 |
| v7 | 15.1 | C_pK +0.76, C_NaCa +0.38, C_Ks -0.26 | 0.057 |
| v8 | 7.05 | C_Kr -0.57, C_NaCa +0.47, C_K1 +0.45 | 0.124 |
| v9 | 3.8 | C_Ks +0.58, C_pK +0.44, C_Kr -0.43 | 0.046 |
| v10 | 1.73 | C_bCa -0.81, C_pCa -0.37, C_bNa -0.28 | 0.041 |
| v11 | 0.0795 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.054 |
| v12 | 0.00923 | C_bNa +0.94, C_bCa -0.33 | 0.017 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.87 |
| C_CaL | 0.96 | 0.91 |
| C_Ks | 0.76 | 0.39 |
| C_pK | 0.26 | 0.18 |
| C_NaK | 0.50 | 0.35 |
| C_Kr | 0.55 | 0.17 |
| C_NaCa | 0.71 | 0.16 |
| C_K1 | 0.65 | 0.23 |
| C_bCa | 0.12 | 0.03 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 583 | C_Na +1.00 | 0.522 | 0.529 |
| v1 | 140 | C_CaL -0.79, C_to +0.55, C_NaK +0.20 | 1.230 | 1.198 |
| v2 | 78.4 | C_NaCa -0.50, C_to -0.49, C_K1 +0.45 | 0.676 | 0.655 |
| v3 | 62.8 | C_to -0.60, C_K1 -0.48, C_NaCa +0.43 | 0.486 | 0.469 |
| v4 | 25.4 | C_Ks -0.67, C_Kr -0.52, C_pK +0.38 | 0.346 | 0.352 |
| v5 | 17.9 | C_K1 -0.57, C_NaCa -0.47, C_Kr -0.33 | 0.056 | 0.060 |
| v6 | 10.1 | C_pK -0.75, C_Kr -0.37, C_CaL -0.34 | 0.097 | 0.104 |
| v7 | 6.86 | C_NaK +0.51, C_NaCa +0.48, C_Kr -0.46 | 0.108 | 0.103 |
| v8 | 4.75 | C_Ks +0.56, C_NaK -0.50, C_Kr -0.43 | 0.037 | 0.055 |
| v9 | 1.05 | C_bCa -0.81, C_pCa -0.36, C_NaK -0.31 | 0.045 | 0.046 |
| v10 | 0.14 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.20 | 0.054 | 0.049 |
| v11 | 0.00939 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.094 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.90 | 0.88 | 0.90 | 0.88 |
| C_Ks | 0.75 | 0.33 | 0.75 | 0.33 |
| C_pK | 0.43 | 0.19 | 0.43 | 0.19 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.58 | 0.25 | 0.58 | 0.25 |
| C_NaCa | 0.70 | 0.66 | 0.70 | 0.66 |
| C_K1 | 0.67 | 0.66 | 0.67 | 0.66 |
| C_bCa | 0.13 | 0.12 | 0.13 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

