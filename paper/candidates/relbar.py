"""Options for Fig. 4: the change of the weighted index from BCL 1000 ms (heat map, BCL 350-1200) next to the index
itself at BCL 400, 1000 and 1200 ms (one panel per level, rows shared). Usage: py -3.13 relbar.py <out_dir> [cond]"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import make_figures as m  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
COND = sys.argv[2] if len(sys.argv) > 2 else 'none'
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({'font.family': 'Arial', 'font.size': 7, 'axes.linewidth': 0.5, 'xtick.major.width': 0.5,
                     'ytick.major.width': 0.5, 'xtick.major.size': 2.5, 'ytick.major.size': 2.5,
                     'axes.spines.top': False, 'axes.spines.right': False, 'savefig.dpi': 300})
N = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa', 'D']
LAB = [r'$g_\mathrm{%s}$' % n for n in N[:-1]] + [r'$D$']
B = np.array(m.BCLS_FINE)
INK, MUTED, GRID = '#222222', '#7a7a7a', '#e6e4df'
DIV = LinearSegmentedColormap.from_list('div', ['#1f4e79', '#6f9fc9', '#f5f4f1', '#e08a74', '#8e1b12'])
LIM = 0.3
SHOW = (400, 1000, 1200)
LEVELS = (('0d', 'Single cell (0D)'), ('own', '1D tissue'))


def data(space):
    M = m.heat_matrix(COND, space, True)
    return M, M - M[:, [list(B).index(1000)]]


ROWS = list(np.argsort(-np.nanmean(m.heat_matrix(COND, 'own', True)[:-1], axis=1))) + [N.index('D')]
YPOS = np.array([r + (0.4 if r == len(ROWS) - 1 else 0) for r in range(len(ROWS))])   # D set apart


def edges(x):
    mid = (x[1:] + x[:-1]) / 2
    return np.concatenate([[x[0] - (mid[0] - x[0])], mid, [x[-1] + (x[-1] - mid[-1])]])


def heat(ax, R, mark_cols=None, numbers=False, coarse=None):
    """Relative heat map (rows ROWS) with the reference column marked by a caret; optional coloured carets at
    mark_cols {bcl: colour}; coarse: only these BCLs, drawn as separate cells with numbers."""
    norm = TwoSlopeNorm(0, -LIM, LIM)
    if coarse:
        idx = [list(B).index(b) for b in coarse]
        for r, row in enumerate(ROWS):
            for c, j in enumerate(idx):
                x = R[row, j]
                ax.add_patch(plt.Rectangle((c + 0.05, YPOS[r] + 0.05), 0.9, 0.9, color=DIV(norm(x)), lw=0))
                if numbers and abs(x) >= 0.005:
                    ax.text(c + 0.5, YPOS[r] + 0.53, f'{x:+.2f}'.replace('0.', '.'), ha='center', va='center',
                            fontsize=4.8, color='white' if abs(x) > 0.17 else INK)
        ax.set_xlim(0, len(coarse)); ax.set_xticks(np.arange(len(coarse)) + 0.5)
        ax.set_xticklabels(coarse, rotation=90, fontsize=6)
        xref = coarse.index(1000) + 0.5
        xs = {b: coarse.index(b) + 0.5 for b in coarse}
    else:
        e = edges(B.astype(float))
        for r, row in enumerate(ROWS):
            for j in range(len(B)):
                ax.add_patch(plt.Rectangle((e[j], YPOS[r]), e[j + 1] - e[j], 0.94, color=DIV(norm(R[row, j])), lw=0))
        ax.set_xlim(e[0], e[-1]); ax.set_xticks([400, 600, 800, 1000, 1200])
        xref = 1000
        xs = {b: b for b in B}
    ax.set_ylim(YPOS[-1] + 1.05, -0.25)
    ax.set_yticks(YPOS + 0.47); ax.set_yticklabels([LAB[i] for i in ROWS])
    ax.tick_params(axis='y', length=0)
    for s in ('left', 'bottom'):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis='x', length=2)
    # reference: caret above the column and a thin outline
    ax.plot([xref], [-0.18], marker='v', ms=4, color=INK, clip_on=False, zorder=5)
    ax.text(xref, -0.55, 'ref.', ha='center', va='bottom', fontsize=5.5, color=INK, clip_on=False)
    for b, col in (mark_cols or {}).items():
        if b != 1000:
            ax.plot([xs[b]], [-0.18], marker='v', ms=4, color=col, clip_on=False, zorder=5)
    ax.set_xlabel('BCL (ms)', labelpad=2)
    return norm


def colorbar(fig, rect, norm):
    cax = fig.add_axes(rect)
    cb = fig.colorbar(plt.cm.ScalarMappable(norm, DIV), cax=cax, orientation='horizontal', extend='both',
                      ticks=[-0.3, -0.15, 0, 0.15, 0.3])
    cb.outline.set_linewidth(0.4); cb.ax.tick_params(labelsize=5.5, length=2, width=0.4)
    cb.set_label(r'$\Delta\tilde\iota_k$ from BCL 1000 ms', fontsize=6, labelpad=1)


def side_axes(ax):
    ax.set_ylim(YPOS[-1] + 1.05, -0.25); ax.set_yticks([])
    ax.spines['left'].set_visible(False)
    ax.set_xlim(0, 1); ax.set_xticks([0, 0.5, 1]); ax.set_xticklabels(['0', '0.5', '1'])
    for x in (0.25, 0.5, 0.75):
        ax.axvline(x, color=GRID, lw=0.5, zorder=0)
    ax.set_xlabel(r'index $\tilde\iota_k$', labelpad=2)


# ------------------------------------------------------------------ side panels
def bars_grouped(ax, M, cols):
    w = 0.28
    for k, b in enumerate(SHOW):
        j = list(B).index(b)
        for r, row in enumerate(ROWS):
            ax.barh(YPOS[r] + 0.19 + k * w, M[row, j], height=w * 0.92, color=cols[b], lw=0)
    side_axes(ax)


def dots(ax, M, cols):
    for r, row in enumerate(ROWS):
        v = [M[row, list(B).index(b)] for b in SHOW]
        y = YPOS[r] + 0.47
        ax.plot([min(v), max(v)], [y, y], color='#c9c6bf', lw=2.2, solid_capstyle='round', zorder=1)
        for b, x in zip(SHOW, v):
            if b == 1000:
                ax.plot(x, y, 'o', ms=4.6, mfc='white', mec=INK, mew=0.9, zorder=3)
            else:
                ax.plot(x, y, 'o', ms=4.2, color=cols[b], mec='white', mew=0.4, zorder=2)
    side_axes(ax)


def bullet(ax, M, cols):
    for r, row in enumerate(ROWS):
        y = YPOS[r] + 0.47
        ref = M[row, list(B).index(1000)]
        ax.barh(y, ref, height=0.62, color='#d9d6cf', lw=0, zorder=1)
        for b, mk in ((400, '<'), (1200, '>')):
            x = M[row, list(B).index(b)]
            ax.plot([ref, x], [y, y], color=cols[b], lw=0.8, zorder=2)
            ax.plot(x, y, marker='|', ms=7, mew=1.6, color=cols[b], zorder=3)
    side_axes(ax)


# ------------------------------------------------------------------ figures
def figure(name, side, cols, legend, coarse=None, numbers=False):
    fig = plt.figure(figsize=(7.0, 5.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[2.15, 1], hspace=0.42, wspace=0.05, left=0.075, right=0.985,
                          top=0.9, bottom=0.165)
    for k, (space, title) in enumerate(LEVELS):
        M, R = data(space)
        ah = fig.add_subplot(gs[k, 0]); ab = fig.add_subplot(gs[k, 1])
        norm = heat(ah, R, cols, numbers, coarse)
        side(ab, M, cols)
        ah.set_title(title, fontsize=8, loc='left', pad=11, x=-0.02)
        ah.text(-0.1, 1.13, 'ac'[k], transform=ah.transAxes, fontsize=9, fontweight='bold')
        ab.text(-0.04, 1.13, 'bd'[k], transform=ab.transAxes, fontsize=9, fontweight='bold')
        if k == 0:
            legend(fig, ab, cols)
    colorbar(fig, [0.25, 0.045, 0.3, 0.012], norm)
    fig.savefig(os.path.join(OUT, f'{name}.png')); fig.savefig(os.path.join(OUT, f'{name}.pdf'))
    plt.close(fig)


def leg_patches(fig, ab, cols):
    hs = [plt.Rectangle((0, 0), 1, 1, color=cols[b]) for b in SHOW]
    ab.legend(hs, [f'{b} ms' for b in SHOW], loc='lower left', bbox_to_anchor=(0.0, 1.08), ncol=3, frameon=False,
              fontsize=6, handlelength=1.0, handleheight=0.8, columnspacing=0.9, borderaxespad=0)


def leg_dots(fig, ab, cols):
    hs = [plt.Line2D([], [], ls='', marker='o', ms=4.2, color=cols[400]),
          plt.Line2D([], [], ls='', marker='o', ms=4.6, mfc='white', mec=INK, mew=0.9),
          plt.Line2D([], [], ls='', marker='o', ms=4.2, color=cols[1200])]
    ab.legend(hs, ['400 ms', '1000 ms', '1200 ms'], loc='lower left', bbox_to_anchor=(0.0, 1.08), ncol=3,
              frameon=False, fontsize=6, handletextpad=0.2, columnspacing=0.9, borderaxespad=0)


def leg_bullet(fig, ab, cols):
    hs = [plt.Rectangle((0, 0), 1, 1, color='#d9d6cf'),
          plt.Line2D([], [], ls='', marker='|', ms=7, mew=1.6, color=cols[400]),
          plt.Line2D([], [], ls='', marker='|', ms=7, mew=1.6, color=cols[1200])]
    ab.legend(hs, ['1000 ms', '400 ms', '1200 ms'], loc='lower left', bbox_to_anchor=(0.0, 1.08), ncol=3,
              frameon=False, fontsize=6, handlelength=1.0, handletextpad=0.3, columnspacing=0.9, borderaxespad=0)


GREYS = {400: '#2b2b2b', 1000: '#8c8c8c', 1200: '#cfcac0'}
WARMCOOL = {400: '#c65a1e', 1000: INK, 1200: '#3b7a8c'}
figure('optA_grouped', bars_grouped, GREYS, leg_patches)
figure('optB_dots', dots, WARMCOOL, leg_dots)
figure('optC_bullet', bullet, WARMCOOL, leg_bullet)
figure('optD_coarse_dots', dots, WARMCOOL, leg_dots, coarse=[350, 400, 450, 500, 600, 700, 800, 900, 1000, 1100, 1200],
       numbers=True)
print('ok')
