# 1D: test1(cisapride) (BCL 450 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl450_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 202.5 ms after the stimulus, dV/dt_max 205 mV/ms, APD30/50/80/90 224.6, 252.4, 275.1, 282.7 ms. 0D cell: activation 1.0 ms, APD90 284.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233, 57.3, 34.64, 27.03, 10.84 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 644 | C_Na +0.91, D -0.42 | 0.509 |
| v1 | 281 | D +0.91, C_Na +0.42 | 0.160 |
| v2 | 118 | C_CaL -0.90, C_NaK +0.29, C_to +0.21 | 1.324 |
| v3 | 74.5 | C_K1 +0.66, C_NaCa -0.63, C_NaK +0.29 | 0.401 |
| v4 | 41.1 | C_to +0.76, C_Ks -0.51, C_NaK -0.27 | 0.384 |
| v5 | 25 | C_Ks +0.65, C_to +0.57, C_CaL +0.32 | 0.251 |
| v6 | 19.3 | C_K1 -0.57, C_NaCa -0.42, C_NaK +0.42 | 0.196 |
| v7 | 14 | C_pK -0.75, C_NaCa -0.44, C_K1 -0.30 | 0.057 |
| v8 | 4.78 | C_Kr -0.68, C_NaK +0.40, C_NaCa +0.40 | 0.114 |
| v9 | 3.01 | C_Kr -0.56, C_NaK -0.49, C_Ks +0.47 | 0.050 |
| v10 | 1.57 | C_bCa -0.82, C_pCa -0.37, C_bNa -0.29 | 0.051 |
| v11 | 0.0785 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.21 | 0.063 |
| v12 | 0.00676 | C_bNa +0.94, C_bCa -0.33 | 0.012 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.98 | 0.80 |
| C_CaL | 0.97 | 0.92 |
| C_Ks | 0.85 | 0.54 |
| C_pK | 0.25 | 0.17 |
| C_NaK | 0.55 | 0.49 |
| C_Kr | 0.26 | 0.16 |
| C_NaCa | 0.65 | 0.64 |
| C_K1 | 0.71 | 0.70 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 |
| D | 0.42 | 0.42 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 548 | C_Na +1.00 | 0.533 | 0.546 |
| v1 | 128 | C_CaL -0.78, C_to +0.55, C_NaK +0.22 | 1.114 | 1.100 |
| v2 | 77.4 | C_NaCa -0.55, C_K1 +0.54, C_to -0.42 | 0.685 | 0.678 |
| v3 | 60.4 | C_to -0.63, C_K1 -0.45, C_CaL -0.36 | 0.445 | 0.435 |
| v4 | 24.2 | C_Ks -0.78, C_pK +0.42, C_Kr -0.28 | 0.303 | 0.316 |
| v5 | 17.1 | C_K1 -0.64, C_NaCa -0.58, C_NaK +0.25 | 0.132 | 0.132 |
| v6 | 8.93 | C_pK -0.81, C_CaL -0.37, C_Kr -0.28 | 0.093 | 0.093 |
| v7 | 4.52 | C_NaK -0.57, C_Kr +0.53, C_NaCa -0.44 | 0.108 | 0.108 |
| v8 | 3.8 | C_Kr -0.65, C_NaK -0.49, C_Ks +0.43 | 0.034 | 0.055 |
| v9 | 1.02 | C_bCa +0.80, C_pCa +0.36, C_bNa +0.28 | 0.050 | 0.047 |
| v10 | 0.124 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.20 | 0.058 | 0.056 |
| v11 | 0.00762 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.093 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.94 | 0.96 | 0.94 |
| C_CaL | 0.90 | 0.86 | 0.90 | 0.86 |
| C_Ks | 0.88 | 0.41 | 0.88 | 0.41 |
| C_pK | 0.46 | 0.19 | 0.46 | 0.19 |
| C_NaK | 0.47 | 0.47 | 0.47 | 0.47 |
| C_Kr | 0.31 | 0.14 | 0.31 | 0.14 |
| C_NaCa | 0.66 | 0.64 | 0.66 | 0.64 |
| C_K1 | 0.71 | 0.71 | 0.71 | 0.71 |
| C_bCa | 0.12 | 0.12 | 0.12 | 0.12 |
| C_pCa | 0.09 | 0.08 | 0.09 | 0.08 |
| C_bNa | 0.04 | 0.04 | 0.04 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

