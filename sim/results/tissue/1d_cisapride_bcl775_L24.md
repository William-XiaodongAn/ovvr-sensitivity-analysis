# 1D: test1(cisapride) (BCL 775 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_cisapride_bcl775_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 184.1 ms after the stimulus, dV/dt_max 274 mV/ms, APD30/50/80/90 258.7, 287.8, 310.6, 317.9 ms. 0D cell: activation 0.9 ms, APD90 318.5 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 240.5, 72.24, 37.89, 26.31, 15.62 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 736 | C_Na +0.92, D -0.39 | 0.489 |
| v1 | 327 | D +0.92, C_Na +0.39 | 0.148 |
| v2 | 151 | C_CaL -0.90, C_to +0.28, C_NaK +0.21 | 1.174 |
| v3 | 66.3 | C_to -0.58, C_K1 +0.46, C_NaCa -0.40 | 0.484 |
| v4 | 56.1 | C_to +0.61, C_K1 +0.58, C_NaCa -0.41 | 0.254 |
| v5 | 34.2 | C_Ks +0.78, C_pK -0.47, C_to +0.30 | 0.549 |
| v6 | 22.2 | C_pK +0.65, C_NaK +0.45, C_CaL +0.36 | 0.120 |
| v7 | 16.4 | C_NaCa +0.60, C_K1 +0.52, C_pK +0.39 | 0.135 |
| v8 | 5.83 | C_NaK +0.58, C_NaCa +0.55, C_bCa -0.34 | 0.090 |
| v9 | 3.83 | C_Kr +0.86, C_Ks -0.32, C_NaK +0.25 | 0.025 |
| v10 | 1.86 | C_bCa -0.78, C_pCa -0.38, C_NaK -0.33 | 0.053 |
| v11 | 0.0723 | C_pCa +0.92, C_bCa -0.30, C_NaK -0.22 | 0.053 |
| v12 | 0.00802 | C_bNa -0.94, C_bCa +0.33 | 0.013 |

S (δ = 0.25) = [1, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.92 | 0.92 |
| C_to | 0.93 | 0.71 |
| C_CaL | 0.93 | 0.92 |
| C_Ks | 0.90 | 0.86 |
| C_pK | 0.55 | 0.52 |
| C_NaK | 0.44 | 0.43 |
| C_Kr | 0.22 | 0.22 |
| C_NaCa | 0.58 | 0.41 |
| C_K1 | 0.74 | 0.47 |
| C_bCa | 0.13 | 0.10 |
| C_pCa | 0.07 | 0.07 |
| C_bNa | 0.04 | 0.04 |
| D | 0.39 | 0.39 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 646 | C_Na +1.00 | 0.524 | 0.512 |
| v1 | 162 | C_CaL +0.80, C_to -0.53, C_NaK -0.17 | 1.065 | 1.000 |
| v2 | 84.7 | C_to -0.75, C_Ks +0.36, C_NaK +0.33 | 0.688 | 0.653 |
| v3 | 58.9 | C_K1 -0.74, C_NaCa +0.54, C_to -0.22 | 0.180 | 0.187 |
| v4 | 34.9 | C_Ks -0.78, C_pK +0.56, C_to -0.16 | 0.548 | 0.556 |
| v5 | 16.8 | C_NaCa -0.60, C_K1 -0.59, C_NaK +0.36 | 0.141 | 0.155 |
| v6 | 13 | C_pK -0.73, C_CaL -0.43, C_Ks -0.34 | 0.031 | 0.031 |
| v7 | 5.95 | C_NaK +0.65, C_NaCa +0.55, C_bCa -0.38 | 0.101 | 0.103 |
| v8 | 4.3 | C_Kr -0.87, C_Ks +0.30, C_K1 +0.23 | 0.019 | 0.021 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.39, C_pCa -0.35 | 0.045 | 0.053 |
| v10 | 0.146 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.20 | 0.046 | 0.055 |
| v11 | 0.00944 | C_bNa +0.94, C_bCa -0.34 | 0.014 | 0.014 |
| v12 | -0 | D +1.00 | 0.000 | 0.076 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.94 | 0.94 | 0.94 | 0.94 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.87 | 0.87 | 0.87 | 0.87 |
| C_pK | 0.62 | 0.62 | 0.62 | 0.62 |
| C_NaK | 0.37 | 0.37 | 0.37 | 0.37 |
| C_Kr | 0.17 | 0.17 | 0.17 | 0.17 |
| C_NaCa | 0.18 | 0.18 | 0.18 | 0.18 |
| C_K1 | 0.15 | 0.15 | 0.15 | 0.15 |
| C_bCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_pCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

