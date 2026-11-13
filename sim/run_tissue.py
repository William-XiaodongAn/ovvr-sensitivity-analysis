"""0D, 1D and 2D identifiability with the activation window and currents at every solver step.

Geometry (same dx and D as the 24 cm spirals):
  1d : 1D-TNNP-tissue, N cells (24 cm); the first ZERO cells are isolated (0D) and stimulated; measured cell N/2.
  2d : 2D-TNNP-tissue, N x N cells (24 x 24 cm); the ZERO x ZERO corner cells are isolated and stimulated;
       measured cell: the centre of the 2D tissue.
Protocol as tissue_common.py (BCL, 1000 s prepacing, 20 beats, beat 21, dt = 0.02 ms, dV/dt_max at the solver step).
Window: [t_act - 100, t_act + 400] ms; below BCL 410 ms it ends 10 ms before the next activation (tissue_common.set_window).
Differences from tissue_common.py / run_paced2d.py:
  - the current matrix A and the measure H both use the window [t_act - 100, t_act + 400] ms around the local
    activation (-40 mV upstroke) of the measured cell;
  - the control run records the currents at every solver step (0.04 ms), so the I_Na and diffusion spikes
    (~0.2 ms wide in tissue) are resolved wherever the upstroke falls;
  - the 0D directions are the common basis: every geometry is also perturbed along them, so that the 0D cell
    and the tissue can be compared direction by direction.
Runs: control, eps = +-0.5 along the 13 vectors of the measured cell ('own') and along the 13 vectors of the 0D
cell ('0d', activation window, 0.04 ms). The '0d' runs are measured at the 0D cell (spaces['0d']) and at the
measured cell of the tissue (spaces['0d_tissue']). The 0D cell is also compared with the 0D pipeline (stimulus
window, 0.2 ms samples) through its singular values.

Steady states: after the 1000 s prepacing the state of the whole tissue is saved as steady_states/<tag>.npz;
a later run with the same tag, drug, BCL and numerics loads it instead of prepacing (--no-state prepaces anyway).

    python run_tissue.py --geometry 1d --drugs none,cisapride,verapamil --bcl 1000 --headless
    python run_tissue.py --geometry 2d --drugs none,cisapride,verapamil --bcl 1000 --headless
    python run_tissue.py --geometry 1d --drugs sotalol --bcl 800 --state-only --headless   # only the steady state
    python run_tissue.py --geometry 1d --drugs sotalol --bcl 700 --tag _test --view       # watch it in Chrome
    python run_tissue.py --geometry 1d --drugs none --bcl 800 --analyse-only              # recompute H from saved runs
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

import tissue_common as c
import webgl_common as r

ROOT = r.ROOT
APPS = {'1d': '1D-TNNP-tissue', '2d': '2D-TNNP-tissue'}
EPS = c.EPS
DELTAS = (0.25, 0.375)
X_SWEEP = c.X_SWEEP


STATE_DIR = os.path.join(ROOT, 'steady_states')
TEXTURES = ['vrnk', 'cssr', 'mhjx', 'dfff', 'rsxr']        # the state textures of the apps, in their file order
STATE_KEYS = ['geometry', 'drug', 'dose_x_cmax', 'bcl_ms', 'prepace_ms', 'dt_ms', 'n', 'dx_cm', 'D_cm2_per_ms', 'zero_d_cells']


def app_dir(args):
    return args.app or APPS[args.geometry]


def state_meta(args, key):
    """What defines a steady state (a saved state is used only if all of it matches)."""
    return {'geometry': args.geometry, 'drug': r.DRUGS[key], 'dose_x_cmax': r.DOSE[key], 'bcl_ms': args.bcl,
            'prepace_ms': args.prepace, 'dt_ms': args.dt, 'n': args.n, 'dx_cm': args.dx, 'D_cm2_per_ms': args.D,
            'zero_d_cells': args.zero}


def read_state(path):
    """(textures {name: (height, width, 4) float32}, meta) of a saved steady state."""
    z = np.load(path)
    return {k: z[k] for k in TEXTURES}, json.loads(str(z['meta']))


def state_mismatch(path, args, key):
    meta = read_state(path)[1]
    want = state_meta(args, key)
    return [k for k in STATE_KEYS if meta.get(k) != want[k]]


class Session(c.TissueSession):
    """TissueSession with the app and URL options of this script. state_url: a raw state file served by the local
    server, loaded instead of prepacing."""

    def __init__(self, port, args, out, state_url=None):
        self.out, self.args = out, args
        self.chrome = r.Chrome(headless=args.headless, window_size=(1450, 1000) if args.view else (1100, 650))
        try:
            self._start(port, args, state_url)
        except BaseException:                       # a failed start must not leave the browser running on the GPU
            self.chrome.close()
            raise

    def _start(self, port, args, state_url):
        opts = {'n': args.n, 'dx': args.dx, 'D': args.D, 'zero': args.zero, 'bcl': args.bcl,
                'prepace': int(round(args.prepace)), 'beats': args.beats, 'pre': 100, 'post': args.post,
                'dt': args.dt, 'spf': args.spf, 'dvsub': args.dvdt_sub}
        if args.geometry == '2d':
            opts['patch'] = 'corner'
        if state_url:
            opts['state'] = state_url
        if args.view:
            opts['view'] = 1
        self.chrome.call('Page.navigate', url=f'http://127.0.0.1:{port}/{app_dir(args)}/index.html?'
                                              f'{urllib.parse.urlencode(opts)}')
        for _ in range(300):
            if self.chrome.eval("typeof window.tissue !== 'undefined'"):
                break
            time.sleep(0.2)
        else:
            raise RuntimeError('app did not load')
        self.config = self.chrome.eval('window.tissue.config')
        print(f'  WebGL renderer: {self.chrome.eval(r.WEBGL_RENDERER)}', flush=True)
        print(f'  config: {self.config}', flush=True)
        self.wait_idle(24 * 3600, 'load state' if state_url else 'prepace')

    def save_state(self, path, meta):
        """Save the state the runs start from (after the prepace) as path (.npz: the textures + meta)."""
        raw = os.path.join(self.out, 'steady_state.f32')
        if os.path.exists(raw):
            os.remove(raw)
        self.chrome.eval("window.tissue.saveState('steady_state.f32')")
        self.wait_idle(600, 'save state')
        n, geo = self.args.n, self.args.geometry
        shape = (len(TEXTURES), 1 if geo == '1d' else n, n, 4)
        for _ in range(120):
            if os.path.exists(raw) and os.path.getsize(raw) == 4 * int(np.prod(shape)):
                break
            time.sleep(0.5)
        else:
            raise RuntimeError(f'steady state not received ({raw})')
        a = np.fromfile(raw, dtype=np.float32).reshape(shape)
        meta = dict(meta, drug_block=self.config['drug_block'], textures=TEXTURES, shape=list(shape[1:]),
                    app=app_dir(self.args), made=time.strftime('%Y-%m-%d %H:%M'))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        np.savez_compressed(path, meta=np.array(json.dumps(meta)), **{k: a[i] for i, k in enumerate(TEXTURES)})
        os.remove(raw)
        print(f'  steady state saved: {os.path.relpath(path, ROOT)}', flush=True)


def probes(meta):
    """(index of the 0D cell, index of the measured cell) in the V and current arrays."""
    if meta.get('geometry', '1d').startswith('2d'):
        return {'v0': 0, 'vm': 1, 'i0': 0, 'im': 1}
    cells = meta['current_cells']
    return {'v0': 0, 'vm': meta['n'] // 2, 'i0': cells.index(0), 'im': cells.index(meta['n'] // 2)}


def load_run(out, name):
    meta = json.load(open(os.path.join(out, name + '.json')))
    n = meta['n_samples']
    V = np.fromfile(os.path.join(out, name + '_V.f32'), dtype=np.float32).astype(float)
    V = V.reshape(n, -1)
    t = meta['t0'] + np.arange(n) * meta['record_interval']
    I = tI = None
    if meta['currents']:
        nI = meta['n_samples_I']
        I = np.fromfile(os.path.join(out, name + '_I.f32'), dtype=np.float32).astype(float)
        I = I.reshape(nI, -1, len(c.CURRENTS))
        tI = meta['t0'] + np.arange(nI) * meta['time_step']
    return meta, t, V, tI, I


def drop_frozen(out, names):
    """Runs in which even the stimulated cell (column 0: 1D tissue cell 0 / 2D tissue corner probe) never depolarises: the page
    stopped advancing (seen in 2D with V constant at rest, and in 1D with V constant at +22 mV). Their files are removed so that
    the next attempt redoes them. Returns the names removed."""
    bad = []
    for n in names:
        if not os.path.exists(os.path.join(out, n + '.json')):
            continue
        v0 = load_run(out, n)[2][:, 0]
        if v0.max() - v0.min() < 50.0:           # no AP at all: the page stopped (V constant, at rest or depolarised)
            bad.append(n)
            for suffix in ('.json', '_V.f32', '_I.f32'):
                if os.path.exists(os.path.join(out, n + suffix)):
                    os.remove(os.path.join(out, n + suffix))
    return bad


def act_rows(tI, t_act):
    return (tI >= t_act + c.WINDOW_MS[0] - 1e-9) & (tI <= t_act + c.WINDOW_MS[1] + 1e-9)


def vector_sets(args, meta, t, V, tI, I):
    p = probes(meta)
    sets = {}
    ta_m = c.activation_time(t, V[:, p['vm']])
    _, S, Vt = np.linalg.svd(I[act_rows(tI, ta_m), p['im'], :], full_matrices=False)
    sets['own'] = {'sigma': S.tolist(), 'Vt': Vt.tolist(), 'rows': int(act_rows(tI, ta_m).sum())}
    ta_0 = c.activation_time(t, V[:, p['v0']])
    A0 = I[act_rows(tI, ta_0), p['i0'], :]
    _, S0, Vt0 = np.linalg.svd(A0, full_matrices=False)
    sets['0d'] = {'sigma': S0.tolist(), 'Vt': Vt0.tolist(), 'rows': int(len(A0))}
    # the 0D pipeline's matrix: stimulus window, every 5th step (0.2 ms), 12 columns
    k = np.round((tI - tI[0]) / meta['time_step']).astype(int)
    coarse = (k % meta['record_every'] == 0) & (tI >= c.WINDOW_MS[0] - 1e-9) & (tI <= c.WINDOW_MS[1] + 1e-9)
    _, Sc, _ = np.linalg.svd(I[coarse, p['i0'], :12], full_matrices=False)
    sets['_sigma_0d_coarse'] = Sc.tolist()
    sets['_max_abs_Idiff_0d'] = float(np.max(np.abs(A0[:, 12])))
    return sets


def run_sets(args):
    """The direction sets that are run: the measured cell's own; the 0D cell's in 1D (always) and in 2D (--with-0d)."""
    return ('own', '0d') if args.geometry == '1d' or args.with_0d else ('own',)


def all_runs(args, sets):
    for name in run_sets(args):
        for i, v in enumerate(sets[name]['Vt']):
            for e in EPS:
                yield f'{name}_v{i}_eps{e:+.1f}', [1.0 + e * x for x in v]


def run_drug(key, drug_dict, port, args):
    tag = f'{args.geometry}_{key}_bcl{args.bcl:g}{args.tag}'
    out = os.path.join(ROOT, 'data', 'tissue', tag)
    os.makedirs(out, exist_ok=True)
    r.Handler.save_dir = out
    print(f'\n=== {tag}: {r.DRUGS[key]} ===', flush=True)
    if not args.analyse_only:
        with open(os.path.join(ROOT, app_dir(args), 'drug_data.js'), 'w') as f:
            f.write('const drugData = ' + json.dumps(r.drug_data(drug_dict, key), indent=4) + ';')
    # steady state: this tag's file, else the paper's (_L24) if drug, BCL and numerics are the same
    spath = os.path.join(STATE_DIR, f'{tag}.npz')    # where a new one is saved
    candidates = [os.path.join(STATE_DIR, f'{args.geometry}_{key}_bcl{args.bcl:g}{t}.npz') for t in dict.fromkeys([args.tag, '_L24'])]

    def find_state():
        for f in candidates:
            if os.path.exists(f):
                bad = state_mismatch(f, args, key)
                if not bad:
                    return f
                print(f'  {os.path.relpath(f, ROOT)} not used: different {bad}', flush=True)
        return None

    def state_url():
        """The saved steady state as a raw file served to the page, or None (prepace)."""
        f = None if args.no_state else find_state()
        if f is None:
            return None
        raw = os.path.join(out, os.path.basename(f)[:-4] + '.f32')
        tex = read_state(f)[0]
        np.stack([tex[k] for k in TEXTURES]).astype(np.float32).tofile(raw)
        print(f'  steady state from {os.path.relpath(f, ROOT)} (no prepace)', flush=True)
        return '/' + os.path.relpath(raw, ROOT).replace(os.sep, '/')

    def new_session():
        url = state_url()
        s = Session(port, args, out, url)
        if url is None and not os.path.exists(spath):     # 2D states (80 MB) are in .gitignore
            s.save_state(spath, state_meta(args, key))
        return s

    if args.analyse_only:                            # H, spaces and indices again from the saved runs
        meta, t, V, tI, I = load_run(out, 'control')
        sets = vector_sets(args, meta, t, V, tI, I)
        missing = [n for n, _ in all_runs(args, sets) if not os.path.exists(os.path.join(out, n + '.json'))]
        if missing:
            raise SystemExit(f'{tag}: {len(missing)} runs missing (e.g. {missing[0]}); run without --analyse-only')
        return analyse(key, out, sets, args, tag)
    if args.state_only:                              # the steady state (and with --check-control one control beat)
        if find_state() is not None and not args.check_control:
            print(f'  {os.path.relpath(find_state(), ROOT)} exists', flush=True)
            return None
        session = new_session()
        try:
            if args.check_control:
                session.run([{'name': 'state_check', 'mult': [1.0] * 13}])
        finally:
            session.close()
        return None
    session = None
    try:
        for attempt in range(3):
            try:
                if not os.path.exists(os.path.join(out, 'control.json')):
                    session = session or new_session()
                    session.run([{'name': 'control', 'mult': [1.0] * 13, 'currents': True}])
                meta, t, V, tI, I = load_run(out, 'control')
                sets = vector_sets(args, meta, t, V, tI, I)
                jobs = [{'name': n, 'mult': m} for n, m in all_runs(args, sets)
                        if not os.path.exists(os.path.join(out, n + '.json'))]
                if jobs:
                    session = session or new_session()
                    for k in range(0, len(jobs), 13):
                        session.run(jobs[k:k + 13])
                        print(f'  {min(k + 13, len(jobs))}/{len(jobs)} runs saved', flush=True)
                bad = drop_frozen(out, ['control'] + [n for n, _ in all_runs(args, sets)])
                if bad:
                    raise RuntimeError(f'stimulated cell never fired (frozen page) in {bad}, files removed')
                break
            except Exception as e:                       # noqa: BLE001 - restart Chrome and redo what is missing
                if args.view and not args.headless and session is not None and not session.chrome.window_open():
                    print('  the window was closed: stopped (finished runs are kept; the same command continues)', flush=True)
                    raise SystemExit(1) from None
                print(f'  {type(e).__name__}: {e}; restarting the browser', flush=True)
                if session is not None:
                    try:
                        session.close()
                    except Exception:                    # noqa: BLE001
                        pass
                session = None
                if attempt == 2:
                    raise
        res = analyse(key, out, sets, args, tag)
        if args.view and not args.headless and session is not None:
            session.chrome.eval(f'window.tissue.showResult({json.dumps(result_text(res, tag))})')
            print('  the results are shown in the Chrome window; close it to finish', flush=True)
            while session.chrome.window_open():
                time.sleep(1)
    finally:
        if session is not None:
            session.close()
    return res


def result_text(res, tag):
    """Insensitive spaces and indices (delta = 0.25) for the view window."""
    sp, geo = res['spaces'], res['geometry'].upper()
    sets = [(n, lab) for n, lab in (('0d', '0D'), ('0d_tissue', geo + '*'), ('own', geo)) if n in sp]
    L = [f'Results (also in results/tissue/{tag}.md)', '']
    for n, lab in sets:
        L.append(f"  {lab}: insensitive directions S (max H < 0.25) = {sp[n]['0.25']['S']}")
    L += [f'  ({geo}*: {geo} tissue along the 0D directions)', '', '  index      ' + ''.join(f'{lab:>7s}' for _, lab in sets)]
    for k, p in enumerate(c.PARAMS):
        L.append(f'  {p:10s} ' + ''.join(f"{sp[n]['0.25']['index'][k]:7.2f}" for n, _ in sets))
    return '\n'.join(L)


def analyse(key, out, sets, args, tag):
    meta, t, V0, _, _ = load_run(out, 'control')
    p = probes(meta)
    Tw = np.arange(round((c.WINDOW_MS[1] - c.WINDOW_MS[0]) / 0.2) + 1) * 0.2

    def trace(Vr, m, v_index, dv_index):
        ta = c.activation_time(t, Vr[:, v_index])
        return {'t_act': ta, 'v': c.window(t, Vr[:, v_index], ta)[1] if np.isfinite(ta) else None,
                'dv': m['dvdt_max'][dv_index]}

    dv_m = p['vm']                                  # dvdt_max: per cell (1d) or per probe (2d)
    base_m = trace(V0, meta, p['vm'], dv_m)
    base_0 = trace(V0, meta, p['v0'], p['v0'])

    def H(name):
        """H of one run at the measured cell ('m') and at the 0D cell ('0')."""
        mr, _, Vr, _, _ = load_run(out, name)
        hs = {}
        for which, base, vi in (('m', base_m, p['vm']), ('0', base_0, p['v0'])):
            tr = trace(Vr, mr, vi, vi)
            h = c.H_terms(Tw, base['v'], tr['v'], base['dv'], tr['dv']) if tr['v'] is not None else {'H': np.inf}
            h['t_act'] = tr['t_act']
            hs[which] = h
        return hs

    res = {'drug': r.DRUGS[key], 'key': key, 'geometry': args.geometry, 'config': meta, 'window_ms': list(c.WINDOW_MS),
           'baseline': {'t_act_measured_ms': base_m['t_act'], 't_act_0d_ms': base_0['t_act'],
                        'dvdt_max_measured': base_m['dv'], 'dvdt_max_0d': base_0['dv'],
                        'apd_measured': {f: r.compute_apd(base_m['v'], Tw, f) for f in (30, 50, 80, 90)},
                        'apd_0d': {f: r.compute_apd(base_0['v'], Tw, f) for f in (30, 50, 80, 90)}},
           'H_control': H('control')['m']['H'], 'rows_A': sets['own']['rows'],
           'sigma_0d_coarse': sets['_sigma_0d_coarse'], 'max_abs_Idiff_0d': sets['_max_abs_Idiff_0d'], 'sets': {}}
    for name, which in [x for x in (('own', 'm'), ('0d', '0')) if x[0] in run_sets(args)]:
        vecs = []
        for i, v in enumerate(sets[name]['Vt']):
            hs = {f'{e:+.1f}': H(f'{name}_v{i}_eps{e:+.1f}') for e in EPS}
            vec = {'v': v, 'sigma': sets[name]['sigma'][i], 'H': max(h[which]['H'] for h in hs.values()),
                   'terms': {e: h[which] for e, h in hs.items()}}
            if name == '0d':                        # the same runs at the measured cell of the tissue
                vec['H_tissue'] = max(h['m']['H'] for h in hs.values())
                vec['terms_tissue'] = {e: h['m'] for e, h in hs.items()}
            vecs.append(vec)
        res['sets'][name] = {'sigma': sets[name]['sigma'], 'vectors': vecs}
    res['spaces'] = {}
    for space, name, field in (('own', 'own', 'H'), ('0d', '0d', 'H'), ('0d_tissue', '0d', 'H_tissue')):
        if name not in res['sets']:
            continue
        vecs = res['sets'][name]['vectors']
        Vt = np.array([v['v'] for v in vecs])
        res['spaces'][space] = {f'{d:g}': {'S': (S := [i for i, v in enumerate(vecs) if v[field] < d]), 'index': c.index(Vt, S)}
                                for d in sorted(set(DELTAS) | {5 * x for x in X_SWEEP})}
    path = os.path.join(ROOT, 'results', 'tissue', f'{tag}.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(res, open(path, 'w'), indent=1, default=float)
    write_report(res, path[:-5] + '.md')
    return res


def write_report(res, path):
    cfg, b = res['config'], res['baseline']
    geo = ('1D tissue of %d cells' % cfg['n']) if res['geometry'] == '1d' else ('2D tissue of %d x %d cells' % (cfg['n'], cfg['n']))
    L = [f"# {res['geometry'].upper()}: {res['drug']} (BCL {cfg['bcl']:g} ms, activation window, currents every 0.04 ms)", '',
         f"{geo}, dx = {10 * cfg['dx_cm']:.4f} mm ({cfg['n'] * cfg['dx_cm']:.0f} cm), D = {cfg['D']} cm^2/ms, "
         f"{cfg['zero_d_cells']} isolated stimulated cells per side at the {'left end' if res['geometry'] == '1d' else 'corner'}; "
         f"prepace {cfg['prepace_time'] / 1000:g} s{' (saved steady state steady_states/' + os.path.basename(cfg['state_file'])[:-4] + '.npz)' if cfg.get('state_file') else ''}, "
         f"{cfg['beats']} beats, beat {cfg['beats'] + 1}; A has {res['rows_A']} rows.", '',
         f"Measured cell: activation {b['t_act_measured_ms']:.1f} ms after the stimulus, dV/dt_max {b['dvdt_max_measured']:.0f} mV/ms, "
         f"APD30/50/80/90 {', '.join(f'{b['apd_measured'][f]:.1f}' for f in (30, 50, 80, 90))} ms. 0D cell: activation "
         f"{b['t_act_0d_ms']:.1f} ms, APD90 {b['apd_0d'][90]:.1f} ms; max |Idiff| = {res['max_abs_Idiff_0d']:.1e}. "
         f"H(control) = {res['H_control']:.1e}.", '',
         f"0D cell singular values, stimulus window at 0.2 ms (the 0D pipeline's matrix): "
         f"{', '.join(f'{x:.4g}' for x in res['sigma_0d_coarse'][:5])} ...", '']
    geo = res['geometry'].upper()
    for name, spaces, title in (('own', [('own', '')], f'{geo} vectors, measured cell'),
                                ('0d', [('0d', '0D cell'), ('0d_tissue', f'{geo} tissue')],
                                 f'0D vectors (0.04 ms, activation window) at the 0D cell and at the measured cell of the {geo} tissue')):
        if name not in res['sets']:
            continue
        both = name == '0d'
        L += [f'## {title}', '', '| v | sigma | main components | H |' + (f' H {geo} tissue |' if both else ''),
              '|---|---|---|---|' + ('---|' if both else '')]
        for i, v in enumerate(res['sets'][name]['vectors']):
            L.append(f"| v{i} | {v['sigma']:.3g} | {c.components(v['v'], c.PARAMS)} | {v['H']:.3f} |"
                     + (f" {v['H_tissue']:.3f} |" if both else ''))
        for space, label in spaces:
            sp = res['spaces'][space]
            L += ['', (f'{label}: ' if label else '') + ' · '.join(f"S (δ = {d:g}) = {sp[f'{d:g}']['S']}" for d in DELTAS)]
        cols = [(space, label, d) for space, label in spaces for d in DELTAS]
        L += ['', '| parameter | ' + ' | '.join(f'index δ = {d:g}' + (f' ({label})' if label else '') for _, label, d in cols) + ' |',
              '|---|' + '---|' * len(cols)]
        for k, nm in enumerate(c.PARAMS):
            L.append(f'| {nm} | ' + ' | '.join(f"{res['spaces'][space][f'{d:g}']['index'][k]:.2f}" for space, _, d in cols) + ' |')
        L.append('')
    open(path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--geometry', choices=('1d', '2d'), required=True)
    p.add_argument('--drugs', default='none,cisapride,verapamil')
    p.add_argument('--bcl', type=float, default=1000.0)
    p.add_argument('--prepace', type=float, default=1e6)
    p.add_argument('--beats', type=int, default=20)
    p.add_argument('--post', type=float, default=900.0, help='recording after the stimulus [ms]: must reach t_act + 400')
    p.add_argument('--n', type=int, default=1024)
    p.add_argument('--dx', type=float, default=24 / 1024)
    p.add_argument('--D', type=float, default=0.001)
    p.add_argument('--zero', type=int, default=None, help='isolated cells (1d) or cells per side (2d); default 4 / 2')
    p.add_argument('--dt', type=float, default=0.02)
    p.add_argument('--spf', type=int, default=None)
    p.add_argument('--tag', default='_L24')
    p.add_argument('--headless', action='store_true')
    p.add_argument('--state-only', action='store_true', help='only make (and save) the steady state, no runs')
    p.add_argument('--check-control', action='store_true', help='with --state-only: also one control beat (state_check)')
    p.add_argument('--no-state', action='store_true', help='prepace even if a saved steady state exists')
    p.add_argument('--app', default=None, help='app folder relative to sim/ (a copy, for runs in parallel)')
    p.add_argument('--view', action='store_true', help='show the simulation in a Chrome window (same results, slower)')
    p.add_argument('--analyse-only', action='store_true', help='only recompute H, spaces and indices from the saved runs')
    p.add_argument('--with-0d', action='store_true', help='2d: also perturb along the 0D directions (common basis)')
    p.add_argument('--dvdt-sub', type=int, default=1, choices=(1, 2),
                   help='dV/dt_max sampled every dt (1, default) or every 2 dt = 0.04 ms (2, the runs before 2026-11-12)')
    args = p.parse_args()
    args.zero = args.zero or (4 if args.geometry == '1d' else 2)
    c.set_window(args.bcl)
    if args.view:                                    # fewer steps per frame: smooth display; the results do not change
        args.spf = args.spf or (200 if args.geometry == '1d' else 50)
    args.spf = args.spf or (2000 if args.geometry == '1d' else 200)
    drug_dict = pickle.load(open(os.path.join(ROOT, 'drug_dict.pkl'), 'rb'))
    if args.analyse_only:
        for key in args.drugs.split(','):
            run_drug(key, drug_dict, None, args)
        return
    server = ThreadingHTTPServer(('127.0.0.1', r.free_port()), r.Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        for key in args.drugs.split(','):
            run_drug(key, drug_dict, server.server_address[1], args)
    finally:
        server.shutdown()


if __name__ == '__main__':
    main()
