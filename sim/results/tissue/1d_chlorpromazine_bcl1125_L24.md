# 1D: Chloropromazine I (BCL 1125 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl1125_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 180.0 ms after the stimulus, dV/dt_max 296 mV/ms, APD30/50/80/90 255.1, 279.5, 297.6, 303.3 ms. 0D cell: activation 0.9 ms, APD90 303.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 249.8, 77.37, 39.14, 23.13, 16.09 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 768 | C_Na +0.92, D -0.38 | 0.487 |
| v1 | 342 | D +0.92, C_Na +0.38 | 0.145 |
| v2 | 163 | C_CaL -0.90, C_to +0.32, C_pK +0.17 | 1.125 |
| v3 | 68.6 | C_to -0.79, C_Ks +0.39, C_NaK +0.29 | 0.544 |
| v4 | 51.3 | C_K1 +0.72, C_NaCa -0.47, C_to +0.31 | 0.139 |
| v5 | 35 | C_Ks +0.75, C_pK -0.52, C_Kr +0.23 | 0.581 |
| v6 | 20.7 | C_pK +0.69, C_CaL +0.38, C_to +0.36 | 0.042 |
| v7 | 18.2 | C_NaCa +0.59, C_Kr +0.47, C_K1 +0.42 | 0.121 |
| v8 | 6.12 | C_Kr +0.73, C_K1 -0.45, C_NaCa -0.41 | 0.056 |
| v9 | 4.48 | C_NaK -0.61, C_NaCa -0.47, C_Ks +0.37 | 0.064 |
| v10 | 1.66 | C_bCa +0.79, C_NaK +0.38, C_pCa +0.35 | 0.056 |
| v11 | 0.0798 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.040 |
| v12 | 0.00866 | C_bNa -0.94, C_bCa +0.35 | 0.012 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.31 | 0.31 |
| C_NaCa | 0.20 | 0.20 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 678 | C_Na +1.00 | 0.524 | 0.506 |
| v1 | 173 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.041 | 0.982 |
| v2 | 87.5 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.672 | 0.641 |
| v3 | 51.8 | C_K1 +0.74, C_NaCa -0.47, C_Kr +0.29 | 0.183 | 0.183 |
| v4 | 36 | C_Ks -0.75, C_pK +0.56, C_Kr -0.21 | 0.579 | 0.584 |
| v5 | 18.2 | C_NaCa -0.59, C_Kr -0.49, C_K1 -0.38 | 0.108 | 0.127 |
| v6 | 14.2 | C_pK +0.65, C_CaL +0.42, C_Ks +0.32 | 0.025 | 0.040 |
| v7 | 6.56 | C_Kr -0.75, C_K1 +0.43, C_Ks +0.35 | 0.060 | 0.057 |
| v8 | 4.67 | C_NaK -0.65, C_NaCa -0.53, C_bCa +0.37 | 0.080 | 0.077 |
| v9 | 1.07 | C_bCa -0.77, C_NaK -0.45, C_pCa -0.32 | 0.050 | 0.061 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.22, C_NaK -0.20 | 0.036 | 0.042 |
| v11 | 0.00955 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.012 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.84 | 0.84 | 0.84 | 0.84 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.30 | 0.30 | 0.30 | 0.30 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

