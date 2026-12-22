"""Colour options for the index heat maps (no drug, 0D and 1D): heat_colours.png

    py -3.13 heat_colours.py
"""
import json
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import Normalize, TwoSlopeNorm  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TISSUE = os.path.normpath(os.path.join(HERE, '..', '..', 'sim', 'results', 'tissue'))
plt.rcParams.update({'font.family': 'serif', 'font.size': 8})
NAMES = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa']
TEX = [r'$I_\mathrm{%s}$' % n for n in NAMES] + ['$D$']
BCLS = [350, 400, 450] + list(range(500, 1201, 25))
OPTIONS = [('A  viridis, white line at 0.5', 'viridis', Normalize(0, 1), 'white'),
           ('B  blue - white - red, centred at 0.5', 'RdBu_r', TwoSlopeNorm(0.5, 0, 1), None),
           ('C  YlGnBu, black line at 0.5', 'YlGnBu', Normalize(0, 1), 'black'),
           ('D  cividis, white line at 0.5', 'cividis', Normalize(0, 1), 'white')]


def matrix(space):
    return np.array([json.load(open(os.path.join(TISSUE, f'1d_none_bcl{b}_L24.json')))['spaces'][space]['0.25']['index']
                     for b in BCLS]).T


def threshold_lines(ax, M, xe, color):
    """Cell edges between an index >= 0.5 and one < 0.5."""
    ok = M >= 0.5
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            if j + 1 < M.shape[1] and ok[i, j] != ok[i, j + 1]:
                ax.plot([xe[j + 1]] * 2, [i - 0.5, i + 0.5], color=color, lw=1.1, solid_capstyle='butt')
            if i + 1 < M.shape[0] and ok[i, j] != ok[i + 1, j]:
                ax.plot([xe[j], xe[j + 1]], [i + 0.5] * 2, color=color, lw=1.1, solid_capstyle='butt')


x = np.array(BCLS, float)
xe = np.r_[x[0] - 25, (x[1:] + x[:-1]) / 2, x[-1] + 12.5]
Ms = {'single cell (0D)': matrix('0d'), '1D tissue': matrix('own')}
fig, axs = plt.subplots(len(OPTIONS), 2, figsize=(6.69, 2.25 * len(OPTIONS)))
fig.subplots_adjust(left=0.08, right=0.9, top=0.96, bottom=0.04, hspace=0.45, wspace=0.12)
for r, (title, cmap, norm, line) in enumerate(OPTIONS):
    for c, (lab, M) in enumerate(Ms.items()):
        ax = axs[r, c]
        im = ax.pcolormesh(xe, np.arange(14) - 0.5, M, cmap=cmap, norm=norm, edgecolor='face', lw=0, antialiased=False)
        if line:
            threshold_lines(ax, M, xe, line)
        ax.set_ylim(12.5, -0.5); ax.set_xlim(xe[0], xe[-1])
        ax.set_yticks(range(13)); ax.set_yticklabels(TEX, fontsize=6.5)
        ax.set_xticks([400, 600, 800, 1000, 1200]); ax.tick_params(length=2, labelsize=6.5)
        ax.set_title(lab, fontsize=7.5, pad=2)
        for s in ax.spines.values():
            s.set_visible(False)
    axs[r, 0].text(0, 1.22, title, transform=axs[r, 0].transAxes, fontsize=8.5, fontweight='bold')
    pos = axs[r, 1].get_position()
    cax = fig.add_axes([0.915, pos.y0, 0.015, pos.height])
    cb = fig.colorbar(im, cax=cax, ticks=[0, 0.25, 0.5, 0.75, 1]); cb.ax.tick_params(labelsize=6)
fig.savefig(os.path.join(HERE, 'heat_colours.png'), dpi=250)
print('written')
