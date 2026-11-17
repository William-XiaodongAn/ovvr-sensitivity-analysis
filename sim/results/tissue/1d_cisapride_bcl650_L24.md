# 1D: test1(cisapride) (BCL 650 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl650_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 187.1 ms after the stimulus, dV/dt_max 259 mV/ms, APD30/50/80/90 251.4, 280.5, 303.7, 311.3 ms. 0D cell: activation 0.9 ms, APD90 312.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 237.7, 68.74, 36.59, 27.64, 14.31 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 718 | C_Na +0.92, D -0.39 | 0.488 |
| v1 | 318 | D +0.92, C_Na +0.39 | 0.143 |
| v2 | 143 | C_CaL -0.90, C_to +0.27, C_NaK +0.23 | 1.254 |
| v3 | 68 | C_K1 +0.61, C_NaCa -0.55, C_NaK +0.36 | 0.399 |
| v4 | 53.9 | C_to +0.77, C_K1 +0.38, C_Ks -0.37 | 0.359 |
| v5 | 31.4 | C_Ks +0.78, C_pK -0.41, C_to +0.35 | 0.477 |
| v6 | 21.6 | C_pK +0.62, C_NaK +0.49, C_K1 -0.36 | 0.154 |
| v7 | 16.2 | C_NaCa +0.58, C_K1 +0.51, C_pK +0.48 | 0.117 |
| v8 | 6.02 | C_NaK -0.57, C_NaCa -0.52, C_bCa +0.34 | 0.086 |
| v9 | 3.72 | C_Kr +0.84, C_Ks -0.36, C_NaK +0.26 | 0.029 |
| v10 | 1.88 | C_bCa -0.79, C_pCa -0.38, C_NaK -0.30 | 0.043 |
| v11 | 0.0804 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.22 | 0.052 |
| v12 | 0.00835 | C_bNa +0.94, C_bCa -0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.54 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.90 | 0.82 |
| C_pK | 0.48 | 0.44 |
| C_NaK | 0.47 | 0.45 |
| C_Kr | 0.24 | 0.24 |
| C_NaCa | 0.61 | 0.56 |
| C_K1 | 0.72 | 0.62 |
| C_bCa | 0.12 | 0.12 |
| C_pCa | 0.08 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 628 | C_Na +1.00 | 0.524 | 0.515 |
| v1 | 154 | C_CaL +0.79, C_to -0.54, C_NaK -0.18 | 1.094 | 1.049 |
| v2 | 81.8 | C_to -0.71, C_NaK +0.37, C_Ks +0.34 | 0.707 | 0.676 |
| v3 | 61.9 | C_K1 -0.70, C_NaCa +0.55, C_to -0.30 | 0.232 | 0.223 |
| v4 | 32 | C_Ks -0.78, C_pK +0.54, C_to -0.17 | 0.482 | 0.487 |
| v5 | 16.9 | C_K1 -0.62, C_NaCa -0.59, C_NaK +0.34 | 0.143 | 0.152 |
| v6 | 12.2 | C_pK -0.75, C_CaL -0.42, C_Ks -0.31 | 0.044 | 0.047 |
| v7 | 6.09 | C_NaK +0.66, C_NaCa +0.53, C_bCa -0.37 | 0.105 | 0.098 |
| v8 | 4.25 | C_Kr -0.85, C_Ks +0.33, C_NaK -0.24 | 0.021 | 0.024 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.36, C_pCa -0.35 | 0.041 | 0.041 |
| v10 | 0.147 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.049 | 0.049 |
| v11 | 0.00947 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.094 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.41 | 0.41 | 0.41 | 0.41 |
| C_Kr | 0.20 | 0.20 | 0.20 | 0.20 |
| C_NaCa | 0.26 | 0.26 | 0.26 | 0.26 |
| C_K1 | 0.21 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

