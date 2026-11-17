# 1D: test1(cisapride) (BCL 550 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl550_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 191.7 ms after the stimulus, dV/dt_max 242 mV/ms, APD30/50/80/90 241.9, 270.6, 293.8, 301.5 ms. 0D cell: activation 0.9 ms, APD90 302.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 236.4, 64.32, 35.3, 28.25, 12.8 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 693 | C_Na +0.91, D -0.40 | 0.498 |
| v1 | 306 | D +0.91, C_Na +0.40 | 0.149 |
| v2 | 132 | C_CaL -0.90, C_NaK +0.26, C_to +0.25 | 1.278 |
| v3 | 70.7 | C_K1 +0.65, C_NaCa -0.61, C_NaK +0.33 | 0.371 |
| v4 | 49.2 | C_to +0.80, C_Ks -0.42, C_K1 +0.28 | 0.384 |
| v5 | 28.6 | C_Ks +0.75, C_to +0.42, C_pK -0.32 | 0.399 |
| v6 | 20.5 | C_pK +0.55, C_NaK +0.49, C_K1 -0.44 | 0.176 |
| v7 | 15.7 | C_pK +0.59, C_NaCa +0.54, C_K1 +0.45 | 0.061 |
| v8 | 5.63 | C_NaK -0.53, C_NaCa -0.48, C_Kr +0.46 | 0.104 |
| v9 | 3.49 | C_Kr -0.76, C_Ks +0.41, C_NaK -0.34 | 0.037 |
| v10 | 1.8 | C_bCa +0.80, C_pCa +0.38, C_bNa +0.28 | 0.039 |
| v11 | 0.0841 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.055 |
| v12 | 0.00802 | C_bNa +0.94, C_bCa -0.33 | 0.018 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.96 | 0.94 |
| C_CaL | 0.95 | 0.94 |
| C_Ks | 0.88 | 0.88 |
| C_pK | 0.39 | 0.39 |
| C_NaK | 0.50 | 0.38 |
| C_Kr | 0.25 | 0.21 |
| C_NaCa | 0.64 | 0.19 |
| C_K1 | 0.71 | 0.30 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 602 | C_Na +1.00 | 0.529 | 0.528 |
| v1 | 144 | C_CaL +0.78, C_to -0.55, C_NaK -0.20 | 1.105 | 1.057 |
| v2 | 79 | C_to -0.63, C_NaK +0.40, C_NaCa -0.37 | 0.727 | 0.701 |
| v3 | 63.2 | C_K1 -0.63, C_NaCa +0.50, C_to -0.44 | 0.348 | 0.342 |
| v4 | 28.6 | C_Ks -0.79, C_pK +0.50, C_Kr -0.20 | 0.408 | 0.413 |
| v5 | 17.1 | C_K1 -0.64, C_NaCa -0.59, C_NaK +0.30 | 0.135 | 0.132 |
| v6 | 11.1 | C_pK -0.78, C_CaL -0.40, C_Ks -0.27 | 0.065 | 0.067 |
| v7 | 5.61 | C_NaK +0.65, C_NaCa +0.50, C_bCa -0.37 | 0.105 | 0.110 |
| v8 | 4.14 | C_Kr -0.80, C_Ks +0.38, C_NaK -0.32 | 0.027 | 0.034 |
| v9 | 1.05 | C_bCa -0.78, C_pCa -0.35, C_NaK -0.33 | 0.041 | 0.037 |
| v10 | 0.145 | C_pCa +0.93, C_bCa -0.27, C_NaK -0.20 | 0.051 | 0.055 |
| v11 | 0.00901 | C_bNa +0.94, C_bCa -0.34 | 0.013 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.96 | 0.86 | 0.96 | 0.86 |
| C_CaL | 0.89 | 0.84 | 0.89 | 0.84 |
| C_Ks | 0.88 | 0.85 | 0.88 | 0.85 |
| C_pK | 0.56 | 0.54 | 0.56 | 0.54 |
| C_NaK | 0.45 | 0.45 | 0.45 | 0.45 |
| C_Kr | 0.25 | 0.24 | 0.25 | 0.24 |
| C_NaCa | 0.63 | 0.39 | 0.63 | 0.39 |
| C_K1 | 0.72 | 0.34 | 0.72 | 0.34 |
| C_bCa | 0.12 | 0.09 | 0.12 | 0.09 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.04 | 0.03 | 0.04 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

