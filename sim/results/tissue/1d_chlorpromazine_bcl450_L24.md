# 1D: Chloropromazine I (BCL 450 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl450_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 200.1 ms after the stimulus, dV/dt_max 213 mV/ms, APD30/50/80/90 212.6, 235.8, 254.6, 261.3 ms. 0D cell: activation 1.0 ms, APD90 263.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 232.8, 59.07, 35.18, 27.07, 10.8 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 654 | C_Na +0.91, D -0.42 | 0.505 |
| v1 | 286 | D +0.91, C_Na +0.42 | 0.160 |
| v2 | 122 | C_CaL -0.91, C_NaK +0.28, C_to +0.22 | 1.430 |
| v3 | 76.5 | C_NaCa +0.66, C_K1 -0.61, C_NaK -0.30 | 0.325 |
| v4 | 40.8 | C_to +0.82, C_Ks -0.40, C_NaK -0.26 | 0.386 |
| v5 | 24.7 | C_Ks +0.59, C_Kr +0.50, C_to +0.46 | 0.295 |
| v6 | 20.1 | C_K1 +0.55, C_NaK -0.53, C_Kr +0.37 | 0.104 |
| v7 | 13.5 | C_pK -0.76, C_NaCa -0.37, C_Ks +0.31 | 0.075 |
| v8 | 6.75 | C_Kr +0.60, C_K1 -0.45, C_NaCa -0.44 | 0.133 |
| v9 | 3.33 | C_Ks +0.58, C_pK +0.48, C_NaK -0.44 | 0.053 |
| v10 | 1.62 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.28 | 0.045 |
| v11 | 0.0769 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.058 |
| v12 | 0.00805 | C_bNa +0.94, C_bCa -0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.84 |
| C_CaL | 0.97 | 0.91 |
| C_Ks | 0.72 | 0.42 |
| C_pK | 0.21 | 0.15 |
| C_NaK | 0.51 | 0.38 |
| C_Kr | 0.58 | 0.20 |
| C_NaCa | 0.72 | 0.14 |
| C_K1 | 0.65 | 0.22 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.01 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 559 | C_Na +1.00 | 0.524 | 0.540 |
| v1 | 132 | C_CaL -0.79, C_to +0.54, C_NaK +0.21 | 1.223 | 1.196 |
| v2 | 78.6 | C_NaCa -0.57, C_K1 +0.53, C_to -0.39 | 0.625 | 0.620 |
| v3 | 60.5 | C_to -0.67, C_K1 -0.40, C_CaL -0.38 | 0.559 | 0.564 |
| v4 | 24.2 | C_Ks -0.61, C_Kr -0.59, C_NaCa -0.30 | 0.289 | 0.309 |
| v5 | 17.3 | C_K1 -0.57, C_NaCa -0.45, C_Ks +0.39 | 0.048 | 0.053 |
| v6 | 9.05 | C_pK -0.76, C_Kr -0.41, C_CaL -0.31 | 0.115 | 0.115 |
| v7 | 6.41 | C_NaK -0.50, C_Kr +0.46, C_NaCa -0.46 | 0.097 | 0.098 |
| v8 | 4.32 | C_Ks +0.56, C_NaK -0.54, C_pK +0.41 | 0.041 | 0.060 |
| v9 | 1.02 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.28 | 0.049 | 0.047 |
| v10 | 0.131 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.20 | 0.056 | 0.056 |
| v11 | 0.00838 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.094 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.95 | 0.96 | 0.95 |
| C_CaL | 0.90 | 0.88 | 0.90 | 0.88 |
| C_Ks | 0.69 | 0.34 | 0.69 | 0.34 |
| C_pK | 0.35 | 0.17 | 0.35 | 0.17 |
| C_NaK | 0.48 | 0.47 | 0.48 | 0.47 |
| C_Kr | 0.64 | 0.25 | 0.64 | 0.25 |
| C_NaCa | 0.73 | 0.67 | 0.73 | 0.67 |
| C_K1 | 0.68 | 0.66 | 0.68 | 0.66 |
| C_bCa | 0.14 | 0.12 | 0.14 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

