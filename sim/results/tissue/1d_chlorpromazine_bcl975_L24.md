# 1D: Chloropromazine I (BCL 975 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl975_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 181.5 ms after the stimulus, dV/dt_max 286 mV/ms, APD30/50/80/90 252.5, 277.0, 295.3, 301.2 ms. 0D cell: activation 0.9 ms, APD90 301.8 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 246.3, 75.74, 38.46, 24.42, 15.51 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 756 | C_Na +0.92, D -0.38 | 0.483 |
| v1 | 337 | D +0.92, C_Na +0.38 | 0.145 |
| v2 | 159 | C_CaL -0.90, C_to +0.31, C_NaK +0.18 | 1.195 |
| v3 | 67.1 | C_to -0.75, C_Ks +0.37, C_NaK +0.32 | 0.520 |
| v4 | 53.8 | C_K1 +0.67, C_NaCa -0.49, C_to +0.40 | 0.130 |
| v5 | 33.9 | C_Ks +0.76, C_pK -0.49, C_Kr +0.26 | 0.578 |
| v6 | 21.1 | C_pK +0.68, C_NaK +0.41, C_CaL +0.36 | 0.064 |
| v7 | 18.4 | C_NaCa +0.57, C_Kr +0.49, C_K1 +0.43 | 0.117 |
| v8 | 6.35 | C_Kr -0.66, C_NaCa +0.47, C_K1 +0.44 | 0.067 |
| v9 | 4.84 | C_NaK -0.56, C_Ks +0.44, C_Kr -0.37 | 0.056 |
| v10 | 1.75 | C_bCa +0.79, C_NaK +0.37, C_pCa +0.37 | 0.052 |
| v11 | 0.0721 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.049 |
| v12 | 0.00936 | C_bNa -0.94, C_bCa +0.34 | 0.016 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.84 | 0.84 |
| C_CaL | 0.91 | 0.91 |
| C_Ks | 0.85 | 0.85 |
| C_pK | 0.55 | 0.55 |
| C_NaK | 0.37 | 0.37 |
| C_Kr | 0.36 | 0.36 |
| C_NaCa | 0.27 | 0.27 |
| C_K1 | 0.28 | 0.28 |
| C_bCa | 0.08 | 0.08 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 665 | C_Na +1.00 | 0.520 | 0.507 |
| v1 | 169 | C_CaL +0.81, C_to -0.53, C_pK -0.17 | 1.094 | 1.037 |
| v2 | 86 | C_to -0.77, C_CaL -0.34, C_Ks +0.34 | 0.681 | 0.642 |
| v3 | 54.6 | C_K1 -0.72, C_NaCa +0.52, C_Kr -0.26 | 0.144 | 0.135 |
| v4 | 34.7 | C_Ks -0.75, C_pK +0.55, C_Kr -0.25 | 0.567 | 0.567 |
| v5 | 18.4 | C_NaCa -0.58, C_Kr -0.48, C_K1 -0.43 | 0.109 | 0.125 |
| v6 | 13.5 | C_pK -0.66, C_CaL -0.42, C_Ks -0.30 | 0.035 | 0.041 |
| v7 | 6.63 | C_Kr -0.70, C_K1 +0.42, C_NaCa +0.37 | 0.074 | 0.057 |
| v8 | 5.24 | C_NaK -0.64, C_NaCa -0.46, C_Ks +0.35 | 0.077 | 0.070 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.43, C_pCa -0.33 | 0.050 | 0.056 |
| v10 | 0.144 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.041 | 0.042 |
| v11 | 0.0101 | C_bNa -0.94, C_bCa +0.35 | 0.015 | 0.015 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.95 | 0.95 | 0.95 | 0.95 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.32 | 0.32 | 0.32 | 0.32 |
| C_Kr | 0.30 | 0.30 | 0.30 | 0.30 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

