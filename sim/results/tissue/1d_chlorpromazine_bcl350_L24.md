# 1D: Chloropromazine I (BCL 350 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl350_L24.npz), 20 beats, beat 21; A has 11000 rows.

Measured cell: activation 221.0 ms after the stimulus, dV/dt_max 158 mV/ms, APD30/50/80/90 186.2, 207.8, 226.0, 232.5 ms. 0D cell: activation 1.0 ms, APD90 235.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 221.7, 49.31, 34.93, 22.39, 9.595 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 578 | C_Na +0.89, D -0.45 | 0.535 |
| v1 | 247 | D +0.89, C_Na +0.45 | 0.194 |
| v2 | 104 | C_CaL -0.88, C_NaK +0.33, C_Kr +0.16 | 1.520 |
| v3 | 78.7 | C_NaCa +0.67, C_K1 -0.62, C_CaL -0.29 | 0.410 |
| v4 | 30.2 | C_to -0.61, C_Ks +0.57, C_NaK +0.37 | 0.381 |
| v5 | 20.6 | C_to +0.57, C_Kr +0.52, C_NaCa +0.41 | 0.181 |
| v6 | 18.8 | C_to +0.52, C_K1 -0.50, C_NaK +0.47 | 0.103 |
| v7 | 9.75 | C_pK -0.60, C_NaK -0.45, C_NaCa -0.42 | 0.100 |
| v8 | 5.31 | C_Kr +0.67, C_Ks -0.41, C_pK +0.41 | 0.129 |
| v9 | 2.32 | C_pK +0.61, C_Ks +0.50, C_NaK -0.44 | 0.070 |
| v10 | 1.22 | C_bCa -0.81, C_pCa -0.35, C_pK +0.29 | 0.050 |
| v11 | 0.0592 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.21 | 0.067 |
| v12 | 0.00657 | C_bNa -0.94, C_bCa +0.34 | 0.021 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.63 | 0.63 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.59 | 0.59 |
| C_pK | 0.09 | 0.09 |
| C_NaK | 0.55 | 0.55 |
| C_Kr | 0.36 | 0.36 |
| C_NaCa | 0.69 | 0.69 |
| C_K1 | 0.66 | 0.66 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 |
| D | 0.45 | 0.45 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 480 | C_Na +1.00 | 0.531 | 0.590 |
| v1 | 110 | C_CaL -0.80, C_to +0.49, C_NaK +0.26 | 1.296 | 1.337 |
| v2 | 77.9 | C_NaCa -0.64, C_K1 +0.61, C_NaK +0.29 | 0.490 | 0.534 |
| v3 | 50 | C_to -0.74, C_Ks +0.37, C_CaL -0.31 | 0.573 | 0.613 |
| v4 | 21.5 | C_Kr -0.63, C_NaCa -0.45, C_Ks -0.44 | 0.221 | 0.234 |
| v5 | 14.9 | C_K1 +0.54, C_Ks -0.50, C_NaCa +0.40 | 0.117 | 0.136 |
| v6 | 6.19 | C_Kr +0.62, C_pK +0.57, C_K1 -0.35 | 0.127 | 0.128 |
| v7 | 5.03 | C_NaK +0.66, C_pK +0.42, C_NaCa +0.35 | 0.039 | 0.057 |
| v8 | 3.25 | C_pK -0.63, C_Ks -0.53, C_NaK +0.46 | 0.047 | 0.081 |
| v9 | 1.09 | C_bCa +0.85, C_pCa +0.35, C_bNa +0.30 | 0.069 | 0.072 |
| v10 | 0.0912 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.20 | 0.065 | 0.067 |
| v11 | 0.00669 | C_bNa -0.94, C_bCa +0.35 | 0.017 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.103 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.40 | 0.40 | 0.40 | 0.40 |
| C_pK | 0.11 | 0.11 | 0.11 | 0.11 |
| C_NaK | 0.49 | 0.49 | 0.49 | 0.49 |
| C_Kr | 0.26 | 0.26 | 0.26 | 0.26 |
| C_NaCa | 0.67 | 0.67 | 0.67 | 0.67 |
| C_K1 | 0.67 | 0.67 | 0.67 | 0.67 |
| C_bCa | 0.11 | 0.11 | 0.11 | 0.11 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

