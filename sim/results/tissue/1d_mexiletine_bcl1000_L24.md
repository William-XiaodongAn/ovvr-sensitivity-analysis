# 1D: Mexiletine I (BCL 1000 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl1000_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 192.1 ms after the stimulus, dV/dt_max 248 mV/ms, APD30/50/80/90 268.2, 294.4, 313.4, 319.2 ms. 0D cell: activation 1.0 ms, APD90 320.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 267.9, 71.02, 35.15, 22.54, 14.12 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 705 | C_Na +0.91, D -0.40 | 0.502 |
| v1 | 313 | D +0.91, C_Na +0.40 | 0.163 |
| v2 | 149 | C_CaL -0.91, C_to +0.28, C_NaK +0.18 | 1.241 |
| v3 | 60.4 | C_to -0.72, C_NaK +0.34, C_Ks +0.32 | 0.512 |
| v4 | 49.4 | C_K1 +0.68, C_to +0.47, C_NaCa -0.41 | 0.130 |
| v5 | 30.7 | C_Ks +0.75, C_pK -0.47, C_Kr +0.29 | 0.590 |
| v6 | 22.6 | C_pK +0.69, C_NaK +0.40, C_to +0.36 | 0.082 |
| v7 | 17.6 | C_NaCa +0.61, C_Kr +0.45, C_K1 +0.40 | 0.128 |
| v8 | 6.05 | C_Kr +0.73, C_K1 -0.42, C_NaCa -0.41 | 0.072 |
| v9 | 3.98 | C_NaK -0.58, C_NaCa -0.45, C_Ks +0.45 | 0.056 |
| v10 | 1.72 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.36 | 0.064 |
| v11 | 0.072 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.23 | 0.053 |
| v12 | 0.00758 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.80 | 0.80 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.54 | 0.54 |
| C_NaK | 0.40 | 0.40 |
| C_Kr | 0.39 | 0.39 |
| C_NaCa | 0.29 | 0.29 |
| C_K1 | 0.36 | 0.36 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 613 | C_Na +1.00 | 0.513 | 0.530 |
| v1 | 159 | C_CaL +0.81, C_to -0.52, C_pK -0.18 | 1.139 | 1.084 |
| v2 | 78.6 | C_to -0.77, C_CaL -0.33, C_NaK +0.31 | 0.674 | 0.654 |
| v3 | 50.4 | C_K1 +0.75, C_NaCa -0.45, C_Kr +0.27 | 0.161 | 0.165 |
| v4 | 31.6 | C_Ks -0.73, C_pK +0.56, C_Kr -0.26 | 0.578 | 0.584 |
| v5 | 17.5 | C_NaCa -0.62, C_Kr -0.44, C_K1 -0.41 | 0.127 | 0.137 |
| v6 | 11.7 | C_pK -0.64, C_CaL -0.43, C_Kr -0.32 | 0.042 | 0.047 |
| v7 | 6.08 | C_Kr +0.70, C_Ks -0.40, C_K1 -0.36 | 0.063 | 0.060 |
| v8 | 4.33 | C_NaK -0.64, C_NaCa -0.51, C_Ks +0.36 | 0.063 | 0.074 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.34 | 0.062 | 0.059 |
| v10 | 0.14 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.21 | 0.046 | 0.046 |
| v11 | 0.0084 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.080 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.34 | 0.34 | 0.34 | 0.34 |
| C_Kr | 0.32 | 0.32 | 0.32 | 0.32 |
| C_NaCa | 0.20 | 0.20 | 0.20 | 0.20 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

