# 1D: Mexiletine I (BCL 975 ms, activation window, currents every 0.04 ms)

1D tissue of 1024 cells, dx = 0.2344 mm (24 cm), D = 0.001 cm^2/ms, 4 isolated stimulated cells per side at the left end; prepace 1000 s (saved steady state steady_states/1d_mexiletine_bcl975_L24.npz), 20 beats, beat 21; A has 12500 rows.

Measured cell: activation 192.4 ms after the stimulus, dV/dt_max 245 mV/ms, APD30/50/80/90 267.7, 293.8, 312.8, 318.7 ms. 0D cell: activation 1.0 ms, APD90 320.3 ms; max |Idiff| = 0.0e+00. H(control) = 0.0e+00.

0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): 266.3, 70.7, 35.04, 22.7, 14.04 ...

## 1D vectors, measured cell

| v | sigma | main components | H |
|---|---|---|---|
| v0 | 703 | C_Na +0.91, D -0.40 | 0.500 |
| v1 | 312 | D +0.91, C_Na +0.40 | 0.159 |
| v2 | 148 | C_CaL -0.91, C_to +0.28, C_NaK +0.19 | 1.257 |
| v3 | 60.2 | C_to -0.70, C_NaK +0.35, C_K1 +0.33 | 0.502 |
| v4 | 49.6 | C_K1 +0.67, C_to +0.50, C_NaCa -0.41 | 0.127 |
| v5 | 30.6 | C_Ks +0.75, C_pK -0.46, C_Kr +0.30 | 0.591 |
| v6 | 22.6 | C_pK +0.69, C_NaK +0.41, C_to +0.36 | 0.079 |
| v7 | 17.6 | C_NaCa +0.60, C_Kr +0.45, C_K1 +0.40 | 0.124 |
| v8 | 6.08 | C_Kr +0.72, C_NaCa -0.42, C_K1 -0.42 | 0.063 |
| v9 | 4.03 | C_NaK -0.57, C_Ks +0.46, C_NaCa -0.44 | 0.053 |
| v10 | 1.73 | C_bCa +0.78, C_NaK +0.38, C_pCa +0.37 | 0.065 |
| v11 | 0.0705 | C_pCa -0.92, C_bCa +0.27, C_NaK +0.23 | 0.054 |
| v12 | 0.00765 | C_bNa -0.94, C_bCa +0.34 | 0.020 |

S (δ = 0.25) = [1, 4, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [1, 4, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 | index δ = 0.375 |
|---|---|---|
| C_Na | 0.91 | 0.91 |
| C_to | 0.78 | 0.78 |
| C_CaL | 0.92 | 0.92 |
| C_Ks | 0.83 | 0.83 |
| C_pK | 0.53 | 0.53 |
| C_NaK | 0.41 | 0.41 |
| C_Kr | 0.40 | 0.40 |
| C_NaCa | 0.31 | 0.31 |
| C_K1 | 0.38 | 0.38 |
| C_bCa | 0.10 | 0.10 |
| C_pCa | 0.06 | 0.06 |
| C_bNa | 0.03 | 0.03 |
| D | 0.41 | 0.41 |

## 0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the 1D tissue

| v | sigma | main components | H | H 1D tissue |
|---|---|---|---|---|
| v0 | 611 | C_Na +1.00 | 0.513 | 0.528 |
| v1 | 158 | C_CaL +0.81, C_to -0.52, C_pK -0.17 | 1.146 | 1.097 |
| v2 | 78.4 | C_to -0.77, C_CaL -0.32, C_NaK +0.31 | 0.678 | 0.657 |
| v3 | 50.8 | C_K1 -0.75, C_NaCa +0.46, C_Kr -0.27 | 0.157 | 0.155 |
| v4 | 31.4 | C_Ks -0.73, C_pK +0.56, C_Kr -0.27 | 0.576 | 0.587 |
| v5 | 17.6 | C_NaCa -0.61, C_Kr -0.44, C_K1 -0.42 | 0.128 | 0.144 |
| v6 | 11.7 | C_pK -0.64, C_CaL -0.42, C_Kr -0.33 | 0.045 | 0.047 |
| v7 | 6.08 | C_Kr -0.69, C_Ks +0.39, C_K1 +0.36 | 0.066 | 0.053 |
| v8 | 4.4 | C_NaK -0.63, C_NaCa -0.49, C_Ks +0.38 | 0.064 | 0.074 |
| v9 | 1.08 | C_bCa -0.77, C_NaK -0.44, C_pCa -0.34 | 0.062 | 0.066 |
| v10 | 0.14 | C_pCa +0.93, C_bCa -0.24, C_NaK -0.21 | 0.048 | 0.050 |
| v11 | 0.00846 | C_bNa -0.94, C_bCa +0.35 | 0.014 | 0.019 |
| v12 | -0 | D +1.00 | 0.000 | 0.085 |

0D cell: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

1D tissue: S (δ = 0.25) = [3, 5, 6, 7, 8, 9, 10, 11, 12] · S (δ = 0.375) = [3, 5, 6, 7, 8, 9, 10, 11, 12]

| parameter | index δ = 0.25 (0D cell) | index δ = 0.375 (0D cell) | index δ = 0.25 (1D tissue) | index δ = 0.375 (1D tissue) |
|---|---|---|---|---|
| C_Na | 1.00 | 1.00 | 1.00 | 1.00 |
| C_to | 0.93 | 0.93 | 0.93 | 0.93 |
| C_CaL | 0.87 | 0.87 | 0.87 | 0.87 |
| C_Ks | 0.80 | 0.80 | 0.80 | 0.80 |
| C_pK | 0.64 | 0.64 | 0.64 | 0.64 |
| C_NaK | 0.35 | 0.35 | 0.35 | 0.35 |
| C_Kr | 0.33 | 0.33 | 0.33 | 0.33 |
| C_NaCa | 0.21 | 0.21 | 0.21 | 0.21 |
| C_K1 | 0.19 | 0.19 | 0.19 | 0.19 |
| C_bCa | 0.07 | 0.07 | 0.07 | 0.07 |
| C_pCa | 0.06 | 0.06 | 0.06 | 0.06 |
| C_bNa | 0.02 | 0.02 | 0.02 | 0.02 |
| D | 0.00 | 0.00 | 0.00 | 0.00 |

