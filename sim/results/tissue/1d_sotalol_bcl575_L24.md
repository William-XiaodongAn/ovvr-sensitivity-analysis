# 1D: Sotalol I (BCL 575 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl575_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 185.4 ms after the stimulus, dV/dt_max 269 mV/ms, APD30/50/80/90 230.0, 255.7, 276.2, 282.7 ms. 0D cell: activation 0.9 ms, APD90 284.4 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244, 60, 32.05, 24.67, 11 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 738 | C_Na +0.92, D -0.40 | 0.486 |
| v1 | 325 | D +0.92, C_Na +0.40 | 0.133 |
| v2 | 117 | C_CaL -0.88, C_to +0.34, C_NaK +0.24 | 1.200 |
| v3 | 61.4 | C_K1 +0.64, C_NaCa -0.52, C_NaK +0.37 | 0.384 |
| v4 | 46.1 | C_to +0.77, C_K1 +0.37, C_Ks -0.36 | 0.408 |
| v5 | 24.2 | C_Ks +0.75, C_to +0.35, C_Kr +0.32 | 0.405 |
| v6 | 19 | C_K1 +0.57, C_NaCa +0.49, C_NaK -0.46 | 0.155 |
| v7 | 13.5 | C_pK -0.78, C_NaCa -0.36, C_NaK -0.27 | 0.050 |
| v8 | 4.93 | C_Kr +0.61, C_NaCa -0.49, C_NaK -0.42 | 0.080 |
| v9 | 3.4 | C_Kr -0.57, C_Ks +0.50, C_NaK -0.43 | 0.035 |
| v10 | 1.8 | C_bCa +0.81, C_pCa +0.36, C_bNa +0.28 | 0.043 |
| v11 | 0.0734 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.22 | 0.052 |
| v12 | 0.00801 | C_bNa -0.94, C_bCa +0.34 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.95 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.86 | 0.86 |
| C_pK | 0.38 | 0.38 |
| C_NaK | 0.49 | 0.49 |
| C_Kr | 0.38 | 0.38 |
| C_NaCa | 0.59 | 0.59 |
| C_K1 | 0.75 | 0.75 |
| C_bCa | 0.14 | 0.14 |
| C_pCa | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 |
| D | 0.40 | 0.40 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 643 | C_Na +1.00 | 0.554 | 0.516 |
| v1 | 134 | C_CaL +0.71, C_to -0.66, C_NaK -0.16 | 0.966 | 0.912 |
| v2 | 71.7 | C_to -0.61, C_NaK +0.42, C_CaL -0.39 | 0.793 | 0.753 |
| v3 | 55.2 | C_K1 -0.70, C_NaCa +0.47, C_to -0.33 | 0.326 | 0.315 |
| v4 | 24.6 | C_Ks -0.79, C_pK +0.40, C_Kr -0.33 | 0.408 | 0.423 |
| v5 | 17.7 | C_NaCa -0.58, C_K1 -0.57, C_NaK +0.34 | 0.105 | 0.116 |
| v6 | 12.2 | C_pK -0.83, C_CaL -0.38, C_NaK -0.24 | 0.055 | 0.060 |
| v7 | 5.02 | C_Kr -0.70, C_NaCa +0.44, C_NaK +0.35 | 0.097 | 0.079 |
| v8 | 3.97 | C_NaK -0.57, C_Kr -0.47, C_Ks +0.44 | 0.044 | 0.053 |
| v9 | 1.23 | C_bCa -0.78, C_NaK -0.37, C_pCa -0.35 | 0.047 | 0.045 |
| v10 | 0.153 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.21 | 0.048 | 0.044 |
| v11 | 0.00867 | C_bNa +0.94, C_bCa -0.35 | 0.014 | 0.017 |
| v12 | -0 | D +1.00 | 0.000 | 0.083 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.98 | 0.92 | 0.98 | 0.92 |
| C_CaL | 0.90 | 0.84 | 0.90 | 0.84 |
| C_Ks | 0.86 | 0.85 | 0.86 | 0.85 |
| C_pK | 0.45 | 0.44 | 0.45 | 0.44 |
| C_NaK | 0.45 | 0.45 | 0.45 | 0.45 |
| C_Kr | 0.38 | 0.37 | 0.38 | 0.37 |
| C_NaCa | 0.59 | 0.34 | 0.59 | 0.34 |
| C_K1 | 0.76 | 0.28 | 0.76 | 0.28 |
| C_bCa | 0.15 | 0.10 | 0.15 | 0.10 |
| C_pCa | 0.08 | 0.08 | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

