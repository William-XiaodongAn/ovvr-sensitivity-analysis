# Identifiability index against the BCL (0D and 1D tissue)

One row per condition, BCL and level, from `results/tissue/1d_<condition>_bcl<BCL>_L24.json`
(`sim/run_tissue.py`, collected by `sim/bcl_summary.py`).

| column | meaning |
|---|---|
| condition | none, cisapride, sotalol, mexiletine, chlorpromazine, terfenadine |
| bcl_ms | basic cycle length of the 1000 s prepacing, the 20 perturbed beats and the recorded beat 21 |
| level | 0D: the isolated cell 0 of the 1D tissue; 1D: the middle cell of the 1D tissue |
| basis | 0D: the singular directions of the 0D cell (the common basis of all levels); own: the 1D tissue's own directions |
| apd90_ms | APD90 of the unperturbed recorded beat at that cell |
| cv_cm_per_s | conduction velocity of the unperturbed beat between cells N/4 and 3N/4 (1D only) |
| insensitive_S | singular directions with max H < 0.25 (indices into the directions of that basis) |
| index_* | identifiability index (delta = 0.25) of the 12 conductances and the diffusion coefficient D |

`directions.csv`: one row per condition, BCL and 0D direction v_i (components v_*, singular value sigma), with
max over eps = +-0.5 of H at the 0D cell (H_0D) and at the middle of the 1D tissue (H_1D), and the terms of H
(L2, APD30/50/80, dV/dt) for the eps that gives the maximum. The same runs, measured at two cells.

BCL 500-1200 ms in steps of 25 ms. Runs made with several browsers on the GPU at once differ from sequential runs by
~0.001 mV (H ~ 1e-5); this does not change any index at two decimals.
