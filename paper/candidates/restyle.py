"""Prototypes of new figures for the pacing-rate results (no drug unless stated), after Gutenkunst 2007 (spectrum),
Sarkar & Sobie 2010 (matrix + rows expanded) and Cummins 2014 (categorical summary).
Usage: py -3.13 restyle.py <out_dir>"""
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, ListedColormap, BoundaryNorm  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import make_figures as m  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.family': 'Arial', 'font.size': 7, 'axes.linewidth': 0.5, 'xtick.major.width': 0.5,
                     'ytick.major.width': 0.5, 'xtick.major.size': 2.5, 'ytick.major.size': 2.5,
                     'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 300})
N = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa', 'D']
LAB = [r'$g_\mathrm{%s}$' % n for n in N[:-1]] + [r'$D$']
I = {n: i for i, n in enumerate(N)}
B = m.BCLS_FINE
INK, MUTED = '#222222', '#8a8a8a'


def vectors(c, b, space):
    return json.load(open(os.path.join(m.TISSUE, f'1d_{c}_bcl{b}_L24.json')))['sets'][space]['vectors']


# ------------------------------------------------------------------ 1. spectrum of H against the BCL
GROUPS = [('K1', 'NaCa'), ('Ks', 'Kr'), ('to',), ('D',)]
GCOL = {('K1', 'NaCa'): '#c0392b', ('Ks', 'Kr'): '#2166ac', ('to',): '#e08214', ('D',): '#6a3d9a'}
GLAB = {('K1', 'NaCa'): r'$g_\mathrm{K1}$, $g_\mathrm{NaCa}$', ('Ks', 'Kr'): r'$g_\mathrm{Ks}$, $g_\mathrm{Kr}$',
        ('to',): r'$g_\mathrm{to}$', ('D',): r'$D$'}


def group_of(v):
    k = N[int(np.argmax(np.abs(v)))]
    for g in GROUPS:
        if k in g:
            return g
    return None


def spectrum():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.6), sharey=True)
    for ax, (space, title) in zip(axs, (('0d', 'Single cell (0D)'), ('own', '1D tissue'))):
        ax.axhspan(1e-3, m.DELTA, color='#f1efe9', zorder=0, lw=0)
        ax.axhline(m.DELTA, color=INK, lw=0.6, ls=(0, (3, 2)), zorder=1)
        for b in B:
            for v in vectors('none', b, space):
                h = max(v['H'], 1.2e-3)
                g = group_of(v['v'])
                ax.plot([b - 9, b + 9], [h, h], color=GCOL[g] if g else '#b5b5b5', lw=1.3 if g else 0.8,
                        solid_capstyle='butt', zorder=3 if g else 2)
        ax.set_yscale('log'); ax.set_ylim(8e-4, 3); ax.set_xlim(330, 1220)
        ax.set_xticks([400, 600, 800, 1000, 1200]); ax.set_xlabel('BCL (ms)')
        ax.set_title(title, fontsize=8, loc='left', pad=4, color=INK)
        ax.text(1215, m.DELTA * 0.8, r'$\delta = 0.25$', ha='right', va='top', fontsize=6.5, color=INK)
        ax.text(1215, 1.4e-3, 'insensitive', ha='right', va='bottom', fontsize=6.5, color=MUTED)
    axs[0].set_ylabel(r'measure $H_i$ of direction $\mathbf{v}_i$')
    hs = [plt.Line2D([], [], color=GCOL[g], lw=1.5) for g in GROUPS] + [plt.Line2D([], [], color='#b5b5b5', lw=1)]
    fig.legend(hs, [GLAB[g] for g in GROUPS] + ['other'], loc='upper center', ncol=5, frameon=False,
               bbox_to_anchor=(0.5, 1.02), fontsize=7, handlelength=1.4, title='dominant parameter of the direction',
               title_fontsize=6.5)
    for ax, l in zip(axs, 'ab'):
        ax.text(-0.13 if l == 'a' else -0.05, 1.04, l, transform=ax.transAxes, fontsize=9, fontweight='bold')
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.15, top=0.8, wspace=0.06)
    fig.savefig(os.path.join(OUT, 'proto1_spectrum.png')); fig.savefig(os.path.join(OUT, 'proto1_spectrum.pdf'))
    plt.close(fig)


# ------------------------------------------------------------------ 2. matrix on a coarse grid + rows as curves
COARSE = [350, 400, 450, 500, 600, 700, 800, 900, 1000, 1100, 1200]
CMAP = LinearSegmentedColormap.from_list('idx', ['#fbf7f4', '#f0b8a0', '#d4553a', '#8e1b12', '#4a0a06'])


def order_rows():
    M = m.heat_matrix('none', 'own', True)
    idx = [i for i in np.argsort(-np.nanmean(M[:-1], axis=1))]
    return idx + [I['D']]


def matrix_with_curves():
    rows = order_rows()
    fig = plt.figure(figsize=(7.0, 3.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 0.78], wspace=0.16, left=0.06, right=0.99, top=0.86, bottom=0.12)
    for k, (space, title) in enumerate((('0d', 'Single cell (0D)'), ('own', '1D tissue'))):
        ax = fig.add_subplot(gs[0, k])
        M = m.heat_matrix('none', space, True, bcls=COARSE)[rows]
        for r in range(M.shape[0]):
            y = r + (0.35 if r == M.shape[0] - 1 else 0)           # D set apart
            for c in range(M.shape[1]):
                x = M[r, c]
                ax.add_patch(plt.Rectangle((c + 0.04, y + 0.04), 0.92, 0.92, color=CMAP(x), lw=0))
                ax.text(c + 0.5, y + 0.52, f'{x:.2f}'[1:] if x < 1 else '1.0', ha='center', va='center', fontsize=5.2,
                        color='white' if x > 0.55 else INK)
        ax.set_xlim(0, len(COARSE)); ax.set_ylim(M.shape[0] + 0.35, 0)
        ax.set_xticks(np.arange(len(COARSE)) + 0.5)
        ax.set_xticklabels([str(b) for b in COARSE], rotation=90, fontsize=6)
        ax.set_yticks([r + 0.5 + (0.35 if r == len(rows) - 1 else 0) for r in range(len(rows))])
        ax.set_yticklabels([LAB[i] for i in rows] if k == 0 else [])
        ax.tick_params(length=0); [s.set_visible(False) for s in ax.spines.values()]
        ax.set_xlabel('BCL (ms)'); ax.set_title(title, fontsize=8, loc='left', pad=4, x=0.03)
        ax.text(-0.13 if k == 0 else -0.03, 1.08, 'ab'[k], transform=ax.transAxes, fontsize=9, fontweight='bold')
    # rows expanded
    sub = gs[0, 2].subgridspec(4, 1, hspace=0.45)
    show = [('K1', '#c0392b'), ('NaCa', '#e08214'), ('Ks', '#2166ac'), ('to', '#1b7837')]
    M0, M1 = m.heat_matrix('none', '0d', True), m.heat_matrix('none', 'own', True)
    for j, (n, col) in enumerate(show):
        ax = fig.add_subplot(sub[j])
        ax.plot(B, M0[I[n]], color=col, lw=1.1, label='0D')
        ax.plot(B, M1[I[n]], color=col, lw=1.1, ls=(0, (3, 1.5)), label='1D')
        ax.set_ylim(0.2, 1.0); ax.set_yticks([0.25, 0.5, 0.75]); ax.set_xlim(340, 1210)
        ax.set_xticks([400, 600, 800, 1000, 1200]); ax.tick_params(labelsize=6)
        if j < 3:
            ax.set_xticklabels([])
        ax.text(0.98, 0.9, LAB[I[n]], transform=ax.transAxes, ha='right', va='top', fontsize=7.5, color=col)
        ax.set_ylabel(r'$\tilde\iota$', fontsize=7, labelpad=1)
        if j == 0:
            ax.legend(loc='lower left', bbox_to_anchor=(0.0, 1.0), fontsize=6, frameon=False, ncol=2, handlelength=2,
                      borderaxespad=0.1)
            ax.text(-0.3, 1.25, 'c', transform=ax.transAxes, fontsize=9, fontweight='bold')
    ax.set_xlabel('BCL (ms)')
    fig.savefig(os.path.join(OUT, 'proto2_matrix.png')); fig.savefig(os.path.join(OUT, 'proto2_matrix.pdf'))
    plt.close(fig)


# ------------------------------------------------------------------ 3. drugs: categorical summary of the rate effect
def drug_summary():
    rows = order_rows()
    conds = [c for c, _ in m.CONDS]
    names = ['none', 'cisa.', 'sota.', 'mexi.', 'chlor.', 'terf.']
    fast = [B.index(b) for b in (350, 400, 450)]
    slow = [B.index(b) for b in (1000, 1100, 1200)]
    cols = []
    for space in ('0d', 'own'):
        for c in conds:
            M = m.heat_matrix(c, space, True)
            cols.append(np.nanmean(M[:, fast], axis=1) - np.nanmean(M[:, slow], axis=1))
    Dlt = np.array(cols).T[rows]
    bounds = [-1, -0.15, -0.05, 0.05, 0.15, 1]
    cmap = ListedColormap(['#2166ac', '#9ac3e0', '#f4f2ef', '#f0a58c', '#c0392b'])
    fig, ax = plt.subplots(figsize=(4.2, 3.4))
    norm = BoundaryNorm(bounds, cmap.N)
    for r in range(Dlt.shape[0]):
        y = r + (0.35 if r == Dlt.shape[0] - 1 else 0)
        for c in range(Dlt.shape[1]):
            x = c + (0.5 if c >= 6 else 0)
            ax.add_patch(plt.Rectangle((x + 0.05, y + 0.05), 0.9, 0.9, color=cmap(norm(Dlt[r, c])), lw=0))
    ax.set_xlim(0, 12.5); ax.set_ylim(Dlt.shape[0] + 0.35, -0.9)
    ax.set_xticks([c + 0.5 + (0.5 if c >= 6 else 0) for c in range(12)])
    ax.set_xticklabels(names * 2, rotation=90, fontsize=6)
    ax.set_yticks([r + 0.5 + (0.35 if r == len(rows) - 1 else 0) for r in range(len(rows))])
    ax.set_yticklabels([LAB[i] for i in rows])
    ax.tick_params(length=0); [s.set_visible(False) for s in ax.spines.values()]
    ax.text(3, -0.35, 'single cell (0D)', ha='center', fontsize=7)
    ax.text(9.5, -0.35, '1D tissue', ha='center', fontsize=7)
    labels = ['lower by > 0.15', 'lower by 0.05–0.15', 'within ±0.05', 'higher by 0.05–0.15', 'higher by > 0.15']
    hs = [plt.Rectangle((0, 0), 1, 1, color=cmap(i)) for i in range(5)]
    ax.legend(hs[::-1], labels[::-1], loc='center left', bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=6,
              title='index at BCL 350–450 ms\nvs 1000–1200 ms', title_fontsize=6, handlelength=1.2, handleheight=1.2)
    fig.subplots_adjust(left=0.1, right=0.66, top=0.95, bottom=0.14)
    fig.savefig(os.path.join(OUT, 'proto3_drugs.png')); fig.savefig(os.path.join(OUT, 'proto3_drugs.pdf'))
    plt.close(fig)


spectrum()
matrix_with_curves()
drug_summary()
print('ok')
