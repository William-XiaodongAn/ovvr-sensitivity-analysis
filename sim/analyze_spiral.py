"""Spiral-wave features from a 2D-TNNP-spiral run: phase singularities / tip trajectory, rotation period,
wavelength, core size, distance of the tip to the boundary, stability.

    python analyze_spiral.py data/spiral/none results/spiral_none
"""
import glob
import math
import json
import os
import sys

import numpy as np
from scipy import ndimage

V_ISO = -40.0          # mV, wavefront / activation level
T_TRANSIENT = 2000.0   # ms after S1 ignored for the steady-state features
TIP_UTH = -40.0        # mV, tip threshold (tiptShader test); the WebGL default -80 mV is recorded too, but it is
                       # within a few mV of the lowest V in the 2D tissue and follows the recovering tissue, not the pivot
TIP_MERGE = 4.0        # grid cells, tip detections closer than this are one tip


def to_mV(q):
    return -90.0 + 140.0 * q.astype(np.float32) / 255.0


def load(folder):
    meta = json.load(open(os.path.join(folder, 'meta.json')))
    cfg = meta['config']
    n = cfg['snapshot_size']
    snaps = np.concatenate([np.fromfile(f, dtype=np.uint8) for f in sorted(glob.glob(os.path.join(folder, 'snapshots_*.u8')))])
    snaps = to_mV(snaps.reshape(-1, n, n))                       # [frame, y, x]
    row = to_mV(np.fromfile(os.path.join(folder, 'row_trace.u8'), dtype=np.uint8).reshape(-1, cfg['width']))
    col = to_mV(np.fromfile(os.path.join(folder, 'col_trace.u8'), dtype=np.uint8).reshape(-1, cfg['height']))
    return meta, snaps, row, col


def cluster(points, radius):
    """Merge PS detections closer than radius (pixels) into one."""
    out = []
    for p in points:
        for q in out:
            if np.hypot(*(p - q[0])) < radius:
                q[1].append(p)
                break
        else:
            out.append([p, [p]])
    return np.array([np.mean(q[1], axis=0) for q in out]) if out else np.zeros((0, 2))


def smooth(frame, passes=2):
    """3x3 box filter (edges replicated), a light denoising of the uint8-quantised snapshots."""
    f = frame
    for _ in range(passes):
        p = np.pad(f, 1, mode='edge')
        f = sum(p[i:i + f.shape[0], j:j + f.shape[1]] for i in range(3) for j in range(3)) / 9.0
    return f


def phase_singularities(prev, cur, margin=3, merge_px=10, pair_px=20):
    """Phase from (V(t) - V_iso, V(t - tau) - V_iso); PS where the phase winds by +-2*pi around a 2x2
    plaquette. Detections of the same sign closer than merge_px are merged; +/- pairs closer than pair_px
    (spurious pairs at the noisy wave back near the core) are removed."""
    theta = np.arctan2(smooth(prev) - V_ISO, smooth(cur) - V_ISO)
    wrap = lambda d: (d + np.pi) % (2 * np.pi) - np.pi
    a, b, c, d = theta[:-1, :-1], theta[:-1, 1:], theta[1:, 1:], theta[1:, :-1]
    winding = wrap(b - a) + wrap(c - b) + wrap(d - c) + wrap(a - d)
    ys, xs = np.nonzero(np.abs(winding) > np.pi)
    keep = (xs >= margin) & (ys >= margin) & (xs < cur.shape[1] - 1 - margin) & (ys < cur.shape[0] - 1 - margin)
    pts = np.stack([xs[keep] + 0.5, ys[keep] + 0.5], axis=1)
    sign = np.sign(winding[ys[keep], xs[keep]])
    plus, minus = cluster(pts[sign > 0], merge_px), cluster(pts[sign < 0], merge_px)
    used_p, used_m = set(), set()
    for i, p in enumerate(plus):
        if len(minus):
            dist = np.hypot(*(minus - p).T)
            j = int(np.argmin(dist))
            if dist[j] < pair_px and j not in used_m:
                used_p.add(i); used_m.add(j)
    plus = np.array([p for i, p in enumerate(plus) if i not in used_p]).reshape(-1, 2)
    minus = np.array([m for j, m in enumerate(minus) if j not in used_m]).reshape(-1, 2)
    return np.concatenate([plus, minus]), np.concatenate([np.ones(len(plus)), -np.ones(len(minus))])


def gpu_tip_detections(folder, meta, uth=TIP_UTH):
    """Tips found on the GPU (tipFindShader: V = uth isoline x dV/dt = 0, full grid, one time step apart)
    every tip_dt. Returns the sample times and, per sample, the tips (cm) after merging the
    16x16-block detections closer than TIP_MERGE cells; None if the run has no tips.f32."""
    path = os.path.join(folder, 'tips.f32')
    if not os.path.exists(path) or 'tip_t0' not in meta:
        return None
    cfg = meta['config']
    d = np.fromfile(path, dtype=np.float32).reshape(-1, 5).astype(float)      # t, threshold index, n, x, y
    d = d[d[:, 1] == list(cfg['tip_thresholds']).index(uth)]
    t = meta['tip_t0'] + np.arange(meta['n_tip_samples']) * meta['tip_dt']
    k = np.clip(np.round((d[:, 0] - meta['tip_t0']) / meta['tip_dt']).astype(int), 0, len(t) - 1)
    dx = cfg['ds_x'] / cfg['width']
    tips = [np.zeros((0, 2)) for _ in t]
    # plain Python floats and one stable sort (same merge order as a mask per sample): long loops of numpy-scalar
    # arithmetic crash this machine's Python 3.13 now and then (access violation)
    order = np.argsort(k, kind='stable')
    ks, rows = k[order].tolist(), d[order, 2:].tolist()
    i = 0
    while i < len(ks):
        s, groups = ks[i], []                        # [weight, sum x, sum y]
        while i < len(ks) and ks[i] == s:
            n, x, y = rows[i]
            for g in groups:
                if math.hypot(g[1] / g[0] - x, g[2] / g[0] - y) < TIP_MERGE:
                    g[0] += n; g[1] += n * x; g[2] += n * y
                    break
            else:
                groups.append([n, n * x, n * y])
            i += 1
        tips[s] = np.array([[(g[1] / g[0] + 0.5) * dx, (g[2] / g[0] + 0.5) * dx] for g in groups])
    return t, tips


def gpu_tip_features(t, tips, period, L, t_from=T_TRANSIENT, start=None, gate_cm=2.0):
    """Track the tip after t_from (nearest detection to the previous position) and measure the core. Only
    detections within gate_cm of the core centre count: the mean tip position over the last rotation, at first
    start [cm] (e.g. the centre of the snapshot phase singularities); the GPU test can also fire along a slowly
    repolarising wave back, far from the core.
    R = median over rotations of the mean distance of the tip from that rotation's centre,
    D = distance between the mean tip position of the first and of the last fifth (drift).
    Returns (features, sample times, tracked tip in cm), or None if the tip was not found."""
    track, tt, n_det, last, csum = [], [], [], None, [np.zeros(2)]
    ref = None if start is None else np.asarray(start, dtype=float)
    for ti, p in zip(t, tips):
        if ti < t_from:
            continue
        n_det.append(len(p))
        if ref is not None and len(p):
            p = p[np.hypot(*(p - ref).T) < gate_cm]
        if len(p):
            q = p[0] if last is None else p[int(np.argmin(np.hypot(*(p - last).T)))]
            track.append(q); tt.append(ti); last = q
            csum.append(csum[-1] + q)
            k0 = int(np.searchsorted(tt, ti - period))
            ref = (csum[-1] - csum[k0]) / (len(tt) - k0)
    track, tt, n_det = np.array(track).reshape(-1, 2), np.array(tt), np.array(n_det)
    if len(track) < 10:
        return None
    radii, t0 = [], tt[0]
    while t0 + period <= tt[-1]:
        w = (tt >= t0) & (tt < t0 + period)
        if w.sum() > 5:
            radii.append(float(np.hypot(*(track[w] - track[w].mean(0)).T).mean()))
        t0 += period
    fifth = len(track) // 5
    return {'core_radius_cm': float(np.median(radii)) if radii else None,
            'core_radius_iqr_cm': float(np.subtract(*np.percentile(radii, [75, 25]))) if len(radii) > 3 else None,
            'rotations': len(radii),
            'core_radius_global_cm': float(np.hypot(*(track - track.mean(0)).T).mean()),
            'drift_cm': float(np.hypot(*(track[-fifth:].mean(0) - track[:fifth].mean(0)))),
            'min_distance_to_boundary_cm': float(np.minimum.reduce([track[:, 0], track[:, 1], L - track[:, 0], L - track[:, 1]]).min()),
            'fraction_detected': float((n_det > 0).mean()), 'fraction_multiple': float((n_det > 1).mean())}, tt, track


def activation_times(trace, dt):
    up = np.nonzero((trace[:-1] < V_ISO) & (trace[1:] >= V_ISO))[0]
    return (up + (V_ISO - trace[up]) / (trace[up + 1] - trace[up])) * dt


def leading_edge(prev, cur):
    """Pixels of the upstroke front in cur: excited (V >= V_iso) in cur, not in prev, next to resting tissue."""
    e0, e1 = smooth(prev) >= V_ISO, smooth(cur) >= V_ISO
    return e1 & ~e0 & ndimage.binary_dilation(~e1)


def conduction_velocity(snaps, t_snap, t_start, period, center, px_cm, core_excl_cm=2.5, edge_excl_cm=1.0):
    """CV from the displacement of the upstroke front between consecutive snapshots of one rotation
    [t_start, t_start + period): distance of each front pixel of frame k+1 to the front of frame k, divided by the
    snapshot interval, away from the core and the boundaries. Returns (median CV in cm/ms, number of pixels used).
    (An activation-time map interpolated between 10 ms snapshots is nearly flat inside each band and
    overestimates the CV, the more the faster the wave.)"""
    k0 = max(int(np.searchsorted(t_snap, t_start)), 1)
    k1 = int(np.searchsorted(t_snap, t_start + period))
    n = snaps.shape[1]
    yy, xx = np.mgrid[0:n, 0:n]
    far = np.hypot(xx - center[0], yy - center[1]) * px_cm > core_excl_cm
    inside = np.minimum.reduce([xx, yy, n - 1 - xx, n - 1 - yy]) * px_cm > edge_excl_cm
    d = []
    for k in range(k0, min(k1, len(snaps) - 1)):
        f0, f1 = leading_edge(snaps[k - 1], snaps[k]), leading_edge(snaps[k], snaps[k + 1])
        if not f0.any() or not f1.any():
            continue
        dist = ndimage.distance_transform_edt(~f0)[f1 & far & inside]
        d.append(dist[dist > 0.5] * px_cm / (t_snap[k + 1] - t_snap[k]))
    d = np.concatenate(d) if d else np.zeros(0)
    return (float(np.median(d)), int(d.size)) if d.size else (None, 0)


def front_spacing(snaps, t_snap, center, px_cm, t_from=T_TRANSIENT, core_excl_cm=2.5, every=5, n_rays=72):
    """Wavelength straight from the snapshots: along rays from the core centre, the distance between consecutive
    upstroke fronts of the same frame (V_iso crossings interpolated between ray samples). Returns the median in
    cm, or None. (CV * T from the front displacement agrees within a few %, but the displacement over one
    10 ms snapshot interval is only ~8 pixels, which quantises CV in steps of 1-2 %.)"""
    n = snaps.shape[1]
    r = np.arange(0, 1.5 * n, 0.5)
    out = []
    for k in range(0, len(snaps) - 1, every):
        if t_snap[k] < t_from:
            continue
        f0, f1 = smooth(snaps[k]), smooth(snaps[k + 1])
        for th in np.linspace(0, 2 * np.pi, n_rays, endpoint=False):
            x, y = center[0] + r * np.cos(th), center[1] + r * np.sin(th)
            ok = (x >= 0) & (y >= 0) & (x <= n - 1) & (y <= n - 1)
            v0 = ndimage.map_coordinates(f0, [y[ok], x[ok]], order=1)
            v1 = ndimage.map_coordinates(f1, [y[ok], x[ok]], order=1)
            # upstroke front: excited behind, resting ahead, and the point just ahead activates in the next frame
            idx = np.array([i for i in np.nonzero((v0[:-1] >= V_ISO) & (v0[1:] < V_ISO))[0] if i + 4 < len(v1) and v1[i + 4] >= V_ISO], dtype=int)
            frac = (v0[idx] - V_ISO) / (v0[idx] - v0[idx + 1]) if len(idx) else np.zeros(0)
            pos = (r[ok][idx] + frac * (r[1] - r[0])) * px_cm
            pos = pos[pos > core_excl_cm]
            if len(pos) > 1:
                out += list(np.diff(pos))
    return float(np.median(out)) if out else None


def analyze(folder, out_prefix):
    meta, snaps, row, col = load(folder)
    cfg = meta['config']
    n = cfg['snapshot_size']
    L = cfg['ds_x']                                  # domain side (cm)
    px_cm = L / n
    dt_snap, dt_rec = cfg['snapshot_interval'], cfg['record_interval']
    t_snap = meta.get('snapshot_t0', dt_snap) + np.arange(len(snaps)) * dt_snap      # ms after S1
    t_rec0 = meta.get('record_t0', dt_rec)
    s2 = [e['t'] for e in meta['events'] if e['event'] == 'S2 start']

    # phase singularities per frame
    ps_count, tips = [], []
    for k in range(1, len(snaps)):
        pts, _ = phase_singularities(snaps[k - 1], snaps[k])
        ps_count.append(len(pts))
        tips.append(pts)
    ps_count = np.array(ps_count)
    t_ps = t_snap[1:]
    steady = t_ps >= T_TRANSIENT
    single = steady & (ps_count == 1)
    tip_xy, last = [], None                          # follow the PS closest to the previous tip position
    for k in np.nonzero(steady & (ps_count >= 1))[0]:
        pts = tips[k]
        p = pts[0] if last is None else pts[int(np.argmin(np.hypot(*(pts - last).T)))]
        tip_xy.append(p); last = p
    tip_xy = np.array(tip_xy).reshape(-1, 2)

    summary = {'drug': meta['drug'], 'domain_cm': L, 'grid': cfg['width'], 'dx_mm': 10 * L / cfg['width'],
               'dt_ms': cfg['dt'], 'S2_ms': s2[0] if s2 else None,
               'PS_count_steady': {'mean': float(ps_count[steady].mean()) if steady.any() else None,
                                   'max': int(ps_count[steady].max()) if steady.any() else None,
                                   'fraction_single': float(single.sum() / max(steady.sum(), 1)),
                                   'fraction_zero': float((steady & (ps_count == 0)).sum() / max(steady.sum(), 1))}}

    # rotation period from activation times along the recorded row (points away from the core)
    periods = []
    for x in np.linspace(0.1, 0.9, 9):
        ta = t_rec0 + activation_times(row[:, int(x * cfg['width'])], dt_rec)
        ta = ta[ta >= T_TRANSIENT]
        if len(ta) > 2:
            periods += list(np.diff(ta))
    if periods:
        summary['period_ms'] = {'median': float(np.median(periods)), 'mean': float(np.mean(periods)),
                                'std': float(np.std(periods)), 'n': len(periods)}

    if len(tip_xy):
        center = tip_xy.mean(axis=0)
        radius = np.hypot(*(tip_xy - center).T)
        dist_boundary = np.minimum.reduce([tip_xy[:, 0], tip_xy[:, 1], n - 1 - tip_xy[:, 0], n - 1 - tip_xy[:, 1]])
        per = summary.get('period_ms', {}).get('median')
        cvs, n_cv = [], 0                            # median over every rotation after the transient
        if per:
            t_start = T_TRANSIENT
            while t_start + per <= t_snap[-1]:
                c, n_px = conduction_velocity(snaps, t_snap, t_start, per, center, px_cm)
                if c:
                    cvs.append(c)
                    n_cv += n_px
                t_start += per
        cv = float(np.median(cvs)) if cvs else None
        summary['cv_rotations'] = len(cvs)
        summary['cv_spread'] = float((np.percentile(cvs, 75) - np.percentile(cvs, 25)) / np.median(cvs)) if len(cvs) > 3 else None
        summary.update({
            'tip_center_cm': (center * px_cm).tolist(),
            'core_radius_cm': {'mean': float(radius.mean() * px_cm), 'max': float(radius.max() * px_cm)},
            'tip_drift_cm': float(np.hypot(*(tip_xy[-len(tip_xy) // 5:].mean(0) - tip_xy[:len(tip_xy) // 5].mean(0))) * px_cm),
            'tip_min_distance_to_boundary_cm': float(dist_boundary.min() * px_cm),
            'cv_cm_per_s': {'median': cv * 1000.0, 'n_pixels': n_cv} if cv else None,
            'wavelength_cv_T_cm': cv * per if cv else None,              # check: CV * T
        })
        lam = front_spacing(snaps, t_snap, center, px_cm)                 # lambda: front-to-front distance
        summary['wavelength_cm'] = {'median': lam if lam else summary['wavelength_cv_T_cm'],
                                    'method': 'front spacing' if lam else 'CV * T'} if (lam or cv) else None

    # tip and core from the GPU tip detections (as the WebGL tip trajectory), if the run has them
    per = summary.get('period_ms', {}).get('median')
    if per:
        for uth in cfg.get('tip_thresholds', []):
            det = gpu_tip_detections(folder, meta, uth)
            start = tip_xy.mean(axis=0) * px_cm if len(tip_xy) else None   # snapshot PS centre
            res = gpu_tip_features(*det, per, L, start=start) if det else None
            if res:
                summary.setdefault('gpu_tip', {})[f'{uth:g}'] = res[0]
                if uth == TIP_UTH:
                    tip_xy = res[2] / px_cm                  # plot the GPU trajectory

    json.dump(summary, open(out_prefix + '.json', 'w'), indent=1)
    plot(snaps, t_snap, ps_count, t_ps, tip_xy, row, dt_rec, t_rec0, cfg, px_cm, summary, out_prefix + '.png')
    return summary


def plot(snaps, t_snap, ps_count, t_ps, tip_xy, row, dt_rec, t_rec0, cfg, px_cm, summary, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    L = cfg['ds_x']
    fig = plt.figure(figsize=(15, 9))
    times = np.linspace(t_snap[0], t_snap[-1], 6)
    for i, t in enumerate(times):
        ax = fig.add_subplot(3, 4, i + 1 + (i // 4) * 0)
        k = int(np.argmin(np.abs(t_snap - t)))
        ax.imshow(snaps[k], origin='lower', extent=[0, L, 0, L], cmap='turbo', vmin=-90, vmax=40)
        ax.set_title(f't = {t_snap[k]:.0f} ms'); ax.set_xticks([]); ax.set_yticks([])
    ax = fig.add_subplot(3, 4, 7)
    ax.imshow(snaps[-1], origin='lower', extent=[0, L, 0, L], cmap='gray', vmin=-90, vmax=40)
    if len(tip_xy):
        ax.plot(tip_xy[:, 0] * px_cm, tip_xy[:, 1] * px_cm, 'r.', ms=1.0)
    ax.set_title('tip trajectory (t > 2 s)'); ax.set_xlabel('cm'); ax.set_ylabel('cm')
    ax = fig.add_subplot(3, 4, 8)
    ax.plot(t_ps / 1000, ps_count, 'k-', lw=0.8); ax.set_xlabel('t (s)'); ax.set_title('# phase singularities')
    ax = fig.add_subplot(3, 1, 3)
    t = (t_rec0 + np.arange(len(row)) * dt_rec) / 1000
    for x in (0.2, 0.5, 0.8):
        ax.plot(t, row[:, int(x * cfg['width'])], lw=0.6, label=f'row y={cfg["row"]}, x={x * L:.1f} cm')
    ax.set_xlabel('t (s)'); ax.set_ylabel('V (mV)'); ax.legend(loc='upper right', fontsize=8)
    lam = summary.get('wavelength_cm') or {}
    per = summary.get('period_ms') or {}
    gpu = summary.get('gpu_tip', {}).get(f'{TIP_UTH:g}')
    core = (f"core radius {gpu['core_radius_cm'] or float('nan'):.2f} cm, drift {gpu['drift_cm']:.2f} cm (GPU tip)" if gpu else
            f"core radius {summary.get('core_radius_cm', {}).get('mean', float('nan')):.2f} cm")
    name = {'test3(none)': 'no drug'}.get(summary['drug'], summary['drug'])
    fig.suptitle(f"{name}: period {per.get('median', float('nan')):.1f} ms, wavelength {lam.get('median', float('nan')):.2f} cm, "
                 f"{core}, "
                 f"tip-boundary min {summary.get('tip_min_distance_to_boundary_cm', float('nan')):.2f} cm (domain {L} cm)")
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


if __name__ == '__main__':
    print(json.dumps(analyze(sys.argv[1], sys.argv[2]), indent=1))
