"""Collect the 0D/1D results at every BCL into results/bcl_scan/: one CSV per condition, all.csv, the H of every
0D direction at the 0D cell and in the 1D tissue (directions.csv) and a README.

    python bcl_summary.py

Reads results/tissue/1d_<condition>_bcl<BCL>_L24.json (written by run_tissue.py); the conduction velocity needs the
raw control run (data/tissue/<tag>/control*), otherwise its column is empty.
"""
import csv
import glob
import json
import os
import re

import run_tissue as rt
import tissue_common as c

ROOT = rt.ROOT
OUT = os.path.join(ROOT, 'results', 'bcl_scan')
CONDS = ['none', 'cisapride', 'sotalol', 'mexiletine', 'chlorpromazine', 'terfenadine']
NAMES = ['INa', 'Ito', 'ICaL', 'IKs', 'IpK', 'INaK', 'IKr', 'INaCa', 'IK1', 'IbCa', 'IpCa', 'IbNa', 'D']
COLS = ['condition', 'bcl_ms', 'level', 'basis', 'apd90_ms', 'cv_cm_per_s', 'insensitive_S'] + [f'index_{n}' for n in NAMES]
TERMS = ['L2', 'APD30', 'APD50', 'APD80', 'dVdt']
DCOLS = (['condition', 'bcl_ms', 'direction', 'sigma'] + [f'v_{n}' for n in NAMES] + ['H_0D', 'H_1D']
         + [f'{t}_{lev}' for lev in ('0D', '1D') for t in TERMS])

README = """# Identifiability index against the BCL (0D and 1D tissue)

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
"""


def conduction_velocity(tag):
    out = os.path.join(ROOT, 'data', 'tissue', tag)
    if not os.path.exists(os.path.join(out, 'control.json')):
        return ''
    m, t, V, _, _ = rt.load_run(out, 'control')
    n = m['n']
    ta = [c.activation_time(t, V[:, i]) for i in (n // 4, 3 * n // 4)]
    return f"{(n // 2) * m['dx_cm'] / (ta[1] - ta[0]) * 1000:.2f}"


def main():
    os.makedirs(OUT, exist_ok=True)
    every, directions = [], []
    for cond in CONDS:
        rows = []
        for f in glob.glob(os.path.join(ROOT, 'results', 'tissue', f'1d_{cond}_bcl*_L24.json')):
            bcl = int(re.search(r'_bcl(\d+)_', f).group(1))
            res = json.load(open(f))
            b = res['baseline']
            cv = conduction_velocity(os.path.basename(f)[:-5])
            for part, level, basis, apd in (('0d', '0D', '0D', b['apd_0d']['90']), ('0d_tissue', '1D', '0D', b['apd_measured']['90']),
                                            ('own', '1D', 'own', b['apd_measured']['90'])):
                sp = res['spaces'][part]['0.25']
                rows.append([cond, bcl, level, basis, f'{apd:.1f}', cv if level == '1D' else '', ' '.join(map(str, sp['S']))]
                            + [f'{x:.3f}' for x in sp['index']])
            for i, v in enumerate(res['sets']['0d']['vectors']):
                worst = [max(v[key].values(), key=lambda h: h['H']) for key in ('terms', 'terms_tissue')]
                directions.append([cond, bcl, i, f"{v['sigma']:.4g}"] + [f'{x:+.4f}' for x in v['v']]
                                  + [f"{v['H']:.4f}", f"{v['H_tissue']:.4f}"] + [f'{h[t]:.4f}' for h in worst for t in TERMS])
        rows.sort(key=lambda r: (r[1], r[2], r[3]))
        with open(os.path.join(OUT, f'{cond}.csv'), 'w', newline='') as fh:
            csv.writer(fh).writerows([COLS] + rows)
        every += rows
        print(f'{cond}: {len(rows) // 3} BCLs')
    with open(os.path.join(OUT, 'all.csv'), 'w', newline='') as fh:
        csv.writer(fh).writerows([COLS] + every)
    directions.sort(key=lambda r: (CONDS.index(r[0]), r[1], r[2]))
    with open(os.path.join(OUT, 'directions.csv'), 'w', newline='') as fh:
        csv.writer(fh).writerows([DCOLS] + directions)
    open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write(README)
    print('written', OUT)


if __name__ == '__main__':
    main()
