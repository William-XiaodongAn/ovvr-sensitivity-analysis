# 1D: Mexiletine I (BCL 1200 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1200_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 190.1 ms after the stimulus, dV/dt_max 256 mV/ms, APD30/50/80/90 271.9, 298.1, 316.9, 322.5 ms. 0D cell: activation 1.0 ms, APD90 323.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 274.5, 73.05, 35.83, 21.49, 14.69 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 718 | C_Na +0.92, D -0.40 | 0.498 |
| v1 | 319 | D +0.91, C_Na +0.40 | 0.155 |
| v2 | 154 | C_CaL -0.91, C_to +0.30, C_pK +0.18 | 1.149 |
| v3 | 62.2 | C_to -0.79, C_Ks +0.35, C_NaK +0.30 | 0.517 |
| v4 | 47.6 | C_K1 +0.74, C_NaCa -0.39, C_to +0.34 | 0.164 |
| v5 | 31.8 | C_Ks +0.75, C_pK -0.50, C_Kr +0.24 | 0.606 |
| v6 | 22.3 | C_pK +0.69, C_to +0.38, C_CaL +0.37 | 0.048 |
| v7 | 17.2 | C_NaCa +0.62, C_Kr +0.45, C_NaK -0.37 | 0.134 |
| v8 | 5.92 | C_Kr +0.76, C_K1 -0.42, C_NaCa -0.36 | 0.048 |
| v9 | 3.62 | C_NaK -0.61, C_NaCa -0.53, C_Ks +0.38 | 0.071 |
| v10 | 1.6 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.34 | 0.063 |
| v11 | 0.0852 | C_pCa -0.93, C_bCa +0.24, C_NaK +0.22 | 0.045 |
| v12 | 0.00711 | C_bNa -0.93, C_bCa +0.35 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.84 | 0.84 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.35 | 0.35 |
| C_Kr | 0.33 | 0.33 |
| C_NaCa | 0.21 | 0.21 |
| C_K1 | 0.30 | 0.30 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.03 | 0.03 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 627 | C_Na +1.00 | 0.516 | 0.526 |
| v1 | 163 | C_CaL +0.81, C_to -0.53, C_pK -0.18 | 1.078 | 1.025 |
| v2 | 80.1 | C_to -0.77, C_CaL -0.34, C_Ks +0.32 | 0.663 | 0.633 |
| v3 | 48.1 | C_K1 +0.77, C_NaCa -0.40, C_Kr +0.31 | 0.222 | 0.230 |
| v4 | 32.8 | C_Ks -0.74, C_pK +0.57, C_K1 +0.23 | 0.588 | 0.591 |
| v5 | 17.1 | C_NaCa -0.63, C_Kr -0.45, C_NaK +0.36 | 0.121 | 0.133 |
| v6 | 12.4 | C_pK +0.64, C_CaL +0.43, C_K1 -0.29 | 0.027 | 0.033 |
| v7 | 6.1 | C_Kr -0.73, C_Ks +0.42, C_K1 +0.38 | 0.049 | 0.043 |
| v8 | 3.78 | C_NaK -0.63, C_NaCa -0.57, C_bCa +0.37 | 0.056 | 0.068 |
| v9 | 1.05 | C_bCa -0.76, C_NaK -0.47, C_pCa -0.32 | 0.064 | 0.062 |
| v10 | 0.141 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.040 | 0.039 |
| v11 | 0.00809 | C_bNa -0.93, C_bCa +0.35 | 0.012 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.81 | 0.81 | 0.81 | 0.81 |
| C_pK | 0.65 | 0.65 | 0.65 | 0.65 |
| C_NaK | 0.31 | 0.31 | 0.31 | 0.31 |
| C_Kr | 0.28 | 0.28 | 0.28 | 0.28 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.24 | 0.24 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

