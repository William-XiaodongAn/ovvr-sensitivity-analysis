# 1D: Mexiletine I (BCL 725 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl725_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 195.9 ms after the stimulus, dV/dt_max 231 mV/ms, APD30/50/80/90 258.1, 284.3, 303.7, 309.8 ms. 0D cell: activation 1.0 ms, APD90 312.1 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 256.3, 66.3, 33.67, 24.67, 12.76 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 682 | C_Na +0.91, D -0.41 | 0.504 |
| v1 | 301 | D +0.91, C_Na +0.41 | 0.163 |
| v2 | 138 | C_CaL -0.91, C_to +0.25, C_NaK +0.22 | 1.368 |
| v3 | 61.4 | C_K1 +0.58, C_NaCa -0.49, C_NaK +0.37 | 0.391 |
| v4 | 48.7 | C_to +0.79, C_K1 +0.40, C_Ks -0.26 | 0.314 |
| v5 | 28.2 | C_Ks +0.73, C_Kr +0.38, C_pK -0.35 | 0.529 |
| v6 | 22 | C_pK +0.63, C_NaK +0.47, C_K1 -0.35 | 0.162 |
| v7 | 17.6 | C_NaCa +0.55, C_pK +0.51, C_Kr +0.44 | 0.086 |
| v8 | 6.47 | C_Kr +0.63, C_NaCa -0.49, C_K1 -0.41 | 0.091 |
| v9 | 4.21 | C_Ks +0.56, C_NaK -0.47, C_Kr -0.41 | 0.047 |
| v10 | 1.82 | C_bCa +0.78, C_pCa +0.38, C_NaK +0.35 | 0.058 |
| v11 | 0.07 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.059 |
| v12 | 0.00856 | C_bNa -0.94, C_bCa +0.33 | 0.017 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.94 | 0.52 |
| C_CaL | 0.94 | 0.93 |
| C_Ks | 0.80 | 0.76 |
| C_pK | 0.45 | 0.40 |
| C_NaK | 0.47 | 0.46 |
| C_Kr | 0.48 | 0.48 |
| C_NaCa | 0.60 | 0.54 |
| C_K1 | 0.72 | 0.60 |
| C_bCa | 0.13 | 0.13 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 588 | C_Na +1.00 | 0.512 | 0.534 |
| v1 | 148 | C_CaL +0.80, C_to -0.53, C_NaK -0.18 | 1.217 | 1.171 |
| v2 | 75.3 | C_to -0.73, C_NaK +0.37, C_CaL -0.29 | 0.700 | 0.672 |
| v3 | 55.2 | C_K1 -0.70, C_NaCa +0.51, C_to -0.31 | 0.202 | 0.201 |
| v4 | 28.5 | C_Ks -0.72, C_pK +0.54, C_Kr -0.36 | 0.521 | 0.528 |
| v5 | 17.9 | C_NaCa -0.58, C_K1 -0.50, C_Kr -0.41 | 0.123 | 0.131 |
| v6 | 11 | C_pK -0.66, C_CaL -0.41, C_Kr -0.38 | 0.073 | 0.080 |
| v7 | 6.29 | C_Kr -0.55, C_NaCa +0.47, C_NaK +0.41 | 0.091 | 0.082 |
| v8 | 4.84 | C_Ks +0.54, C_NaK -0.54, C_Kr -0.39 | 0.046 | 0.059 |
| v9 | 1.14 | C_bCa -0.78, C_NaK -0.39, C_pCa -0.36 | 0.055 | 0.059 |
| v10 | 0.141 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.052 | 0.056 |
| v11 | 0.00916 | C_bNa +0.94, C_bCa -0.34 | 0.015 | 0.016 |
| v12 | -0 | D +1.00 | 0.000 | 0.095 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.91 | 0.91 |
| C_CaL | 0.86 | 0.86 | 0.86 | 0.86 |
| C_Ks | 0.77 | 0.77 | 0.77 | 0.77 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.41 | 0.41 | 0.41 | 0.41 |
| C_Kr | 0.42 | 0.42 | 0.42 | 0.42 |
| C_NaCa | 0.30 | 0.30 | 0.30 | 0.30 |
| C_K1 | 0.21 | 0.21 | 0.21 | 0.21 |
| C_bCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.03 | 0.03 | 0.03 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

