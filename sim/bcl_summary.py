"""Collect the 0D/1D results at every BCL into results/bcl_scan/: one CSV per condition, all.csv and a README.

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
COLS = ['condition', 'bcl_ms', 'level', 'apd90_ms', 'cv_cm_per_s', 'insensitive_S'] + [f'index_{n}' for n in NAMES]

README = """# Identifiability index against the BCL (0D and 1D tissue)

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
    every = []
    for cond in CONDS:
        rows = []
        for f in glob.glob(os.path.join(ROOT, 'results', 'tissue', f'1d_{cond}_bcl*_L24.json')):
            bcl = int(re.search(r'_bcl(\d+)_', f).group(1))
            res = json.load(open(f))
            b = res['baseline']
            cv = conduction_velocity(os.path.basename(f)[:-5])
            for part, level, apd in (('0d', '0D', b['apd_0d']['90']), ('own', '1D', b['apd_measured']['90'])):
                sp = res['spaces'][part]['0.25']
                rows.append([cond, bcl, level, f'{apd:.1f}', cv if level == '1D' else '', ' '.join(map(str, sp['S']))]
                            + [f'{x:.3f}' for x in sp['index']])
        rows.sort(key=lambda r: (r[1], r[2]))
        with open(os.path.join(OUT, f'{cond}.csv'), 'w', newline='') as fh:
            csv.writer(fh).writerows([COLS] + rows)
        every += rows
        print(f'{cond}: {len(rows) // 2} BCLs')
    with open(os.path.join(OUT, 'all.csv'), 'w', newline='') as fh:
        csv.writer(fh).writerows([COLS] + every)
    open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8').write(README)
    print('written', OUT)


if __name__ == '__main__':
    main()
