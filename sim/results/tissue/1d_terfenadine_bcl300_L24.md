# 1D: Terfenadine I (BCL 300 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_terfenadine_bcl300_L24.npz), 20 beats, beat 21; A has 9750 rows.

Measured cell: activation 255.4 ms after the stimulus, dV/dt_max 103 mV/ms, APD30/50/80/90 174.9, 198.2, 218.4, 225.5 ms. 0D cell: activation 1.0 ms, APD90 227.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 181.4, 41.77, 35.19, 18.09, 8.878 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 485 | C_Na +0.87, D -0.49 | 0.611 |
| v1 | 200 | D +0.87, C_Na +0.49 | 0.262 |
| v2 | 93.8 | C_CaL -0.68, C_K1 +0.42, C_NaK +0.39 | inf |
| v3 | 79.7 | C_K1 +0.62, C_CaL +0.61, C_NaCa -0.46 | 0.489 |
| v4 | 27.6 | C_Ks -0.72, C_NaK -0.44, C_CaL -0.34 | 0.359 |
| v5 | 19.6 | C_NaCa -0.69, C_K1 -0.52, C_Kr -0.36 | 0.338 |
| v6 | 13.2 | C_to +0.95, C_NaK +0.22, C_CaL +0.20 | 0.033 |
| v7 | 7.01 | C_pK +0.58, C_NaK +0.50, C_Kr -0.40 | 0.122 |
| v8 | 4.11 | C_Kr +0.81, C_Ks -0.44, C_pK +0.24 | 0.075 |
| v9 | 1.54 | C_pK -0.65, C_NaK +0.45, C_bCa -0.43 | 0.144 |
| v10 | 0.796 | C_bCa +0.76, C_pK -0.41, C_pCa +0.35 | 0.053 |
| v11 | 0.0431 | C_pCa -0.91, C_bCa +0.30, C_NaK +0.21 | 0.099 |
| v12 | 0.00759 | C_bNa -0.94, C_bCa +0.34 | 0.024 |

S (δ = 0.25) = [6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 1.00 | 0.87 |
| C_to | 0.25 | 0.11 |
| C_CaL | 0.98 | 0.91 |
| C_Ks | 0.81 | 0.23 |
| C_pK | 0.08 | 0.05 |
| C_NaK | 0.61 | 0.39 |
| C_Kr | 0.43 | 0.19 |
| C_NaCa | 0.91 | 0.58 |
| C_K1 | 0.96 | 0.75 |
| C_bCa | 0.15 | 0.09 |
| C_pCa | 0.11 | 0.06 |
| C_bNa | 0.05 | 0.03 |
| D | 1.00 | 0.49 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 393 | C_Na +1.00 | 0.539 | 0.697 |
| v1 | 93.4 | C_CaL -0.71, C_NaK +0.36, C_K1 +0.33 | inf | inf |
| v2 | 78.7 | C_K1 -0.67, C_NaCa +0.48, C_CaL -0.45 | 0.446 | 0.622 |
| v3 | 40.4 | C_to -0.74, C_Ks +0.50, C_NaK +0.33 | 0.522 | 0.551 |
| v4 | 19.9 | C_NaCa +0.68, C_K1 +0.45, C_Ks +0.39 | 0.279 | 0.314 |
| v5 | 14.5 | C_Ks -0.53, C_to -0.50, C_CaL -0.46 | 0.159 | 0.206 |
| v6 | 5.11 | C_Kr -0.66, C_NaK +0.55, C_NaCa +0.31 | 0.068 | 0.090 |
| v7 | 4.44 | C_Kr +0.57, C_NaK +0.47, C_pK +0.44 | 0.051 | 0.040 |
| v8 | 2.13 | C_pK -0.84, C_NaK +0.38, C_Ks -0.30 | 0.090 | 0.131 |
| v9 | 0.922 | C_bCa -0.88, C_pCa -0.31, C_bNa -0.31 | 0.095 | 0.109 |
| v10 | 0.0584 | C_pCa +0.93, C_bCa -0.25, C_NaK -0.19 | 0.080 | 0.095 |
| v11 | 0.00617 | C_bNa -0.93, C_bCa +0.36 | 0.022 | 0.028 |
| v12 | -0 | D +1.00 | 0.000 | 0.094 |

0D cell: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.85 | 0.85 | 0.85 | 0.85 |
| C_CaL | 0.85 | 0.84 | 0.85 | 0.84 |
| C_Ks | 0.67 | 0.55 | 0.67 | 0.55 |
| C_pK | 0.09 | 0.07 | 0.09 | 0.07 |
| C_NaK | 0.51 | 0.50 | 0.51 | 0.50 |
| C_Kr | 0.44 | 0.21 | 0.44 | 0.21 |
| C_NaCa | 0.88 | 0.56 | 0.88 | 0.56 |
| C_K1 | 0.91 | 0.80 | 0.91 | 0.80 |
| C_bCa | 0.15 | 0.10 | 0.15 | 0.10 |
| C_pCa | 0.09 | 0.09 | 0.09 | 0.09 |
| C_bNa | 0.05 | 0.04 | 0.05 | 0.04 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

