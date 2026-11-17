# 1D: Chloropromazine I (BCL 1175 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl1175_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 179.6 ms after the stimulus, dV/dt_max 299 mV/ms, APD30/50/80/90 255.7, 280.1, 298.1, 303.8 ms. 0D cell: activation 1.0 ms, APD90 304.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 252.1, 77.86, 39.35, 22.82, 16.24 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 773 | C_Na +0.92, D -0.38 | 0.483 |
| v1 | 344 | D +0.92, C_Na +0.38 | 0.143 |
| v2 | 164 | C_CaL -0.90, C_to +0.33, C_pK +0.17 | 1.109 |
| v3 | 69.1 | C_to -0.79, C_Ks +0.40, C_NaK +0.28 | 0.543 |
| v4 | 50.6 | C_K1 +0.72, C_NaCa -0.46, C_to +0.29 | 0.141 |
| v5 | 35.2 | C_Ks +0.75, C_pK -0.52, C_Kr +0.22 | 0.578 |
| v6 | 20.5 | C_pK +0.69, C_CaL +0.38, C_to +0.37 | 0.034 |
| v7 | 18.1 | C_NaCa +0.59, C_Kr +0.47, C_K1 +0.41 | 0.114 |
| v8 | 6.08 | C_Kr +0.73, C_K1 -0.45, C_NaCa -0.39 | 0.050 |
| v9 | 4.38 | C_NaK -0.61, C_NaCa -0.50, C_Ks +0.36 | 0.062 |
| v10 | 1.64 | C_bCa +0.79, C_NaK +0.39, C_pCa +0.35 | 0.052 |
| v11 | 0.0825 | C_pCa -0.93, C_bCa +0.25, C_NaK +0.22 | 0.041 |
| v12 | 0.0085 | C_bNa -0.94, C_bCa +0.35 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.88 | 0.88 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.59 | 0.59 |
| C_NaK | 0.33 | 0.33 |
| C_Kr | 0.30 | 0.30 |
| C_NaCa | 0.19 | 0.19 |
| C_K1 | 0.24 | 0.24 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 |
| D | 0.38 | 0.38 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 683 | C_Na +1.00 | 0.525 | 0.504 |
| v1 | 174 | C_CaL +0.80, C_to -0.53, C_pK -0.17 | 1.026 | 0.972 |
| v2 | 88 | C_to -0.78, C_CaL -0.35, C_Ks +0.35 | 0.671 | 0.630 |
| v3 | 51 | C_K1 +0.74, C_NaCa -0.46, C_Kr +0.30 | 0.201 | 0.193 |
| v4 | 36.3 | C_Ks -0.75, C_pK +0.56, C_Kr -0.20 | 0.579 | 0.583 |
| v5 | 18.2 | C_NaCa -0.60, C_Kr -0.49, C_K1 -0.36 | 0.107 | 0.120 |
| v6 | 14.4 | C_pK +0.64, C_CaL +0.42, C_Ks +0.32 | 0.024 | 0.037 |
| v7 | 6.56 | C_Kr -0.75, C_K1 +0.43, C_Ks +0.35 | 0.057 | 0.046 |
| v8 | 4.51 | C_NaK -0.65, C_NaCa -0.55, C_bCa +0.37 | 0.078 | 0.076 |
| v9 | 1.06 | C_bCa -0.77, C_NaK -0.46, C_pCa -0.31 | 0.050 | 0.057 |
| v10 | 0.142 | C_pCa +0.94, C_bCa -0.21, C_NaK -0.20 | 0.033 | 0.034 |
| v11 | 0.00942 | C_bNa -0.93, C_bCa +0.35 | 0.013 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.074 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.84 | 0.84 | 0.84 | 0.84 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.29 | 0.29 | 0.29 | 0.29 |
| C_Kr | 0.25 | 0.25 | 0.25 | 0.25 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.20 | 0.20 | 0.20 | 0.20 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

