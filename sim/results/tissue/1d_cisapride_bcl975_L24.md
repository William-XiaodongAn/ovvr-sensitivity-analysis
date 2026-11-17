# 1D: test1(cisapride) (BCL 975 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl975_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.4 ms after the stimulus, dV/dt_max 288 mV/ms, APD30/50/80/90 263.8, 292.5, 314.7, 321.6 ms. 0D cell: activation 0.9 ms, APD90 322.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.4, 75.52, 39.22, 24.22, 16.88 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 756 | C_Na +0.92, D -0.38 | 0.483 |
| v1 | 337 | D +0.92, C_Na +0.38 | 0.145 |
| v2 | 159 | C_CaL -0.90, C_to +0.30, C_NaK +0.18 | 1.077 |
| v3 | 68 | C_to -0.76, C_Ks +0.42, C_NaK +0.32 | 0.534 |
| v4 | 53.7 | C_K1 +0.74, C_NaCa -0.48, C_to +0.34 | 0.153 |
| v5 | 36.7 | C_Ks +0.78, C_pK -0.52, C_to +0.26 | 0.596 |
| v6 | 22.1 | C_pK +0.66, C_NaK +0.41, C_CaL +0.38 | 0.086 |
| v7 | 16.4 | C_NaCa +0.62, C_K1 +0.50, C_pK +0.32 | 0.145 |
| v8 | 5.12 | C_NaK +0.58, C_NaCa +0.58, C_bCa -0.34 | 0.081 |
| v9 | 3.89 | C_Kr +0.85, C_Ks -0.31, C_NaK +0.29 | 0.028 |
| v10 | 1.77 | C_bCa -0.78, C_pCa -0.37, C_NaK -0.35 | 0.056 |
| v11 | 0.0708 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.051 |
| v12 | 0.00756 | C_bNa -0.94, C_bCa +0.34 | 0.014 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.86 | 0.86 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.90 | 0.90 |
| C_pK | 0.58 | 0.58 |
| C_NaK | 0.37 | 0.37 |
| C_Kr | 0.18 | 0.18 |
| C_NaCa | 0.21 | 0.21 |
| C_K1 | 0.25 | 0.25 |
| C_bCa | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 664 | C_Na +1.00 | 0.527 | 0.506 |
| v1 | 169 | C_CaL +0.80, C_to -0.53, C_pK -0.18 | 0.998 | 0.944 |
| v2 | 87.7 | C_to -0.77, C_Ks +0.38, C_CaL -0.33 | 0.672 | 0.636 |
| v3 | 54.2 | C_K1 +0.77, C_NaCa -0.50, C_NaK +0.22 | 0.171 | 0.174 |
| v4 | 37.8 | C_Ks -0.77, C_pK +0.57, C_to -0.16 | 0.601 | 0.604 |
| v5 | 16.5 | C_NaCa +0.63, C_K1 +0.55, C_NaK -0.37 | 0.135 | 0.149 |
| v6 | 13.8 | C_pK -0.72, C_CaL -0.44, C_Ks -0.36 | 0.025 | 0.025 |
| v7 | 5.14 | C_NaK +0.63, C_NaCa +0.58, C_bCa -0.39 | 0.095 | 0.093 |
| v8 | 4.29 | C_Kr -0.88, C_Ks +0.29, C_NaK -0.25 | 0.019 | 0.033 |
| v9 | 1.06 | C_bCa -0.76, C_NaK -0.42, C_pCa -0.33 | 0.048 | 0.051 |
| v10 | 0.143 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.042 | 0.043 |
| v11 | 0.00894 | C_bNa -0.94, C_bCa +0.35 | 0.015 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.077 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.14 | 0.14 | 0.14 | 0.14 |
| C_NaCa | 0.14 | 0.14 | 0.14 | 0.14 |
| C_K1 | 0.14 | 0.14 | 0.14 | 0.14 |
| C_bCa | 0.05 | 0.05 | 0.05 | 0.05 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

