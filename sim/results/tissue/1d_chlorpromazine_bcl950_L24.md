# 1D: Chloropromazine I (BCL 950 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl950_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.8 ms after the stimulus, dV/dt_max 287 mV/ms, APD30/50/80/90 251.9, 276.4, 294.7, 300.6 ms. 0D cell: activation 0.9 ms, APD90 301.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.9, 75.4, 38.32, 24.66, 15.41 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 754 | C_Na +0.92, D -0.38 | 0.487 |
| v1 | 336 | D +0.92, C_Na +0.39 | 0.149 |
| v2 | 159 | C_CaL -0.90, C_to +0.31, C_NaK +0.18 | 1.191 |
| v3 | 66.8 | C_to -0.73, C_Ks +0.36, C_NaK +0.33 | 0.520 |
| v4 | 54.2 | C_K1 +0.66, C_NaCa -0.49, C_to +0.43 | 0.149 |
| v5 | 33.6 | C_Ks +0.76, C_pK -0.48, C_Kr +0.27 | 0.569 |
| v6 | 21.1 | C_pK +0.67, C_NaK +0.43, C_CaL +0.36 | 0.075 |
| v7 | 18.4 | C_NaCa +0.57, C_Kr +0.49, C_K1 +0.43 | 0.113 |
| v8 | 6.41 | C_Kr -0.65, C_NaCa +0.48, C_K1 +0.44 | 0.075 |
| v9 | 4.89 | C_NaK -0.54, C_Ks +0.45, C_Kr -0.40 | 0.054 |
| v10 | 1.77 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.36 | 0.060 |
| v11 | 0.0713 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.045 |
| v12 | 0.00951 | C_bNa -0.94, C_bCa +0.34 | 0.023 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.83 | 0.83 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.85 | 0.85 |
| C_pK | 0.54 | 0.54 |
| C_NaK | 0.38 | 0.38 |
| C_Kr | 0.37 | 0.37 |
| C_NaCa | 0.28 | 0.28 |
| C_K1 | 0.30 | 0.30 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 663 | C_Na +1.00 | 0.519 | 0.510 |
| v1 | 169 | C_CaL +0.81, C_to -0.53, C_pK -0.16 | 1.104 | 1.042 |
| v2 | 85.7 | C_to -0.77, C_CaL -0.34, C_Ks +0.34 | 0.681 | 0.653 |
| v3 | 55.2 | C_K1 -0.72, C_NaCa +0.53, C_Kr -0.25 | 0.143 | 0.139 |
| v4 | 34.5 | C_Ks -0.75, C_pK +0.55, C_Kr -0.25 | 0.564 | 0.566 |
| v5 | 18.4 | C_NaCa -0.58, C_Kr -0.48, C_K1 -0.44 | 0.109 | 0.122 |
| v6 | 13.4 | C_pK -0.67, C_CaL -0.42, C_K1 +0.30 | 0.037 | 0.054 |
| v7 | 6.64 | C_Kr -0.69, C_K1 +0.42, C_NaCa +0.39 | 0.076 | 0.074 |
| v8 | 5.33 | C_NaK -0.64, C_NaCa -0.44, C_Ks +0.36 | 0.076 | 0.076 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.43, C_pCa -0.33 | 0.049 | 0.051 |
| v10 | 0.144 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.042 | 0.047 |
| v11 | 0.0102 | C_bNa -0.94, C_bCa +0.35 | 0.015 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.073 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.30 | 0.30 | 0.30 | 0.30 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

