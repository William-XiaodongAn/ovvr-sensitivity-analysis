# Identifiability of ionic conductances from single cardiac cells to tissue

Some combinations of ionic conductances can be changed a lot without changing the action potential (AP) of a
single cell, so they cannot be identified from AP measurements (Jæger, Wall & Tveito, *Chaos* 29, 073102, 2019).
This repository extends that singular-value-decomposition (SVD) analysis from the single cell (0D) to 1D tissue,
paced 2D tissue and spiral waves of the ten Tusscher–Panfilov (TP06) model, without drug and with five drugs, and
contains the paper draft built from the results.

## Layout

```
sim/                         simulation and analysis (run everything from here)
  1D-TNNP-tissue/              WebGL app: 1D tissue whose first 4 cells are isolated (0D) and stimulated
  2D-TNNP-tissue/              WebGL app: 2D tissue paced from 2 x 2 isolated cells in a corner
  2D-TNNP-spiral/              WebGL app: S1S2 spiral waves with tip tracking
  run_tissue.py                entry point: 0D, 1D and 2D identifiability (currents, SVD, perturbations, H, index)
  run_spiral.py                entry point: spiral waves along the 13 directions of the paced 2D tissue
  check_spiral_baseline.py     is the unperturbed spiral a single stable spiral? (exit 0 yes, 3 no)
  analyze_spiral.py            period, wavelength, tip and core drift of a spiral run
  reanalyze_spiral.py          re-analyse saved spiral runs without re-simulating
  webgl_common.py              shared: headless Chrome, local web server, drug data, model constants
  tissue_common.py             shared: browser session of the tissue apps, AP window, measure H, index
  spiral_common.py             shared: browser session of the spiral app, S2 search, single-cell steady state
  spiral_features.py           shared: spiral features and the stable-spiral test
  drug_dict.pkl                drug IC50 and Hill data (Passini et al. 2017, Table S3)
  make_steady_states.py        the steady states of the paper, several browsers in parallel
  steady_states/               1000 s steady states per drug and BCL (README inside); runs load them
  results/                     result summaries (JSON + Markdown); raw runs go to sim/data/ (not in the repository)
paper/                       LaTeX draft; make_figures.py writes figures/ and tables/ from sim/results
  webgl_screenshots/           demo copies of the apps with a display, and the screenshots of Fig. 3
report/                      make_tissue_page.py: HTML progress page (tables, index-vs-BCL charts, spiral figures)
pipelines/run_all.sh         every run of the paper, then figures, paper and page
pipelines/sync_overleaf.sh   copy the paper into a local clone of the Overleaf project and push it
```

## Requirements

- Python ≥ 3.10 with `pip install -r requirements.txt`
- Google Chrome (driven headless over the DevTools protocol) and a GPU with WebGL 2
- LaTeX (`latexmk`, `revtex4-2`) for the paper

## Reproduce

Every index in the paper comes from one command per level. `<drug>` is `none`, `cisapride`, `sotalol`, `mexiletine`,
`chlorpromazine` or `terfenadine`; `<bcl>` is in ms. Run from `sim/`.

| Index | Command | Result (in `sim/results/`) | RTX 4090 |
|---|---|---|---|
| 0D and 1D | `python run_tissue.py --geometry 1d --drugs <drug> --bcl <bcl> --headless` | `tissue/1d_<drug>_bcl<bcl>_L24.json` | 11 min |
| Paced 2D tissue | `python run_tissue.py --geometry 2d --drugs <drug> --bcl <bcl> --headless` | `tissue/2d_<drug>_bcl<bcl>_L24.json` | 4 h |
| Spiral wave | `python run_spiral.py --drugs <drug> --bcl <bcl>` | `spiral_2d_<drug>_24cm_v2d_bcl<bcl>.json` (no `_bcl` part at 1000 ms) | 4 h |

Then `cd ../paper && python make_figures.py && latexmk -pdf main.tex` computes the weighted indices from these files
and writes the figures and tables. This step needs no GPU, so the indices of the paper can be recomputed from the
committed results in seconds.

- A finished result is skipped. To rerun it, delete its file first (for a spiral also the folder
  `spiral_sens/<drug>_24cm_v2d_bcl<bcl>/`, which holds one JSON and one PNG per perturbation).
- The spiral needs the paced 2D tissue result of the same drug and BCL (its 13 directions).
- Runs start from the saved 1000 s steady states in `sim/steady_states/`; a missing one is computed first
  (1D: + 75 min, spiral: + 6 min). The 2D tissue states are not in the repository (80 MB each) and are recomputed.
- `bash pipelines/run_all.sh` (from the repository root) does the BCL 1000 ms runs of all drugs and the 1D runs at
  500 to 1200 ms, then the paper. The other BCLs are run with the commands above.
- `check_spiral_baseline.py <drug>` tests that the unperturbed spiral is single and stable (exit 0) before a drug is used.

### Watch a run

| Script | Without a display (paper runs) | With a Chrome window |
|---|---|---|
| `run_tissue.py` | `--headless` | `--view` without `--headless` (V of the tissue, the AP of the measured and the 0D cell) |
| `run_spiral.py`, `check_spiral_baseline.py` | default | `--headed` (pacing, every S2 attempt, the 8 s spiral) |

Same protocol, slower. Add `--tag _test`: without it a finished result is skipped and a new one is written under the
paper's file name. Stop with Ctrl-C.

```bash
python run_tissue.py --geometry 1d --drugs none --bcl 450 --tag _test --view     # 0D + 1D
python run_tissue.py --geometry 2d --drugs none --bcl 450 --tag _test --view     # paced 2D tissue
python run_spiral.py --drugs none --bcl 450 --tag _test --headed                 # spiral: pacing, S2 search, 8 s spiral
```

Sequential runs without a display are bit-reproducible on one machine; a display or other simulations on the GPU at
the same time change V by ~0.001 mV (H ~ 10⁻⁶). Between GPUs (RTX 4090 and RTX 3070) one spiral perturbation differed
by 0.01 ms in period and 0.005 in H_2D. File tags: `_L24` = 24 cm domain; `_24cm_v2d` = 24 cm spiral along the
2D-tissue directions.

## Method in brief

- TP06 epicardial model; 1D tissue of 1024 cells (24 cm) and 2D tissue of 1024 × 1024 cells (24 × 24 cm);
  dt = 0.02 ms, D = 0.001 cm²/ms.
- The stimulated cells have no diffusion (D = 0 in their own equation), so they are exact single cells (0D) that also
  drive the wave into the tissue. The 0D measurement is the first cell of the 1D tissue, the tissue measurement its
  middle (1D) or the centre of the 2D tissue.
- Current matrix of the recorded beat (beat 21 after 1000 s prepacing and 20 perturbed beats) in the window
  [t_act − 100, t_act + 400] ms around the local activation; in tissue the diffusion current is a 13th column.
- Each singular direction is tested with c_k → c_k(1 + ε v_ik), ε = ±0.5. AP measure H = L2 + dV/dt_max +
  APD30/50/80, insensitive if H < 0.25; identifiability index ι_k = (1 − Σ_{i∈S} v_ik²)^½.
- Spiral measure H_2D = |ΔT|/T + |Δλ|/λ + |Δd|/λ (rotation period, front-to-front wavelength, core drift),
  insensitive if H_2D < 0.15; breakup, termination or a tip at the boundary gives H_2D = ∞.
- Drugs: cisapride as in Jæger et al. (c_Kr = 0.5); sotalol, mexiletine, chlorpromazine and terfenadine as Hill block
  at 4 EFTPC_max. Only drugs with a single stable unperturbed spiral are used.

## Notes

- Raw runs (voltage, currents and spiral snapshots, ≈ 150 GB) are not included. `paper/make_figures.py` keeps the
  committed Figs. 2 and 3 and Table I when they are missing; the report uses the cached figures in `report/spiral_cmp/`.
- The WebGL apps use ComputeGL/Abubu.js by Abouzar Kaboudian (Kaboudian, Cherry & Fenton, *Sci. Adv.* 5, eaav6019, 2019).
