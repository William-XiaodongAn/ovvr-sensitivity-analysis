# 1D: Chloropromazine I (BCL 525 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl525_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 192.7 ms after the stimulus, dV/dt_max 237 mV/ms, APD30/50/80/90 225.7, 249.6, 268.7, 275.3 ms. 0D cell: activation 0.9 ms, APD90 277.2 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 233.9, 64, 35.14, 28.37, 11.69 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 688 | C_Na +0.91, D -0.41 | 0.496 |
| v1 | 304 | D +0.91, C_Na +0.41 | 0.150 |
| v2 | 132 | C_CaL -0.91, C_NaK +0.26, C_to +0.25 | 1.406 |
| v3 | 73.5 | C_NaCa -0.64, C_K1 +0.61, C_NaK +0.32 | 0.313 |
| v4 | 46.9 | C_to -0.84, C_Ks +0.36, C_K1 -0.23 | 0.391 |
| v5 | 26.6 | C_Ks -0.67, C_Kr -0.46, C_to -0.39 | 0.377 |
| v6 | 20.3 | C_NaK -0.55, C_K1 +0.52, C_Kr +0.34 | 0.148 |
| v7 | 15.8 | C_pK -0.75, C_NaCa -0.39, C_Kr -0.28 | 0.053 |
| v8 | 7.12 | C_Kr +0.55, C_NaCa -0.48, C_K1 -0.45 | 0.118 |
| v9 | 4.02 | C_Ks +0.58, C_Kr -0.45, C_pK +0.42 | 0.039 |
| v10 | 1.78 | C_bCa +0.81, C_pCa +0.37, C_bNa +0.28 | 0.040 |
| v11 | 0.0795 | C_pCa +0.92, C_bCa -0.31, C_NaK -0.21 | 0.057 |
| v12 | 0.00971 | C_bNa +0.94, C_bCa -0.33 | 0.017 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 3, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.97 | 0.95 |
| C_CaL | 0.96 | 0.95 |
| C_Ks | 0.77 | 0.77 |
| C_pK | 0.29 | 0.29 |
| C_NaK | 0.49 | 0.37 |
| C_Kr | 0.53 | 0.48 |
| C_NaCa | 0.70 | 0.28 |
| C_K1 | 0.66 | 0.24 |
| C_bCa | 0.12 | 0.04 |
| C_pCa | 0.08 | 0.06 |
| C_bNa | 0.04 | 0.01 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 594 | C_Na +1.00 | 0.522 | 0.527 |
| v1 | 143 | C_CaL +0.79, C_to -0.55, C_NaK -0.20 | 1.227 | 1.193 |
| v2 | 78.6 | C_to -0.55, C_NaCa -0.46, C_K1 +0.41 | 0.695 | 0.670 |
| v3 | 63.4 | C_to -0.56, C_K1 -0.52, C_NaCa +0.47 | 0.462 | 0.451 |
| v4 | 26.1 | C_Ks -0.69, C_Kr -0.49, C_pK +0.41 | 0.368 | 0.376 |
| v5 | 18.1 | C_K1 -0.57, C_NaCa -0.48, C_Kr -0.36 | 0.068 | 0.070 |
| v6 | 10.5 | C_pK -0.75, C_CaL -0.36, C_Kr -0.36 | 0.091 | 0.099 |
| v7 | 7.01 | C_NaK +0.51, C_NaCa +0.49, C_Kr -0.46 | 0.113 | 0.104 |
| v8 | 4.95 | C_Ks +0.56, C_NaK -0.48, C_Kr -0.46 | 0.037 | 0.055 |
| v9 | 1.06 | C_bCa -0.81, C_pCa -0.36, C_NaK -0.33 | 0.044 | 0.044 |
| v10 | 0.144 | C_pCa +0.93, C_bCa -0.28, C_NaK -0.20 | 0.052 | 0.055 |
| v11 | 0.00984 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.018 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.97 | 0.95 | 0.97 | 0.97 |
| C_CaL | 0.90 | 0.89 | 0.90 | 0.90 |
| C_Ks | 0.76 | 0.33 | 0.76 | 0.76 |
| C_pK | 0.46 | 0.20 | 0.46 | 0.46 |
| C_NaK | 0.46 | 0.46 | 0.46 | 0.46 |
| C_Kr | 0.55 | 0.26 | 0.55 | 0.55 |
| C_NaCa | 0.69 | 0.65 | 0.69 | 0.69 |
| C_K1 | 0.66 | 0.66 | 0.66 | 0.66 |
| C_bCa | 0.13 | 0.12 | 0.13 | 0.13 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

