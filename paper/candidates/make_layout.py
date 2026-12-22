"""Prototypes for the figure plan (each level with its own singular directions, as in the paper).

    py -3.13 make_layout.py          # P1_map.png, P2_lines.png

P1: index map, parameter x BCL, one panel per level (0D, 1D, paced 2D, spiral); colour split at 0.5.
P2: index against the BCL for the parameters that change, all levels in one panel.
2D and spiral are drawn at every BCL that has a result (results/tissue/2d_none_bcl<B>_L24.json,
results/spiral_2d_none_24cm_v2d[_bcl<B>].json).
"""
import json
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import BoundaryNorm, ListedColormap  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.normpath(os.path.join(HERE, '..', '..', 'sim'))
TISSUE = os.path.join(SIM, 'results', 'tissue')
plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.linewidth': 0.6, 'legend.frameon': False, 'savefig.dpi': 220})
NAMES = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa']
TEX = [r'$g_\mathrm{%s}$' % n for n in NAMES] + [r'$D$']
# rows grouped: always identifiable, rate dependent, never identifiable, diffusion
ORDER = [0, 2, 1, 3, 6, 4, 5, 7, 8, 9, 10, 11, 12]
GROUP_BREAKS = [3, 9, 12]                     # lines after these rows
BCLS = [350, 400, 450] + list(range(500, 1201, 25))
SPARSE = [400, 600, 800, 1000, 1200]          # BCLs of the paced 2D tissue and the spiral

# split sequential colour: greys below 0.5 (not identifiable), blues from 0.5 (identifiable)
BOUNDS = np.round(np.arange(0, 1.01, 0.1), 2)
COLS = ['#f7f7f7', '#e6e6e6', '#d2d2d2', '#bdbdbd', '#a3a3a3',
        '#c6dbef', '#9ecae1', '#6baed6', '#3182bd', '#08519c']
CMAP, NORM = ListedColormap(COLS), BoundaryNorm(BOUNDS, len(COLS))
LEVEL = {'0D': ('#000000', 'o', 'single cell (0D)'), '1D': ('#0072B2', 's', '1D tissue'),
         '2D': ('#009E73', '^', 'paced 2D tissue'), 'spiral': ('#D55E00', 'D', 'spiral wave')}


def index_1d(drug, bcl, space):
    f = os.path.join(TISSUE, f'1d_{drug}_bcl{bcl}_L24.json')
    return np.array(json.load(open(f))['spaces'][space]['0.25']['index']) if os.path.exists(f) else None


def index_2d(drug, bcl):
    f = os.path.join(TISSUE, f'2d_{drug}_bcl{bcl}_L24.json')
    return np.array(json.load(open(f))['spaces']['own']['0.25']['index']) if os.path.exists(f) else None


def index_spiral(drug, bcl):
    f = os.path.join(SIM, 'results', f'spiral_2d_{drug}_24cm_v2d' + ('' if bcl == 1000 else f'_bcl{bcl}') + '.json')
    return np.array(json.load(open(f))['spaces']['0.05']['index']) if os.path.exists(f) else None


def grid(drug):
    """{level: (BCLs, matrix 13 x n)} with NaN where not run."""
    out = {}
    for lev, sp in (('0D', '0d'), ('1D', 'own')):
        out[lev] = (BCLS, np.array([index_1d(drug, b, sp) for b in BCLS]).T)
    for lev, fn in (('2D', index_2d), ('spiral', index_spiral)):
        cols = [fn(drug, b) for b in SPARSE]
        out[lev] = (SPARSE, np.array([c if c is not None else np.full(13, np.nan) for c in cols]).T)
    return out


def P1(drug='none'):
    g = grid(drug)
    fig = plt.figure(figsize=(6.69, 3.0))
    gs = fig.add_gridspec(1, 5, width_ratios=[1, 1, 0.42, 0.42, 0.05], wspace=0.08, left=0.075, right=0.94,
                          bottom=0.17, top=0.86)
    for j, lev in enumerate(('0D', '1D', '2D', 'spiral')):
        ax = fig.add_subplot(gs[0, j])
        b, M = g[lev]
        M = M[ORDER]
        if lev in ('0D', '1D'):                  # real BCL axis, cell edges half-way between BCLs
            x = np.array(b, float)
            edges = np.r_[x[0] - 25, (x[1:] + x[:-1]) / 2, x[-1] + 12.5]
            ax.pcolormesh(edges, np.arange(14) - 0.5, np.ma.masked_invalid(M), cmap=CMAP, norm=NORM)
            ax.set_xticks([400, 600, 800, 1000, 1200]); ax.set_xlim(edges[0], edges[-1])
        else:                                     # the five BCLs as equal columns
            im = ax.pcolormesh(np.arange(len(b) + 1) - 0.5, np.arange(14) - 0.5, np.ma.masked_invalid(M), cmap=CMAP, norm=NORM)
            for k, bb in enumerate(b):
                if np.all(np.isnan(M[:, k])):
                    ax.text(k, 6, 'running', rotation=90, ha='center', va='center', fontsize=6, color='0.55')
            ax.set_xticks(range(len(b))); ax.set_xticklabels([str(x) for x in b], rotation=90, fontsize=6.5)
        ax.set_ylim(12.5, -0.5)
        for r in GROUP_BREAKS:
            ax.axhline(r - 0.5, color='white', lw=1.6)
        ax.set_title(LEVEL[lev][2], fontsize=8, pad=3)
        ax.set_xlabel('BCL (ms)', fontsize=7.5)
        ax.tick_params(length=2, labelsize=7)
        if j == 0:
            ax.set_yticks(range(13)); ax.set_yticklabels([TEX[k] for k in ORDER], fontsize=7.5)
        else:
            ax.set_yticks([])
        for s in ax.spines.values():
            s.set_visible(False)
    cax = fig.add_subplot(gs[0, 4])
    cb = fig.colorbar(plt.cm.ScalarMappable(NORM, CMAP), cax=cax, ticks=[0, 0.25, 0.5, 0.75, 1])
    cb.set_label(r'identifiability index $\iota_k$', fontsize=7.5); cb.ax.tick_params(labelsize=6.5)
    cb.ax.axhline(0.5, color='k', lw=1)
    fig.text(0.075, 0.95, 'no drug; each level with its own singular directions; grey: index < 0.5, blue: index ≥ 0.5',
             fontsize=7, color='0.35')
    fig.savefig(os.path.join(HERE, 'P1_map.png'))
    plt.close(fig)


def P2(drug='none'):
    g = grid(drug)
    show = [8, 7, 3, 6, 4, 1, 5, 12]               # the parameters that change
    fig, axs = plt.subplots(2, 4, figsize=(6.69, 3.6), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.12, top=0.86, wspace=0.08, hspace=0.32)
    for ax, k in zip(axs.flat, show):
        ax.axhspan(0, 0.5, color='0.95', lw=0, zorder=0)
        for lev in ('0D', '1D'):
            b, M = g[lev]
            ax.plot(b, M[k], color=LEVEL[lev][0], lw=1.1, label=LEVEL[lev][2])
        for lev in ('2D', 'spiral'):
            b, M = g[lev]
            ok = np.isfinite(M[k])
            ax.plot(np.array(b)[ok], M[k][ok], ls='none', marker=LEVEL[lev][1], ms=4.5, color=LEVEL[lev][0],
                    mec='white', mew=0.5, label=LEVEL[lev][2])
        ax.set_title(TEX[k], fontsize=8.5, pad=2)
        ax.set_ylim(-0.03, 1.05); ax.set_xlim(330, 1220); ax.set_xticks([400, 800, 1200]); ax.set_yticks([0, 0.5, 1])
        ax.tick_params(labelsize=7)
    for ax in axs[1]:
        ax.set_xlabel('BCL (ms)', fontsize=7.5)
    for ax in axs[:, 0]:
        ax.set_ylabel('index', fontsize=7.5)
    h, l = axs.flat[0].get_legend_handles_labels()
    fig.legend(h, l, loc='upper center', ncol=4, fontsize=7.5, bbox_to_anchor=(0.53, 1.0), handlelength=1.6)
    fig.savefig(os.path.join(HERE, 'P2_lines.png'))
    plt.close(fig)


CONDS = [('none', 'No drug'), ('cisapride', 'Cisapride'), ('sotalol', 'Sotalol'), ('mexiletine', 'Mexiletine'),
         ('chlorpromazine', 'Chlorpromazine'), ('terfenadine', 'Terfenadine')]


def _edges():
    x = np.array(BCLS, float)
    return np.r_[x[0] - 25, (x[1:] + x[:-1]) / 2, x[-1] + 12.5]


def Q1():
    """Atlas: one map (parameter x BCL) per condition and level (0D, 1D)."""
    fig, axs = plt.subplots(len(CONDS), 2, figsize=(6.69, 8.6), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.1, right=0.9, bottom=0.05, top=0.95, wspace=0.05, hspace=0.18)
    e = _edges()
    for r_, (d, lab) in enumerate(CONDS):
        g = grid(d)
        for c_, lev in enumerate(('0D', '1D')):
            ax = axs[r_, c_]
            ax.pcolormesh(e, np.arange(14) - 0.5, g[lev][1][ORDER], cmap=CMAP, norm=NORM)
            for rr in GROUP_BREAKS:
                ax.axhline(rr - 0.5, color='white', lw=1.2)
            ax.set_ylim(12.5, -0.5); ax.set_xlim(e[0], e[-1]); ax.set_xticks([400, 600, 800, 1000, 1200])
            ax.set_yticks(range(13)); ax.set_yticklabels([TEX[k] for k in ORDER], fontsize=5.5)
            ax.tick_params(length=1.5, labelsize=6.5)
            for s in ax.spines.values():
                s.set_visible(False)
            if r_ == 0:
                ax.set_title(LEVEL[lev][2], fontsize=8)
            if c_ == 0:
                ax.text(-0.2, 0.5, lab, transform=ax.transAxes, rotation=90, va='center', ha='center', fontsize=8)
    for ax in axs[-1]:
        ax.set_xlabel('BCL (ms)', fontsize=7.5)
    cax = fig.add_axes([0.92, 0.3, 0.015, 0.4])
    cb = fig.colorbar(plt.cm.ScalarMappable(NORM, CMAP), cax=cax, ticks=[0, 0.5, 1])
    cb.set_label('index', fontsize=7.5); cb.ax.tick_params(labelsize=6.5)
    fig.savefig(os.path.join(HERE, 'Q1_atlas_drugs.png'))
    plt.close(fig)


def Q2():
    """One panel per rate-dependent parameter: rows = condition (0D above 1D), columns = BCL."""
    show = [8, 7, 3, 6, 4, 5, 1, 12]
    G = {d: grid(d) for d, _ in CONDS}
    fig, axs = plt.subplots(2, 4, figsize=(6.69, 4.4), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.155, right=0.91, bottom=0.1, top=0.93, wspace=0.06, hspace=0.22)
    e = _edges()
    labels = []
    for d, lab in CONDS:
        labels += [f'{lab} 0D', '1D']
    for ax, k in zip(axs.flat, show):
        M = np.array([G[d][lev][1][k] for d, _ in CONDS for lev in ('0D', '1D')])
        ax.pcolormesh(e, np.arange(len(M) + 1) - 0.5, M, cmap=CMAP, norm=NORM)
        for rr in range(2, len(M), 2):
            ax.axhline(rr - 0.5, color='white', lw=1.4)
        ax.set_ylim(len(M) - 0.5, -0.5); ax.set_xlim(e[0], e[-1]); ax.set_xticks([400, 800, 1200])
        ax.set_yticks(range(len(M))); ax.set_yticklabels(labels, fontsize=6)
        ax.set_title(TEX[k], fontsize=8.5, pad=2)
        ax.tick_params(length=1.5, labelsize=6.5)
        for s in ax.spines.values():
            s.set_visible(False)
    for ax in axs[1]:
        ax.set_xlabel('BCL (ms)', fontsize=7.5)
    cax = fig.add_axes([0.925, 0.3, 0.012, 0.4])
    cb = fig.colorbar(plt.cm.ScalarMappable(NORM, CMAP), cax=cax, ticks=[0, 0.5, 1])
    cb.set_label('index', fontsize=7.5); cb.ax.tick_params(labelsize=6.5)
    fig.savefig(os.path.join(HERE, 'Q2_parameter_drug_BCL.png'))
    plt.close(fig)


if __name__ == '__main__':
    P1(); P2(); Q1(); Q2()
    print('written')
