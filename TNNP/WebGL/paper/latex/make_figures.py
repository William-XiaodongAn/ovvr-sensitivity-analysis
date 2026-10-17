"""Figures and table snippets of the paper draft (TNNP/WebGL/paper/latex).

    python make_figures.py        # writes figures/*.pdf, tables/*.tex and tables/macros.tex

The 0D example (Fig. 2) and the tissue tables use the unified settings (activation window, currents every
0.04 ms) as soon as results/tissue/*_L24.json exist, else the original settings of the 0D pipeline.
Every table file ends with its closing rule (a \\hline after \\input inside a tabular is an error).
"""
import json
import os
import pickle
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, 'report'))
import run_paper_table as r  # noqa: E402

FIG = os.path.join(HERE, 'figures')
TAB = os.path.join(HERE, 'tables')
os.makedirs(FIG, exist_ok=True)
os.makedirs(TAB, exist_ok=True)
plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.linewidth': 0.6, 'lines.linewidth': 1.0, 'legend.frameon': False})
LATEX_NAMES = [r'$I_\mathrm{Na}$', r'$I_\mathrm{to}$', r'$I_\mathrm{CaL}$', r'$I_\mathrm{Ks}$', r'$I_\mathrm{pK}$',
               r'$I_\mathrm{NaK}$', r'$I_\mathrm{Kr}$', r'$I_\mathrm{NaCa}$', r'$I_\mathrm{K1}$', r'$I_\mathrm{bCa}$',
               r'$I_\mathrm{pCa}$', r'$I_\mathrm{bNa}$']
DELTA = 0.25
END = r'\hline\hline'
TISSUE = os.path.join(ROOT, 'results', 'tissue')
UNIFIED = os.path.join(TISSUE, '1d_none_bcl1000_L24.json')


def write_table(name, lines):
    open(os.path.join(TAB, name), 'w').write('\n'.join(lines + [END]) + '\n')


# ---------------------------------------------------------------------------
# Fig. 2: the method on the 0D model (no drug)
# ---------------------------------------------------------------------------
def zero_d_data():
    """The single cell without drug: unified settings (0D cell of the 24 cm cable) when those runs exist,
    else the original settings of the 0D pipeline."""
    if os.path.exists(UNIFIED):
        import run_cable as rc
        import run_tissue as rt
        res = json.load(open(UNIFIED))
        out = os.path.join(ROOT, 'data', 'tissue', '1d_none_bcl1000_L24')
        meta, t, V, tI, I = rt.load_run(out, 'control')
        p = rt.probes(meta)
        ta = rc.activation_time(t, V[:, p['v0']])
        rows = rt.act_rows(tI, ta)
        tw, v = rc.window(t, V[:, p['v0']], ta)

        def pert(i, e):
            _, tt, Vr, _, _ = rt.load_run(out, f'0d_v{i}_eps{float(e):+.1f}')
            return rc.window(tt, Vr[:, p['v0']], rc.activation_time(tt, Vr[:, p['v0']]))[1]
        vecs = res['sets']['0d']['vectors'][:12]                 # the 13th is the pure-D direction (sigma = 0)
        return {'unified': True, 't': tw - 100, 'v': v, 'tA': tI[rows] - ta, 'A': I[rows, p['i0'], :12],
                'H': np.array([x['H'] for x in vecs]), 'sigma': np.array(res['sets']['0d']['sigma'][:12]), 'pert': pert}
    d0 = os.path.join(ROOT, 'data', 'none')
    name = r.DRUGS['none']
    v, A = r.read_baseline(os.path.join(d0, f'voltage_TNNP_pacingPeriod_1000_{name}.csv'))
    t = np.arange(len(v)) * r.DT_RECORD - 100
    res = json.load(open(os.path.join(ROOT, 'results', 'identifiability_results_7fixes_dt0.02.json')))['none']
    pert = lambda i, e: r.read_voltage(os.path.join(d0, f'voltage_vector{i}_epsilon_{e}_pacingPeriod_1000_drug_name_{name}.csv'))
    return {'unified': False, 't': t, 'v': v, 'tA': t, 'A': A, 'H': np.max(np.array(res['H']), axis=1),
            'sigma': np.array(res['singular_values']), 'pert': pert}


def fig_method_0d():
    z = zero_d_data()
    t, v, tA, A, H, sigma, pert = z['t'], z['v'], z['tA'], z['A'], z['H'], z['sigma'], z['pert']
    xlab = r'$t - t_\mathrm{act}$ (ms)' if z['unified'] else 't (ms)'

    fig = plt.figure(figsize=(7.0, 2.4))
    gs = fig.add_gridspec(1, 4, width_ratios=[1.25, 1.0, 1.0, 1.0], wspace=0.5, left=0.075, right=0.99, bottom=0.19, top=0.88)
    sub = gs[0].subgridspec(2, 1, height_ratios=[1, 2.3], hspace=0.08)
    axv = fig.add_subplot(sub[0])
    axv.plot(t, v, color='k', lw=0.8)
    axv.set_xlim(-100, 400); axv.set_xticklabels([]); axv.set_yticks([-80, 0]); axv.set_ylabel('V (mV)')
    axv.set_title('(a) one beat', loc='left', fontsize=8)
    ax = fig.add_subplot(sub[1])
    show = [0, 2, 6, 3, 8, 7, 5]                       # INa, ICaL, IKr, IKs, IK1, INaCa, INaK
    cols = plt.cm.tab10(np.arange(len(show)))
    for c, k in zip(cols, show):
        ax.plot(tA, A[:, k], color=c, lw=0.8, label=LATEX_NAMES[k])
    ax.set_ylim(-12, 4); ax.set_xlim(-100, 400)
    ax.set_xlabel(xlab); ax.set_ylabel('current (A/F)')
    ax.text(20, -11.3, r'$I_\mathrm{Na}$ peak %.0f A/F (clipped)' % A[:, 0].min(), fontsize=6, color=cols[0])
    ax.legend(ncol=4, fontsize=5.5, loc='lower right', bbox_to_anchor=(1.0, 0.12), handlelength=0.9, columnspacing=0.6)

    ax = fig.add_subplot(gs[1])
    i = np.arange(12)
    ax.semilogy(i, sigma, 'o-', color='0.3', ms=3)
    ax.set_xticks(i); ax.set_xticklabels([f'{k}' for k in i], fontsize=6)
    ax.set_xlabel('singular vector $i$'); ax.set_ylabel(r'$\sigma_i$')
    ax.set_title(r'(b) singular values', loc='left', fontsize=8)

    ax = fig.add_subplot(gs[2])
    ins = H < DELTA
    ax.bar(i[~ins], H[~ins], color='#c0392b', label='identifiable')
    ax.bar(i[ins], H[ins], color='#2f6fb5', label=r'insensitive ($\in S$)')
    ax.axhline(DELTA, color='k', lw=0.7, ls='--'); ax.text(11.5, DELTA + 0.03, r'$\delta$', ha='right', fontsize=7)
    ax.set_xticks(i); ax.set_xticklabels([f'{k}' for k in i], fontsize=6)
    ax.set_xlabel('singular vector $i$'); ax.set_ylabel(r'$\max_\epsilon H_i$')
    ax.legend(fontsize=5.5, loc='upper right', handlelength=1.0)
    ax.set_title('(c) measure $H$', loc='left', fontsize=8)

    ax = fig.add_subplot(gs[3])
    zin = ax.inset_axes([0.5, 0.42, 0.46, 0.32])
    for a_, lw0 in ((ax, 1.2), (zin, 1.0)):
        a_.plot(t, v, color='k', lw=lw0, label='baseline')
        for vi, col in ((0, '#c0392b'), (9, '#2f6fb5')):
            for e, ls in (('-0.5', '-'), ('0.5', ':')):
                a_.plot(t, pert(vi, e), color=col, lw=0.8, ls=ls,
                        label=(f'$v_{{{vi}}}$, $H$ = {H[vi]:.2f}' if e == '-0.5' else None))
    zin.set_xlim(-0.5, 4); zin.set_ylim(-90, 45); zin.tick_params(labelsize=5.5)
    zin.set_title('upstroke', fontsize=6, pad=1)
    ax.set_xlim(-100, 400); ax.set_xlabel(xlab); ax.set_ylabel('V (mV)')
    ax.legend(fontsize=6, loc='lower left')
    ax.set_title(r'(d) $\epsilon=\pm0.5$', loc='left', fontsize=8)
    fig.savefig(os.path.join(FIG, 'fig_method_0d.pdf'))
    plt.close(fig)
    return z['unified'], H


# ---------------------------------------------------------------------------
# Fig. 3: the four geometries
# ---------------------------------------------------------------------------
def fig_geometry():
    from make_report import tip_track
    fig, axs = plt.subplots(1, 4, figsize=(7.0, 2.05), gridspec_kw={'width_ratios': [0.6, 1.5, 1, 1], 'wspace': 0.25},
                            constrained_layout=False)
    fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.04)
    tissue, iso, meas = '#e6e9ef', '#33415c', '#c0392b'

    ax = axs[0]; ax.axis('off'); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_aspect('equal')
    ax.add_patch(Rectangle((0.3, 0.35), 0.4, 0.3, facecolor=iso, edgecolor='none'))
    ax.text(0.5, 0.2, 'single cell\nstimulated', ha='center', va='top', fontsize=7)
    ax.set_title('(a) 0D', loc='left', fontsize=8)

    ax = axs[1]; ax.axis('off'); ax.set_xlim(-0.5, 25); ax.set_ylim(-3, 3)
    ax.add_patch(Rectangle((0, -0.4), 24, 0.8, facecolor=tissue, edgecolor='0.4', lw=0.6))
    ax.add_patch(Rectangle((0, -0.4), 0.6, 0.8, facecolor=iso, edgecolor='none'))
    ax.plot([12], [0], marker='v', color=meas, ms=6)
    ax.annotate('4 isolated cells\n(D = 0, stimulated)', xy=(0.3, -0.45), xytext=(0.3, -2.6), fontsize=6.5,
                arrowprops=dict(arrowstyle='-', lw=0.5))
    ax.text(12, 0.8, 'measured cell (12 cm)', ha='center', fontsize=6.5, color=meas)
    ax.annotate('', xy=(10, 1.9), xytext=(1, 1.9), arrowprops=dict(arrowstyle='->', lw=0.7, color='0.4'))
    ax.text(5.5, 2.2, 'plane wave', ha='center', fontsize=6.5, color='0.4')
    ax.text(24, -1.2, '24 cm', ha='right', fontsize=6.5, color='0.4')
    ax.set_title('(b) 1D cable', loc='left', fontsize=8)

    ax = axs[2]; ax.axis('off'); ax.set_xlim(-1, 25); ax.set_ylim(-1, 25); ax.set_aspect('equal')
    ax.add_patch(Rectangle((0, 0), 24, 24, facecolor=tissue, edgecolor='0.4', lw=0.6))
    ax.add_patch(Rectangle((0, 0), 0.9, 0.9, facecolor=iso, edgecolor='none'))
    for rad in (8, 14):
        ax.add_patch(matplotlib.patches.Arc((0, 0), 2 * rad, 2 * rad, theta1=0, theta2=90, color='0.45', lw=0.7, ls='--'))
    ax.plot([12], [12], marker='o', color=meas, ms=5)
    ax.text(12, 13.2, 'measured\n(centre)', ha='center', fontsize=6.5, color=meas)
    ax.text(1.2, 1.5, r'2$\times$2 isolated', fontsize=6.5)
    ax.text(24, -0.8, '24 cm', ha='right', va='top', fontsize=6.5, color='0.4')
    ax.set_title('(c) 2D sheet, paced', loc='left', fontsize=8)

    ax = axs[3]
    run = 'none_24cm_v2d' if os.path.exists(os.path.join(ROOT, 'results', 'spiral_sens', 'none_24cm_v2d', 'baseline.json')) else 'none_24cm_tip'
    folder = os.path.join(ROOT, 'data', 'spiral_sens', run, 'baseline')
    summ = json.load(open(os.path.join(ROOT, 'results', 'spiral_sens', run, 'baseline.json')))
    period = summ['period_ms']['median'] if isinstance(summ['period_ms'], dict) else summ['period_ms']
    tr = tip_track(folder, period)
    L = tr['cfg']['ds_x']
    k = int(np.argmin(np.abs(tr['t_snap'] - 6000)))
    ax.imshow(tr['snaps'][k], origin='lower', extent=[0, L, 0, L], cmap='inferno', vmin=-90, vmax=30)
    if tr['track'] is not None and len(tr['track']):
        ax.plot(tr['track'][:, 0], tr['track'][:, 1], '.', color='w', ms=0.6)
        c0 = np.median(tr['track'], axis=0)
        ax.annotate('tip trajectory', xy=(c0[0], c0[1]), xytext=(c0[0] + 0.25 * L, c0[1] - 0.3 * L), color='w', fontsize=6.5,
                    arrowprops=dict(arrowstyle='->', color='w', lw=0.7))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title('(d) 2D spiral (S1S2)', loc='left', fontsize=8)
    ax.text(0.98 * L, 0.02 * L, f'{L:g} cm', color='w', fontsize=6.5, ha='right', va='bottom')
    fig.savefig(os.path.join(FIG, 'fig_geometry.pdf'))
    plt.close(fig)
    return run


# ---------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------
TABLE_DRUGS = [('Bepridil I', 'Bepridil'), ('Chloropromazine I', 'Chlorpromazine'), ('Cisapride I', 'Cisapride'),
               ('Diltiazem I', 'Diltiazem'), ('Dofetilide I', 'Dofetilide'), ('Mexiletine I', 'Mexiletine'),
               ('Quinidine', 'Quinidine'), ('Ranolazine', 'Ranolazine'), ('Sotalol I', 'Sotalol'),
               ('Terfenadine I', 'Terfenadine'), ('Verapamil I', 'Verapamil')]
CHANNELS = [('INa', r'$I_\mathrm{Na}$'), ('IKr', r'$I_\mathrm{Kr}$'), ('ICaL', r'$I_\mathrm{CaL}$'),
            ('IKs', r'$I_\mathrm{Ks}$'), ('Ito', r'$I_\mathrm{to}$'), ('IK1', r'$I_\mathrm{K1}$')]


def fmt(x):
    return f'{x:.3g}' if x < 1000 else f'{x:.0f}'


def table_drugs():
    dd = pickle.load(open(os.path.join(ROOT, 'drug_dict.pkl'), 'rb'))
    rows = []
    for key, name in TABLE_DRUGS:
        d = dd[key]
        cells = [f"{fmt(d[ch]['IC50'])} ({d[ch]['h']:.3g})" if ch in d else '--' for ch, _ in CHANNELS]
        rows.append(f"{name} & {fmt(d['EFTPCmax'])} & " + ' & '.join(cells) + r' \\')
    head = r'\textbf{Drug} & EFTPC$_\mathrm{max}$ & ' + ' & '.join(h for _, h in CHANNELS) + r' \\'
    write_table('drugs.tex', [head, r'\hline'] + rows)


def table_0d_paper():
    res = json.load(open(os.path.join(ROOT, 'results', 'identifiability_results_7fixes_dt0.02.json')))
    rows = []
    for k, name in enumerate(r.TABLE_ORDER):
        cells = []
        for cond in ('none', 'cisapride', 'verapamil'):
            ours, paper = res[cond]['identifiability'][name], r.PAPER_TABLE_IV[cond][k]
            mark = '' if abs(round(ours, 2) - paper) < 0.005 else '$^*$'
            cells += [f'{paper:.2f}', f'{ours:.2f}{mark}']
        rows.append(LATEX_NAMES[k] + ' & ' + ' & '.join(cells) + r' \\')
    write_table('index_0d_paper.tex', rows)


def table_0d_cipa():
    keys = [('bepridil', 'Bep'), ('chlorpromazine', 'Chl'), ('cisapride_cipa', 'Cis'), ('diltiazem', 'Dil'),
            ('dofetilide', 'Dof'), ('mexiletine', 'Mex'), ('ranolazine', 'Ran'), ('sotalol', 'Sot'),
            ('terfenadine', 'Ter'), ('verapamil_cipa', 'Ver')]
    res = {k: json.load(open(os.path.join(ROOT, 'results', 'identifiability_0d', f'{k}_dt0.02.json'))) for k, _ in keys}
    head = r'\textbf{Current} & ' + ' & '.join(a for _, a in keys) + r' \\'
    rows = [LATEX_NAMES[i] + ' & ' + ' & '.join(f"{res[k]['identifiability'][n]:.2f}" for k, _ in keys) + r' \\'
            for i, n in enumerate(r.TABLE_ORDER)]
    write_table('index_0d_cipa.tex', [head, r'\hline'] + rows)


def table_tissue():
    """Identifiability index with the unified settings: 0D cell, 1D cable and paced 2D sheet ('--' if not run yet)."""
    def idx(name, part):
        p = os.path.join(TISSUE, f'{name}.json')
        return json.load(open(p))['spaces'][part]['0.25']['index'] if os.path.exists(p) else None
    cols = []
    for cond in ('none', 'cisapride', 'verapamil'):
        cols += [idx(f'1d_{cond}_bcl1000_L24', '0d'), idx(f'1d_{cond}_bcl1000_L24', 'own'), idx(f'2d_{cond}_bcl1000_L24', 'own')]
    names = LATEX_NAMES + ['$D$']
    rows = [nm + ' & ' + ' & '.join('--' if col is None else f'{col[k]:.2f}' for col in cols) + r' \\'
            for k, nm in enumerate(names)]
    write_table('index_tissue.tex', rows)


def macros(unified, spiral_run):
    setting = ('unified settings: activation window, currents every 0.04~ms' if unified else
               r'original settings of Ref.~\onlinecite{jaeger2019detecting}')
    spiral = 'new spiral protocol' if spiral_run.endswith('v2d') else r'earlier spiral protocol \todo{replace}'
    open(os.path.join(TAB, 'macros.tex'), 'w').write(
        '\\newcommand{\\figtwosetting}{' + setting + '}\n' + '\\newcommand{\\spiralexample}{' + spiral + '}\n')


if __name__ == '__main__':
    unified, H = fig_method_0d()
    print('0D example:', 'unified settings' if unified else 'original settings', np.round(H, 3).tolist())
    spiral_run = fig_geometry()
    table_drugs(); table_0d_paper(); table_0d_cipa(); table_tissue()
    macros(unified, spiral_run)
    print('done')
