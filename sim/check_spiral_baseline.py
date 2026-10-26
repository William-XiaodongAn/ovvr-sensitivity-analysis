"""Is the unperturbed spiral of a condition a single stable spiral with the run_spiral.py protocol?
Runs only the baseline (kept in results/spiral_sens/<drug><tag>/, so a later full run reuses it).

    python check_spiral_baseline.py verapamil
    python check_spiral_baseline.py sotalol --tag _test --headed     # new folder, Chrome window shows the spiral
"""
import sys

import numpy as np

import run_spiral as s2
from spiral_features import features

drug = sys.argv[1]
sys.argv = [sys.argv[0], '--drugs', drug] + sys.argv[2:]      # further options as in run_spiral.py
p = s2.argparse.ArgumentParser()
for a, kw in [('--bcl', dict(type=float, default=1000.0)), ('--tissue-tag', dict(default='_L24')),
              ('--spiral', dict(type=float, default=8000)), ('--dt', dict(type=float, default=0.02)),
              ('--size', dict(type=int, default=1024)), ('--ds', dict(type=float, default=24.0)),
              ('--snap', dict(type=int, default=512)), ('--s12', dict(type=float, default=1.0)),
              ('--tag', dict(default='_24cm_v2d')), ('--headed', dict(action='store_true')), ('--drugs', dict())]:
    p.add_argument(a, **kw)
args = p.parse_args()
s2.steady_state(drug, args.dt)
summ = s2.simulate(drug, args, [('baseline', np.ones(13))])['baseline']
f = features(summ)
ps = summ['PS_count_steady'] if summ else None
print('features:', f)
if summ:
    print(f"single PS {ps['fraction_single']:.3f}, no PS {ps['fraction_zero']:.3f}, max PS {ps['max']}, "
          f"T {summ['period_ms']['median']:.1f} ms (std {summ['period_ms']['std']:.1f}), lambda {summ['wavelength_cm']['median']:.2f} cm, "
          f"GPU drift {summ['gpu_tip']['-40']['drift_cm']:.2f} cm, PS drift {summ['tip_drift_cm']:.2f} cm, "
          f"tip-boundary min {summ['tip_min_distance_to_boundary_cm']:.2f} cm")
sys.exit(0 if isinstance(f, dict) else 3)          # 3: not a single stable spiral
