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
ROOT = os.path.abspath(os.path.join(HERE, '..', 'sim'))
sys.path.insert(0, ROOT)
import webgl_common as r  # noqa: E402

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
DELTA_2D = 0.15                                               # spiral tolerance, 3x with x = 5% (delta = 5x)
END = r'\hline\hline'
TISSUE = os.path.join(ROOT, 'results', 'tissue')
UNIFIED = os.path.join(TISSUE, '1d_none_bcl1000_L24.json')


# every condition of the paper: no drug and the drugs whose unperturbed spiral is a single stable spiral
CONDS = [('none', 'No drug'), ('cisapride', 'Cisapride'), ('sotalol', 'Sotalol'), ('mexiletine', 'Mexiletine'),
         ('chlorpromazine', 'Chlorpromazine'), ('terfenadine', 'Terfenadine')]
DRUGS = CONDS[1:]


def write_table(name, lines, after=()):
    """lines, the closing rule END, then rows below it (a table note)."""
    open(os.path.join(TAB, name), 'w').write('\n'.join(lines + [END] + list(after)) + '\n')


# ---------------------------------------------------------------------------
# Fig. 2: the method on the 0D model (no drug)
# ---------------------------------------------------------------------------
def zero_d_data():
    """The single cell without drug: unified settings (0D cell of the 24 cm 1D tissue) when those runs exist,
    else the original settings of the 0D pipeline."""
    if os.path.exists(UNIFIED):
        import tissue_common as rc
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
def tip_track(folder, period):
    """Snapshots, their times and the GPU tip track (cm) after 2 s of a spiral run."""
    from analyze_spiral import load as load_run, gpu_tip_detections, gpu_tip_features, TIP_UTH
    meta, snaps, _, _ = load_run(folder)
    cfg = meta['config']
    t_snap = meta['snapshot_t0'] + np.arange(len(snaps)) * cfg['snapshot_interval']
    _, _, track = gpu_tip_features(*gpu_tip_detections(folder, meta, TIP_UTH), period, cfg['ds_x'])
    return {'snaps': snaps, 't_snap': t_snap, 'track': track, 'cfg': cfg}


def fig_geometry():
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
    ax.set_title('(b) 1D tissue', loc='left', fontsize=8)

    ax = axs[2]; ax.axis('off'); ax.set_xlim(-1, 25); ax.set_ylim(-1, 25); ax.set_aspect('equal')
    ax.add_patch(Rectangle((0, 0), 24, 24, facecolor=tissue, edgecolor='0.4', lw=0.6))
    ax.add_patch(Rectangle((0, 0), 0.9, 0.9, facecolor=iso, edgecolor='none'))
    for rad in (8, 14):
        ax.add_patch(matplotlib.patches.Arc((0, 0), 2 * rad, 2 * rad, theta1=0, theta2=90, color='0.45', lw=0.7, ls='--'))
    ax.plot([12], [12], marker='o', color=meas, ms=5)
    ax.text(12, 13.2, 'measured\n(centre)', ha='center', fontsize=6.5, color=meas)
    ax.text(1.2, 1.5, r'2$\times$2 isolated', fontsize=6.5)
    ax.text(24, -0.8, '24 cm', ha='right', va='top', fontsize=6.5, color='0.4')
    ax.set_title('(c) 2D tissue, paced', loc='left', fontsize=8)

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
    ax.text(0.98 * L, 0.98 * L, f'{L:g} cm', color='w', fontsize=6.5, ha='right', va='top')
    fig.savefig(os.path.join(FIG, 'fig_geometry.pdf'))
    plt.close(fig)
    return run



def fig_geometry_webgl():
    """Fig. 3 from frames of the WebGL apps (their own ComputeGL display, no drug): (a) the 1D tissue 150 ms after the
    stimulus, zoom: its first 16 cells 1.2 ms after the stimulus onset, when only the 4 isolated (0D) cells have fired;
    (b) the 2D tissue 200 ms after the stimulus, zoom: the 8 x 8 corner cells at 1.2 ms; (c) the spiral 6 s after S1."""
    import matplotlib.image as mpimg
    d = os.path.join(FIG, 'webgl')
    names = {'tissue1d': 'webgl_1d_tissue.png', 'tissue1d_stim': 'webgl_1d_tissue_stim.png', 'tissue2d': 'webgl_2d_tissue.png',
             'tissue2d_stim': 'webgl_2d_tissue_stim.png', 'spiral': 'webgl_2d_spiral.png'}
    if not all(os.path.exists(os.path.join(d, n)) for n in names.values()):
        return False
    im = {k: mpimg.imread(os.path.join(d, n))[..., :3] for k, n in names.items()}
    meas, link = '#c0392b', '0.45'
    fig = plt.figure(figsize=(7.0, 2.45))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.95, 1, 1], wspace=0.06, left=0.005, right=0.995, top=0.9, bottom=0.03)

    # (a) 1D tissue; zoom of its first n cells at the stimulus
    n = 16
    ax = fig.add_subplot(gs[0]); ax.set_xlim(-12, 1036); ax.set_ylim(-140, 640); ax.axis('off')
    ax.imshow(im['tissue1d'], extent=[0, 1024, 0, 64], aspect='auto', interpolation='nearest')
    ax.add_patch(Rectangle((0, 0), 1024, 64, fill=False, edgecolor='0.3', lw=0.6))
    ax.add_patch(Rectangle((0, 0), n, 64, fill=False, edgecolor='k', lw=0.8))
    ax.plot([512], [64 + 28], marker='v', color=meas, ms=5)
    ax.text(512, 64 + 62, '1D measurement (12 cm)', ha='center', fontsize=6.5, color=meas)
    ax.text(0, -40, '$t$ = 150 ms', ha='left', va='top', fontsize=6.5, color='0.35')
    ax.text(1024, -40, '24 cm', ha='right', va='top', fontsize=6.5, color='0.35')
    zx0, zx1, zy0, zy1 = 230, 1000, 380, 560
    ins = ax.inset_axes([zx0, zy0, zx1 - zx0, zy1 - zy0], transform=ax.transData)
    ins.imshow(im['tissue1d_stim'][32:33, :n], extent=[0, n, 0, 1], aspect='auto', interpolation='nearest')
    for k in range(1, n):
        ins.axvline(k, color='w', lw=0.5)
    ins.add_patch(Rectangle((0.04, 0.04), 3.92, 0.92, fill=False, edgecolor='k', lw=1.5))
    ins.set_xlim(0, n); ins.set_ylim(0, 1); ins.set_xticks([]); ins.set_yticks([])
    ins.set_title(f'first {n} cells, $t$ = 1.2 ms', fontsize=6.5, pad=2)
    ins.text(0.0, -0.1, '0D: 4 isolated cells ($D$ = 0, the only stimulated cells);\nthe first one is the 0D measurement',
             transform=ins.transAxes, fontsize=6.3, va='top', ha='left')
    ax.plot([zx0, 0], [zy0, 64], color=link, lw=0.5)
    ax.plot([zx0, 0], [zy1, 64], color=link, lw=0.5)
    ax.set_title('(a) 1D tissue with its 0D cells', loc='left', fontsize=8)

    # (b) paced 2D tissue; zoom of the m x m corner cells at the stimulus
    m = 8
    ax = fig.add_subplot(gs[1]); ax.imshow(im['tissue2d'], extent=[0, 24, 0, 24], interpolation='nearest')
    ax.set_xticks([]); ax.set_yticks([])
    ax.plot([12], [12], marker='o', color='w', mec=meas, ms=5, mew=1.2)
    ax.text(12, 10.3, '2D measurement', ha='center', va='top', fontsize=6.5, color='w')
    ax.text(23.4, 0.6, '$t$ = 200 ms', ha='right', va='bottom', fontsize=6.5, color='w')
    ax.text(23.4, 23.4, '24 cm', ha='right', va='top', fontsize=6.5, color='w')
    ins = ax.inset_axes([0.06, 0.57, 0.33, 0.33])
    ins.imshow(im['tissue2d_stim'][-m:, :m], extent=[0, m, 0, m], interpolation='nearest')
    for k in range(1, m):
        ins.axvline(k, color='w', lw=0.5); ins.axhline(k, color='w', lw=0.5)
    ins.add_patch(Rectangle((0.06, 0.06), 1.88, 1.88, fill=False, edgecolor='k', lw=1.5))
    ins.set_xticks([]); ins.set_yticks([])
    for sp_ in ins.spines.values():
        sp_.set_edgecolor('w')
    ins.set_title(r'corner, $t$ = 1.2 ms', fontsize=5.8, color='w', pad=2, loc='left')
    ins.text(0.0, -0.06, r'2$\times$2 isolated', transform=ins.transAxes, fontsize=5.8, color='w', va='top')
    ax.plot([0.12, 0.06 * 24], [0.12, 0.57 * 24], color='w', lw=0.5)
    ax.set_title('(b) 2D tissue, paced', loc='left', fontsize=8)

    # (c) spiral
    ax = fig.add_subplot(gs[2]); ax.imshow(im['spiral'], extent=[0, 24, 0, 24]); ax.set_xticks([]); ax.set_yticks([])
    ax.text(23.4, 23.2, '24 cm', ha='right', va='top', fontsize=6.5, color='w')
    ax.set_title('(c) 2D spiral (S1S2)', loc='left', fontsize=8)
    fig.savefig(os.path.join(FIG, 'fig_geometry.pdf'), dpi=300)
    plt.close(fig)
    return True


# ---------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------
FACTOR_CHANNELS = [('C_Na', r'$c_\mathrm{Na}$'), ('C_Kr', r'$c_\mathrm{Kr}$'), ('C_CaL', r'$c_\mathrm{CaL}$'),
                   ('C_Ks', r'$c_\mathrm{Ks}$'), ('C_to', r'$c_\mathrm{to}$'), ('C_K1', r'$c_\mathrm{K1}$')]


def table_drugs():
    """Conductance factors c_k of every drug, as used in the runs (control run of the BCL 1000 1D tissue)."""
    rows = []
    for key, name in DRUGS:
        m = json.load(open(os.path.join(ROOT, 'data', 'tissue', f'1d_{key}_bcl1000_L24', 'control.json')))
        blk = m['drug_block']
        # block below 1% (c_k > 0.99): footnote a, so that 1.00 is not read as "not blocked"
        cells = ['--' if blk[ch] == 1 else f'{blk[ch]:.2f}' + (r'$^\mathrm{a}$' if blk[ch] > 0.99 else '')
                 for ch, _ in FACTOR_CHANNELS]
        rows.append(f'{name} & ' + ' & '.join(cells) + r' \\')
    head = r'\textbf{Drug} & ' + ' & '.join(h for _, h in FACTOR_CHANNELS) + r' \\'
    note = r'\multicolumn{7}{l}{\rule{0pt}{9pt}\footnotesize $^\mathrm{a}$Block $1 - c_k$ below 1\%.}'
    write_table('drugs.tex', [head, r'\hline'] + rows, after=[note])


def shade(v, base):
    """Cell colour of a 1D/2D index by its change from 0D: up1-3 / dn1-3 (0.01-0.04, 0.05-0.14, >= 0.15)."""
    d = round(v, 2) - round(base, 2)
    a = abs(d)
    if a < 0.005:
        return f'{v:.2f}'
    level = 1 if a < 0.045 else 2 if a < 0.145 else 3
    return '\\cellcolor{' + ('up' if d > 0 else 'dn') + f'{level}}}{v:.2f}'


TABLE_BCLS = [300, 350, 400, 450, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400]
TABLE_FULL = 0.3                                               # change at which the shade is full (upc / dnc)


def colour_key(than, ref):
    """Key line below a table: blue lower / red higher than the reference, grey the reference column; the shade
    grows linearly with the change and is full at TABLE_FULL."""
    key = [('dnc', 'lower than ' + than), ('upc', 'higher than ' + than), ('gray!25', ref + ' (reference)')]
    return r'\mbox{\footnotesize ' + r'\qquad '.join(r'\swatch{' + col + r'}\,' + txt for col, txt in key) + '}'


def shade_cont(v, base, full=TABLE_FULL):
    """Cell colour by the change from base, continuous: upc!p (higher) or dnc!p (lower), p = 100 |change| / full,
    capped at 100; no colour if the two values agree to two decimals."""
    d = round(v, 2) - round(base, 2)
    if abs(d) < 0.005:
        return f'{v:.2f}'
    p = int(round(min(abs(d) / full, 1.0) * 100))
    return '\\cellcolor{' + ('upc' if d > 0 else 'dnc') + f'!{p}}}{v:.2f}'


BLOCK_KEYS = ['C_Na', 'C_to', 'C_CaL', 'C_Ks', 'C_pK', 'C_NaK', 'C_Kr', 'C_NaCa', 'C_K1', 'C_bCa', 'C_pCa', 'C_bNa']
BLOCK_BAR_EM = 4.0                                             # bar length of a full (100 %) block


def factor_cell(c_k):
    """Left-column cell of a drug table: a grey bar of length proportional to the block 1 - c_k, then the block in %
    ('<1%' below 0.5 %, without a bar); empty for a channel the drug does not block."""
    b = 1.0 - c_k
    if b <= 0:
        return ''
    if b < 0.005:
        return r'\footnotesize $<$1\%'
    return (r'{\color{black!45}\rule{' + f'{b * BLOCK_BAR_EM:.2f}' + r'em}{1.1ex}}\,\footnotesize '
            + f'{round(b * 100):d}' + r'\%')


def table_bcl():
    """One table per condition: weighted index of the 13 parameters at the BCLs of TABLE_BCLS (columns), single cell
    (0D) above and 1D tissue (1D) below, each value shaded by its change from the same level at BCL 1000 ms (the
    framed column). tables/index_bcl_<condition>.tex holds the whole table (no drug in the Results, the drugs in the
    appendix)."""
    names = LATEX_NAMES + ['$D$']
    nb = len(TABLE_BCLS)
    jref = TABLE_BCLS.index(1000)
    spec = 'l|' + 'c' * jref + '|c|' + 'c' * (nb - jref - 1)
    def spiral(c):
        """Weighted index of the spiral wave (H_2D, delta_2D) along the paced 2D directions of each BCL; NaN ('--') at the
        BCLs without a spiral run."""
        M = np.full((len(names), nb), np.nan)
        for j, b in enumerate(TABLE_BCLS):
            if spiral_done(c, b):
                M[:, j] = weighted_index(json.load(open(spiral_file(c, b)))['vectors'], delta=DELTA_2D)
        return M

    for c, title in CONDS:
        rows = []
        drug = c != 'none'                                     # drug tables get a column of conductance factors
        if drug:
            blk = json.load(open(os.path.join(ROOT, 'data', 'tissue', f'1d_{c}_bcl1000_L24', 'control.json')))['drug_block']
            fac = [factor_cell(blk.get(k, 1.0)) for k in BLOCK_KEYS] + ['']
        ncol = nb + 1 + drug
        levels =[('0d', '0D'), ('own', '1D')] + ([('spiral', 'Spiral wave')] if c == 'none' else [])
        for k, (space, lab) in enumerate(levels):
            M = spiral(c) if space == 'spiral' else heat_matrix(c, space, True, bcls=TABLE_BCLS)
            rows += [r'\midrule', r'\multicolumn{' + str(ncol) + r'}{c}{\textbf{' + lab + r'}} \\', r'\midrule']
            for r, nm in enumerate(names):
                cells = []
                for b in range(nb):
                    v = M[r, b]
                    if np.isnan(v):
                        cells.append('--')
                    elif b == jref:
                        cells.append(r'\cellcolor{gray!25}' + f'{v:.2f}')
                    else:
                        cells.append(shade_cont(v, M[r, jref]))
                rows.append(nm + ' & ' + (fac[r] + ' & ' if drug else '') + ' & '.join(cells) + r' \\')
        if c == 'none':
            missing = [b for b in TABLE_BCLS if not spiral_done('none', b)]
            cap = (r'\caption{Weighted identifiability index $\tilde\iota_k$ [Eq.~\eqref{eq:windex}] without drug at '
                   r'BCLs from 300 to 1400~ms (columns, BCL in ms): the AP of the single cell (0D) and of the middle '
                   r'of the 24~cm 1D tissue (1D), each along its own singular directions at that BCL ($H$, '
                   r'$\delta = 0.25$), and the spiral wave along the directions of the paced 2D tissue at that BCL '
                   r'($H_{2D}$, $\delta_{2D} = 0.15$; Sec.~\ref{sec:spiral}); the colour gives the change from '
                   r'BCL 1000~ms at the same level. The drugs are in '
                   r'Tables~\ref{tab:bcl_cisapride}--\ref{tab:bcl_terfenadine} (Appendix~\ref{app:bcl}).'
                   + (r' \todo{Spiral at BCL ' + ', '.join(str(b) for b in missing) + r'~ms still running.}'
                      if missing else '') + '}')
        else:
            cap = (r'\caption{As Table~\ref{tab:bcl_none}, with ' + title.lower() + r'; the bars give the block '
                   r'$1 - c_k$ of each channel (Table~\ref{tab:drugs}).}')
        lines = [r'\begin{table*}[htbp]', r'\centering', r'\normalsize', r'\setlength{\tabcolsep}{5pt}', cap,
                 r'\label{tab:bcl_' + c + '}',
                 r'\begin{adjustbox}{max width=\textwidth, max totalheight=0.9\textheight}',
                 r'\begin{tabular}{' + ('l|l|' + spec[2:] if drug else spec) + '}', r'\toprule',
                 r'BCL & ' + ('block & ' if drug else '') + ' & '.join(str(b) for b in TABLE_BCLS) + r' \\']
        lines += rows + [r'\bottomrule', r'\end{tabular}%', r'\end{adjustbox}',
                         r'\par\vspace{5pt}', colour_key('at BCL 1000~ms', 'BCL 1000~ms'), r'\end{table*}']
        open(os.path.join(TAB, f'index_bcl_{c}.tex'), 'w').write('\n'.join(lines) + '\n')


# ---------------------------------------------------------------------------
# Fig. 4: identifiability against the pacing rate (0D and 1D)
# ---------------------------------------------------------------------------
BCLS = [400, 500, 600, 700, 800, 900, 1000, 1100, 1200]      # the index tables
BCLS_FINE = [350, 400, 450] + list(range(500, 1201, 25))       # Fig. 4: every 25 ms from 500, every 50 ms below
BCL_DRUGS = [('none', 'No drug'), ('cisapride', 'Cisapride'), ('sotalol', 'Sotalol'), ('mexiletine', 'Mexiletine'),
             ('chlorpromazine', 'Chlorpromazine'), ('terfenadine', 'Terfenadine')]
C_CELL, C_TISSUE = '#2a78d6', '#eb6834'


def bcl_series(drug, k, bcls=BCLS_FINE):
    """Index of parameter k at every BCL: (single cell, middle of the 1D tissue), NaN where not run."""
    c, t = [], []
    for b in bcls:
        f = os.path.join(TISSUE, f'1d_{drug}_bcl{b}_L24.json')
        if os.path.exists(f):
            sp = json.load(open(f))['spaces']
            c.append(sp['0d']['0.25']['index'][k]); t.append(sp['own']['0.25']['index'][k])
        else:
            c.append(np.nan); t.append(np.nan)
    return np.array(c), np.array(t)


C_HIDDEN = '#2a78d6'                                          # shading: seen in the cell, not in tissue


def fig_bcl(drug, path, height=5.4):
    """Index of the 12 conductances and of D against the BCL in the single cell and the 1D tissue, one panel per
    parameter. Shaded orange where the index is >= 0.5 in the 1D tissue but < 0.5 in the cell, blue the reverse."""
    x = np.array(BCLS_FINE)
    mid = (x[1:] + x[:-1]) / 2                                   # shading: half-way to the neighbouring BCLs
    left, right = np.r_[x[0], mid], np.r_[mid, x[-1]]
    names = LATEX_NAMES + ['$D$']
    fig, axs = plt.subplots(4, 4, figsize=(6.69, height), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.075, right=0.97, top=1 - 0.55 / height, bottom=0.45 / height, wspace=0.1, hspace=0.36)
    for k, nm in enumerate(names):
        ax = axs.flat[k]
        cell, tis = bcl_series(drug, k)
        for lo, hi, a, z in zip(left, right, cell, tis):
            if z >= 0.5 > a or a >= 0.5 > z:
                ax.axvspan(lo, hi, lw=0, alpha=0.15, color=C_TISSUE if z >= 0.5 else C_HIDDEN)
        for y, col, lab in ((cell, C_CELL, 'single cell (0D)'), (tis, C_TISSUE, '1D tissue')):
            ok = np.isfinite(y)                                  # BCLs not run are left out
            ax.plot(x[ok], y[ok], marker='o', color=col, ms=1.6, lw=1.0, label=lab)
        ax.set_ylim(0, 1.05); ax.set_xlim(330, 1220); ax.set_xticks([400, 800, 1200]); ax.set_yticks([0, 0.5, 1])
        ax.grid(axis='y', color='0.9', lw=0.5)
        ax.tick_params(labelsize=8)
        ax.set_title(nm, fontsize=8, pad=2)
    for k in range(len(names), 16):
        axs.flat[k].set_visible(False)
    for k in range(16):                                         # BCL labels under the lowest panel of every column
        if k < len(names) and (k + 4 >= len(names)):
            axs.flat[k].tick_params(labelbottom=True)
            axs.flat[k].set_xlabel('BCL (ms)', fontsize=8)
    for r in range(4):
        axs[r, 0].set_ylabel('index', fontsize=8)
    from matplotlib.patches import Patch
    h, l = axs.flat[0].get_legend_handles_labels()
    h += [Patch(facecolor=C_TISSUE, alpha=0.15, lw=0), Patch(facecolor=C_HIDDEN, alpha=0.15, lw=0)]
    l += [r'$\geq$ 0.5 in the 1D tissue, $<$ 0.5 in the cell', r'$\geq$ 0.5 in the cell, $<$ 0.5 in the 1D tissue']
    fig.legend(h, l, loc='upper center', ncol=2, fontsize=8, handlelength=1.6, bbox_to_anchor=(0.53, 1.0))
    fig.savefig(path)
    plt.close(fig)


def figs_bcl():
    """Fig. 4 (no drug) and one appendix figure per drug."""
    for c, _ in CONDS:
        if c == 'none':
            fig_bcl(c, os.path.join(FIG, 'fig_bcl.pdf'))
        else:                                                   # appendix: two per page
            fig_bcl(c, os.path.join(FIG, f'fig_bcl_{c}.pdf'), height=4.0)


# ---------------------------------------------------------------------------
# Heat maps: index of every parameter against the BCL, one per condition and level
# ---------------------------------------------------------------------------
HEAT_CMAP = 'Reds'                                             # continuous, white (index 0) to dark red (1)
HEAT_LEVELS = {'0d': ('0d', 'single cell (0D)'), '1d': ('own', '1D tissue')}


def weighted_index(vectors, delta=DELTA, n=2):
    """Weighted index: iota_k = sqrt(1 - sum_i w_i v_ik^2) with w_i = 1 / (1 + (H_i/delta)^n), the share of the prior
    variance left along v_i in a linear-Gaussian model (prior +-eps, tolerance delta, response H_i at eps); the hard
    index of the paper is the limit n -> infinity (w_i = 1 if H_i < delta, else 0)."""
    V = np.array([v['v'] for v in vectors])
    w = 1.0 / (1.0 + (np.array([v['H'] for v in vectors]) / delta) ** n)
    return np.sqrt(np.clip(1.0 - (w[:, None] * V ** 2).sum(axis=0), 0.0, 1.0))


HEAT_REL_LIMIT = 0.6                                           # colour range of the relative maps: +-0.6


def heat_matrix(cond, space, weighted=False, tissue=None, bcls=None):
    """Index (13 parameters x BCLs) of one condition and direction set; NaN where not run."""
    M = []
    for b in bcls or BCLS_FINE:
        f = os.path.join(tissue or TISSUE, f'1d_{cond}_bcl{b}_L24.json')
        if not os.path.exists(f):
            M.append([np.nan] * 13)
            continue
        res = json.load(open(f))
        M.append(weighted_index(res['sets'][space]['vectors']) if weighted else res['spaces'][space]['0.25']['index'])
    return np.array(M).T


def fig_heat(cond, title, level, path, weighted=False, relative=False, tissue=None):
    """Index of the 12 conductances and of D (rows) against the BCL (columns) at one level; each level with its own
    singular directions at every BCL. Columns span half-way to the neighbouring BCLs; BCLs not run are blank.
    weighted: the weighted index (weighted_index) instead of the hard one. relative: the change from the same level
    and condition at BCL 1000 ms (blue lower, red higher; the reference column framed). tissue: another results/tissue folder."""
    from matplotlib.colors import Normalize, TwoSlopeNorm
    space, lab = HEAT_LEVELS[level]
    M = heat_matrix(cond, space, weighted, tissue)
    if relative:
        ref = heat_matrix(cond, space, weighted, tissue, [1000])[:, 0]     # the same level at BCL 1000 ms
        M = M - ref[:, None]
        cmap, norm = plt.get_cmap('RdBu_r'), TwoSlopeNorm(0, -HEAT_REL_LIMIT, HEAT_REL_LIMIT)
    else:
        cmap, norm = plt.get_cmap(HEAT_CMAP), Normalize(0, 1)
    x = np.array(BCLS_FINE, float)
    edges = np.r_[x[0] - (x[1] - x[0]) / 2, (x[1:] + x[:-1]) / 2, x[-1] + (x[-1] - x[-2]) / 2]
    fig, ax = plt.subplots(figsize=(3.37, 2.45))
    fig.subplots_adjust(left=0.15, right=0.86, bottom=0.17, top=0.9)
    ax.pcolormesh(edges, np.arange(14) - 0.5, np.ma.masked_invalid(M), cmap=cmap, norm=norm, edgecolor='face', lw=0,
                  rasterized=True)                            # one 600 dpi image: no seams between the cells
    ax.set_ylim(12.5, -0.5); ax.set_xlim(edges[0], edges[-1])
    if relative:                                      # the reference: this level at BCL 1000 ms
        j = BCLS_FINE.index(1000)
        ax.add_patch(Rectangle((edges[j], -0.5), edges[j + 1] - edges[j], 13, fill=False, edgecolor='k', lw=1.0,
                               clip_on=False, zorder=3))
    ax.set_yticks(range(13)); ax.set_yticklabels(LATEX_NAMES + ['$D$'], fontsize=7)
    ax.set_xticks([400, 600, 800, 1000, 1200]); ax.tick_params(length=2, labelsize=7)
    ax.set_xlabel('BCL (ms)', fontsize=8)
    ax.set_title(f'{title}, {lab}' + (', weighted' if weighted else '') + (', vs BCL 1000 ms' if relative else ''),
                 fontsize=8, pad=3)
    for sp in ax.spines.values():
        sp.set_visible(False)
    cax = fig.add_axes([0.88, 0.17, 0.025, 0.73])
    if relative:
        cb = fig.colorbar(plt.cm.ScalarMappable(norm, cmap), cax=cax, ticks=[-0.6, -0.3, 0, 0.3, 0.6], extend='both')
        cb.set_label('change from BCL 1000 ms', fontsize=7, labelpad=2)
    else:
        cb = fig.colorbar(plt.cm.ScalarMappable(norm, cmap), cax=cax, ticks=[0, 0.25, 0.5, 0.75, 1])
        cb.set_label(r'index $\iota_k$', fontsize=7.5, labelpad=2)
    cb.ax.tick_params(labelsize=6.5)
    fig.savefig(path, dpi=600)
    plt.close(fig)


def figs_heat():
    """figures/heat_<condition>_<0d|1d>_w.pdf (weighted index) and rel_<condition>_<0d|1d>_w.pdf (its change from the
    same level at BCL 1000 ms). The hard index is only described in the text."""
    for c, title in CONDS:
        for level in HEAT_LEVELS:
            fig_heat(c, title, level, os.path.join(FIG, f'heat_{c}_{level}_w.pdf'), weighted=True)
            fig_heat(c, title, level, os.path.join(FIG, f'rel_{c}_{level}_w.pdf'), weighted=True, relative=True)


def bcl_thresholds():
    """Largest BCL at which the I_K1 index is >= 0.5, in the cell and in tissue, per drug (for the text)."""
    out = {}
    for drug, _ in BCL_DRUGS:
        cell, tis = bcl_series(drug, 8)
        out[drug] = (max([b for b, v in zip(BCLS_FINE, cell) if v >= 0.5], default=None),
                     max([b for b, v in zip(BCLS_FINE, tis) if v >= 0.5], default=None))
    return out


# ---------------------------------------------------------------------------
# Table IV: paced 2D tissue vs spiral; Table V: CiPA drugs in 0D, 1D, 2D
# ---------------------------------------------------------------------------
SPIRAL_CONDS = CONDS


def spiral_file(c, bcl=1000):
    """Spiral run of condition c along the paced 2D directions of BCL bcl (prepaced at that BCL)."""
    return os.path.join(ROOT, 'results', f'spiral_2d_{c}_24cm_v2d' + ('' if bcl == 1000 else f'_bcl{bcl}') + '.json')


def spiral_done(c, bcl=1000):
    """The spiral run exists and every perturbed spiral could be initiated. 'no spiral' is a failure of the S1-S2
    initiation of that run (to be rerun), not a property of the spiral, and would count as H_2D = inf."""
    f = spiral_file(c, bcl)
    return os.path.exists(f) and not any(t.get('event') == 'no spiral'
                                         for v in json.load(open(f))['vectors'] for t in v['terms'].values())


def table_spiral():
    """Weighted index of the paced 2D tissue (H, delta) and of the spiral (H_2D, delta_2D) along the paced 2D
    directions at BCL 1000 ms, every condition."""
    names = LATEX_NAMES + ['$D$']
    data = {}
    for c, _ in SPIRAL_CONDS:
        f, fp = spiral_file(c), os.path.join(TISSUE, f'2d_{c}_bcl1000_L24.json')
        if not (os.path.exists(f) and os.path.exists(fp)):
            data[c] = (None, None)
            continue
        vs = json.load(open(f))['vectors']
        paced = json.load(open(fp))['sets']['own']['vectors']   # the current paced 2D H ('H_2d' in the spiral file is
        assert max(abs(a - b) for v, p in zip(vs, paced)       # the copy made when the spiral was run)
                   for a, b in zip(v['v'], p['v'])) < 1e-4, c
        data[c] = (weighted_index(paced), weighted_index(vs, delta=DELTA_2D))
    rows = []
    for k, nm in enumerate(names):
        cells = []
        for c, _ in SPIRAL_CONDS:
            i2, isp = data[c]
            cells.append('--' if i2 is None else r'\cellcolor{gray!25}' + f'{i2[k]:.2f}')
            cells.append('--' if isp is None else shade_cont(isp[k], i2[k]))
        rows.append(nm + ' & ' + ' & '.join(cells) + r' \\')
    open(os.path.join(TAB, 'index_spiral.tex'), 'w').write('\n'.join(rows) + '\n' + r'\bottomrule' + '\n')
    open(os.path.join(TAB, 'key_spiral.tex'), 'w').write(colour_key('the paced 2D tissue', 'Paced 2D') + '\n')


def max_2d_vs_1d():
    """Largest |2D - 1D| weighted index difference over all conditions and BCLs with a paced 2D run (for the text)."""
    worst = 0.0
    for c, _ in CONDS:
        for b in TABLE_BCLS:
            f1, f2 = (os.path.join(TISSUE, f'{g}_{c}_bcl{b}_L24.json') for g in ('1d', '2d'))
            if os.path.exists(f1) and os.path.exists(f2):
                i1 = weighted_index(json.load(open(f1))['sets']['own']['vectors'])
                i2 = weighted_index(json.load(open(f2))['sets']['own']['vectors'])
                worst = max(worst, max(abs(round(a, 2) - round(b, 2)) for a, b in zip(i1, i2)))
    return worst


WEIGHT_CMAP = ['#ffffff', '#f0b4a4', '#d65640', '#7a2414']    # Fig. 1: white (index 0) to dark red (1), red = upc of the tables
STEP_COLOR = '#1d2430'                                          # steps of the hard index: near black, not a table colour


def fig_weight():
    """Fig. 1: hard index against weighted index of the single cell without drug over the BCL, and H of the
    singular directions that cross delta (the cause of the steps of the hard index)."""
    import re
    from matplotlib.colors import LinearSegmentedColormap
    bcls = sorted(int(m.group(1)) for f in os.listdir(TISSUE)
                  if (m := re.fullmatch(r'1d_none_bcl(\d+)_L24\.json', f)) and 300 <= int(m.group(1)) <= 1400)
    runs = [json.load(open(os.path.join(TISSUE, f'1d_none_bcl{b}_L24.json'))) for b in bcls]
    hard = np.array([run['spaces']['0d'][f'{DELTA}']['index'][:12] for run in runs]).T
    vecs = [run['sets']['0d']['vectors'] for run in runs]
    wtd = np.array([weighted_index(vs)[:12] for vs in vecs]).T

    # v_3 and v_4 (numbered by decreasing sigma from 0, as in Fig. 2) are the only directions whose H crosses delta
    # from 300 to 1400 ms. They keep their number at every BCL: following each by its overlap with the direction at
    # the neighbouring BCL (|overlap| 0.94-1.00) gives v_3 and v_4 throughout. Their composition changes with the BCL.
    for j in (3, 4):
        for i in range(len(bcls) - 1):
            V = np.array([v['v'] for v in vecs[i + 1]])
            assert int(np.argmax(abs(V @ np.array(vecs[i][j]['v'])))) == j, (bcls[i], j)
    h_k1 = np.array([vs[3]['H'] for vs in vecs])
    h_kr = np.array([vs[4]['H'] for vs in vecs])

    x = np.array(bcls, dtype=float)
    edges = np.concatenate([[x[0] - (x[1] - x[0]) / 2], (x[1:] + x[:-1]) / 2, [x[-1] + (x[-1] - x[-2]) / 2]])
    cmap = LinearSegmentedColormap.from_list('w2b', WEIGHT_CMAP)
    fig = plt.figure(figsize=(3.4, 4.7))
    gs = fig.add_gridspec(3, 2, width_ratios=[1, 0.035], height_ratios=[1, 1, 0.75], hspace=0.32, wspace=0.04,
                          left=0.15, right=0.9, bottom=0.085, top=0.955)
    axs = [fig.add_subplot(gs[0, 0])]
    axs += [fig.add_subplot(gs[1, 0], sharex=axs[0]), fig.add_subplot(gs[2, 0], sharex=axs[0])]
    for ax, M, title in ((axs[0], hard, r'(a) index $\iota_k$ (threshold $H_i < \delta$)'),
                         (axs[1], wtd, r'(b) weighted index $\tilde\iota_k$')):
        im = ax.pcolormesh(edges, np.arange(13), M, cmap=cmap, vmin=0, vmax=1, shading='flat', rasterized=True)
        ax.set_yticks(np.arange(12) + 0.5)
        ax.set_yticklabels(LATEX_NAMES, fontsize=6.5)
        ax.set_ylim(12, 0)
        ax.tick_params(axis='y', length=0)
        ax.tick_params(labelbottom=False)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_title(title, loc='left', fontsize=7.5, pad=3)
    cb = fig.colorbar(im, cax=fig.add_subplot(gs[0:2, 1]))
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=6, length=2)
    ax = axs[2]
    ax.axhspan(0, DELTA, color='0.92', zorder=0)
    ax.axhline(DELTA, color='k', lw=0.6, ls='--')
    ax.text(edges[-1] + 5, DELTA, r'$\delta$', fontsize=7, va='center')
    ax.plot(x, h_k1, color='k', lw=1.0, marker='o', ms=2.2, mfc='white', mew=0.7)
    ax.plot(x, h_kr, color='k', lw=1.0, marker='o', ms=2.2, mfc='white', mew=0.7)
    ax.text(950, 0.06, r'$\boldsymbol{v}_3$', fontsize=7.5, ha='center')
    ax.text(950, 0.615, r'$\boldsymbol{v}_4$', fontsize=7.5, ha='center')
    for h in (h_k1, h_kr):                # H crosses delta between two simulated BCLs: the map steps at the cell edge
        for i in range(1, len(bcls) - 1):   # not 300-325 ms: v_4 is at delta at 300 ms (0.252), the step is small
            if (h[i] - DELTA) * (h[i + 1] - DELTA) < 0:
                ax.axvspan(x[i], x[i + 1], color=STEP_COLOR, alpha=0.18, lw=0, zorder=0)
                for a in axs[:2]:         # same band over the maps, above the cells
                    a.axvspan(x[i], x[i + 1], color=STEP_COLOR, alpha=0.22, lw=0, zorder=3)
    ax.set_ylim(0, 0.7)
    ax.set_yticks([0, 0.25, 0.5])
    ax.set_ylabel('$H$')
    ax.set_title(r'(c) $H$ of the directions that cross $\delta$', loc='left', fontsize=7.5, pad=3)
    ax.set_xlabel('BCL (ms)')
    ax.set_xlim(edges[0], edges[-1])
    ax.set_xticks([300, 500, 700, 900, 1100, 1300])
    ax.tick_params(labelsize=7)
    fig.savefig(os.path.join(FIG, 'fig_weight.pdf'), dpi=600)
    plt.close(fig)
    return bcls


def macros(unified, spiral_run):
    spiral = 'new spiral protocol' if spiral_run.endswith('v2d') else r'earlier spiral protocol \todo{replace}'
    open(os.path.join(TAB, 'macros.tex'), 'w').write('\\newcommand{\\spiralexample}{' + spiral + '}\n')


if __name__ == '__main__':
    raw = os.path.join(ROOT, 'data')
    if os.path.isdir(os.path.join(raw, 'tissue', '1d_none_bcl1000_L24')) and os.path.isdir(os.path.join(raw, 'spiral_sens', 'none_24cm_v2d')):
        unified, H = fig_method_0d()
        spiral_run = 'none_24cm_v2d' if fig_geometry_webgl() else fig_geometry()
    else:                               # Figs. 2 and 3 need the raw runs (sim/data, not in the repository)
        print('raw data not found: Figs. 2 and 3 kept as committed')
        unified, spiral_run = True, 'none_24cm_v2d'
    if os.path.isdir(os.path.join(raw, 'tissue')):     # Table I reads the factors from the runs
        table_drugs()
    print('Fig. 1 BCLs:', fig_weight())
    table_bcl(); table_spiral()
    print('I_K1 index >= 0.5 up to BCL (cell, tissue):', bcl_thresholds())
    print('largest |2D - 1D| at BCL 1000:', max_2d_vs_1d())
    macros(unified, spiral_run)
    print('done')
