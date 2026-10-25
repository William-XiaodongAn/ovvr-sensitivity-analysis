# Identifiability of ionic conductances from single cardiac cells to tissue

Some combinations of ionic conductances can be changed a lot without changing the action potential (AP) of a
single cell, so they cannot be identified from AP measurements (Jæger, Wall & Tveito, *Chaos* 29, 073102, 2019).
This repository extends that singular-value-decomposition (SVD) analysis from the isolated cell (0D) to a cable
(1D), a paced sheet (2D) and spiral waves of the ten Tusscher–Panfilov (TP06) model, without drug and with five
drugs, and contains the paper draft built from the results.

## Layout

```
sim/                      simulation and analysis (run everything from here)
  1D-TNNP-cable/            WebGL app: cable with isolated (0D) cells at one end
  2D-TNNP-paced/            WebGL app: sheet paced from isolated cells in a corner
  2D-TNNP-spiral/           WebGL app: S1S2 spiral waves, tip tracking
  run_tissue.py             0D, 1D and 2D identifiability (current matrix, SVD, perturbations, H, index)
  run_spiral_2d.py          spiral waves along the 13 directions of the paced sheet
  check_spiral_baseline.py  is the unperturbed spiral a single stable spiral?
  analyze_spiral.py         period, wavelength, tip and core drift of a spiral run
  run_paper_table.py, run_cable.py, run_spiral.py, run_spiral_sensitivity.py   shared helpers
  reanalyze_spiral.py       re-analyse saved spiral runs without re-simulating
  drug_dict.pkl             drug IC50 and Hill data (Passini et al. 2017, Table S3)
  initial_states/           1000 s single-cell steady states (spiral initial conditions)
  results/                  result summaries (JSON + Markdown); raw runs go to sim/data/ (not in the repository)
paper/                    LaTeX draft; make_figures.py writes figures/ and tables/ from sim/results
  webgl_screenshots/        demo copies of the apps with a display, and the screenshots of Fig. 3
report/                   make_tissue_page.py: HTML progress page (tables, index-vs-BCL charts, spiral figures)
pipelines/run_all.sh      every run of the paper, then figures, paper and page
```

## Requirements

- Python ≥ 3.10 with `pip install -r requirements.txt`
- Google Chrome (driven headless over the DevTools protocol) and a GPU with WebGL 2
- LaTeX (`latexmk`, `revtex4-2`) for the paper

## Reproduce

```bash
bash pipelines/run_all.sh
```

The script skips finished results and retries crashed runs, so it can be restarted at any time. Single steps:

```bash
cd sim
python run_tissue.py --geometry 1d --drugs none --bcl 1000 --headless   # 0D + 1D, results/tissue/1d_none_bcl1000_L24.json
python run_tissue.py --geometry 2d --drugs none --bcl 1000 --headless   # paced sheet
python check_spiral_baseline.py none                                     # exit 0: stable spiral
python run_spiral_2d.py --drugs none                                     # results/spiral_2d_none_24cm_v2d.json
cd ../paper && python make_figures.py && latexmk -pdf main.tex
```

Run times on an RTX 4090: cable ≈ 25 min per condition and BCL, sheet ≈ 4 h per condition, spiral ≈ 4 h per
condition (27 runs of 8 s).

## Method in brief

- TP06 epicardial model; 24 cm cable (1024 cells) and 24 × 24 cm sheet (1024²); dt = 0.02 ms, D = 0.001 cm²/ms.
- The stimulated cells have no diffusion, so they are exact single cells (0D) that also drive the wave into the tissue.
- Current matrix of the recorded beat (beat 21 after 1000 s prepacing and 20 perturbed beats) in the window
  [t_act − 100, t_act + 400] ms around the local activation; in tissue the diffusion current is a 13th column.
- Each SVD direction is tested with c_k → c_k(1 + ε v_ik), ε = ±0.5. AP measure H = L2 + dV/dt_max + APD30/50/80,
  insensitive if H < 0.25; identifiability index ι_k = (1 − Σ_{i∈S} v_ik²)^½.
- Spiral measure H_2D = |ΔT|/T + |Δλ|/λ + |Δd|/λ (rotation period, front-to-front wavelength, core drift),
  insensitive if H_2D < 0.15; breakup, termination or a tip at the boundary gives H_2D = ∞.
- Drugs: cisapride as in Jæger et al. (c_Kr = 0.5); sotalol, mexiletine, chlorpromazine and terfenadine as Hill block
  at 4 EFTPC_max. Only drugs with a single stable unperturbed spiral are used.

## Notes

- Raw runs (voltage, currents and spiral snapshots, ≈ 150 GB) are not included. `paper/make_figures.py` keeps the
  committed Figs. 2 and 3 and Table I when they are missing; the report uses the cached figures in `report/spiral_cmp/`.
- The WebGL apps use ComputeGL/Abubu.js by Abouzar Kaboudian (Kaboudian, Cherry & Fenton, *Sci. Adv.* 5, eaav6019, 2019).
