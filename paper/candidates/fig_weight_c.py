"""Proposals for panel (c) of Fig. 1 that do not name a tracked direction by a composition it has only near the
crossing. Writes candidates/fig_c_<1..4>.png (and .pdf). The maps (a, b) are those of make_figures.fig_weight."""
import json
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import make_figures as mf  # noqa: E402

P = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa']
SUB = [r'$_\mathrm{' + p + '}$' for p in P]
DELTA = mf.DELTA

bcls = sorted(int(m.group(1)) for f in os.listdir(mf.TISSUE)
              if (m := re.fullmatch(r'1d_none_bcl(\d+)_L24\.json', f)) and 300 <= int(m.group(1)) <= 1400)
runs = [json.load(open(os.path.join(mf.TISSUE, f'1d_none_bcl{b}_L24.json'))) for b in bcls]
hard = np.array([r['spaces']['0d'][f'{DELTA}']['index'][:12] for r in runs]).T
vecs = [r['sets']['0d']['vectors'] for r in runs]
wtd = np.array([mf.weighted_index(vs)[:12] for vs in vecs]).T
x = np.array(bcls, float)
edges = np.concatenate([[x[0] - (x[1] - x[0]) / 2], (x[1:] + x[:-1]) / 2, [x[-1] + (x[-1] - x[-2]) / 2]])
# all directions with sigma > 0 (the pure-D direction of the single cell has sigma = 0 and H = 0)
VV = [np.array([v['v'][:12] for v in vs if v['sigma'] > 1e-9]) for vs in vecs]
HH = [np.array([min(v['H'], 50.0) for v in vs if v['sigma'] > 1e-9]) for vs in vecs]


def track(i0, j0):
    """Indices j[i] of one direction followed over the BCL by its overlap with the neighbouring BCL."""
    out = {i0: j0}
    for rng in (range(i0 + 1, len(bcls)), range(i0 - 1, -1, -1)):
        ref = VV[i0][j0]
        for i in rng:
            j = int(np.argmax(abs(VV[i] @ ref)))
            out[i] = j
            ref = VV[i][j] * np.sign(VV[i][j] @ ref)
    return [out[i] for i in range(len(bcls))]


i1000, i400 = bcls.index(1000), bcls.index(400)
T1 = track(i1000, int(np.argmax(abs(VV[i1000][:, 8]) * (HH[i1000] < 1))))
T2 = track(i400, int(np.argmin(abs(HH[i400] - DELTA))))
TRACKS = (T1, T2)


def h_of(T):
    return np.array([HH[i][j] for i, j in enumerate(T)])


def v_of(T):
    V = [VV[i][j] for i, j in enumerate(T)]
    for i in range(1, len(V)):                      # a continuous sign along the track
        if V[i] @ V[i - 1] < 0:
            V[i] = -V[i]
    i0 = np.argmax(abs(V[len(V) // 2]))
    s = np.sign(V[len(V) // 2][i0])
    return np.array(V) * s


CROSS = []                                        # (track, i): H crosses delta between bcls[i] and bcls[i+1]
for t, T in enumerate(TRACKS):
    h = h_of(T)
    for i in range(len(bcls) - 1):
        if (h[i] - DELTA) * (h[i + 1] - DELTA) < 0:
            CROSS.append((t, i))
CROSS.sort(key=lambda c: c[1])


def comp_at(t, i):
    """Direction at the crossing: the mean of the two neighbouring BCLs (aligned), normalised."""
    V = v_of(TRACKS[t])
    v = V[i] + V[i + 1]
    return v / np.linalg.norm(v)


def short(v, n=2):
    o = np.argsort(-abs(v))[:n]
    return ', '.join('$g$' + SUB[k] for k in o)


def maps(fig, gs, rows=2):
    cmap = LinearSegmentedColormap.from_list('w2r', mf.WEIGHT_CMAP)
    axs = [fig.add_subplot(gs[0, 0])]
    axs.append(fig.add_subplot(gs[1, 0], sharex=axs[0]))
    for ax, M, title in ((axs[0], hard, r'(a) index $\iota_k$ (threshold $H_i < \delta$)'),
                         (axs[1], wtd, r'(b) weighted index $\tilde\iota_k$')):
        im = ax.pcolormesh(edges, np.arange(13), M, cmap=cmap, vmin=0, vmax=1, shading='flat', rasterized=True)
        ax.set_yticks(np.arange(12) + 0.5)
        ax.set_yticklabels(mf.LATEX_NAMES, fontsize=6.5)
        ax.set_ylim(12, 0)
        ax.tick_params(axis='y', length=0)
        ax.tick_params(labelbottom=False)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_title(title, loc='left', fontsize=7.5, pad=3)
    cb = fig.colorbar(im, cax=fig.add_subplot(gs[0:2, 1]))
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=6, length=2)
    return axs


def bands(axs, alpha_maps=0.22, alpha_c=0.18, label=False):
    for n, (t, i) in enumerate(CROSS):
        for a in axs[:2]:
            a.axvspan(x[i], x[i + 1], color=mf.STEP_COLOR, alpha=alpha_maps, lw=0, zorder=3)
        for a in axs[2:]:
            a.axvspan(x[i], x[i + 1], color=mf.STEP_COLOR, alpha=alpha_c, lw=0, zorder=0)
        if label:
            axs[0].text((x[i] + x[i + 1]) / 2, -0.25, str(n + 1), ha='center', va='bottom', fontsize=6.5,
                        fontweight='bold')


def bcl_axis(ax):
    ax.set_xlabel('BCL (ms)')
    ax.set_xlim(edges[0], edges[-1])
    ax.set_xticks([300, 500, 700, 900, 1100, 1300])
    ax.tick_params(labelsize=7)


def delta_line(ax, log=False):
    ax.axhline(DELTA, color='k', lw=0.6, ls='--', zorder=1)
    ax.text(edges[-1] + 5, DELTA, r'$\delta$', fontsize=7, va='center')


def save(fig, n):
    for ext in ('png', 'pdf'):
        fig.savefig(os.path.join(HERE, f'fig_c_{n}.{ext}'), dpi=300 if ext == 'png' else 600)
    plt.close(fig)


def base(height=4.7, ratios=(1, 1, 0.75), extra=0):
    fig = plt.figure(figsize=(3.4, height))
    gs = fig.add_gridspec(3 + extra, 2, width_ratios=[1, 0.035], height_ratios=list(ratios), hspace=0.32,
                          wspace=0.04, left=0.15, right=0.9, bottom=0.085 * 4.7 / height, top=1 - 0.045 * 4.7 / height)
    return fig, gs


def numbers(ax, y):
    for n, (t, i) in enumerate(CROSS):
        ax.text((x[i] + x[i + 1]) / 2, y, str(n + 1), ha='center', va='bottom', fontsize=6.5, fontweight='bold')


def all_dots(ax):
    """Every singular direction as a dot at each BCL; the two that change side of delta in a band are black."""
    for i, b in enumerate(bcls):
        ax.plot(np.full(len(HH[i]), b), HH[i], 'o', ms=1.5, mfc='white', mec='0.6', mew=0.45, zorder=2)
    for t, i in CROSS:
        T = TRACKS[t]
        ax.plot([bcls[i], bcls[i + 1]], [HH[i][T[i]], HH[i + 1][T[i + 1]]], '-o', ms=2.4, lw=0.8, color='k', zorder=4)
    delta_line(ax)
    ax.set_yscale('log')
    ax.set_ylim(0.02, 4)
    ax.set_ylabel('$H_i$')


def bars(fig, cell, title_y=None):
    """The direction at each crossing: v_k, signed so that its largest component is positive."""
    sub = cell.subgridspec(1, len(CROSS), wspace=0.15)
    for n, (t, i) in enumerate(CROSS):
        a = fig.add_subplot(sub[0, n])
        v = comp_at(t, i)
        v = v * np.sign(v[np.argmax(abs(v))])
        a.barh(np.arange(12), v, color=['0.2' if s > 0 else '0.65' for s in v], height=0.75)
        a.axvline(0, color='k', lw=0.5)
        a.set_ylim(11.6, -0.6)
        a.set_xlim(-0.9, 0.9)
        a.set_yticks(np.arange(12))
        a.set_yticklabels(mf.LATEX_NAMES if n == 0 else [], fontsize=5.2)
        a.tick_params(axis='y', length=0)
        a.set_xticks([-0.5, 0, 0.5])
        a.set_xticklabels(['−.5', '0', '.5'])
        a.tick_params(axis='x', labelsize=5.2, length=2, pad=1)
        a.set_title(f'{n + 1}: {bcls[i]}–{bcls[i + 1]}', fontsize=6, pad=2)
        for s in ('top', 'right', 'left'):
            a.spines[s].set_visible(False)
        if n == 0:
            first = a
    return first


# 1: all directions, no tracking, short composition labels at the crossings
fig, gs = base()
axs = maps(fig, gs)
ax = fig.add_subplot(gs[2, 0], sharex=axs[0])
axs.append(ax)
all_dots(ax)
bands(axs)
for n, (t, i) in enumerate(CROSS):
    v = comp_at(t, i)
    ax.text((x[i] + x[i + 1]) / 2 + (6 if n < 3 else -6), 4.6 if n % 2 == 0 else 3.0, short(v), fontsize=5.4,
            ha='left' if n < 3 else 'right', va='top')
ax.set_title(r'(c) $H_i$ of all singular directions', loc='left', fontsize=7.5, pad=10)
bcl_axis(ax)
save(fig, 1)

# 2: the two tracked curves, unnamed, dark only near their crossings (squared overlap with the direction at the
# crossing > 0.9 fully dark, < 0.5 faded); the composition is written at each crossing
fig, gs = base()
axs = maps(fig, gs)
ax = fig.add_subplot(gs[2, 0], sharex=axs[0])
axs.append(ax)
ax.axhspan(0, DELTA, color='0.92', zorder=0)
for t, T in enumerate(TRACKS):
    h, V = h_of(T), v_of(T)
    cs = [comp_at(tt, i) for tt, i in CROSS if tt == t]
    ov = np.max([(V @ c) ** 2 for c in cs], axis=0)
    al = 0.12 + 0.88 * np.clip((ov - 0.5) / 0.4, 0, 1)
    for i in range(len(bcls) - 1):
        ax.plot(x[i:i + 2], h[i:i + 2], color='k', lw=1.0, alpha=min(al[i], al[i + 1]), solid_capstyle='butt')
    ax.scatter(x, h, s=3.5, c=[(0, 0, 0, a) for a in al], zorder=3, lw=0)
for n, (t, i) in enumerate(CROSS):
    ax.text((x[i] + x[i + 1]) / 2 + (6 if n < 3 else -6), 0.03, short(comp_at(t, i)), fontsize=5.4,
            ha='left' if n < 3 else 'right', va='bottom', rotation=90 if n < 2 else 0)
bands(axs)
delta_line(ax)
ax.set_ylim(0, 0.7)
ax.set_yticks([0, 0.25, 0.5])
ax.set_ylabel('$H$')
ax.set_title(r'(c) $H$ of the directions that cross $\delta$', loc='left', fontsize=7.5, pad=3)
bcl_axis(ax)
save(fig, 2)


def with_bars(n_fig, panel_c):
    fig = plt.figure(figsize=(3.4, 6.2))
    gs = fig.add_gridspec(5, 2, width_ratios=[1, 0.035], height_ratios=[1, 1, 0.7, 0.1, 0.62], hspace=0.38,
                          wspace=0.04, left=0.15, right=0.9, bottom=0.045, top=0.965)
    axs = maps(fig, gs)
    ax = fig.add_subplot(gs[2, 0], sharex=axs[0])
    axs.append(ax)
    panel_c(ax)
    bands(axs)
    bcl_axis(ax)
    first = bars(fig, gs[4, 0])
    top = first.get_position().y1
    fig.text(first.get_position().x0 - 0.0, top + 0.022, r'(d) direction $\mathbf{v}$ at crossings 1–4', fontsize=7.5, va='bottom', transform=fig.transFigure)
    save(fig, n_fig)


# 3: numbered crossings; (c) the two tracked H curves without names; (d) the direction at each crossing
def c3(ax):
    ax.axhspan(0, DELTA, color='0.92', zorder=0)
    for t, T in enumerate(TRACKS):
        ax.plot(x, h_of(T), color=('k', '0.55')[t], lw=1.0, marker='o', ms=2.0, mfc='white', mew=0.6)
    numbers(ax, 0.66)
    delta_line(ax)
    ax.set_ylim(0, 0.75)
    ax.set_yticks([0, 0.25, 0.5])
    ax.set_ylabel('$H$')
    ax.set_title(r'(c) $H$ of the two directions that cross $\delta$', loc='left', fontsize=7.5, pad=3)


with_bars(3, c3)


# 4: numbered crossings; (c) all directions as dots, no tracking; (d) the direction at each crossing
def c4(ax):
    all_dots(ax)
    numbers(ax, 2.2)
    ax.set_title(r'(c) $H_i$ of all singular directions', loc='left', fontsize=7.5, pad=3)


with_bars(4, c4)
print('crossings:', [(bcls[i], bcls[i + 1], short(comp_at(t, i), 3)) for t, i in CROSS])

