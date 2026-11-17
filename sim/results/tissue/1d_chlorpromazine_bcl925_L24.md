# 1D: Chloropromazine I (BCL 925 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_chlorpromazine_bcl925_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 182.1 ms after the stimulus, dV/dt_max 285 mV/ms, APD30/50/80/90 251.2, 275.7, 294.1, 300.0 ms. 0D cell: activation 0.9 ms, APD90 301.0 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 244.8, 75.09, 38.19, 24.92, 15.27 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 752 | C_Na +0.92, D -0.39 | 0.487 |
| v1 | 335 | D +0.92, C_Na +0.39 | 0.146 |
| v2 | 158 | C_CaL -0.90, C_to +0.30, C_NaK +0.19 | 1.215 |
| v3 | 66.6 | C_to -0.72, C_Ks +0.35, C_NaK +0.34 | 0.519 |
| v4 | 54.6 | C_K1 +0.65, C_NaCa -0.49, C_to +0.46 | 0.169 |
| v5 | 33.4 | C_Ks +0.76, C_pK -0.47, C_Kr +0.28 | 0.567 |
| v6 | 21.1 | C_pK +0.67, C_NaK +0.44, C_CaL +0.36 | 0.090 |
| v7 | 18.4 | C_NaCa +0.56, C_Kr +0.49, C_K1 +0.43 | 0.116 |
| v8 | 6.47 | C_Kr -0.63, C_NaCa +0.50, C_K1 +0.44 | 0.085 |
| v9 | 4.94 | C_NaK -0.53, C_Ks +0.46, C_Kr -0.42 | 0.058 |
| v10 | 1.78 | C_bCa +0.79, C_pCa +0.37, C_NaK +0.36 | 0.053 |
| v11 | 0.0706 | C_pCa -0.92, C_bCa +0.28, C_NaK +0.22 | 0.046 |
| v12 | 0.00965 | C_bNa -0.94, C_bCa +0.34 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.82 | 0.82 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.85 | 0.85 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.39 | 0.39 |
| C_Kr | 0.38 | 0.38 |
| C_NaCa | 0.30 | 0.30 |
| C_K1 | 0.32 | 0.32 |
| C_bCa | 0.09 | 0.09 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 661 | C_Na +1.00 | 0.519 | 0.510 |
| v1 | 168 | C_CaL +0.81, C_to -0.53, C_pK -0.16 | 1.113 | 1.057 |
| v2 | 85.4 | C_to -0.77, C_CaL -0.34, C_Ks +0.33 | 0.684 | 0.655 |
| v3 | 55.8 | C_K1 -0.71, C_NaCa +0.53, C_Kr -0.25 | 0.145 | 0.139 |
| v4 | 34.2 | C_Ks -0.75, C_pK +0.55, C_Kr -0.26 | 0.559 | 0.561 |
| v5 | 18.4 | C_NaCa -0.57, C_Kr -0.48, C_K1 -0.45 | 0.108 | 0.129 |
| v6 | 13.3 | C_pK -0.67, C_CaL -0.42, C_K1 +0.30 | 0.039 | 0.051 |
| v7 | 6.67 | C_Kr -0.68, C_K1 +0.41, C_NaCa +0.41 | 0.080 | 0.076 |
| v8 | 5.42 | C_NaK -0.63, C_NaCa -0.42, C_Ks +0.38 | 0.072 | 0.080 |
| v9 | 1.08 | C_bCa -0.78, C_NaK -0.42, C_pCa -0.34 | 0.050 | 0.049 |
| v10 | 0.144 | C_pCa +0.94, C_bCa -0.24, C_NaK -0.20 | 0.043 | 0.047 |
| v11 | 0.0104 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.082 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.88 | 0.88 | 0.88 | 0.88 |
| C_Ks | 0.83 | 0.83 | 0.83 | 0.83 |
| C_pK | 0.61 | 0.61 | 0.61 | 0.61 |
| C_NaK | 0.33 | 0.33 | 0.33 | 0.33 |
| C_Kr | 0.31 | 0.31 | 0.31 | 0.31 |
| C_NaCa | 0.19 | 0.19 | 0.19 | 0.19 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

