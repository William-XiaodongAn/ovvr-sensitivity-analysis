# 1D: Sotalol I (BCL 625 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_sotalol_bcl625_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.0 ms after the stimulus, dV/dt_max 276 mV/ms, APD30/50/80/90 234.5, 260.3, 280.7, 287.2 ms. 0D cell: activation 0.9 ms, APD90 288.7 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 245, 61.74, 32.6, 24.44, 11.48 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 747 | C_Na +0.92, D -0.39 | 0.485 |
| v1 | 330 | D +0.92, C_Na +0.39 | 0.135 |
| v2 | 121 | C_CaL -0.88, C_to +0.35, C_NaK +0.23 | 1.190 |
| v3 | 60.6 | C_K1 +0.62, C_NaCa -0.48, C_NaK +0.39 | 0.423 |
| v4 | 47.7 | C_to +0.74, C_K1 +0.43, C_Ks -0.34 | 0.394 |
| v5 | 25.2 | C_Ks +0.76, C_pK -0.35, C_to +0.33 | 0.440 |
| v6 | 18.9 | C_K1 -0.56, C_NaCa -0.48, C_NaK +0.47 | 0.150 |
| v7 | 14.1 | C_pK +0.77, C_NaCa +0.37, C_CaL +0.27 | 0.046 |
| v8 | 4.96 | C_Kr +0.59, C_NaCa -0.51, C_NaK -0.44 | 0.079 |
| v9 | 3.55 | C_Kr -0.60, C_Ks +0.49, C_NaK -0.42 | 0.035 |
| v10 | 1.83 | C_bCa +0.80, C_pCa +0.36, C_NaK +0.29 | 0.051 |
| v11 | 0.0747 | C_pCa +0.92, C_bCa -0.28, C_NaK -0.22 | 0.050 |
| v12 | 0.00819 | C_bNa -0.94, C_bCa +0.34 | 0.015 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.95 | 0.95 |
| C_CaL | 0.94 | 0.94 |
| C_Ks | 0.87 | 0.87 |
| C_pK | 0.41 | 0.41 |
| C_NaK | 0.48 | 0.48 |
| C_Kr | 0.36 | 0.36 |
| C_NaCa | 0.57 | 0.57 |
| C_K1 | 0.75 | 0.75 |
| C_bCa | 0.15 | 0.15 |
| C_pCa | 0.08 | 0.08 |
| C_bNa | 0.05 | 0.05 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 652 | C_Na +1.00 | 0.552 | 0.511 |
| v1 | 138 | C_CaL +0.72, C_to -0.66, C_NaK -0.15 | 0.972 | 0.916 |
| v2 | 72.9 | C_to -0.64, C_CaL -0.41, C_NaK +0.40 | 0.786 | 0.756 |
| v3 | 54.7 | C_K1 -0.73, C_NaCa +0.49, C_CaL -0.29 | 0.268 | 0.255 |
| v4 | 25.7 | C_Ks -0.79, C_pK +0.43, C_Kr -0.30 | 0.443 | 0.455 |
| v5 | 17.6 | C_NaCa -0.60, C_K1 -0.57, C_NaK +0.34 | 0.112 | 0.125 |
| v6 | 12.7 | C_pK -0.81, C_CaL -0.39, C_NaK -0.23 | 0.049 | 0.052 |
| v7 | 5.06 | C_Kr -0.69, C_NaCa +0.45, C_NaK +0.36 | 0.091 | 0.079 |
| v8 | 4.1 | C_NaK -0.56, C_Kr -0.49, C_Ks +0.43 | 0.044 | 0.053 |
| v9 | 1.25 | C_bCa -0.78, C_NaK -0.38, C_pCa -0.35 | 0.048 | 0.048 |
| v10 | 0.154 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.21 | 0.047 | 0.047 |
| v11 | 0.00888 | C_bNa +0.94, C_bCa -0.35 | 0.014 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.078 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.98 | 0.93 | 0.98 | 0.93 |
| C_CaL | 0.90 | 0.85 | 0.90 | 0.85 |
| C_Ks | 0.86 | 0.86 | 0.86 | 0.86 |
| C_pK | 0.48 | 0.47 | 0.48 | 0.47 |
| C_NaK | 0.45 | 0.43 | 0.45 | 0.43 |
| C_Kr | 0.36 | 0.34 | 0.36 | 0.34 |
| C_NaCa | 0.57 | 0.29 | 0.57 | 0.29 |
| C_K1 | 0.76 | 0.23 | 0.76 | 0.23 |
| C_bCa | 0.15 | 0.09 | 0.15 | 0.09 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.05 | 0.03 | 0.05 | 0.03 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

