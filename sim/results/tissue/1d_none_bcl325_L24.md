# 1D: test3(none) (BCL 325 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s, 20 beats, beat 21; A has 8006 rows.

Measured cell: activation -94.8 ms after the stimulus, dV/dt_max 141 mV/ms, APD30/50/80/90 177.1, 197.9, 215.6, 222.1 ms. 0D cell: activation 1.0 ms, APD90 224.6 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 213.1, 46.68, 35.46, 20.71, 9.355 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 550 | C_Na +0.89, D -0.46 | 0.555 |
| v1 | 233 | D +0.89, C_Na +0.46 | 0.225 |
| v2 | 99.4 | C_CaL -0.90, C_NaK +0.32, C_Kr +0.16 | 1.578 |
| v3 | 65.2 | C_K1 -0.66, C_NaCa +0.62, C_CaL -0.24 | 0.525 |
| v4 | 27.3 | C_Ks +0.61, C_to -0.48, C_NaK +0.42 | 0.349 |
| v5 | 17.9 | C_to +0.76, C_Kr +0.37, C_NaCa +0.34 | 0.105 |
| v6 | 17 | C_K1 +0.48, C_NaCa +0.47, C_NaK -0.43 | 0.160 |
| v7 | 8.72 | C_pK +0.53, C_NaK +0.47, C_NaCa +0.44 | 0.112 |
| v8 | 4.64 | C_Kr -0.66, C_Ks +0.52, C_pK -0.38 | 0.111 |
| v9 | 1.81 | C_pK -0.70, C_NaK +0.44, C_Ks -0.43 | 0.087 |
| v10 | 0.958 | C_bCa +0.84, C_pCa +0.35, C_bNa +0.29 | 0.056 |
| v11 | 0.0517 | C_pCa -0.92, C_bCa +0.29, C_NaK +0.20 | 0.074 |
| v12 | 0.00657 | C_bNa -0.94, C_bCa +0.35 | 0.019 |

S (δ = 0.25) = [1, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.89 | 0.89 |
| C_to | 0.51 | 0.15 |
| C_CaL | 0.95 | 0.93 |
| C_Ks | 0.63 | 0.17 |
| C_pK | 0.07 | 0.06 |
| C_NaK | 0.58 | 0.40 |
| C_Kr | 0.39 | 0.28 |
| C_NaCa | 0.64 | 0.63 |
| C_K1 | 0.72 | 0.66 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.10 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.46 | 0.46 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 454 | C_Na +1.00 | 0.533 | 0.619 |
| v1 | 104 | C_CaL -0.80, C_to +0.45, C_NaK +0.29 | 1.344 | 1.402 |
| v2 | 78.9 | C_NaCa -0.64, C_K1 +0.62, C_NaK +0.25 | 0.421 | 0.522 |
| v3 | 46.3 | C_to +0.76, C_Ks -0.39, C_NaK -0.32 | 0.572 | 0.590 |
| v4 | 20.9 | C_Kr -0.63, C_NaCa -0.50, C_Ks -0.38 | 0.223 | 0.230 |
| v5 | 14.2 | C_K1 -0.51, C_Ks +0.51, C_NaCa -0.37 | 0.135 | 0.795 |
| v6 | 5.82 | C_Kr -0.67, C_Ks +0.38, C_K1 +0.36 | 0.122 | 0.132 |
| v7 | 4.76 | C_NaK -0.67, C_pK -0.52, C_CaL -0.32 | 0.045 | 0.047 |
| v8 | 2.77 | C_pK +0.75, C_Ks +0.47, C_NaK -0.37 | 0.052 | 0.091 |
| v9 | 1.1 | C_bCa +0.87, C_pCa +0.33, C_bNa +0.30 | 0.076 | 0.077 |
| v10 | 0.0813 | C_pCa +0.93, C_bCa -0.26, C_NaK -0.19 | 0.068 | 0.071 |
| v11 | 0.00652 | C_bNa -0.93, C_bCa +0.35 | 0.019 | 0.021 |
| v12 | -0 | D +1.00 | 0.000 | 0.113 |

0D cell: S (δ = 0.25) = [4, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.91 | 0.91 | 0.97 | 0.97 |
| C_CaL | 0.86 | 0.86 | 0.92 | 0.92 |
| C_Ks | 0.42 | 0.42 | 0.66 | 0.66 |
| C_pK | 0.09 | 0.09 | 0.25 | 0.25 |
| C_NaK | 0.49 | 0.49 | 0.53 | 0.53 |
| C_Kr | 0.27 | 0.27 | 0.31 | 0.31 |
| C_NaCa | 0.66 | 0.66 | 0.76 | 0.76 |
| C_K1 | 0.68 | 0.68 | 0.85 | 0.85 |
| C_bCa | 0.11 | 0.11 | 0.15 | 0.15 |
| C_pCa | 0.08 | 0.08 | 0.09 | 0.09 |
| C_bNa | 0.04 | 0.04 | 0.05 | 0.05 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

