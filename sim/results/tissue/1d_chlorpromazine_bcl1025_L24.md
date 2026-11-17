# 1D: Chloropromazine I (BCL 1025 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl1025_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.0 ms after the stimulus, dV/dt_max 291 mV/ms, APD30/50/80/90 253.4, 277.8, 296.0, 301.8 ms. 0D cell: activation 0.9 ms, APD90 302.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 247.6, 76.31, 38.69, 23.97, 15.71 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 761 | C_Na +0.92, D -0.38 | 0.486 |
| v1 | 339 | D +0.92, C_Na +0.38 | 0.143 |
| v2 | 161 | C_CaL -0.90, C_to +0.31, C_NaK +0.17 | 1.168 |
| v3 | 67.6 | C_to -0.77, C_Ks +0.38, C_NaK +0.31 | 0.530 |
| v4 | 53 | C_K1 +0.69, C_NaCa -0.49, C_to +0.36 | 0.130 |
| v5 | 34.2 | C_Ks +0.76, C_pK -0.50, C_Kr +0.25 | 0.580 |
| v6 | 20.9 | C_pK +0.68, C_NaK +0.40, C_CaL +0.37 | 0.059 |
| v7 | 18.3 | C_NaCa +0.58, C_Kr +0.48, C_K1 +0.43 | 0.116 |
| v8 | 6.26 | C_Kr -0.69, C_NaCa +0.45, C_K1 +0.45 | 0.069 |
| v9 | 4.74 | C_NaK -0.58, C_Ks +0.42, C_NaCa -0.41 | 0.056 |
| v10 | 1.73 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.36 | 0.057 |
| v11 | 0.0743 | C_pCa -0.93, C_bCa +0.27, C_NaK +0.22 | 0.046 |
| v12 | 0.00914 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.56 | 0.56 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.34 | 0.34 |
| C_NaCa | 0.24 | 0.24 |
| C_K1 | 0.26 | 0.26 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 670 | C_Na +1.00 | 0.521 | 0.509 |
| v1 | 171 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.077 | 1.011 |
| v2 | 86.5 | C_to -0.77, C_CaL -0.35, C_Ks +0.34 | 0.678 | 0.644 |
| v3 | 53.6 | C_K1 +0.73, C_NaCa -0.50, C_Kr +0.27 | 0.151 | 0.149 |
| v4 | 35.2 | C_Ks -0.75, C_pK +0.56, C_Kr -0.23 | 0.571 | 0.573 |
| v5 | 18.3 | C_NaCa -0.59, C_Kr -0.48, C_K1 -0.42 | 0.109 | 0.124 |
| v6 | 13.7 | C_pK -0.66, C_CaL -0.42, C_Ks -0.30 | 0.031 | 0.047 |
| v7 | 6.6 | C_Kr +0.72, C_K1 -0.42, C_NaCa -0.35 | 0.069 | 0.056 |
| v8 | 5.06 | C_NaK -0.65, C_NaCa -0.49, C_bCa +0.35 | 0.080 | 0.081 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.44, C_pCa -0.33 | 0.050 | 0.054 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.039 | 0.042 |
| v11 | 0.00994 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.079 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.29 | 0.29 | 0.29 | 0.29 |
| C_NaCa | 0.17 | 0.17 | 0.17 | 0.17 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

