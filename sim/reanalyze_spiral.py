"""Re-run analyze_spiral.analyze on saved spiral runs (data/spiral_sens/<name>/<label>) after a change of the
analysis, keeping the S2 search history of each run. The previous summaries are copied to
results/spiral_sens/<name>_before_reanalysis/ first. Then aggregate with run_spiral_2d.py (no simulation is repeated).

    python reanalyze_spiral.py none_24cm_v2d [labels...]
    python reanalyze_spiral.py --tips-only none_24cm_v2d [labels...]   # only the GPU tip features (fast)
    python reanalyze_spiral.py --lambda-only none_24cm_v2d [labels...] # only the wavelength (front spacing)
"""
import json
import os
import shutil
import sys

import numpy as np

import analyze_spiral as a
from analyze_spiral import analyze
import run_paper_table as r

args = sys.argv[1:]
tips_only = '--tips-only' in args
lambda_only = '--lambda-only' in args
args = [x for x in args if x not in ('--tips-only', '--lambda-only')]
name = args[0]
data_dir = os.path.join(r.ROOT, 'data', 'spiral_sens', name)
res_dir = os.path.join(r.ROOT, 'results', 'spiral_sens', name)
backup = res_dir + '_before_reanalysis'
os.makedirs(backup, exist_ok=True)
labels = args[1:] or sorted(f[:-5] for f in os.listdir(res_dir) if f.endswith('.json'))
for label in labels:
    prefix = os.path.join(res_dir, label)
    old = json.load(open(prefix + '.json'))
    if not os.path.exists(os.path.join(backup, label + '.json')):
        shutil.copy(prefix + '.json', backup)
    if old is None:                                        # no single spiral: nothing to analyse
        print(f'{label}: no spiral, kept', flush=True)
        continue
    if lambda_only:
        meta, snaps, _, _ = a.load(os.path.join(data_dir, label))
        cfg = meta['config']
        px = cfg['ds_x'] / cfg['snapshot_size']
        t_snap = meta.get('snapshot_t0', cfg['snapshot_interval']) + np.arange(len(snaps)) * cfg['snapshot_interval']
        lam = a.front_spacing(snaps, t_snap, np.array(old['tip_center_cm']) / px, px)
        cvT = old.get('wavelength_cv_T_cm') or old['cv_cm_per_s']['median'] * old['period_ms']['median'] / 1000.0
        before = old['wavelength_cm']['median']
        old['wavelength_cv_T_cm'] = cvT
        old.pop('wavelength_spacing_cm', None)
        old['wavelength_cm'] = {'median': lam if lam else cvT, 'method': 'front spacing' if lam else 'CV * T'}
        json.dump(old, open(prefix + '.json', 'w'), indent=1)
        print(f"{label}: lambda {before:.2f} -> {old['wavelength_cm']['median']:.3f} cm (CV*T {cvT:.2f})", flush=True)
        continue
    if tips_only:
        folder = os.path.join(data_dir, label)
        meta = json.load(open(os.path.join(folder, 'meta.json')))
        cfg = meta['config']
        for uth in cfg.get('tip_thresholds', []):
            det = a.gpu_tip_detections(folder, meta, uth)
            res = a.gpu_tip_features(*det, old['period_ms']['median'], cfg['ds_x'], start=old['tip_center_cm']) if det else None
            if res:
                before = old.get('gpu_tip', {}).get(f'{uth:g}', {}).get('drift_cm')
                old.setdefault('gpu_tip', {})[f'{uth:g}'] = res[0]
                if uth == a.TIP_UTH:
                    print(f"{label}: drift {before:.2f} -> {res[0]['drift_cm']:.2f} cm, R {res[0]['core_radius_cm']:.2f} cm", flush=True)
        json.dump(old, open(prefix + '.json', 'w'), indent=1)
        continue
    for trial in range(3):                                 # sporadic interpreter faults
        try:
            s = analyze(os.path.join(data_dir, label), prefix)
            break
        except Exception as e:                             # noqa: BLE001
            print(f'  {label}: analysis failed ({e}), retrying', flush=True)
    else:
        raise RuntimeError(f'{label}: analysis failed 3 times')
    s.update({k: v for k, v in old.items() if k not in s})     # S2 window and attempts from the run
    json.dump(s, open(prefix + '.json', 'w'), indent=1)
    print(f"{label}: CV {old['cv_cm_per_s']['median']:.1f} -> {s['cv_cm_per_s']['median']:.1f} cm/s, "
          f"lambda {old['wavelength_cm']['median']:.2f} -> {s['wavelength_cm']['median']:.2f} cm "
          f"(CV*T {s['wavelength_cv_T_cm']:.2f})", flush=True)
