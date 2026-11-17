# 1D: Terfenadine I (BCL 500 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl500_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 195.4 ms after the stimulus, dV/dt_max 229 mV/ms, APD30/50/80/90 231.9, 259.2, 281.2, 288.7 ms. 0D cell: activation 0.9 ms, APD90 290.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.1, 61.38, 34.72, 27.94, 11.68 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 676 | C_Na +0.91, D -0.41 | 0.501 |
| v1 | 297 | D +0.91, C_Na +0.41 | 0.155 |
| v2 | 126 | C_CaL -0.90, C_NaK +0.27, C_to +0.24 | 1.312 |
| v3 | 72.7 | C_K1 +0.65, C_NaCa -0.63, C_NaK +0.31 | 0.358 |
| v4 | 45.5 | C_to +0.80, C_Ks -0.44, C_K1 +0.25 | 0.384 |
| v5 | 26.5 | C_Ks +0.71, C_to +0.46, C_CaL +0.29 | 0.335 |
| v6 | 19.8 | C_K1 -0.52, C_NaK +0.48, C_pK +0.42 | 0.176 |
| v7 | 15.2 | C_pK -0.70, C_NaCa -0.48, C_K1 -0.35 | 0.046 |
| v8 | 5.66 | C_Kr +0.61, C_NaCa -0.45, C_NaK -0.43 | 0.108 |
| v9 | 3.49 | C_Kr -0.60, C_Ks +0.49, C_NaK -0.44 | 0.044 |
| v10 | 1.72 | C_bCa +0.82, C_pCa +0.37, C_bNa +0.28 | 0.041 |
| v11 | 0.0819 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.053 |
| v12 | 0.00783 | C_bNa +0.94, C_bCa -0.33 | 0.011 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.84 |
| C_CaL | 0.96 | 0.90 |
| C_Ks | 0.86 | 0.46 |
| C_pK | 0.31 | 0.19 |
| C_NaK | 0.52 | 0.36 |
| C_Kr | 0.31 | 0.11 |
| C_NaCa | 0.65 | 0.13 |
| C_K1 | 0.70 | 0.25 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 578 | C_Na +1.00 | 0.527 | 0.534 |
| v1 | 137 | C_CaL -0.78, C_to +0.55, C_NaK +0.20 | 1.136 | 1.099 |
| v2 | 77.6 | C_to -0.53, C_NaCa -0.47, C_K1 +0.45 | 0.707 | 0.689 |
| v3 | 62.5 | C_to -0.55, C_K1 -0.54, C_NaCa +0.42 | 0.422 | 0.408 |
| v4 | 26.1 | C_Ks -0.77, C_pK +0.46, C_Kr -0.28 | 0.358 | 0.365 |
| v5 | 17.3 | C_K1 -0.63, C_NaCa -0.57, C_Kr -0.30 | 0.115 | 0.115 |
| v6 | 10.1 | C_pK -0.78, C_CaL -0.38, C_Kr -0.30 | 0.083 | 0.083 |
| v7 | 5.46 | C_NaK +0.56, C_Kr -0.50, C_NaCa +0.47 | 0.100 | 0.104 |
| v8 | 4.27 | C_Kr -0.64, C_NaK -0.47, C_Ks +0.46 | 0.035 | 0.050 |
| v9 | 1.04 | C_bCa -0.80, C_pCa -0.36, C_NaK -0.31 | 0.045 | 0.045 |
| v10 | 0.137 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.20 | 0.053 | 0.051 |
| v11 | 0.00861 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.013 |
| v12 | -0 | D +1.00 | 0.000 | 0.088 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.94 | 0.96 | 0.94 |
| C_CaL | 0.90 | 0.87 | 0.90 | 0.87 |
| C_Ks | 0.86 | 0.38 | 0.86 | 0.38 |
| C_pK | 0.51 | 0.21 | 0.51 | 0.21 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.33 | 0.17 | 0.33 | 0.17 |
| C_NaCa | 0.65 | 0.63 | 0.65 | 0.63 |
| C_K1 | 0.70 | 0.70 | 0.70 | 0.70 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

