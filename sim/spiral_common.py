"""S1S2 spirals in 2D-TNNP-spiral, driven over the Chrome DevTools protocol.

Initial state: the 1000 s steady state of the single cell paced at 1 Hz with the drug, computed in WebGL
(webgl_steady_state, saved as steady_states/spiral_<drug>.json), is loaded into every cell of the 2D tissue
(the 2D tissue is uniform before S1). run_spiral.py always uses this state. The authors' MATLAB states
(initial_states/*.mat, not in this repository) are used only by the older spiral_features.py runs and only
if the file exists; with prepace_ms the whole 2D tissue is prepaced in WebGL instead.
Each run then does what the 0D perturbation runs do before recording (20 beats at 1 Hz with the
currents scaled by `multipliers`), followed by S1S2 and the spiral.

The S2 time is searched automatically: every attempt restores the state after the 20 beats, applies
S1 and S2 and runs until 1 s after S2; the attempt is classified from the phase singularities (PS)
    single   : exactly one PS                      -> spiral initiated
    multiple : more than one PS                    -> rejected
    early    : no PS, the S2 wave did not propagate (S2 region still refractory)
    late     : no PS, the S2 wave propagated freely (no unidirectional block)
The window [earliest, latest] S2 time giving a single spiral is bracketed to S2_TOL, S2 is placed in
its middle and that attempt is continued and recorded. If the middle does not give a single spiral (the S2 times
that do are not always one interval), the tested S2 time nearest to the middle that gave one is used.

    python spiral_common.py                          # no drug, unperturbed, 8 s of spiral, dt = 0.02 ms
    python spiral_common.py --spiral 3000 --dt 0.1 --tag _test   # quick test

Output: data/spiral/<drug><tag>/ and results/spiral_<drug><tag>.{json,png}.
"""
import argparse
import json
import os
import pickle
import shutil
import threading
import time
from http.server import ThreadingHTTPServer

import numpy as np
from scipy.io import loadmat

import webgl_common as r
from analyze_spiral import analyze, phase_singularities, to_mV

SPIRAL_APP = '2D-TNNP-spiral'
STATES = {'none': 'tentusscher_init.mat', 'verapamil': 'tentusscher_init_verapamil.mat',
          'cisapride': 'tentusscher_init_cisapride.mat'}
S2_STEP = 20.0     # ms, step while looking for a first successful S2
S2_TOL = 2.0       # ms, resolution of the window edges
MAX_ATTEMPTS = 60
S2_SAME = 0.11     # ms, two S2 times closer than this are the same attempt: the app moves S2 to its time grid (488.5 -> 488.52 ms)


class NoSpiral(RuntimeError):
    """No S2 time gave a single spiral (a result, not a failure of the machinery)."""


def state_textures(y):
    """CellML state order (Xr1 Xr2 Xs m h j d f f2 fCass s r Ca_i R' Ca_SR Ca_ss Na_i V K_i) -> textures."""
    y = [float(v) for v in y]
    return {'u_vrnk': [y[17], y[13], y[16] - 9.0, y[18] - 136.0],      # Na_i, K_i stored as offsets
            'u_cssr': [y[12], y[15], y[14], 0.0],
            'u_mhjx': [y[3], y[4], y[5], y[2]],
            'u_dfff': [y[6], y[7], y[8], y[9]],
            'u_rsxr': [y[11], y[10], y[0], y[1]]}


def write_drug_data(drug_dict, key):
    data = r.drug_data(drug_dict, key)                  # EFTPCmax scaled by the dose of the key
    with open(os.path.join(r.ROOT, SPIRAL_APP, 'drug_data.js'), 'w') as f:
        f.write('const drugData = ' + json.dumps(data, indent=4) + ';')


def wait_status(chrome, prefix, t0, timeout=600):
    last, start = None, time.time()
    while True:
        if time.time() - start > timeout:
            raise TimeoutError(f'waited {timeout} s for {prefix!r}, status {last!r}, error {chrome.eval("window.simError")!r}')
        status = chrome.eval('window.simStatus')
        error = chrome.eval("window.simError || (window.ComputeGL && ComputeGL.gl.isContextLost() ? 'webgl context lost' : null)")
        if error:
            raise RuntimeError(f'page error: {error}')
        if status != last and not status.startswith(('attempt', 'checking', 'queued')):
            print(f'{time.time() - t0:7.0f} s  {status}', flush=True)
        last = status
        if status.startswith(prefix):
            return status
        time.sleep(0.5)


def command(chrome, cmd):
    # set the status in the same call, so a stale status of the previous step is never read
    chrome.eval('window.simCommand = ' + json.dumps(cmd) + "; window.simStatus = 'queued'")


def core_pair(h):
    """Check frame with three PS of net winding +-1: one spiral plus a +/- pair (seen for ~30 ms at a broad core)."""
    return h['outcome'] == 'multiple' and h.get('n_PS') == 3 and abs(h.get('net_PS', 0)) == 1


class S2Search:
    def __init__(self, chrome, out, t0):
        self.chrome, self.out, self.t0 = chrome, out, t0
        self.history = []

    def attempt(self, s2_time, extra=False):
        if len(self.history) >= MAX_ATTEMPTS and not extra:
            raise NoSpiral(f'no S2 window found in {MAX_ATTEMPTS} attempts')
        command(self.chrome, {'action': 'attempt', 's2_time': s2_time})
        n = int(wait_status(self.chrome, 'check ', self.t0).split()[1])
        info = json.load(open(r.wait_for(os.path.join(self.out, f'check_{n}.json'))))
        size = int(self.chrome.eval('window.simConfig.snapshot_size'))
        frames = to_mV(np.fromfile(r.wait_for(os.path.join(self.out, f'check_{n}.u8')), dtype=np.uint8).reshape(2, size, size))
        # a uniform field at ~0 mV is a zero readback (lost context); a uniform field at rest is a result
        if frames[1].max() - frames[1].min() < 1.0 and abs(frames[1].mean()) < 10.0:
            raise RuntimeError(f'uniform check frame (V = {frames[1].mean():.1f} mV): readback or context failure')
        pts, signs = phase_singularities(frames[0], frames[1])
        info['n_PS'], info['net_PS'] = len(pts), int(round(float(np.sum(signs))))
        if info['s2_time'] is None:
            info['outcome'] = 'no S2'
        elif len(pts) == 1:
            info['outcome'] = 'single'
        elif len(pts) > 1:
            info['outcome'] = 'multiple'
        else:
            info['outcome'] = 'late' if info['propagated'] else 'early'
        print(f"    attempt {n}: S2 = {info['s2_time']} ms ({info['s2_rule']}) -> {info['outcome']}", flush=True)
        self.history.append(info)
        return info

    def outcome(self, s2_time):
        for h in self.history:
            if h['s2_time'] is not None and abs(h["s2_time"] - s2_time) < S2_SAME:
                return h['outcome']
        return self.attempt(s2_time)['outcome']

    def run(self):
        first = self.attempt(None)                       # first guess: S2 when the probe has recovered
        t = first['s2_time']
        if t is None:
            t = (first['t_probe_excited'] or 100.0) + 300.0
            o = self.outcome(t)
        else:
            o = first['outcome']
        lo = hi = None                                   # latest 'early', earliest 'late'
        while o != 'single':
            if o == 'early':
                lo = t if lo is None else max(lo, t)
            elif o == 'late':
                hi = t if hi is None else min(hi, t)
            if lo is not None and hi is not None:
                if hi - lo <= S2_TOL:
                    raise NoSpiral(f'S2 window narrower than {S2_TOL} ms')
                t = 0.5 * (lo + hi)
            elif o == 'early':
                t += S2_STEP
            elif o == 'late':
                t -= S2_STEP
            else:                                        # multiple: try a slightly later S2
                t += S2_STEP / 2
            # an S2 time tested before would be answered from the history and the steps above would repeat for ever
            # (seen: multiple, multiple, late, back to the first; or 'multiple' in the middle of early and late).
            # Without an 'early' (or 'late') bound the search first goes on beyond the tested range in steps of
            # S2_STEP, so that the whole vulnerable window is scanned before any refinement (BCL 1200, v0 +0.5: 40
            # attempts were spent refining 478-499 ms while the neighbouring BCLs have the window at 335-490 ms); with
            # both bounds it tests the middle of the widest untested gap between them.
            tested = sorted({h['s2_time'] for h in self.history if h['s2_time'] is not None
                             and (lo is None or h['s2_time'] >= lo) and (hi is None or h['s2_time'] <= hi)})
            if any(abs(t - s) < S2_SAME for s in tested):
                if lo is None:
                    t = tested[0] - S2_STEP
                elif hi is None:
                    t = tested[-1] + S2_STEP
                else:
                    width, t = max((q - p, 0.5 * (p + q)) for p, q in zip(tested, tested[1:]))
                    if width <= S2_TOL:
                        raise NoSpiral(f'no S2 time with a single spiral at a resolution of {S2_TOL} ms')
            o = self.outcome(t)
        t_ok = t
        a = lo                                           # lower edge
        if a is None:
            a = t_ok
            while self.outcome(a - S2_STEP) == 'single':
                a -= S2_STEP
            a -= S2_STEP
        b = t_ok
        while b - a > S2_TOL:
            m = 0.5 * (a + b)
            if self.outcome(m) == 'single':
                b = m
            else:
                a = m
        c, d = t_ok, hi                                  # upper edge
        if d is None:
            d = t_ok
            while self.outcome(d + S2_STEP) == 'single':
                d += S2_STEP
            d += S2_STEP
        while d - c > S2_TOL:
            m = 0.5 * (c + d)
            if self.outcome(m) == 'single':
                c = m
            else:
                d = m
        mid = 0.5 * (b + c)
        final = self.attempt(mid)
        if final['outcome'] != 'single':
            # the S2 times giving a single spiral are not always one interval (e.g. single at 445 and 450 ms, multiple
            # in between): take the tested S2 time nearest to the middle that gave a single spiral and repeat it, so
            # that it is the attempt that is continued
            singles = [h['s2_time'] for h in self.history if h['outcome'] == 'single' and h['s2_time'] is not None]
            t = min(singles, key=lambda s: abs(s - mid))
            print(f"    S2 = {mid:.2f} ms in the middle of the window ({b:.1f}, {c:.1f}) gave {final['outcome']}; "
                  f'using the nearest tested S2 with a single spiral, {t:.2f} ms', flush=True)
            final = self.attempt(t)
            if final['outcome'] != 'single':
                raise NoSpiral(f'S2 = {t:.2f} ms did not give a single spiral again (window ({b:.1f}, {c:.1f}))')
        return (b, c), final

    def run_or_core_pair(self):
        """run(); if no S2 time gives one PS in the check frame, take the middle one of the tested S2 times whose check
        frame has three PS of net winding +-1 and continue that one. The check is one instant, 1000 ms after S2, and a
        broad core shows a +/- pair next to the tip for ~30 ms at a time (BCL 1200, v0 +0.5: three PS at every S2 from
        336 to 486 ms, one PS in 648 of 659 frames of the 8 s spiral). Whether the run is a single spiral is decided
        as for every run by the PS count of the 8 s spiral (spiral_features: breakup if under 95 % single)."""
        try:
            return self.run()
        except NoSpiral as e:
            times = sorted(h['s2_time'] for h in self.history if core_pair(h))
            if not times:
                raise
            t = times[len(times) // 2]
            print(f'    no S2 time with one PS in the check frame ({e}); {len(times)} S2 times from {times[0]:.1f} to '
                  f'{times[-1]:.1f} ms have three PS of net winding 1, continuing S2 = {t:.2f} ms', flush=True)
            final = self.attempt(t, extra=True)
            if not core_pair(final):
                raise NoSpiral(f'S2 = {t:.2f} ms did not give three PS of net winding 1 again') from e
            final['outcome'] = 'core pair'
            return (times[0], times[-1]), final


def state_path(drug, bcl=1000):
    """steady_states/spiral_<drug>.json (BCL 1000 ms) or spiral_<drug>_bcl<BCL>.json."""
    return os.path.join(r.ROOT, 'steady_states', f'spiral_{drug}' + ('' if bcl == 1000 else f'_bcl{bcl:g}') + '.json')


def initial_textures(drug, webgl=False, bcl=1000):
    """1000 s steady state of a drug at the BCL: the WebGL one (webgl_steady_state, state_path), or with webgl=False
    the authors' MATLAB state (1 Hz) where that file exists (initial_states/*.mat)."""
    if bcl == 1000 and drug in STATES and not webgl and os.path.exists(os.path.join(r.ROOT, 'initial_states', STATES[drug])):
        return state_textures(np.asarray(loadmat(os.path.join(r.ROOT, 'initial_states', STATES[drug]))['states']).ravel())
    return json.load(open(state_path(drug, bcl)))['textures']


def webgl_steady_state(drug, dt=0.02, prepace_ms=1e6, headless=True, bcl=1000):
    """Pace a uniform 16x16 2D tissue (= one cell) at the BCL for prepace_ms with the drug model in WebGL and
    return its state in the texture layout of load_state."""
    session = SpiralSession(drug, spiral_ms=100, dt=dt, prepace_ms=prepace_ms, headless=headless, size=16, ds=0.4, snap=16,
                            bcl=bcl)
    try:
        command(session.chrome, {'action': 'get_state'})
        wait_status(session.chrome, 'state', session.t0)
        return session.chrome.eval('window.simState')
    finally:
        session.close()


class SpiralSession:
    """One Chrome page per drug: the initial state is set once, then any number of runs."""

    def __init__(self, drug, spiral_ms=8000, dt=0.02, prepace_ms=None, headless=True, size=512, ds=12.0, snap=256,
                 extra=None, webgl_state=False, bcl=1000):
        """extra: more URL options of the app (e.g. {'s1dur': 1, 's2dur': 1}); webgl_state: start from the
        WebGL steady state even for the drugs that have a MATLAB state; bcl: period of the prepacing and of the
        perturbed beats before S1 (S1 comes one BCL after the last beat)."""
        self.drug, self.t0 = drug, time.time()
        with open(os.path.join(r.ROOT, 'drug_dict.pkl'), 'rb') as f:
            write_drug_data(pickle.load(f), drug)
        self.server = ThreadingHTTPServer(('127.0.0.1', r.free_port()), r.Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.chrome = r.Chrome(headless=headless)
        try:
            self._start(drug, spiral_ms, dt, prepace_ms, size, ds, snap, extra, webgl_state, bcl)
        except BaseException:                       # a failed start must not leave the browser running on the GPU
            self.close()
            raise

    def _start(self, drug, spiral_ms, dt, prepace_ms, size, ds, snap, extra, webgl_state, bcl):
        prepace = 0 if prepace_ms is None else int(round(prepace_ms))
        url = (f'http://127.0.0.1:{self.server.server_address[1]}/{SPIRAL_APP}/index.html?save=post'
               f'&prepace={prepace}&spiral={int(round(spiral_ms))}&dt={dt}&size={size}&ds={ds:g}&snap={snap}'
               + ('' if bcl == 1000 else f'&bcl={bcl:g}')
               + ''.join(f'&{k}={v}' for k, v in (extra or {}).items()))
        self.chrome.call('Page.navigate', url=url)
        for _ in range(300):
            if self.chrome.eval("typeof window.simConfig !== 'undefined' && typeof document.env !== 'undefined'"):
                break
            time.sleep(0.2)
        else:
            raise RuntimeError('spiral app did not load')
        self.config = self.chrome.eval('window.simConfig')
        print(f'WebGL renderer: {self.chrome.eval(r.WEBGL_RENDERER)}')
        print(f'protocol: {self.config}', flush=True)
        if (self.config['prepace_time'] != prepace or abs(self.config['dt'] - dt) > 1e-12
                or self.config['width'] != size or abs(self.config['ds_x'] - ds) > 1e-9
                or self.config['snapshot_size'] != snap or abs(self.config.get('pace_period', 1000) - bcl) > 1e-9):
            raise RuntimeError('app did not pick up the URL options')
        self.chrome.eval('document.env.running = true')
        wait_status(self.chrome, 'ready', self.t0, timeout=600 if prepace_ms is None else 7200)
        if prepace_ms is None:
            command(self.chrome, {'action': 'load_state', 'textures': initial_textures(drug, webgl_state, bcl)})
            wait_status(self.chrome, 'ready loaded', self.t0)

    def run(self, label, multipliers, out, beats=20, s2=None, search_fallback=True):
        """20 perturbed beats, S2 search, spiral; data in `out`. Returns (S2 window, attempt history).
        s2 = (window, S2 time) of an earlier run of the same model skips the search (the simulation is
        deterministic); the search is done anyway if that S2 time does not give a single spiral."""
        if os.path.isdir(out):
            shutil.rmtree(out)
        os.makedirs(out)
        r.Handler.save_dir = out
        command(self.chrome, {'action': 'prepare', 'label': label,
                              'multipliers': [float(m) for m in multipliers], 'beats': beats})
        wait_status(self.chrome, 'prepared ' + label, self.t0)
        search = S2Search(self.chrome, out, self.t0)
        final = search.attempt(s2[1]) if s2 else None
        if final is not None and final['outcome'] == 'single':
            window = tuple(s2[0])
        else:
            if final is not None:
                if not search_fallback:
                    raise NoSpiral(f'S2 = {s2[1]:.1f} ms gave {final["outcome"]}')
                print(f'  {label}: S2 = {s2[1]:.1f} ms of the earlier run gave {final["outcome"]}, searching', flush=True)
            window, final = search.run_or_core_pair()
        print(f'  {label}: S2 window {window[0]:.1f} - {window[1]:.1f} ms, S2 = {final["s2_time"]:.1f} ms', flush=True)
        command(self.chrome, {'action': 'continue'})
        wait_status(self.chrome, 'done ' + label, self.t0, timeout=900)
        r.wait_for(os.path.join(out, 'meta.json'))
        return window, search.history

    def close(self):
        self.chrome.close()
        self.server.shutdown()


def history_summary(window, history):
    return {'S2_window_ms': list(window),
            'S2_attempts': [{k: h[k] for k in ('s2_time', 's2_rule', 'outcome', 'n_PS', 'net_PS', 'propagated')} for h in history]}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--drug', default='none', choices=list(r.DRUGS))
    parser.add_argument('--prepace', type=float, default=None,
                        help='prepace the 2D tissue in WebGL for this many ms instead of loading the 1000 s state')
    parser.add_argument('--spiral', type=float, default=8000, help='ms simulated after S1')
    parser.add_argument('--dt', type=float, default=0.02)
    parser.add_argument('--size', type=int, default=512, help='grid size in pixels')
    parser.add_argument('--ds', type=float, default=12.0, help='domain side in cm')
    parser.add_argument('--snap', type=int, default=256, help='snapshot size in pixels')
    parser.add_argument('--tag', default='', help='suffix for the output folder and result files')
    parser.add_argument('--headed', action='store_true', help='show the Chrome window')
    args = parser.parse_args()

    name = args.drug + args.tag
    out = os.path.join(r.ROOT, 'data', 'spiral', name)
    session = SpiralSession(args.drug, args.spiral, args.dt, args.prepace, headless=not args.headed,
                            size=args.size, ds=args.ds, snap=args.snap)
    try:
        window, history = session.run('baseline', np.ones(12), out)
    finally:
        session.close()
    os.makedirs(os.path.join(r.ROOT, 'results'), exist_ok=True)
    summary = analyze(out, os.path.join(r.ROOT, 'results', f'spiral_{name}'))
    summary.update(history_summary(window, history))
    json.dump(summary, open(os.path.join(r.ROOT, 'results', f'spiral_{name}.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != 'S2_attempts'}, indent=1))


if __name__ == '__main__':
    main()
