"""Do the directions that are insensitive in the paced 2D sheet stay insensitive for spiral waves?

Same model, grid and numerics as run_tissue.py --geometry 2d; differences from run_spiral_sensitivity.py:
    singular vectors v_i : the 13 directions of the paced 2D sheet (results/tissue/2d_<drug>_bcl<bcl><tissue tag>.json),
                           the 13th scales the diffusion coefficient
    initial state        : the WebGL 1000 s steady state of the single cell for every drug (also for the
                           conditions with a MATLAB state), then 20 beats at 1 Hz with the perturbation
    S1, S2               : 1 ms pulses like every other stimulus
    measure              : H_2D = |dT|/T + |dlambda|/lambda + |dD|/lambda (rotation period, wavelength, core
                           drift); H_2D = inf if the spiral breaks up, terminates or reaches the boundary
    insensitive space    : S = { v_i : max_eps H_2D < 3x }, x = 5 % (7.5 % as a check), compared with the
                           paced sheet (delta = 5x)

    python run_spiral_2d.py --drugs none,cisapride
Runs already done (results/spiral_sens/<drug><tag>/<label>.json) are not repeated.
"""
import argparse
import json
import os

import numpy as np

import run_cable as c
import run_paper_table as r
import run_spiral as rsp
from analyze_spiral import analyze
from run_spiral import NoSpiral, SpiralSession, history_summary
from run_spiral_sensitivity import features

EPSILONS = (-0.5, 0.5)
X_MAIN, X_CHECK = 0.05, 0.075
X_SWEEP = (0.01, 0.02, 0.03, 0.05, 0.075, 0.10, 0.125, 0.15, 0.20)
TERMS = ('H_T', 'H_lambda', 'H_D')


def steady_state(drug, dt):
    """The WebGL 1000 s steady state of the single cell (initial_states/<drug>_webgl.json), made if missing."""
    path = os.path.join(r.ROOT, 'initial_states', f'{drug}_webgl.json')
    if not os.path.exists(path):
        print(f'  {drug}: 1000 s WebGL steady state', flush=True)
        textures = rsp.webgl_steady_state(drug, dt=dt)
        json.dump({'drug': drug, 'dict_name': r.DRUGS[drug], 'dose_x_cmax': r.DOSE[drug], 'dt': dt,
                   'prepace_ms': 1e6, 'textures': textures}, open(path, 'w'), indent=1)


def sheet_vectors(drug, args):
    path = os.path.join(r.ROOT, 'results', 'tissue', f'2d_{drug}_bcl{args.bcl:g}{args.tissue_tag}.json')
    res = json.load(open(path))
    own = res['sets']['own']
    return (np.array([v['v'] for v in own['vectors']]), np.array([v['H'] for v in own['vectors']]),
            res['spaces']['own'])


def h_2d(base, pert):
    if isinstance(pert, str):
        return {**{k: np.inf for k in TERMS}, 'H': np.inf, 'event': pert}
    h = {'H_T': abs(pert['T'] - base['T']) / base['T'], 'H_lambda': abs(pert['lambda'] - base['lambda']) / base['lambda'],
         'H_D': abs(pert['D'] - base['D']) / base['lambda']}
    h['H'] = sum(h[k] for k in TERMS)
    h['event'] = None
    return h


def simulate(drug, args, runs):
    name = drug + args.tag
    data_dir = os.path.join(r.ROOT, 'data', 'spiral_sens', name)
    res_dir = os.path.join(r.ROOT, 'results', 'spiral_sens', name)
    os.makedirs(res_dir, exist_ok=True)
    summaries, session = {}, None
    try:
        for label, mult in runs:
            out, prefix = os.path.join(data_dir, label), os.path.join(res_dir, label)
            if os.path.exists(prefix + '.json'):
                summaries[label] = json.load(open(prefix + '.json'))
                print(f'{drug} {label}: done before', flush=True)
                continue
            print(f'=== {drug} {label}', flush=True)
            for trial in range(3):                         # the local Python/Chrome fail now and then
                if session is None:
                    session = SpiralSession(drug, args.spiral, args.dt, headless=not args.headed, size=args.size,
                                            ds=args.ds, snap=args.snap, extra={'s1dur': args.s12, 's2dur': args.s12},
                                            webgl_state=True)
                    if abs(session.config['s1_duration'] - args.s12) > 1e-9 or abs(session.config['s2_duration'] - args.s12) > 1e-9:
                        raise RuntimeError('the app did not pick up the S1/S2 pulse width')
                try:
                    window, history = session.run(label, mult, out)
                    break
                except NoSpiral as e:                      # a result: no single spiral could be initiated
                    window, reason = None, str(e)
                    break
                except Exception as e:                     # noqa: BLE001 - restart the session and redo the run
                    print(f'  {label}: {type(e).__name__}: {e}; restarting the session', flush=True)
                    try:
                        session.close()
                    except Exception:                      # noqa: BLE001
                        pass
                    session = None
            else:
                raise RuntimeError(f'{drug} {label} failed 3 times')
            if window is None:
                print(f'  {label}: no single spiral ({reason})', flush=True)
                summaries[label] = None
                json.dump(None, open(prefix + '.json', 'w'))
                continue
            for trial in range(3):                         # sporadic interpreter faults
                try:
                    s = analyze(out, prefix)
                    break
                except Exception as e:                     # noqa: BLE001
                    print(f'  {label}: analysis failed ({e}), retrying', flush=True)
            else:
                raise RuntimeError(f'{drug} {label}: analysis failed 3 times')
            s.update(history_summary(window, history))
            json.dump(s, open(prefix + '.json', 'w'), indent=1)
            summaries[label] = s
    finally:
        if session is not None:
            session.close()
    return summaries


def run_drug(drug, args):
    steady_state(drug, args.dt)
    V, H_sheet, sp_sheet = sheet_vectors(drug, args)
    runs = [('baseline', np.ones(13))] + [(f'v{i}_eps{e:+.1f}', 1.0 + e * V[i]) for i in range(len(V)) for e in EPSILONS]
    summaries = simulate(drug, args, runs)
    base = features(summaries['baseline'])
    if isinstance(base, str):
        raise RuntimeError(f'{drug}: the unperturbed spiral is not a single stable spiral ({base})')
    vecs = []
    for i in range(len(V)):
        hs = {f'{e:+.1f}': h_2d(base, features(summaries[f'v{i}_eps{e:+.1f}'])) for e in EPSILONS}
        vecs.append({'v': V[i].tolist(), 'H_sheet': float(H_sheet[i]), 'H': max(h['H'] for h in hs.values()), 'terms': hs})
    spaces = {}
    for x in sorted(set(X_SWEEP) | {X_MAIN, X_CHECK}):
        S = [i for i, v in enumerate(vecs) if v['H'] < 3 * x]
        S_sheet = [i for i, v in enumerate(vecs) if v['H_sheet'] < 5 * x]
        spaces[f'{x:g}'] = {'S': S, 'index': c.index(V, S), 'S_sheet': S_sheet, 'index_sheet': c.index(V, S_sheet)}
    b = summaries['baseline']
    res = {'drug': r.DRUGS[drug], 'key': drug, 'baseline': base,
           'baseline_summary': {k: b.get(k) for k in ('PS_count_steady', 'period_ms', 'cv_cm_per_s', 'S2_window_ms',
                                                       'tip_min_distance_to_boundary_cm')},
           'protocol': {'grid': args.size, 'domain_cm': args.ds, 'dt_ms': args.dt, 's1s2_ms': args.s12,
                        'vectors': f'2d sheet, BCL {args.bcl:g}{args.tissue_tag}', 'spiral_ms': args.spiral},
           'vectors': vecs, 'spaces': spaces}
    path = os.path.join(r.ROOT, 'results', f'spiral_2d_{drug}{args.tag}.json')
    json.dump(res, open(path, 'w'), indent=1, default=lambda x: None if not np.isfinite(x) else float(x))
    write_report(res, path[:-5] + '.md')
    return res


def fmt(x):
    return 'inf' if x is None or not np.isfinite(x) else f'{x:.3f}'


def write_report(res, path):
    b = res['baseline']
    L = [f"# Spiral, 2D-sheet vectors: {res['drug']}", '',
         f"Baseline: T = {b['T']:.1f} ms, lambda = {b['lambda']:.2f} cm, drift D = {b['D']:.2f} cm; protocol {res['protocol']}.", '',
         '| v | main components | H sheet | H_T (-/+) | H_lambda (-/+) | H_D (-/+) | H spiral |', '|---|---|---|---|---|---|---|']
    for i, v in enumerate(res['vectors']):
        m, p = v['terms']['-0.5'], v['terms']['+0.5']
        ev = ', '.join(sorted({t['event'] for t in (m, p) if t['event']}))
        L.append(f"| v{i} | {c.components(v['v'], c.PARAMS)} | {v['H_sheet']:.3f} | {fmt(m['H_T'])} / {fmt(p['H_T'])} | "
                 f"{fmt(m['H_lambda'])} / {fmt(p['H_lambda'])} | {fmt(m['H_D'])} / {fmt(p['H_D'])} | "
                 f"{fmt(v['H'])}{' (' + ev + ')' if ev else ''} |")
    L += ['', '| x | S paced sheet (δ = 5x) | S spiral (δ = 3x) |', '|---|---|---|']
    for x, sp in res['spaces'].items():
        L.append(f"| {100 * float(x):g} % | {sp['S_sheet']} | {sp['S']} |")
    L += ['', f'## Identifiability index (x = {100 * X_MAIN:g} %)', '', '| parameter | paced sheet | spiral |', '|---|---|---|']
    sp = res['spaces'][f'{X_MAIN:g}']
    for k, nm in enumerate(c.PARAMS):
        L.append(f"| {nm} | {sp['index_sheet'][k]:.2f} | {sp['index'][k]:.2f} |")
    open(path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--drugs', default='none,cisapride')
    p.add_argument('--bcl', type=float, default=1000.0, help='BCL of the paced-sheet vectors (the app paces at 1 Hz)')
    p.add_argument('--tissue-tag', default='_L24')
    p.add_argument('--spiral', type=float, default=8000, help='ms simulated after S1')
    p.add_argument('--dt', type=float, default=0.02)
    p.add_argument('--size', type=int, default=1024)
    p.add_argument('--ds', type=float, default=24.0)
    p.add_argument('--snap', type=int, default=512)
    p.add_argument('--s12', type=float, default=1.0, help='S1 and S2 pulse width [ms]')
    p.add_argument('--tag', default='_24cm_v2d')
    p.add_argument('--headed', action='store_true')
    args = p.parse_args()
    if args.bcl != 1000:
        raise SystemExit('the spiral app paces the 20 perturbed beats at 1 Hz; other BCLs need the app changed first')
    for d in args.drugs.split(','):
        run_drug(d, args)


if __name__ == '__main__':
    main()
