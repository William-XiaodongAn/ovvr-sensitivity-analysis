"""Prototypes for Fig. 1: why the weighted index. Hard (threshold) index against the weighted index, no drug, 0D.
Writes candidates/fig_weight_<A..D>.pdf and .png."""
import json
import os

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, '..', '..', 'sim', 'results', 'tissue')
plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'mathtext.fontset': 'stix', 'font.serif': ['Times New Roman', 'STIXGeneral', 'DejaVu Serif'],
                     'axes.linewidth': 0.6, 'xtick.major.width': 0.6, 'ytick.major.width': 0.6,
                     'xtick.major.size': 2.5, 'ytick.major.size': 2.5})
DELTA = 0.25
B = [300, 350, 400, 450] + list(range(500, 1201, 25)) + [1300, 1400]
P = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa', 'D']
LAB = [r'$I_\mathrm{' + p + '}$' for p in P[:12]] + ['$D$']
HARD = '0.15'                       # hard index: black
WTD = (58 / 255, 118 / 255, 196 / 255)  # weighted index: the blue of the tables
SP = '0d'


def load():
    hard, wtd, hk1 = [], [], []
    for b in B:
        r = json.load(open(os.path.join(T, f'1d_none_bcl{b}_L24.json')))
        hard.append(r['spaces'][SP]['0.25']['index'])
        vs = r['sets'][SP]['vectors']
        V = np.array([v['v'] for v in vs])
        H = np.array([v['H'] for v in vs])
        w = 1 / (1 + (H / DELTA) ** 2)
        wtd.append(np.sqrt(np.clip(1 - (w[:, None] * V ** 2).sum(0), 0, 1)))
        j = max(range(len(vs)), key=lambda j: abs(vs[j]['v'][8]) * (vs[j]['sigma'] > 20))
        hk1.append(vs[j]['H'])
    return np.array(hard).T, np.array(wtd).T, np.array(hk1)


hard, wtd, hk1 = load()
x = np.array(B)
k1, naca = P.index('K1'), P.index('NaCa')


def crossings():
    """BCLs (linear interpolation) where H of the K1-NaCa direction crosses delta, from 500 ms on."""
    out = []
    for i in range(len(B) - 1):
        if B[i] < 500:
            continue
        a, b = hk1[i] - DELTA, hk1[i + 1] - DELTA
        if a * b < 0:
            out.append(B[i] + (B[i + 1] - B[i]) * a / (a - b))
    return out


XC = crossings()


def bcl_axis(ax, label=True):
    ax.set_xlim(280, 1420)
    ax.set_xticks([300, 500, 700, 900, 1100, 1300])
    if label:
        ax.set_xlabel('BCL (ms)')


def mark_steps(ax):
    for xc in XC:
        ax.axvline(xc, color='0.75', lw=0.6, ls=':', zorder=0)


def index_panel(ax, k, title, legend=False):
    mark_steps(ax)
    ax.plot(x, hard[k], color=HARD, lw=0.9, marker='o', ms=2.2, mfc='white', mew=0.7, label=r'hard $\iota_k$')
    ax.plot(x, wtd[k], color=WTD, lw=1.5, label=r'weighted $\tilde\iota_k$')
    ax.set_ylim(0, 1)
    ax.set_ylabel('index')
    bcl_axis(ax)
    ax.set_title(title, loc='left', fontsize=8)
    if legend:
        ax.legend(fontsize=6.5, frameon=False, loc='upper right', handlelength=1.6)


def save(fig, name):
    for ext in ('pdf', 'png'):
        fig.savefig(os.path.join(HERE, f'fig_weight_{name}.{ext}'), dpi=220, bbox_inches='tight')
    plt.close(fig)


# A: mechanism + result. (a) H of the K1-NaCa direction crosses delta; (b, c) the hard index jumps, the weighted not
fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.1), gridspec_kw={'wspace': 0.38})
ax = axs[0]
ax.axhspan(0, DELTA, color='0.92', zorder=0)
ax.text(1400, 0.02, r'insensitive ($H<\delta$)', ha='right', va='bottom', fontsize=6.5, color='0.4')
ax.axhline(DELTA, color='k', lw=0.6, ls='--')
ax.text(285, DELTA + 0.012, r'$\delta$', fontsize=7, va='bottom')
sel = x >= 500
ax.plot(x[sel], hk1[sel], color='k', lw=1.0, marker='o', ms=2.2, mfc='white', mew=0.7)
for xc in XC:
    ax.plot([xc], [DELTA], 'o', ms=4, mfc='none', mec=(214 / 255, 86 / 255, 64 / 255), mew=1.0)
ax.set_ylim(0, 0.55)
ax.set_ylabel(r'$H$ of the $g_\mathrm{K1}$--$g_\mathrm{NaCa}$ direction')
bcl_axis(ax)
ax.set_title('(a) response', loc='left', fontsize=8)
index_panel(axs[1], k1, r'(b) $I_\mathrm{K1}$', legend=True)
index_panel(axs[2], naca, r'(c) $I_\mathrm{NaCa}$')
save(fig, 'A')

# B: weight function. (a) w(H): step against smooth, with the K1-NaCa direction at 675 and 700 ms; (b) iota_K1
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.2), gridspec_kw={'wspace': 0.3, 'width_ratios': [1, 1.4]})
ax = axs[0]
h = np.linspace(0, 0.75, 400)
ax.plot(h, (h < DELTA).astype(float), color=HARD, lw=1.0, label=r'hard: $w = 1$ if $H<\delta$')
ax.plot(h, 1 / (1 + (h / DELTA) ** 2), color=WTD, lw=1.5, label=r'weighted: $w = 1/[1+(H/\delta)^2]$')
for b, mk in ((675, 's'), (700, 'o')):
    hb = hk1[B.index(b)]
    ax.plot([hb], [float(hb < DELTA)], mk, ms=4, mfc='white', mec=HARD, mew=0.9)
    ax.plot([hb], [1 / (1 + (hb / DELTA) ** 2)], mk, ms=4, mfc='white', mec=WTD, mew=0.9)
    ax.annotate(f'{b} ms', xy=(hb, 1 / (1 + (hb / DELTA) ** 2)), xytext=(hb + (0.09 if b == 675 else -0.2),
                0.72 if b == 675 else 0.3), fontsize=6.5, arrowprops=dict(arrowstyle='-', lw=0.5, color='0.4'))
ax.axvline(DELTA, color='0.6', lw=0.5, ls='--')
ax.text(DELTA + 0.01, 1.03, r'$\delta$', fontsize=7)
ax.set_xlabel(r'response $H_i$ of direction $i$')
ax.set_ylabel(r'weight $w_i$ (share left unidentified)')
ax.set_ylim(-0.03, 1.1)
ax.legend(fontsize=6.2, frameon=False, loc='upper right', bbox_to_anchor=(1.02, 0.93))
ax.set_title(r'(a) weight of a direction', loc='left', fontsize=8)
index_panel(axs[1], k1, r'(b) $I_\mathrm{K1}$, no drug, single cell', legend=True)
save(fig, 'B')

# C: all 13 parameters, small multiples
fig, axs = plt.subplots(2, 7, figsize=(7.0, 2.6), sharex=True, sharey=True,
                        gridspec_kw={'wspace': 0.12, 'hspace': 0.45})
for k in range(14):
    ax = axs.flat[k]
    if k >= 12:
        ax.axis('off')
        continue
    mark_steps(ax)
    ax.plot(x, hard[k], color=HARD, lw=0.7, marker='o', ms=1.2)
    ax.plot(x, wtd[k], color=WTD, lw=1.3)
    ax.set_title(LAB[k], fontsize=7.5, pad=2)
    ax.set_ylim(0, 1.05)
    ax.set_xlim(280, 1420)
    ax.set_xticks([400, 800, 1200])
    ax.tick_params(labelsize=6)
axs[1, 0].set_xlabel('BCL (ms)', fontsize=7)
axs[0, 0].set_ylabel('index', fontsize=7)
axs[1, 0].set_ylabel('index', fontsize=7)
lx = axs.flat[12]
lx.plot([], [], color=HARD, lw=0.7, marker='o', ms=1.6, label=r'hard $\iota_k$')
lx.plot([], [], color=WTD, lw=1.3, label=r'weighted $\tilde\iota_k$')
lx.legend(fontsize=7, frameon=False, loc='center left', bbox_to_anchor=(0.0, 0.5))
save(fig, 'C')

# D: the two maps side by side (parameter x BCL), same colour scale
from matplotlib.colors import LinearSegmentedColormap
cm = LinearSegmentedColormap.from_list('w2b', ['#ffffff', '#3a76c4', '#1b3a66'])
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.5), gridspec_kw={'wspace': 0.08})
edges = np.concatenate([[x[0] - 25], (x[1:] + x[:-1]) / 2, [x[-1] + 50]])
for ax, M, t in ((axs[0], hard, r'(a) hard $\iota_k$ (threshold)'), (axs[1], wtd, r'(b) weighted $\tilde\iota_k$')):
    im = ax.pcolormesh(edges, np.arange(13), M[:12], cmap=cm, vmin=0, vmax=1,
                       shading='flat', rasterized=True)
    ax.set_yticks(np.arange(12) + 0.5)
    ax.set_yticklabels(LAB[:12] if ax is axs[0] else [], fontsize=7)
    ax.set_ylim(12, 0)
    bcl_axis(ax)
    ax.set_title(t, loc='left', fontsize=8)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0, axis='y')
cb = fig.colorbar(im, ax=axs, fraction=0.025, pad=0.015)
cb.outline.set_visible(False)
cb.ax.tick_params(labelsize=6)
save(fig, 'D')
print('steps of the hard index (H crosses delta) at', [round(v) for v in XC])
