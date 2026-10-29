# Identifiability index against the BCL (0D and 1D tissue)

One row per condition, BCL and level, from `results/tissue/1d_<condition>_bcl<BCL>_L24.json`
(`sim/run_tissue.py`, collected by `sim/bcl_summary.py`).

| column | meaning |
|---|---|
| condition | none, cisapride, sotalol, mexiletine, chlorpromazine, terfenadine |
| bcl_ms | basic cycle length of the 1000 s prepacing, the 20 perturbed beats and the recorded beat 21 |
| level | 0D: the isolated cell 0 of the 1D tissue, with its own singular directions; 1D: the middle cell, with its own |
| apd90_ms | APD90 of the unperturbed recorded beat at that cell |
| cv_cm_per_s | conduction velocity of the unperturbed beat between cells N/4 and 3N/4 (1D only) |
| insensitive_S | singular directions with max H < 0.25 (indices into that level's directions) |
| index_* | identifiability index (delta = 0.25) of the 12 conductances and the diffusion coefficient D |

BCL 500-1200 ms in steps of 25 ms. Runs made with several browsers on the GPU at once differ from sequential runs by
~0.001 mV (H ~ 1e-5); this does not change any index at two decimals.
