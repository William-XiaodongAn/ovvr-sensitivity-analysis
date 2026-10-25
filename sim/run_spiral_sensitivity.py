"""Do the 0D-insensitive singular vectors stay insensitive for 2D spiral waves?

Everything is as in the 0D identifiability analysis (run_paper_table.py) except the measure H:
    singular vectors v_i : SVD of the 0D current matrix (data/<drug>/voltage_TNNP_pacingPeriod_1000_*.csv)
    perturbation         : currents scaled by (1 + eps * v_i), eps = -0.5, +0.5
    initial state        : 1000 s steady state of the drug model, then 20 beats at 1 Hz with the perturbation
    measure              : S1S2 spiral (S2 in the middle of its window), features after t > 2 s
                           H_spiral = H_T + H_lambda + H_R + H_D: relative changes of the rotation period,
                           the wavelength (CV * T) and the core radius (tip found on the GPU as in the WebGL
                           tip trajectory, mean distance from the centre of each rotation, median over the
                           rotations), and the change of the drift D of the core over the 6 s, relative to
                           the wavelength; H = inf if no single spiral could be initiated, it broke up,
                           terminated or the tip came near the boundary
    insensitive space    : S_2D = { v_i : max_eps H_spiral < DELTA }, compared with the 0D S

    python run_spiral_sensitivity.py                         # none, verapamil, cisapride; dt = 0.02 ms
    python run_spiral_sensitivity.py --drugs none --vectors 0,11 --spiral 3000 --dt 0.1 --tag _test
    python run_spiral_sensitivity.py --size 1024 --ds 24 --snap 512 --tag _24cm_tip --reuse-s2 _24cm
Runs already done (results/spiral_sens/<drug><tag>/<label>.json) are not repeated. --reuse-s2 takes the
S2 time of each run from an earlier run of the same models instead of searching it again.
"""
import argparse
import json
import os

import numpy as np

import run_paper_table as r
from analyze_spiral import TIP_UTH, analyze
from run_spiral import NoSpiral, SpiralSession, history_summary

DELTA = 0.15                    # 3 terms x 5 %
DELTAS = (0.075, 0.15, 0.3)     # robustness of the conclusion
EPSILONS = (-0.5, 0.5)
MIN_BOUNDARY_CM = 1.0


def zero_d(drug):
    """Singular vectors and 0D results of the corrected WebGL identifiability analysis (dt = 0.02 ms)."""
    v, A = r.read_baseline(os.path.join(r.ROOT, 'data', drug, f'voltage_TNNP_pacingPeriod_1000_{r.DRUGS[drug]}.csv'))
    _, _, V = np.linalg.svd(A, full_matrices=False)
    per_drug = os.path.join(r.ROOT, 'results', 'identifiability_0d', f'{drug}_dt0.02.json')     # CiPA drugs
    res = (json.load(open(per_drug)) if os.path.exists(per_drug) else
           json.load(open(os.path.join(r.ROOT, 'results', 'identifiability_results_7fixes_dt0.02.json')))[drug])
    return V, res['S'], np.max(res['H'], axis=1)


GPU_TIP_MULTIPLE_MAX = 0.9   # GPU tip unusable if (nearly) every sample has several detections


def tip_features(summary):
    """(R, D) from the GPU tip, or from the PS of the snapshots for runs without usable GPU tips (the GPU test
    can fire along the whole front when the front runs into the tail of the previous wave)."""
    gpu = summary.get('gpu_tip', {}).get(f'{TIP_UTH:g}')
    if gpu and gpu.get('fraction_multiple', 0.0) <= GPU_TIP_MULTIPLE_MAX:
        return gpu['core_radius_cm'], gpu['drift_cm']
    return summary['core_radius_cm']['mean'], summary['tip_drift_cm']


def features(summary):
    """(T, lambda, R, D) of a run, or an event name if no single, stable spiral."""
    if summary is None:
        return 'no spiral'
    ps = summary['PS_count_steady']
    if ps['fraction_zero'] > 0.05:
        return 'terminated'
    if ps['fraction_single'] < 0.95:
        return 'breakup'
    if summary.get('tip_min_distance_to_boundary_cm', 0.0) < MIN_BOUNDARY_CM:
        return 'boundary'
    R, D = tip_features(summary)
    return {'T': summary['period_ms']['median'], 'lambda': summary['wavelength_cm']['median'], 'R': R, 'D': D}


def h_spiral(base, pert):
    if isinstance(pert, str):
        return {'H_T': np.inf, 'H_lambda': np.inf, 'H_R': np.inf, 'H_D': np.inf, 'H': np.inf, 'event': pert}
    h = {f'H_{k}': abs(pert[k] - base[k]) / abs(base[k]) for k in ('T', 'lambda', 'R')}
    h['H_D'] = abs(pert['D'] - base['D']) / base['lambda']        # drift in wavelengths
    h['H'] = h['H_T'] + h['H_lambda'] + h['H_R'] + h['H_D']
    h['event'] = None
    return h


def earlier_s2(drug, tag, label):
    """(S2 window, S2 time) of the same run in results/spiral_sens/<drug><tag>, or None."""
    path = os.path.join(r.ROOT, 'results', 'spiral_sens', drug + tag, label + '.json')
    if not os.path.exists(path):
        return None
    s = json.load(open(path))
    if not s or not s.get('S2_attempts') or s['S2_attempts'][-1]['outcome'] != 'single':
        return None
    return s['S2_window_ms'], s['S2_attempts'][-1]['s2_time']


def run_drug(drug, args):
    V, S0, H0 = zero_d(drug)
    name = drug + args.tag
    data_dir = os.path.join(r.ROOT, 'data', 'spiral_sens', name)
    res_dir = os.path.join(r.ROOT, 'results', 'spiral_sens', name)
    os.makedirs(res_dir, exist_ok=True)
    vectors = range(12) if args.vectors is None else [int(i) for i in args.vectors.split(',')]
    runs = [('baseline', np.ones(12))] + [(f'v{i}_eps{e:+.1f}', 1.0 + e * V[i]) for i in vectors for e in EPSILONS]

    summaries, session = {}, None
    try:
        for label, mult in runs:
            out, prefix = os.path.join(data_dir, label), os.path.join(res_dir, label)
            if os.path.exists(prefix + '.json'):
                old_summary = json.load(open(prefix + '.json'))
                if args.reanalyze and old_summary is not None:   # recompute the features from the saved data
                    new_summary = analyze(out, prefix)
                    new_summary.update({k: old_summary[k] for k in ('S2_window_ms', 'S2_attempts') if k in old_summary})
                    json.dump(new_summary, open(prefix + '.json', 'w'), indent=1)
                    old_summary = new_summary
                    print(f'{drug} {label}: re-analysed', flush=True)
                else:
                    print(f'{drug} {label}: done before', flush=True)
                summaries[label] = old_summary
                continue
            if args.reanalyze:
                raise RuntimeError(f'{drug} {label}: not simulated yet')
            print(f'=== {drug} {label}', flush=True)
            for trial in range(3):                         # the local Python/Chrome fail now and then
                if session is None:
                    session = SpiralSession(drug, args.spiral, args.dt, headless=not args.headed,
                                            size=args.size, ds=args.ds, snap=args.snap)
                try:
                    s2 = earlier_s2(drug, args.reuse_s2, label) if args.reuse_s2 else None
                    window, history = session.run(label, mult, out, s2=s2)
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
                except Exception as e:                 # noqa: BLE001
                    print(f'  {label}: analysis failed ({e}), retrying', flush=True)
            else:
                raise RuntimeError(f'{drug} {label}: analysis failed 3 times')
            s.update(history_summary(window, history))
            json.dump(s, open(prefix + '.json', 'w'), indent=1)
            summaries[label] = s
    finally:
        if session is not None:
            session.close()

    base = features(summaries['baseline'])
    baseline_flag = None
    if isinstance(base, str):                         # report anyway, but flag it
        baseline_flag = base
        b = summaries['baseline']
        if b is None:
            raise RuntimeError(f'{drug}: no spiral could be initiated in the unperturbed model')
        R, D = tip_features(b)
        base = {'T': b['period_ms']['median'], 'lambda': b['wavelength_cm']['median'], 'R': R, 'D': D}
        print(f'WARNING {drug}: the unperturbed spiral is not a single stable spiral ({baseline_flag})', flush=True)
    table = []
    for i in vectors:
        hs = {e: h_spiral(base, features(summaries[f'v{i}_eps{e:+.1f}'])) for e in EPSILONS}
        h_max = max(hs[e]['H'] for e in EPSILONS)
        table.append({'vector': i, 'H_0D': float(H0[i]), 'in_S_0D': i in S0,
                      'H_2D': {f'{e:+.1f}': hs[e] for e in EPSILONS}, 'H_2D_max': h_max,
                      'in_S_2D': {str(d): bool(h_max < d) for d in DELTAS}})
    result = {'drug': r.DRUGS[drug], 'baseline': base, 'baseline_flag': baseline_flag,
              'baseline_summary': {k: summaries['baseline'].get(k) for k in
                                   ('PS_count_steady', 'period_ms', 'core_radius_cm', 'tip_drift_cm', 'gpu_tip',
                                    'tip_min_distance_to_boundary_cm', 'cv_cm_per_s', 'S2_window_ms')},
              'grid': {'size': args.size, 'domain_cm': args.ds, 'dt_ms': args.dt}, 'S_0D': S0,
              'S_2D': {str(d): [t['vector'] for t in table if t['in_S_2D'][str(d)]] for d in DELTAS},
              'vectors': table}
    json.dump(result, open(os.path.join(r.ROOT, 'results', f'spiral_sensitivity_{name}.json'), 'w'), indent=1,
              default=lambda x: None if not np.isfinite(x) else float(x))
    return result


def fmt(x):
    return 'inf' if not np.isfinite(x) else f'{x:.3f}'


def report(results, tag):
    lines = []
    for drug, res in results.items():
        b, bs = res['baseline'], res['baseline_summary']
        g = res['grid']
        lines += [f"## {drug} ({g['domain_cm']:g} cm, {g['size']}x{g['size']}, dt = {g['dt_ms']} ms)", '',
                  f"baseline: T = {b['T']:.1f} ms (std {bs['period_ms']['std']:.1f}), lambda = {b['lambda']:.2f} cm, "
                  f"R = {b['R']:.2f} cm, D = {b['D']:.2f} cm, single-PS fraction {bs['PS_count_steady']['fraction_single']:.3f}, "
                  f"tip-boundary min {bs['tip_min_distance_to_boundary_cm']:.2f} cm, S2 window {bs['S2_window_ms']}"
                  + (f"  **WARNING: baseline {res['baseline_flag']}**" if res['baseline_flag'] else ''), '',
                  '| v | 0D max H | in S_0D | H_T (-/+) | H_lambda (-/+) | H_R (-/+) | H_D (-/+) | 2D max H | in S_2D (δ = 0.3) |',
                  '|---|---|---|---|---|---|---|---|---|']
        for t in res['vectors']:
            m, p = t['H_2D']['-0.5'], t['H_2D']['+0.5']
            ev = ', '.join(sorted({x['event'] for x in (m, p) if x['event']}))
            lines.append(f"| v{t['vector']} | {t['H_0D']:.3f} | {'yes' if t['in_S_0D'] else 'no'} | "
                         f"{fmt(m['H_T'])} / {fmt(p['H_T'])} | {fmt(m['H_lambda'])} / {fmt(p['H_lambda'])} | "
                         f"{fmt(m['H_R'])} / {fmt(p['H_R'])} | {fmt(m['H_D'])} / {fmt(p['H_D'])} | "
                         f"{fmt(t['H_2D_max'])}{' (' + ev + ')' if ev else ''} | {'yes' if t['in_S_2D']['0.3'] else 'no'} |")
        lines += ['', f"S_0D = {res['S_0D']}"] + [f"S_2D (δ = {d}) = {s}" for d, s in res['S_2D'].items()] + ['']
    text = '\n'.join(lines)
    print(text)
    open(os.path.join(r.ROOT, 'results', f'spiral_sensitivity{tag}.md'), 'w', encoding='utf-8').write(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--drugs', default='none,verapamil,cisapride')
    parser.add_argument('--vectors', default=None, help='comma-separated subset of singular vectors')
    parser.add_argument('--spiral', type=float, default=8000, help='ms simulated after S1')
    parser.add_argument('--dt', type=float, default=0.02)
    parser.add_argument('--size', type=int, default=512, help='grid size in pixels')
    parser.add_argument('--ds', type=float, default=12.0, help='domain side in cm')
    parser.add_argument('--snap', type=int, default=256, help='snapshot size in pixels')
    parser.add_argument('--tag', default='')
    parser.add_argument('--reuse-s2', default=None, metavar='TAG',
                        help='take the S2 time of each run from results/spiral_sens/<drug>TAG (no new search)')
    parser.add_argument('--reanalyze', action='store_true',
                        help='recompute the features of finished runs from the saved data (no simulation)')
    parser.add_argument('--headed', action='store_true')
    args = parser.parse_args()
    results = {}
    for d in args.drugs.split(','):
        results[d] = run_drug(d, args)
        report({d: results[d]}, f'_{d}{args.tag}')      # one report per drug as soon as it is done
    report(results, args.tag)


if __name__ == '__main__':
    main()
