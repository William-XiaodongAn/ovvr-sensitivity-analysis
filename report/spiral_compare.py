"""Baseline vs perturbed spiral for one direction: V snapshot of each at the same time with the tip path after
2 s, and V at one point over the last rotations, each trace shifted to its own first upstroke.

    from spiral_compare import compare_png;  png_bytes = compare_png('none_24cm_v2d', 'v4_eps-0.5', title)
"""
import glob
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', 'sim'))
sys.path.insert(0, ROOT)
import analyze_spiral as a  # noqa: E402

T_SNAP = 8000.0          # ms, snapshot shown
T_TRACE = 6000.0         # ms, the traces start at the first upstroke after this
TRACE_MS = 1300.0
POINT_X = 0.5            # fraction of the recorded row (y = 0.85 L)
BASE_COLOR, PERT_COLOR = '#3b4252', '#d9480f'


def frame(folder, meta, t):
    """One uint8 snapshot (as mV) closest to t, read without loading the whole run."""
    cfg = meta['config']
    n = cfg['snapshot_size']
    files = sorted(glob.glob(os.path.join(folder, 'snapshots_*.u8')))
    counts = [os.path.getsize(f) // (n * n) for f in files]
    t0 = meta.get('snapshot_t0', cfg['snapshot_interval'])
    k = int(np.clip(round((t - t0) / cfg['snapshot_interval']), 0, sum(counts) - 1))
    t_k = t0 + k * cfg['snapshot_interval']
    for f, c in zip(files, counts):
        if k < c:
            return a.to_mV(np.fromfile(f, dtype=np.uint8, count=n * n, offset=k * n * n).reshape(n, n)), t_k
        k -= c


def run_data(name, label):
    folder = os.path.join(ROOT, 'data', 'spiral_sens', name, label)
    meta = json.load(open(os.path.join(folder, 'meta.json')))
    res = json.load(open(os.path.join(ROOT, 'results', 'spiral_sens', name, label + '.json')))
    cfg = meta['config']
    snap, t_k = frame(folder, meta, T_SNAP)
    row = a.to_mV(np.fromfile(os.path.join(folder, 'row_trace.u8'), dtype=np.uint8).reshape(-1, cfg['width']))
    dt_rec = cfg['record_interval']
    v = row[:, int(POINT_X * cfg['width'])]
    t = meta.get('record_t0', dt_rec) + np.arange(len(v)) * dt_rec
    ta = t[0] + a.activation_times(v, dt_rec)
    t_up = ta[ta >= T_TRACE][0]
    w = (t >= t_up - 30) & (t <= t_up + TRACE_MS)
    track = None
    det = a.gpu_tip_detections(folder, meta, a.TIP_UTH)
    if det:
        out = a.gpu_tip_features(*det, res['period_ms']['median'], cfg['ds_x'], start=res['tip_center_cm'])
        if out and out[0]['fraction_multiple'] <= 0.9:          # else the GPU tip is not usable (see tip_features)
            track = out[2]
    return {'snap': snap, 't_snap': t_k, 'trace_t': t[w] - t_up, 'trace_v': v[w], 'track': track, 'L': cfg['ds_x'],
            'row_y': cfg['row'] * cfg['ds_y'], 'x_point': POINT_X * cfg['ds_x']}


CACHE = os.path.join(HERE, 'spiral_cmp')


def compare_png(name, label, pert_name, dpi=110):
    """PNG bytes; cached in report/1D tissue/spiral_cmp/ until either run's summary changes."""
    os.makedirs(CACHE, exist_ok=True)
    cache = os.path.join(CACHE, f'{name}__{label}.png')
    sources = [os.path.join(ROOT, 'results', 'spiral_sens', name, n + '.json') for n in ('baseline', label)]
    raw = os.path.join(ROOT, 'data', 'spiral_sens', name, label)
    if os.path.exists(cache) and (not os.path.isdir(raw) or os.path.getmtime(cache) > max(os.path.getmtime(f) for f in sources)):
        return open(cache, 'rb').read()
    png = _compare_png(name, label, pert_name, dpi)
    open(cache, 'wb').write(png)
    return png


def _compare_png(name, label, pert_name, dpi=110):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    b, p = run_data(name, 'baseline'), run_data(name, label)
    fig = plt.figure(figsize=(11, 3.3))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.9], wspace=0.12)
    for i, (d, ttl) in enumerate([(b, 'baseline'), (p, pert_name)]):
        ax = fig.add_subplot(gs[0, i])
        ax.imshow(d['snap'], origin='lower', extent=[0, d['L'], 0, d['L']], cmap='turbo', vmin=-90, vmax=40)
        if d['track'] is not None:
            ax.plot(d['track'][:, 0], d['track'][:, 1], '.', color='white', ms=0.3)
        ax.plot([d['x_point']], [d['row_y']], 'o', ms=6, mfc='white', mec='black', mew=1)
        ax.set_title(f"{ttl}, t = {d['t_snap'] / 1000:.0f} s", fontsize=10)
        ax.set_xticks([]); ax.set_yticks([])
    ax = fig.add_subplot(gs[0, 2])
    ax.plot(b['trace_t'], b['trace_v'], color=BASE_COLOR, lw=1.4, label='baseline')
    ax.plot(p['trace_t'], p['trace_v'], color=PERT_COLOR, lw=1.4, label=pert_name)
    ax.set_xlabel('time from the first upstroke after 6 s (ms)', fontsize=9)
    ax.set_ylabel('V (mV)', fontsize=9)
    ax.yaxis.set_label_position('right'); ax.yaxis.tick_right()
    ax.tick_params(labelsize=8)
    for s in ('top', 'left'):
        ax.spines[s].set_visible(False)
    ax.grid(axis='y', color='#e3e6eb', lw=0.6)
    ax.legend(loc='lower left', bbox_to_anchor=(0.0, 1.0), fontsize=9, frameon=False, ncol=2,
              title='V at the marked point', title_fontsize=10, alignment='left')
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=dpi, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    return buf.getvalue()


if __name__ == '__main__':
    open(sys.argv[3], 'wb').write(compare_png(sys.argv[1], sys.argv[2], sys.argv[2]))
