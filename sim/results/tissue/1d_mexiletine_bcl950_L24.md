# 1D: Mexiletine I (BCL 950 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl950_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 192.6 ms after the stimulus, dV/dt_max 244 mV/ms, APD30/50/80/90 267.0, 293.2, 312.3, 318.1 ms. 0D cell: activation 1.0 ms, APD90 319.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 265.3, 70.38, 34.93, 22.88, 13.95 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 701 | C_Na +0.91, D -0.40 | 0.502 |
| v1 | 311 | D +0.91, C_Na +0.41 | 0.160 |
| v2 | 148 | C_CaL -0.91, C_to +0.28, C_NaK +0.19 | 1.269 |
| v3 | 60.1 | C_to -0.68, C_NaK +0.36, C_K1 +0.35 | 0.495 |
| v4 | 49.8 | C_K1 +0.65, C_to +0.53, C_NaCa -0.40 | 0.143 |
| v5 | 30.4 | C_Ks +0.75, C_pK -0.45, C_Kr +0.30 | 0.595 |
| v6 | 22.6 | C_pK +0.69, C_NaK +0.41, C_to +0.36 | 0.095 |
| v7 | 17.6 | C_NaCa +0.60, C_Kr +0.45, C_K1 +0.40 | 0.130 |
| v8 | 6.11 | C_Kr +0.71, C_NaCa -0.43, C_K1 -0.42 | 0.067 |
| v9 | 4.07 | C_NaK -0.56, C_Ks +0.47, C_NaCa -0.42 | 0.056 |
| v10 | 1.74 | C_bCa +0.78, C_NaK +0.37, C_pCa +0.37 | 0.062 |
| v11 | 0.0693 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.23 | 0.053 |
| v12 | 0.00772 | C_bNa -0.94, C_bCa +0.34 | 0.019 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.77 | 0.77 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.82 | 0.82 |
| C_pK | 0.52 | 0.52 |
| C_NaK | 0.41 | 0.41 |
| C_Kr | 0.41 | 0.41 |
| C_NaCa | 0.33 | 0.33 |
| C_K1 | 0.40 | 0.40 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 609 | C_Na +1.00 | 0.513 | 0.529 |
| v1 | 157 | C_CaL +0.81, C_to -0.52, C_pK -0.17 | 1.153 | 1.105 |
| v2 | 78.1 | C_to -0.77, C_CaL -0.32, C_NaK +0.32 | 0.680 | 0.650 |
| v3 | 51.2 | C_K1 -0.75, C_NaCa +0.47, C_Kr -0.26 | 0.151 | 0.149 |
| v4 | 31.2 | C_Ks -0.73, C_pK +0.56, C_Kr -0.28 | 0.574 | 0.581 |
| v5 | 17.6 | C_NaCa -0.61, C_Kr -0.44, C_K1 -0.43 | 0.129 | 0.145 |
| v6 | 11.6 | C_pK -0.64, C_CaL -0.42, C_Kr -0.33 | 0.048 | 0.056 |
| v7 | 6.09 | C_Kr -0.68, C_Ks +0.38, C_K1 +0.36 | 0.069 | 0.058 |
| v8 | 4.47 | C_NaK -0.63, C_NaCa -0.48, C_Ks +0.39 | 0.063 | 0.071 |
| v9 | 1.09 | C_bCa -0.77, C_NaK -0.43, C_pCa -0.34 | 0.061 | 0.060 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.24, C_NaK -0.21 | 0.049 | 0.054 |
| v11 | 0.00853 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.020 |
| v12 | -0 | D +1.00 | 0.000 | 0.093 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.33 | 0.33 | 0.33 | 0.33 |
| C_NaCa | 0.21 | 0.21 | 0.21 | 0.21 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

