# 1D: Chloropromazine I (BCL 800 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl800_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 183.8 ms after the stimulus, dV/dt_max 274 mV/ms, APD30/50/80/90 247.3, 271.8, 290.5, 296.7 ms. 0D cell: activation 0.9 ms, APD90 297.9 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 241.1, 73.06, 37.39, 26.36, 14.52 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 739 | C_Na +0.92, D -0.39 | 0.485 |
| v1 | 329 | D +0.92, C_Na +0.39 | 0.152 |
| v2 | 153 | C_CaL -0.91, C_to +0.29, C_NaK +0.20 | 1.287 |
| v3 | 66.5 | C_to -0.55, C_K1 +0.46, C_NaCa -0.42 | 0.459 |
| v4 | 55.7 | C_to +0.66, C_K1 +0.52, C_NaCa -0.41 | 0.278 |
| v5 | 31.9 | C_Ks +0.75, C_pK -0.43, C_Kr +0.32 | 0.543 |
| v6 | 21.2 | C_pK +0.63, C_NaK +0.49, C_CaL +0.34 | 0.108 |
| v7 | 18.3 | C_NaCa +0.54, C_Kr +0.49, C_pK +0.44 | 0.096 |
| v8 | 6.83 | C_Kr -0.55, C_NaCa +0.53, C_K1 +0.42 | 0.084 |
| v9 | 5.04 | C_Kr -0.52, C_Ks +0.50, C_NaK -0.45 | 0.050 |
| v10 | 1.84 | C_bCa +0.79, C_pCa +0.38, C_NaK +0.34 | 0.057 |
| v11 | 0.0699 | C_pCa -0.92, C_bCa +0.30, C_NaK +0.22 | 0.050 |
| v12 | 0.0104 | C_bNa -0.94, C_bCa +0.33 | 0.017 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.94 | 0.68 |
| C_CaL | 0.94 | 0.92 |
| C_Ks | 0.85 | 0.81 |
| C_pK | 0.50 | 0.47 |
| C_NaK | 0.43 | 0.43 |
| C_Kr | 0.44 | 0.43 |
| C_NaCa | 0.61 | 0.46 |
| C_K1 | 0.70 | 0.47 |
| C_bCa | 0.13 | 0.11 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 647 | C_Na +1.00 | 0.517 | 0.508 |
| v1 | 163 | C_CaL +0.80, C_to -0.53, C_NaK -0.16 | 1.161 | 1.117 |
| v2 | 83.6 | C_to -0.76, C_NaK +0.33, C_CaL -0.33 | 0.693 | 0.655 |
| v3 | 59 | C_K1 -0.69, C_NaCa +0.56, C_to -0.24 | 0.163 | 0.148 |
| v4 | 32.5 | C_Ks -0.75, C_pK +0.54, C_Kr -0.30 | 0.531 | 0.541 |
| v5 | 18.4 | C_NaCa -0.55, C_K1 -0.49, C_Kr -0.47 | 0.108 | 0.128 |
| v6 | 12.8 | C_pK -0.68, C_CaL -0.41, C_K1 +0.29 | 0.050 | 0.062 |
| v7 | 6.9 | C_Kr -0.55, C_NaCa +0.49, C_NaK +0.41 | 0.096 | 0.083 |
| v8 | 5.71 | C_NaK -0.53, C_Ks +0.47, C_Kr -0.47 | 0.049 | 0.061 |
| v9 | 1.09 | C_bCa -0.79, C_NaK -0.40, C_pCa -0.34 | 0.048 | 0.054 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.20 | 0.047 | 0.051 |
| v11 | 0.0109 | C_bNa -0.94, C_bCa +0.34 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.087 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.82 | 0.82 | 0.82 | 0.82 |
| C_pK | 0.59 | 0.59 | 0.59 | 0.59 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.35 | 0.35 | 0.35 | 0.35 |
| C_NaCa | 0.22 | 0.22 | 0.22 | 0.22 |
| C_K1 | 0.16 | 0.16 | 0.16 | 0.16 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

