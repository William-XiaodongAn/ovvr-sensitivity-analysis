# 1D: Chloropromazine I (BCL 1000 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl1000_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.2 ms after the stimulus, dV/dt_max 289 mV/ms, APD30/50/80/90 253.1, 277.5, 295.8, 301.6 ms. 0D cell: activation 0.9 ms, APD90 302.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.3, 76.03, 38.57, 24.16, 15.62 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 758 | C_Na +0.92, D -0.38 | 0.486 |
| v1 | 338 | D +0.92, C_Na +0.38 | 0.146 |
| v2 | 160 | C_CaL -0.90, C_to +0.31, C_NaK +0.18 | 1.173 |
| v3 | 67.3 | C_to -0.76, C_Ks +0.37, C_NaK +0.32 | 0.528 |
| v4 | 53.3 | C_K1 +0.68, C_NaCa -0.49, C_to +0.38 | 0.133 |
| v5 | 34.1 | C_Ks +0.76, C_pK -0.49, C_Kr +0.26 | 0.578 |
| v6 | 21 | C_pK +0.68, C_NaK +0.40, C_CaL +0.37 | 0.063 |
| v7 | 18.3 | C_NaCa +0.58, C_Kr +0.49, C_K1 +0.43 | 0.113 |
| v8 | 6.29 | C_Kr -0.68, C_NaCa +0.46, C_K1 +0.44 | 0.068 |
| v9 | 4.78 | C_NaK -0.57, C_Ks +0.43, C_NaCa -0.39 | 0.059 |
| v10 | 1.74 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.36 | 0.053 |
| v11 | 0.0732 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.22 | 0.043 |
| v12 | 0.00922 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.85 | 0.85 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.85 | 0.85 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.36 | 0.36 |
| C_Kr | 0.35 | 0.35 |
| C_NaCa | 0.25 | 0.25 |
| C_K1 | 0.27 | 0.27 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 667 | C_Na +1.00 | 0.521 | 0.508 |
| v1 | 170 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.085 | 1.024 |
| v2 | 86.3 | C_to -0.77, C_CaL -0.34, C_Ks +0.34 | 0.679 | 0.646 |
| v3 | 54 | C_K1 +0.73, C_NaCa -0.51, C_Kr +0.26 | 0.146 | 0.145 |
| v4 | 35 | C_Ks -0.75, C_pK +0.56, C_Kr -0.24 | 0.570 | 0.566 |
| v5 | 18.4 | C_NaCa -0.58, C_Kr -0.48, C_K1 -0.42 | 0.108 | 0.124 |
| v6 | 13.6 | C_pK -0.66, C_CaL -0.42, C_Ks -0.30 | 0.032 | 0.042 |
| v7 | 6.6 | C_Kr +0.72, C_K1 -0.42, C_NaCa -0.36 | 0.070 | 0.058 |
| v8 | 5.14 | C_NaK -0.65, C_NaCa -0.48, C_bCa +0.35 | 0.079 | 0.080 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.43, C_pCa -0.33 | 0.050 | 0.058 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.23, C_NaK -0.20 | 0.041 | 0.041 |
| v11 | 0.01 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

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
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

