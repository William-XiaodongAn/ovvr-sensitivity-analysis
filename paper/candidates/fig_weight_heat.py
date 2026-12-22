"""Heat-map prototypes for Fig. 1: hard (threshold) index against the weighted index, no drug.
Writes candidates/fig_heat_<1..5>.pdf and .png."""
import json
import os

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, '..', '..', 'sim', 'results', 'tissue')
plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'mathtext.fontset': 'stix',
                     'font.serif': ['Times New Roman', 'STIXGeneral', 'DejaVu Serif'],
                     'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
                     'xtick.major.size': 2.5, 'ytick.major.size': 2.5})
DELTA = 0.25
B = [300, 350, 400, 450] + list(range(500, 1201, 25)) + [1300, 1400]
P = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa', 'D']
LAB = [r'$I_\mathrm{' + p + '}$' for p in P[:12]] + ['$D$']
CM = LinearSegmentedColormap.from_list('w2b', ['#ffffff', '#9cc0e8', '#3a76c4', '#1b3a66'])
DIV = LinearSegmentedColormap.from_list('div', ['#c4553a', '#f2d3c9', '#f2f2f2', '#c9d9f0', '#3a76c4'])
x = np.array(B)
NP = 12                                           # rows shown: the 12 conductances (D only in the 1D tissue)


def load(sp):
    hard, wtd, hk1 = [], [], []
    for b in B:
        r = json.load(open(os.path.join(T, f'1d_none_bcl{b}_L24.json')))
        hard.append(r['spaces'][sp]['0.25']['index'])
        vs = r['sets'][sp]['vectors']
        V = np.array([v['v'] for v in vs])
        H = np.array([v['H'] for v in vs])
        w = 1 / (1 + (H / DELTA) ** 2)
        wtd.append(np.sqrt(np.clip(1 - (w[:, None] * V ** 2).sum(0), 0, 1)))
        j = max(range(len(vs)), key=lambda j: abs(vs[j]['v'][8]) * (vs[j]['sigma'] > 20))
        hk1.append(vs[j]['H'])
    return np.array(hard).T, np.array(wtd).T, np.array(hk1)


hard, wtd, hk1 = load('0d')
hard1, wtd1, _ = load('own')


def crossings(h):
    out = []
    for i in range(len(B) - 1):
        a, b = h[i] - DELTA, h[i + 1] - DELTA
        if B[i] >= 500 and a * b < 0:
            out.append(B[i] + (B[i + 1] - B[i]) * a / (a - b))
    return out


XC = crossings(hk1)
VEC = [json.load(open(os.path.join(T, f'1d_none_bcl{b}_L24.json')))['sets']['0d']['vectors'] for b in B]


def track(b0, chan):
    """H of one singular direction followed over BCL (largest overlap with the direction at the previous BCL).
    Start at b0: K1 = the direction with the largest g_K1 part, Kr = the direction with H closest to delta."""
    i0 = B.index(b0)
    vs = VEC[i0]
    j0 = (max(range(len(vs)), key=lambda j: abs(vs[j]['v'][8]) * (vs[j]['sigma'] > 20)) if chan == 'K1'
          else min(range(len(vs)), key=lambda j: abs(vs[j]['H'] - DELTA)))
    out = {}
    for rng in (range(i0, len(B)), range(i0, -1, -1)):
        ref = np.array(vs[j0]['v'])
        for i in rng:
            V = np.array([v['v'] for v in VEC[i]])
            j = int(np.argmax(abs(V @ ref)))
            out[B[i]] = VEC[i][j]['H']
            ref = V[j]
    return np.array([out[b] for b in B])
EDGES = np.concatenate([[x[0] - 25], (x[1:] + x[:-1]) / 2, [x[-1] + 50]])     # proportional BCL axis


def hmap(ax, M, title, ylab=True, xlab=True, cmap=CM, norm=None, equal=False, gaps=False, n=NP):
    if equal:                                                                  # one column per BCL, as the tables
        ex = np.arange(len(B) + 1)
        im = ax.pcolormesh(ex, np.arange(n + 1), M[:n], cmap=cmap, norm=norm, vmin=None if norm else 0,
                           vmax=None if norm else 1, edgecolors='white' if gaps else 'face',
                           linewidth=0.6 if gaps else 0, rasterized=not gaps)
        ticks = [B.index(b) + 0.5 for b in (300, 500, 700, 900, 1100, 1300)]
        ax.set_xticks(ticks)
        ax.set_xticklabels([300, 500, 700, 900, 1100, 1300])
    else:
        im = ax.pcolormesh(EDGES, np.arange(n + 1), M[:n], cmap=cmap, norm=norm, vmin=None if norm else 0,
                           vmax=None if norm else 1, shading='flat', rasterized=True)
        ax.set_xticks([300, 500, 700, 900, 1100, 1300])
    ax.set_yticks(np.arange(n) + 0.5)
    ax.set_yticklabels(LAB[:n] if ylab else [], fontsize=7)
    ax.set_ylim(n, 0)
    ax.tick_params(axis='y', length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    if xlab:
        ax.set_xlabel('BCL (ms)')
    else:
        ax.tick_params(labelbottom=False)
    ax.set_title(title, loc='left', fontsize=8)
    return im


def mark(ax, equal=False, top=True):
    """Tick marks above the map where H of the K1-NaCa direction crosses delta."""
    for xc in XC:
        if equal:
            i = np.searchsorted(B, xc)
            xc = i
        ax.annotate('', xy=(xc, 0), xytext=(xc, -0.9), annotation_clip=False,
                    arrowprops=dict(arrowstyle='-|>', lw=0.6, color='#c4553a', mutation_scale=6))


def cbar(fig, im, axs, label='index'):
    cb = fig.colorbar(im, ax=axs, fraction=0.02, pad=0.015)
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=6, length=2)
    cb.set_label(label, fontsize=7)
    return cb


def save(fig, name):
    for ext in ('pdf', 'png'):
        fig.savefig(os.path.join(HERE, f'fig_heat_{name}.{ext}'), dpi=220, bbox_inches='tight')
    plt.close(fig)


# 1: stacked, hard above weighted, proportional BCL axis; arrows mark where H crosses delta
fig, axs = plt.subplots(2, 1, figsize=(5.6, 4.2), sharex=True, gridspec_kw={'hspace': 0.28})
hmap(axs[0], hard, r'(a) hard index $\iota_k$ (threshold $H<\delta$)', xlab=False)
im = hmap(axs[1], wtd, r'(b) weighted index $\tilde\iota_k$')
mark(axs[0])
cbar(fig, im, axs)
save(fig, '1')

# 2: three side by side: hard, weighted, and their difference (diverging)
fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.6), gridspec_kw={'wspace': 0.1})
hmap(axs[0], hard, r'(a) hard $\iota_k$')
im = hmap(axs[1], wtd, r'(b) weighted $\tilde\iota_k$', ylab=False)
cbar(fig, im, axs[:2]).set_label('')
dm = hmap(axs[2], wtd - hard, r'(c) $\tilde\iota_k - \iota_k$', ylab=False, cmap=DIV,
          norm=TwoSlopeNorm(0, -0.5, 0.5))
cbar(fig, dm, axs[2]).set_label('')
save(fig, '2')

# 3: the two maps and, below on the same BCL axis, the response H of the K1-NaCa direction (the cause)
fig = plt.figure(figsize=(5.6, 5.0))
gs = fig.add_gridspec(3, 2, width_ratios=[1, 0.025], height_ratios=[1, 1, 0.6], hspace=0.3, wspace=0.03)
axs = [fig.add_subplot(gs[0, 0])]
axs += [fig.add_subplot(gs[1, 0], sharex=axs[0]), fig.add_subplot(gs[2, 0], sharex=axs[0])]
hmap(axs[0], hard, r'(a) hard index $\iota_k$', xlab=False)
im = hmap(axs[1], wtd, r'(b) weighted index $\tilde\iota_k$', xlab=False)
cb = fig.colorbar(im, cax=fig.add_subplot(gs[0:2, 1]))
cb.outline.set_visible(False)
cb.ax.tick_params(labelsize=6, length=2)
cb.set_label('index', fontsize=7)
ax = axs[2]
ax.axhspan(0, DELTA, color='0.92', zorder=0)
ax.axhline(DELTA, color='k', lw=0.6, ls='--')
ax.text(1455, DELTA, r' $\delta$', fontsize=7, va='center')
hK1, hKr = track(1000, 'K1'), track(400, 'Kr')
ax.plot(x, hK1, color='k', lw=1.0, marker='o', ms=2.2, mfc='white', mew=0.7)
ax.plot(x, hKr, color='0.55', lw=1.0, marker='o', ms=2.2, mfc='white', mew=0.7)
ax.text(950, 0.05, r'$g_\mathrm{K1}$--$g_\mathrm{NaCa}$', fontsize=6.5, ha='center')
ax.text(950, 0.635, r'$g_\mathrm{Kr}$--$g_\mathrm{Ks}$', fontsize=6.5, ha='center', color='0.45')
for h in (hK1, hKr):                      # H crosses delta between two simulated BCLs
    for i in range(len(B) - 1):
        if (h[i] - DELTA) * (h[i + 1] - DELTA) < 0:
            ax.axvspan(B[i], B[i + 1], color='#c4553a', alpha=0.18, lw=0, zorder=0)
            for a in axs:                 # the cell edge, where the map steps
                a.axvline((B[i] + B[i + 1]) / 2, color='#c4553a', lw=0.7, ls=':', zorder=3)
ax.set_ylim(0, 0.7)
ax.set_ylabel(r'$H$', rotation=0, labelpad=8)
ax.text(1440, 0.02, r'insensitive', ha='right', va='bottom', fontsize=6.5, color='0.4')
ax.set_title(r'(c) response $H$ of the two directions that cross $\delta$', loc='left', fontsize=8)
ax.set_xlabel('BCL (ms)')
ax.spines[['top', 'right']].set_visible(False)
ax.set_xlim(EDGES[0], EDGES[-1])
ax.set_xticks([300, 500, 700, 900, 1100, 1300])
ax.tick_params(labelbottom=True)
save(fig, '3')

# 4: one column per BCL with white gaps, as the tables
fig, axs = plt.subplots(2, 1, figsize=(5.6, 4.2), sharex=True, gridspec_kw={'hspace': 0.28})
hmap(axs[0], hard, r'(a) hard index $\iota_k$', xlab=False, equal=True, gaps=True)
im = hmap(axs[1], wtd, r'(b) weighted index $\tilde\iota_k$', equal=True, gaps=True)
mark(axs[0], equal=True)
cbar(fig, im, axs)
save(fig, '4')

# 5: as 3, with one column per BCL (the cell style of 4)
fig = plt.figure(figsize=(5.6, 5.0))
gs = fig.add_gridspec(3, 2, width_ratios=[1, 0.025], height_ratios=[1, 1, 0.6], hspace=0.3, wspace=0.03)
axs = [fig.add_subplot(gs[0, 0])]
axs += [fig.add_subplot(gs[1, 0], sharex=axs[0]), fig.add_subplot(gs[2, 0], sharex=axs[0])]
hmap(axs[0], hard, r'(a) hard index $\iota_k$', xlab=False, equal=True, gaps=True)
im = hmap(axs[1], wtd, r'(b) weighted index $\tilde\iota_k$', xlab=False, equal=True, gaps=True)
cb = fig.colorbar(im, cax=fig.add_subplot(gs[0:2, 1]))
cb.outline.set_visible(False)
cb.ax.tick_params(labelsize=6, length=2)
cb.set_label('index', fontsize=7)
ax = axs[2]
xi = np.arange(len(B)) + 0.5
ax.axhspan(0, DELTA, color='0.92', zorder=0)
ax.axhline(DELTA, color='k', lw=0.6, ls='--')
ax.text(len(B), DELTA, r' $\delta$', fontsize=7, va='center')
ax.plot(xi[x >= 500], hk1[x >= 500], color='k', lw=1.0, marker='o', ms=2.2, mfc='white', mew=0.7)
for xc in XC:
    i = int(np.searchsorted(B, xc))
    for a in axs:
        a.axvline(i, color='#c4553a', lw=0.8, ls=':', zorder=3)
ax.set_ylim(0, 0.6)
ax.set_ylabel(r'$H$', rotation=0, labelpad=8)
ax.text(len(B) - 0.2, 0.02, 'insensitive', ha='right', va='bottom', fontsize=6.5, color='0.4')
ax.set_title(r'(c) response $H$ of the $g_\mathrm{K1}$--$g_\mathrm{NaCa}$ direction', loc='left', fontsize=8)
ax.set_xlabel('BCL (ms)')
ax.spines[['top', 'right']].set_visible(False)
ax.set_xlim(0, len(B))
ax.tick_params(labelbottom=True)
save(fig, '5')
print('H crosses delta at', [round(v) for v in XC])
