"""Shared code of the 1D and 2D tissue runs: the browser session that drives 1D-TNNP-tissue / 2D-TNNP-tissue through
window.tissue, the AP window and activation time, the measure H and the identifiability index.
"""
import json
import os
import time
import urllib.parse

import numpy as np

import webgl_common as r

ROOT = r.ROOT
APP = '1D-TNNP-tissue'
EPS = (-0.5, 0.5)
CURRENTS = r.CURRENTS + ['Idiff']
PARAMS = r.SCALE_FACTORS + ['D']
DELTAS = (0.25, 0.375)            # x = 5 % (the paper) and 7.5 % (the 2D tables), 5 terms
X_SWEEP = (0.01, 0.02, 0.03, 0.05, 0.075, 0.10, 0.125, 0.15, 0.20)
WINDOW_MS = (-100.0, 400.0)       # 0D window, relative to the stimulus (or to the activation)
NEXT_BEAT_GAP = 10.0              # ms: at short BCL the window ends this long before the next activation
V_ACT = -40.0                     # mV, upstroke crossing that defines the local activation time


# ---------------------------------------------------------------------------
# Browser side
# ---------------------------------------------------------------------------
class TissueSession:
    def __init__(self, port, key, args, out):
        self.out, self.args, self.key = out, args, key
        self.chrome = r.Chrome(headless=args.headless)
        q = urllib.parse.urlencode({'n': args.n, 'dx': args.dx, 'D': args.D, 'zero': args.zero, 'bcl': args.bcl,
                                    'prepace': int(round(args.prepace)), 'beats': args.beats, 'pre': 100,
                                    'post': args.post, 'dt': args.dt, 'spf': args.spf})
        self.chrome.call('Page.navigate', url=f'http://127.0.0.1:{port}/{APP}/index.html?{q}')
        for _ in range(300):
            if self.chrome.eval("typeof window.tissue !== 'undefined'"):
                break
            time.sleep(0.2)
        else:
            raise RuntimeError(f'{APP} did not load: {self.chrome.eval("String(window.tissue && window.tissue.error)")}')
        self.config = self.chrome.eval('window.tissue.config')
        print(f'  WebGL renderer: {self.chrome.eval(r.WEBGL_RENDERER)}', flush=True)
        print(f'  config: {self.config}', flush=True)
        self.wait_idle(4 * 3600, 'prepace')

    def status(self):
        st = self.chrome.eval('[window.tissue.status, window.tissue.n_done, window.tissue.error]')
        if st[2]:
            raise RuntimeError(f'page error: {st[2]}')
        return st

    def wait_idle(self, timeout, label, n_done=None):
        t0, last = time.time(), None
        while time.time() - t0 < timeout:
            st = self.status()
            if st[0] != last:
                print(f'  {time.time() - t0:7.0f} s  {label}: {st[0]}', flush=True)
                last = st[0]
            if st[0] == 'idle' and (n_done is None or st[1] >= n_done) and \
                    self.chrome.eval('window.tissue.queue.length') == 0:
                return
            time.sleep(1)
        raise TimeoutError(f'{label}: no answer in {timeout} s')

    def run(self, jobs):
        """Queue the jobs and wait until all are saved."""
        n0 = self.status()[1]
        self.chrome.eval(f'window.tissue.run({json.dumps(jobs)})')
        t0 = time.time()
        while True:
            st = self.status()
            done = st[1] - n0
            if done >= len(jobs) and st[0] == 'idle':
                break
            if time.time() - t0 > 1800 * (done + 1):
                raise TimeoutError(f'runs stuck at {done}/{len(jobs)}')
            time.sleep(2)
        for j in jobs:
            wait_files(self.out, j['name'], j.get('currents', False))

    def close(self):
        self.chrome.close()


def wait_files(out, name, currents, timeout=60):
    paths = [os.path.join(out, name + s) for s in (['.json', '_V.f32'] + (['_I.f32'] if currents else []))]
    for _ in range(int(timeout / 0.5)):
        if all(os.path.exists(p) and os.path.getsize(p) > 0 for p in paths):
            return
        time.sleep(0.5)
    raise FileNotFoundError(paths)


def load_run(out, name):
    meta = json.load(open(os.path.join(out, name + '.json')))
    n, N = meta['n_samples'], meta['n']
    V = np.fromfile(os.path.join(out, name + '_V.f32'), dtype=np.float32).reshape(n, N).astype(float)
    I = None
    if meta['currents']:
        I = np.fromfile(os.path.join(out, name + '_I.f32'), dtype=np.float32)
        I = I.reshape(n, len(meta['current_cells']), len(CURRENTS)).astype(float)
    t = meta['t0'] + np.arange(n) * meta['record_interval']
    return meta, t, V, I


# ---------------------------------------------------------------------------
# Measures
# ---------------------------------------------------------------------------
def activation_time(t, v, level=V_ACT):
    """First upstroke with the whole pre-activation part of the window recorded (t_act >= t[0] - WINDOW_MS[0]).
    Far from the stimulus at short BCLs the wave of the previous stimulus crosses early in the recording; taking
    that one would cut the window at the start of the recording (1D at BCL 300-325 ms, 2D at BCL 400 ms)."""
    t_min = t[0] - WINDOW_MS[0]
    i = np.where((v[:-1] < level) & (v[1:] >= level) & (t[1:] >= t_min))[0]
    if len(i) == 0:
        return np.nan
    i = i[0]
    return t[i] + (level - v[i]) * (t[i + 1] - t[i]) / (v[i + 1] - v[i])


def set_window(bcl):
    """[-100, 400] ms around the activation, ended NEXT_BEAT_GAP before the next activation when the BCL is shorter
    than 410 ms (the apps keep pacing while they record, so a 400 ms window would reach into the next beat)."""
    global WINDOW_MS
    WINDOW_MS = (-100.0, min(400.0, bcl - NEXT_BEAT_GAP))
    return WINDOW_MS


def window(t, v, t_ref):
    tw = np.arange(round((WINDOW_MS[1] - WINDOW_MS[0]) / 0.2) + 1) * 0.2
    return tw, np.interp(t_ref + WINDOW_MS[0] + tw, t, v)


def H_terms(T, v, v_bar, dv=None, dv_bar=None):
    """measure_H of webgl_common.py, term by term.

    dV/dt_max: from the solver-step maximum dv, dv_bar recorded on the GPU when given ('dVdt'); the
    0D pipeline's value from the 0.2 ms samples is kept as 'dVdt_sampled'. In the 1D tissue the sampled
    maximum depends on where the upstroke falls between two samples, which moves with the conduction
    time; at the 0D cell the two agree because the upstroke is locked to the stimulus.
    """
    dvdt = lambda x: np.max(np.diff(x) / np.diff(T))
    out = {'L2': np.linalg.norm(v - v_bar) / np.linalg.norm(v)}
    for factor in (30, 50, 80):
        apd, apd_bar = r.compute_apd(v, T, factor), r.compute_apd(v_bar, T, factor)
        out[f'APD{factor}'] = abs(apd - apd_bar) / abs(apd) if np.isfinite(apd_bar) else np.inf
    shape = sum(out.values())
    out['dVdt_sampled'] = abs(dvdt(v) - dvdt(v_bar)) / abs(dvdt(v))
    out['dVdt'] = abs(dv - dv_bar) / abs(dv) if dv is not None else out['dVdt_sampled']
    out['H'] = shape + out['dVdt']
    out['H_sampled'] = shape + out['dVdt_sampled']
    return out


def index(Vt, S):
    """Identifiability index of every parameter: |e_k - P_S e_k| = sqrt(1 - sum_{i in S} V_ik^2)."""
    n = Vt.shape[1]
    return [float(np.sqrt(max(0.0, 1.0 - sum(Vt[i, k] ** 2 for i in S)))) for k in range(n)]


def components(v, names, floor=0.15, n=3):
    big = sorted(((abs(x), x, nm) for x, nm in zip(v, names) if abs(x) >= floor), reverse=True)[:n]
    return ', '.join(f'{nm} {x:+.2f}' for _, x, nm in big)


# ---------------------------------------------------------------------------
