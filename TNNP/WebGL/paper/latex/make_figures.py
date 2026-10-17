"""Figures and table snippets of the paper draft (TNNP/WebGL/paper/latex).

    python make_figures.py        # writes figures/*.pdf and tables/*.tex
"""
import json
import os
import pickle
import shutil
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, Rectangle  # noqa: E402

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


# ---------------------------------------------------------------------------
# Fig. 2: the method on the 0D model (no drug)
# ---------------------------------------------------------------------------
def fig_method_0d():
    d0 = os.path.join(ROOT, 'data', 'none')
    name = r.DRUGS['none']
    v, A = r.read_baseline(os.path.join(d0, f'voltage_TNNP_pacingPeriod_1000_{name}.csv'))
    t = np.arange(len(v)) * r.DT_RECORD - 100
    res = json.load(open(os.path.join(ROOT, 'results', 'identifiability_results_7fixes_dt0.02.json')))['none']
    H = np.max(np.array(res['H']), axis=1)
    sigma = np.array(res['singular_values'])
    pert = lambda i, e: r.read_voltage(os.path.join(d0, f'voltage_vector{i}_epsilon_{e}_pacingPeriod_1000_drug_name_{name}.csv'))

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
        ax.plot(t, A[:, k], color=c, lw=0.8, label=LATEX_NAMES[k])
    ax.set_ylim(-12, 4); ax.set_xlim(-100, 400)
    ax.set_xlabel('t (ms)'); ax.set_ylabel('current (A/F)')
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
    ax.set_xlim(-100, 400); ax.set_xlabel('t (ms)'); ax.set_ylabel('V (mV)')
    ax.legend(fontsize=6, loc='lower left')
    ax.set_title(r'(d) $\epsilon=\pm0.5$', loc='left', fontsize=8)
    fig.savefig(os.path.join(FIG, 'fig_method_0d.pdf'))
    plt.close(fig)
    return H, sigma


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
    folder = os.path.join(ROOT, 'data', 'spiral_sens', 'none_24cm_tip', 'baseline')
    summ = json.load(open(os.path.join(ROOT, 'results', 'spiral_sens', 'none_24cm_tip', 'baseline.json')))
    period = summ['period_ms']['median'] if isinstance(summ['period_ms'], dict) else summ['period_ms']
    tr = tip_track(folder, period)
    L = tr['cfg']['ds_x']
    k = int(np.argmin(np.abs(tr['t_snap'] - 6000)))
    ax.imshow(tr['snaps'][k], origin='lower', extent=[0, L, 0, L], cmap='inferno', vmin=-90, vmax=30)
    if tr['track'] is not None and len(tr['track']):
        ax.plot(tr['track'][:, 0], tr['track'][:, 1], '.', color='w', ms=0.6)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title('(d) 2D spiral (S1S2)', loc='left', fontsize=8)
    if tr['track'] is not None and len(tr['track']):
        c0 = np.median(tr['track'], axis=0)
        ax.annotate('tip trajectory', xy=(c0[0], c0[1]), xytext=(c0[0] + 0.25 * L, c0[1] - 0.3 * L), color='w', fontsize=6.5,
                    arrowprops=dict(arrowstyle='->', color='w', lw=0.7))
    ax.text(0.98 * L, 0.02 * L, f'{L:g} cm', color='w', fontsize=6.5, ha='right', va='bottom')
    fig.savefig(os.path.join(FIG, 'fig_geometry.pdf'))
    plt.close(fig)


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
    head = 'Drug & EFTPC$_\\mathrm{max}$ & ' + ' & '.join(h for _, h in CHANNELS) + r' \\'
    open(os.path.join(TAB, 'drugs.tex'), 'w').write('\n'.join([head, r'\hline'] + rows) + '\n')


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
    open(os.path.join(TAB, 'index_0d_paper.tex'), 'w').write('\n'.join(rows) + '\n')


def table_0d_cipa():
    keys = [('bepridil', 'Bep'), ('chlorpromazine', 'Chl'), ('cisapride_cipa', 'Cis'), ('diltiazem', 'Dil'),
            ('dofetilide', 'Dof'), ('mexiletine', 'Mex'), ('ranolazine', 'Ran'), ('sotalol', 'Sot'),
            ('terfenadine', 'Ter'), ('verapamil_cipa', 'Ver')]
    res = {k: json.load(open(os.path.join(ROOT, 'results', 'identifiability_0d', f'{k}_dt0.02.json'))) for k, _ in keys}
    head = 'Current & ' + ' & '.join(a for _, a in keys) + r' \\'
    rows = [LATEX_NAMES[i] + ' & ' + ' & '.join(f"{res[k]['identifiability'][n]:.2f}" for k, _ in keys) + r' \\'
            for i, n in enumerate(r.TABLE_ORDER)]
    open(os.path.join(TAB, 'index_0d_cipa.tex'), 'w').write('\n'.join([head, r'\hline'] + rows) + '\n')


if __name__ == '__main__':
    H, sigma = fig_method_0d()
    print('0D H', np.round(H, 3).tolist())
    fig_geometry()
    src = os.path.join(ROOT, 'report', 'cable', 'window_figure.png')
    if os.path.exists(src):
        shutil.copy(src, os.path.join(FIG, 'fig_window.png'))
    table_drugs(); table_0d_paper(); table_0d_cipa()
    print('done')
