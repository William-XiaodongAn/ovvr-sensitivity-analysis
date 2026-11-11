# 1D: Mexiletine I (BCL 875 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 193.6 ms after the stimulus, dV/dt_max 238 mV/ms, APD30/50/80/90 264.8, 291.0, 310.1, 316.1 ms. 0D cell: activation 1.0 ms, APD90 317.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 262.8, 69.3, 34.59, 23.45, 13.63 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 695 | C_Na +0.91, D -0.41 | 0.498 |
| v1 | 308 | D +0.91, C_Na +0.41 | 0.165 |
| v2 | 145 | C_CaL -0.91, C_to +0.27, C_NaK +0.20 | 1.288 |
| v3 | 60 | C_to -0.59, C_K1 +0.44, C_NaK +0.37 | 0.473 |
| v4 | 50.1 | C_to +0.63, C_K1 +0.58, C_NaCa -0.37 | 0.195 |
| v5 | 29.8 | C_Ks +0.75, C_pK -0.43, C_Kr +0.33 | 0.589 |
| v6 | 22.5 | C_pK +0.68, C_NaK +0.43, C_to +0.35 | 0.103 |
| v7 | 17.7 | C_NaCa +0.59, C_Kr +0.45, C_K1 +0.41 | 0.131 |
| v8 | 6.22 | C_Kr +0.68, C_NaCa -0.46, C_K1 -0.41 | 0.066 |
| v9 | 4.19 | C_NaK -0.53, C_Ks +0.50, C_NaCa -0.37 | 0.054 |
| v10 | 1.78 | C_bCa +0.78, C_pCa +0.37, C_NaK +0.37 | 0.072 |
| v11 | 0.0671 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.23 | 0.061 |
| v12 | 0.00798 | C_bNa -0.94, C_bCa +0.34 | 0.026 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.69 | 0.69 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.81 | 0.81 |
| C_pK | 0.48 | 0.48 |
| C_NaK | 0.44 | 0.44 |
| C_Kr | 0.44 | 0.44 |
| C_NaCa | 0.40 | 0.40 |
| C_K1 | 0.47 | 0.47 |
| C_bCa | 0.11 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 603 | C_Na +1.00 | 0.504 | 0.527 |
| v1 | 155 | C_CaL +0.81, C_to -0.52, C_pK -0.17 | 1.193 | 1.144 |
| v2 | 77.4 | C_to -0.76, C_NaK +0.33, C_CaL -0.32 | 0.695 | 0.648 |
| v3 | 52.5 | C_K1 -0.74, C_NaCa +0.49, C_Kr -0.24 | 0.138 | 0.147 |
| v4 | 30.5 | C_Ks -0.73, C_pK +0.56, C_Kr -0.30 | 0.574 | 0.571 |
| v5 | 17.8 | C_NaCa -0.60, C_K1 -0.45, C_Kr -0.43 | 0.120 | 0.142 |
| v6 | 11.4 | C_pK -0.64, C_CaL -0.42, C_Kr -0.35 | 0.064 | 0.060 |
| v7 | 6.13 | C_Kr -0.65, C_NaCa +0.39, C_K1 +0.35 | 0.077 | 0.057 |
| v8 | 4.68 | C_NaK -0.61, C_Ks +0.44, C_NaCa -0.43 | 0.073 | 0.085 |
| v9 | 1.1 | C_bCa -0.77, C_NaK -0.42, C_pCa -0.35 | 0.056 | 0.073 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.052 | 0.063 |
| v11 | 0.00876 | C_bNa -0.94, C_bCa +0.35 | 0.016 | 0.025 |
| v12 | -0 | D +1.00 | 0.000 | 0.069 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.79 | 0.79 | 0.79 | 0.79 |
| C_pK | 0.63 | 0.63 | 0.63 | 0.63 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.36 | 0.36 | 0.36 | 0.36 |
| C_NaCa | 0.23 | 0.23 | 0.23 | 0.23 |
| C_K1 | 0.18 | 0.18 | 0.18 | 0.18 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

