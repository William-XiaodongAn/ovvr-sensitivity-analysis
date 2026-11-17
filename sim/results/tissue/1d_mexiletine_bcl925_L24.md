# 1D: Mexiletine I (BCL 925 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl925_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 192.9 ms after the stimulus, dV/dt_max 243 mV/ms, APD30/50/80/90 266.4, 292.5, 311.6, 317.5 ms. 0D cell: activation 1.0 ms, APD90 319.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 264.4, 70.05, 34.83, 23.04, 13.85 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 699 | C_Na +0.91, D -0.41 | 0.500 |
| v1 | 310 | D +0.91, C_Na +0.41 | 0.163 |
| v2 | 147 | C_CaL -0.91, C_to +0.27, C_NaK +0.19 | 1.277 |
| v3 | 60 | C_to -0.66, C_K1 +0.38, C_NaK +0.36 | 0.490 |
| v4 | 50 | C_K1 +0.63, C_to +0.56, C_NaCa -0.40 | 0.158 |
| v5 | 30.2 | C_Ks +0.75, C_pK -0.45, C_Kr +0.31 | 0.592 |
| v6 | 22.6 | C_pK +0.68, C_NaK +0.42, C_to +0.36 | 0.100 |
| v7 | 17.7 | C_NaCa +0.60, C_Kr +0.45, C_K1 +0.40 | 0.127 |
| v8 | 6.14 | C_Kr +0.70, C_NaCa -0.44, C_K1 -0.42 | 0.076 |
| v9 | 4.11 | C_NaK -0.55, C_Ks +0.48, C_NaCa -0.41 | 0.052 |
| v10 | 1.75 | C_bCa +0.78, C_NaK +0.37, C_pCa +0.37 | 0.065 |
| v11 | 0.0684 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.23 | 0.057 |
| v12 | 0.0078 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.74 | 0.74 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.82 | 0.82 |
| C_pK | 0.51 | 0.51 |
| C_NaK | 0.42 | 0.42 |
| C_Kr | 0.42 | 0.42 |
| C_NaCa | 0.35 | 0.35 |
| C_K1 | 0.42 | 0.42 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 607 | C_Na +1.00 | 0.513 | 0.529 |
| v1 | 157 | C_CaL +0.81, C_to -0.52, C_pK -0.17 | 1.161 | 1.114 |
| v2 | 77.9 | C_to -0.76, C_NaK +0.32, C_CaL -0.32 | 0.682 | 0.654 |
| v3 | 51.6 | C_K1 -0.74, C_NaCa +0.47, C_Kr -0.26 | 0.151 | 0.149 |
| v4 | 31 | C_Ks -0.73, C_pK +0.56, C_Kr -0.28 | 0.571 | 0.582 |
| v5 | 17.7 | C_NaCa -0.61, C_Kr -0.43, C_K1 -0.43 | 0.129 | 0.139 |
| v6 | 11.5 | C_pK -0.64, C_CaL -0.42, C_Kr -0.34 | 0.051 | 0.054 |
| v7 | 6.09 | C_Kr -0.67, C_Ks +0.37, C_NaCa +0.36 | 0.071 | 0.059 |
| v8 | 4.54 | C_NaK -0.63, C_NaCa -0.47, C_Ks +0.41 | 0.063 | 0.069 |
| v9 | 1.09 | C_bCa -0.77, C_NaK -0.43, C_pCa -0.34 | 0.061 | 0.059 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.24, C_NaK -0.21 | 0.049 | 0.048 |
| v11 | 0.00859 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.091 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.36 | 0.36 | 0.36 | 0.36 |
| C_Kr | 0.34 | 0.34 | 0.34 | 0.34 |
| C_NaCa | 0.22 | 0.22 | 0.22 | 0.22 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

