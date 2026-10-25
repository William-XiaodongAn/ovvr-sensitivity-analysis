"""0D vs 1D identifiability (Jaeger et al., Chaos 29, 073102 (2019)) in one cable: 1D-TNNP-cable.

The cable has N cells; the first ZERO of them have no diffusion and are the only ones stimulated, so
they are exact 0D cells, and the wave they start runs to the right end. After prepacing at the pacing
period BCL every run restores the prepaced state, applies its multipliers, paces 20 beats and records
the 21st (V of every cell; in the control run also the 12 currents and the diffusion current
Idiff = -D d2V/dx2 at a few cells).

  0D  : the leftmost cell. Current matrix: the 12 currents + Idiff (identically 0) -> V_0D (13 x 13);
        the 12 non-trivial vectors are those of the 12-column 0D matrix, the 13th is pure D.
  1D  : the middle cell. Current matrix: the 12 currents + Idiff -> V_1D (13 x 13); D is a parameter.
  1D12: the middle cell, the 12 currents only (D fixed) -> V_1D12, to see what the D column changes.
  Runs: the control and eps = +-0.5 along every vector of the three sets; H (APD30/50/80, dV/dt_max,
  L2, as in run_paper_table.py) at the leftmost cell and at the middle cell. The middle cell is
  measured in the window aligned to the stimulus (as 0D) and in the window aligned to its own
  activation (-40 mV upstroke crossing), which leaves out the change of the conduction time.

    python run_cable.py --drugs none,cisapride,verapamil --headless
    python run_cable.py --drugs none --prepace 20000 --headless        # quick test
"""
import argparse
import json
import os
import pickle
import threading
import time
import urllib.parse
from http.server import ThreadingHTTPServer

import numpy as np

import run_paper_table as r

ROOT = r.ROOT
APP = '1D-TNNP-cable'
EPS = (-0.5, 0.5)
CURRENTS = r.CURRENTS + ['Idiff']
PARAMS = r.SCALE_FACTORS + ['D']
DELTAS = (0.25, 0.375)            # x = 5 % (the paper) and 7.5 % (the 2D tables), 5 terms
X_SWEEP = (0.01, 0.02, 0.03, 0.05, 0.075, 0.10, 0.125, 0.15, 0.20)
WINDOW_MS = (-100.0, 400.0)       # 0D window, relative to the stimulus (or to the activation)
V_ACT = -40.0                     # mV, upstroke crossing that defines the local activation time


# ---------------------------------------------------------------------------
# Browser side
# ---------------------------------------------------------------------------
class CableSession:
    def __init__(self, port, key, args, out):
        self.out, self.args, self.key = out, args, key
        self.chrome = r.Chrome(headless=args.headless)
        q = urllib.parse.urlencode({'n': args.n, 'dx': args.dx, 'D': args.D, 'zero': args.zero, 'bcl': args.bcl,
                                    'prepace': int(round(args.prepace)), 'beats': args.beats, 'pre': 100,
                                    'post': args.post, 'dt': args.dt, 'spf': args.spf})
        self.chrome.call('Page.navigate', url=f'http://127.0.0.1:{port}/{APP}/index.html?{q}')
        for _ in range(300):
            if self.chrome.eval("typeof window.cable !== 'undefined'"):
                break
            time.sleep(0.2)
        else:
            raise RuntimeError(f'{APP} did not load: {self.chrome.eval("String(window.cable && window.cable.error)")}')
        self.config = self.chrome.eval('window.cable.config')
        print(f'  WebGL renderer: {self.chrome.eval(r.WEBGL_RENDERER)}', flush=True)
        print(f'  config: {self.config}', flush=True)
        self.wait_idle(4 * 3600, 'prepace')

    def status(self):
        st = self.chrome.eval('[window.cable.status, window.cable.n_done, window.cable.error]')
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
                    self.chrome.eval('window.cable.queue.length') == 0:
                return
            time.sleep(1)
        raise TimeoutError(f'{label}: no answer in {timeout} s')

    def run(self, jobs):
        """Queue the jobs and wait until all are saved."""
        n0 = self.status()[1]
        self.chrome.eval(f'window.cable.run({json.dumps(jobs)})')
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
    i = np.where((v[:-1] < level) & (v[1:] >= level))[0]
    if len(i) == 0:
        return np.nan
    i = i[0]
    return t[i] + (level - v[i]) * (t[i + 1] - t[i]) / (v[i + 1] - v[i])


def window(t, v, t_ref):
    tw = np.arange(round((WINDOW_MS[1] - WINDOW_MS[0]) / 0.2) + 1) * 0.2
    return tw, np.interp(t_ref + WINDOW_MS[0] + tw, t, v)


def H_terms(T, v, v_bar, dv=None, dv_bar=None):
    """measure_H of run_paper_table.py, term by term.

    dV/dt_max: from the solver-step maximum dv, dv_bar recorded on the GPU when given ('dVdt'); the
    0D pipeline's value from the 0.2 ms samples is kept as 'dVdt_sampled'. In the cable the sampled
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
def run_drug(key, drug_dict, port, args):
    tag = f'{key}_bcl{args.bcl:g}{args.tag}'
    out = os.path.join(ROOT, 'data', 'cable', tag)
    os.makedirs(out, exist_ok=True)
    r.Handler.save_dir = out
    print(f'\n=== {key}: {r.DRUGS[key]}  (BCL {args.bcl:g} ms) ===', flush=True)
    data = r.drug_data(drug_dict, key)
    with open(os.path.join(ROOT, APP, 'drug_data.js'), 'w') as f:
        f.write('const drugData = ' + json.dumps(data, indent=4) + ';')

    session = None
    try:
        for attempt in range(3):
            try:
                if not os.path.exists(os.path.join(out, 'control.json')):
                    session = session or CableSession(port, key, args, out)
                    session.run([{'name': 'control', 'mult': [1.0] * 13, 'currents': True}])
                meta, t, V, I = load_run(out, 'control')
                sets = vector_sets(meta, t, I)
                jobs = [{'name': name, 'mult': mult} for name, mult in all_runs(sets)
                        if not os.path.exists(os.path.join(out, name + '.json'))]
                if jobs:
                    session = session or CableSession(port, key, args, out)
                    for k in range(0, len(jobs), 13):
                        session.run(jobs[k:k + 13])
                        print(f'  {min(k + 13, len(jobs))}/{len(jobs)} runs saved', flush=True)
                break
            except Exception as e:                       # noqa: BLE001 - restart Chrome and redo what is missing
                print(f'  {type(e).__name__}: {e}; restarting the browser', flush=True)
                if session is not None:
                    try:
                        session.close()
                    except Exception:                    # noqa: BLE001
                        pass
                session = None
                if attempt == 2:
                    raise
    finally:
        if session is not None:
            session.close()
    return analyse(key, out, sets, args)


def vector_sets(meta, t, I):
    cells = meta['current_cells']
    left, mid = cells.index(0), cells.index(meta['n'] // 2)
    rows = (t >= WINDOW_MS[0] - 1e-9) & (t <= WINDOW_MS[1] + 1e-9)
    A0, A1 = I[rows, left, :], I[rows, mid, :]
    sets = {}
    for name, A, cols in (('0d', A0, 13), ('1d', A1, 13), ('1d12', A1[:, :12], 12)):
        _, S, Vt = np.linalg.svd(A, full_matrices=False)
        sets[name] = {'sigma': S.tolist(), 'Vt': Vt.tolist(), 'cols': cols}
    sets['_rows'] = int(rows.sum())
    sets['_max_abs_Idiff_left'] = float(np.max(np.abs(A0[:, 12])))
    return sets


def all_runs(sets):
    for name in ('1d', '0d', '1d12'):
        Vt = np.array(sets[name]['Vt'])
        for i in range(len(Vt)):
            for e in EPS:
                v = list(Vt[i]) + ([] if len(Vt[i]) == 13 else [0.0])      # 1d12: D is not perturbed
                yield f'{name}_v{i}_eps{e:+.1f}', [1.0 + e * x for x in v]


def analyse(key, out, sets, args):
    meta, t, V0, _ = load_run(out, 'control')
    N = meta['n']
    left, mid = 0, N // 2
    q1, q3 = N // 4, 3 * N // 4
    dx = meta['dx_cm']
    stim_rows = (t >= WINDOW_MS[0] - 1e-9) & (t <= WINDOW_MS[1] + 1e-9)
    T = t[stim_rows] - t[stim_rows][0]

    def traces(Vrun, m):
        ta = activation_time(t, Vrun[:, mid])
        dv = m.get('dvdt_max')
        cv = (q3 - q1) * dx / (activation_time(t, Vrun[:, q3]) - activation_time(t, Vrun[:, q1])) * 1000  # cm/s
        return {'left': Vrun[stim_rows, left], 'mid': Vrun[stim_rows, mid], 't_act': ta,
                'mid_act': window(t, Vrun[:, mid], ta)[1] if np.isfinite(ta) else None, 'cv': cv,
                'dv_left': dv[left] if dv else None, 'dv_mid': dv[mid] if dv else None}

    base = traces(V0, meta)
    Tw = window(t, V0[:, mid], base['t_act'])[0]

    def measures(name):
        mr, _, Vr, _ = load_run(out, name)
        tr = traces(Vr, mr)
        m = {'left': H_terms(T, base['left'], tr['left'], base['dv_left'], tr['dv_left']),
             'mid': H_terms(T, base['mid'], tr['mid'], base['dv_mid'], tr['dv_mid']),
             'mid_act': (H_terms(Tw, base['mid_act'], tr['mid_act'], base['dv_mid'], tr['dv_mid'])
                         if tr['mid_act'] is not None else {'H': np.inf, 'H_sampled': np.inf}),
             't_act_ms': tr['t_act'], 'cv_cm_s': tr['cv']}
        return m

    control = measures('control')
    res = {'drug': r.DRUGS[key], 'key': key, 'config': meta, 'rows': sets['_rows'],
           'max_abs_Idiff_left': sets['_max_abs_Idiff_left'],
           'baseline': {'t_act_mid_ms': base['t_act'], 'cv_cm_s': base['cv'],
                        'dvdt_max_left': base['dv_left'], 'dvdt_max_mid': base['dv_mid'],
                        'apd_left': {f: r.compute_apd(base['left'], T, f) for f in (30, 50, 80, 90)},
                        'apd_mid': {f: r.compute_apd(base['mid'], T, f) for f in (30, 50, 80, 90)}},
           'H_control': {k: control[k]['H'] for k in ('left', 'mid', 'mid_act')}, 'sets': {}}
    for name in ('0d', '1d', '1d12'):
        Vt = np.array(sets[name]['Vt'])
        vecs = []
        for i in range(len(Vt)):
            ms = {f'{e:+.1f}': measures(f'{name}_v{i}_eps{e:+.1f}') for e in EPS}
            vecs.append({'v': Vt[i].tolist(), 'sigma': sets[name]['sigma'][i],
                         'H_left': max(ms[e]['left']['H'] for e in ms),
                         'H_mid': max(ms[e]['mid']['H'] for e in ms),
                         'H_mid_act': max(ms[e]['mid_act']['H'] for e in ms),
                         'H_left_sampled': max(ms[e]['left']['H_sampled'] for e in ms),
                         'H_mid_sampled': max(ms[e]['mid']['H_sampled'] for e in ms),
                         'cv_cm_s': {e: ms[e]['cv_cm_s'] for e in ms},
                         't_act_mid_ms': {e: ms[e]['t_act_ms'] for e in ms},
                         'terms': {e: {k: ms[e][k] for k in ('left', 'mid', 'mid_act')} for e in ms}})
        res['sets'][name] = {'sigma': sets[name]['sigma'], 'vectors': vecs}
    res['spaces'] = spaces(res)
    path = os.path.join(ROOT, 'results', 'cable', f'{key}_bcl{args.bcl:g}{args.tag}.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(res, open(path, 'w'), indent=1, default=float)
    write_report(res, path[:-5] + '.md')
    return res


# which measure decides the auxiliary space of which set
MEASURE = {'0d': ('0d', 'H_left'), '1d': ('1d', 'H_mid'), '1d_act': ('1d', 'H_mid_act'), '1d12': ('1d12', 'H_mid'),
           '1d12_act': ('1d12', 'H_mid_act'), '0d_vectors_in_1d': ('0d', 'H_mid'),
           '0d_vectors_in_1d_act': ('0d', 'H_mid_act'),
           '0d_sampled_dvdt': ('0d', 'H_left_sampled'), '1d_sampled_dvdt': ('1d', 'H_mid_sampled')}


def spaces(res):
    out = {}
    for label, (name, h) in MEASURE.items():
        vecs = res['sets'][name]['vectors']
        Vt = np.array([v['v'] for v in vecs])
        out[label] = {}
        for delta in sorted(set(DELTAS) | {5 * x for x in X_SWEEP}):
            S = [i for i, v in enumerate(vecs) if v[h] < delta]
            out[label][f'{delta:g}'] = {'S': S, 'index': None if label.startswith('0d_vectors') else index(Vt, S)}
    return out


def write_report(res, path):
    c, b = res['config'], res['baseline']
    L = [f"# 0D vs 1D: {res['drug']} (BCL {c['bcl']:g} ms)", '',
         f"Cable: {c['n']} cells x {10 * c['dx_cm']:.4f} mm = {c['n'] * c['dx_cm']:.2f} cm, D = {c['D']} cm^2/ms, "
         f"first {c['zero_d_cells']} cells 0D (D = 0, stimulated); prepace {c['prepace_time'] / 1000:g} s, "
         f"{c['beats']} beats, record beat {c['beats'] + 1}; dt = {c['dt']} ms.", '',
         f"Baseline: CV = {b['cv_cm_s']:.1f} cm/s, middle cell activates {b['t_act_mid_ms']:.1f} ms after the stimulus, "
         f"dV/dt_max left / middle = {b['dvdt_max_left'] or float('nan'):.0f} / {b['dvdt_max_mid'] or float('nan'):.0f} mV/ms; "
         f"APD30/50/80/90 left = {', '.join(f'{b['apd_left'][f]:.1f}' for f in (30, 50, 80, 90))} ms, "
         f"middle = {', '.join(f'{b['apd_mid'][f]:.1f}' for f in (30, 50, 80, 90))} ms. "
         f"H(control) left / mid / mid-act = {res['H_control']['left']:.1e} / {res['H_control']['mid']:.1e} / "
         f"{res['H_control']['mid_act']:.1e}; max |Idiff| at the 0D cell = {res['max_abs_Idiff_left']:.1e}.", '']
    for name, title, names in (('0d', '0D (leftmost cell), 13 columns', PARAMS),
                               ('1d', '1D (middle cell), 13 columns (D as a parameter)', PARAMS),
                               ('1d12', '1D (middle cell), 12 columns (D fixed)', r.SCALE_FACTORS)):
        L += [f'## {title}', '', '| v | sigma | main components | H left (0D) | H mid | H mid (activation) |',
              '|---|---|---|---|---|---|']
        for i, v in enumerate(res['sets'][name]['vectors']):
            L.append(f"| v{i} | {v['sigma']:.3g} | {components(v['v'], names)} | {v['H_left']:.3f} | "
                     f"{v['H_mid']:.3f} | {v['H_mid_act']:.3f} |")
        L.append('')
    L += ['## Auxiliary spaces', '', '| measure | ' + ' | '.join(f'delta = {d:g}' for d in DELTAS) + ' |',
          '|---|' + '---|' * len(DELTAS)]
    for label in MEASURE:
        L.append(f'| {label} | ' + ' | '.join(str(res['spaces'][label][f'{d:g}']['S']) for d in DELTAS) + ' |')
    L += ['', '## Identifiability index', '']
    for d in DELTAS:
        L += [f'delta = {d:g}', '', '| parameter | 0D | 1D | 1D (activation) | 1D 12 col | 1D 12 col (activation) |',
              '|---|---|---|---|---|---|']
        sp = res['spaces']
        for k, nm in enumerate(PARAMS):
            row = [sp[lab][f'{d:g}']['index'][k] if k < len(sp[lab][f'{d:g}']['index']) else None
                   for lab in ('0d', '1d', '1d_act', '1d12', '1d12_act')]
            L.append(f'| {nm} | ' + ' | '.join('-' if x is None else f'{x:.2f}' for x in row) + ' |')
        L.append('')
    open(path, 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--drugs', default='none,cisapride,verapamil')
    p.add_argument('--bcl', type=float, default=1000.0, help='pacing period [ms]')
    p.add_argument('--prepace', type=float, default=1e6, help='prepacing time [ms] (0D pipeline: 1000 s)')
    p.add_argument('--beats', type=int, default=20)
    p.add_argument('--post', type=float, default=500.0, help='recording after the stimulus [ms]')
    p.add_argument('--n', type=int, default=256)
    p.add_argument('--dx', type=float, default=24 / 1024, help='cm (as the 24 cm / 1024 px spirals)')
    p.add_argument('--D', type=float, default=0.001, help='cm^2/ms (diffCoef of the 2D apps)')
    p.add_argument('--zero', type=int, default=5, help='number of 0D cells at the left end')
    p.add_argument('--dt', type=float, default=0.02)
    p.add_argument('--spf', type=int, default=2000, help='time steps per animation frame')
    p.add_argument('--tag', default='', help='suffix of the data and result names (tests)')
    p.add_argument('--headless', action='store_true')
    args = p.parse_args()

    drug_dict = pickle.load(open(os.path.join(ROOT, 'drug_dict.pkl'), 'rb'))
    server = ThreadingHTTPServer(('127.0.0.1', r.free_port()), r.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        for key in args.drugs.split(','):
            run_drug(key, drug_dict, server.server_address[1], args)
    finally:
        server.shutdown()


if __name__ == '__main__':
    main()
