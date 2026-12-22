"""Candidate figures for the common basis: every level is perturbed along the single cell's (0D) directions.

    py -3.13 make_candidates.py            # all candidates -> candidates/C*.png
    py -3.13 make_candidates.py C2 C6      # only some

Data: results/tissue/1d_<cond>_bcl<BCL>_L24.json (0D cell and middle of the 1D tissue, sets['0d']),
results/tissue/2d_none_bcl1000_L24.json (centre of the paced 2D tissue, sets['0d'], if run along the 0D directions),
results/spiral_0d_none_24cm_v0d.json (spiral along the 0D directions, if run). Missing levels are left out.
"""
import json
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import TwoSlopeNorm  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.normpath(os.path.join(HERE, '..', '..', 'sim'))
sys.path.insert(0, SIM)
import run_tissue as rt  # noqa: E402
import tissue_common as c  # noqa: E402

plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.linewidth': 0.6, 'lines.linewidth': 1.0, 'legend.frameon': False, 'savefig.dpi': 220})
TISSUE = os.path.join(SIM, 'results', 'tissue')
BCLS = list(range(500, 1201, 25))
CONDS = [('none', 'No drug'), ('cisapride', 'Cisapride'), ('sotalol', 'Sotalol'), ('mexiletine', 'Mexiletine'),
         ('chlorpromazine', 'Chlorpromazine'), ('terfenadine', 'Terfenadine')]
NAMES = ['Na', 'to', 'CaL', 'Ks', 'pK', 'NaK', 'Kr', 'NaCa', 'K1', 'bCa', 'pCa', 'bNa']
TEX = [r'$I_\mathrm{%s}$' % n for n in NAMES] + [r'$D$']
SHORT = [r'$\mathrm{%s}$' % n for n in NAMES] + [r'$D$']
K1, NACA, TO, KS = 8, 7, 1, 3
# Okabe-Ito: distinguishable with colour-vision deficiency
LEVELS = {'0D': ('#000000', 'o', 'single cell (0D)'), '1D': ('#0072B2', 's', '1D tissue'),
          '2D': ('#009E73', '^', 'paced 2D tissue'), 'spiral': ('#D55E00', 'D', 'spiral wave')}
DRUG_COL = {'none': '#000000', 'cisapride': '#E69F00', 'sotalol': '#56B4E9', 'mexiletine': '#009E73',
            'chlorpromazine': '#0072B2', 'terfenadine': '#D55E00'}
DELTA = {'0D': 0.25, '1D': 0.25, '2D': 0.25, 'spiral': 0.15}        # spiral: delta_2D = 3x, x = 5 %
TERMS = ['L2', 'APD30', 'APD50', 'APD80', 'dVdt']
TERM_LAB = [r'$L_2$', r'APD$_{30}$', r'APD$_{50}$', r'APD$_{80}$', r'd$V$/d$t$']
TERM_COL = ['#332288', '#88CCEE', '#44AA99', '#117733', '#DDCC77']
H_FLOOR = 3e-3

_cache = {}


def res1d(cond, bcl):
    key = (cond, bcl)
    if key not in _cache:
        _cache[key] = json.load(open(os.path.join(TISSUE, f'1d_{cond}_bcl{bcl}_L24.json')))
    return _cache[key]


def vecs(cond, bcl):
    return np.array([v['v'] for v in res1d(cond, bcl)['sets']['0d']['vectors']])


def H(cond, bcl, level='0D'):
    field = 'H' if level == '0D' else 'H_tissue'
    return np.array([v[field] for v in res1d(cond, bcl)['sets']['0d']['vectors']])


def index(cond, bcl, space):
    return np.array(res1d(cond, bcl)['spaces'][space]['0.25']['index'])


def track(cond, start, ref=1000):
    """Index of direction `start` (at BCL ref) at every BCL, followed by continuity (largest |cos| with the
    neighbouring BCL)."""
    out = {ref: start}
    for seq in (range(ref + 25, BCLS[-1] + 1, 25), range(ref - 25, BCLS[0] - 1, -25)):
        cur = vecs(cond, ref)[start]
        for b in seq:
            V = vecs(cond, b)
            i = int(np.argmax(np.abs(V @ cur)))
            out[b], cur = i, V[i]
    return [out[b] for b in BCLS]


def k1_direction(cond, bcl=1000):
    V = vecs(cond, bcl)
    return int(np.argmax(V[:, K1] ** 2 + V[:, NACA] ** 2))


def label(v, n=2):
    big = sorted(range(len(v)), key=lambda k: -abs(v[k]))[:n]
    return ', '.join(f'{SHORT[k]} {v[k]:+.2f}' for k in big)


def higher_levels(cond='none', bcl=1000):
    """{level: (H per 0D direction, index)} for the 2D tissue and the spiral, when they have been run."""
    out = {}
    p2 = os.path.join(TISSUE, f'2d_{cond}_bcl{bcl}_L24.json')
    if os.path.exists(p2):
        r2 = json.load(open(p2))
        if '0d' in r2['sets'] and 'H_tissue' in r2['sets']['0d']['vectors'][0]:
            out['2D'] = (np.array([v['H_tissue'] for v in r2['sets']['0d']['vectors']]),
                         np.array(r2['spaces']['0d_tissue']['0.25']['index']))
    ps = os.path.join(SIM, 'results', f'spiral_0d_{cond}_24cm_v0d.json')
    if os.path.exists(ps):
        rs = json.load(open(ps))
        h = np.array([np.inf if v['H'] is None else v['H'] for v in rs['vectors']])
        out['spiral'] = (h, np.array(rs['spaces']['0.05']['index']))
    return out


def save(fig, name):
    fig.savefig(os.path.join(HERE, name + '.png'))
    fig.savefig(os.path.join(HERE, name + '.pdf'))
    plt.close(fig)
    print('written', name)


# ---------------------------------------------------------------------------
def C1():
    """H at the 0D cell against H in the 1D tissue, every 0D direction, condition and BCL."""
    h0, h1, b = [], [], []
    for cond, _ in CONDS:
        for bcl in BCLS:
            h0 += list(H(cond, bcl, '0D')); h1 += list(H(cond, bcl, '1D')); b += [bcl] * 13
    h0, h1, b = np.array(h0), np.array(h1), np.array(b)
    fig, ax = plt.subplots(figsize=(3.37, 3.1))
    fig.subplots_adjust(left=0.16, right=0.86, bottom=0.14, top=0.95)
    for x0, x1, y0, y1, col in ((H_FLOOR, .25, H_FLOOR, .25, '#e8eef6'), (.25, 10, .25, 10, '#f6e9e4')):
        ax.fill_between([x0, x1], y0, y1, color=col, lw=0)
    sc = ax.scatter(np.maximum(h0, H_FLOOR), np.maximum(h1, H_FLOOR), c=b, cmap='viridis', s=5, lw=0, alpha=0.8)
    ax.plot([H_FLOOR, 10], [H_FLOOR, 10], color='0.5', lw=0.6)
    ax.axvline(.25, color='k', lw=0.6, ls='--'); ax.axhline(.25, color='k', lw=0.6, ls='--')
    ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(H_FLOOR, 5); ax.set_ylim(H_FLOOR, 5)
    ax.set_xlabel(r'$H$ at the single cell (0D)'); ax.set_ylabel(r'$H$ in the 1D tissue (same direction)')
    hid, seen = (h0 < .25) & (h1 < .25), (h0 >= .25) & (h1 >= .25)
    flips = ~(hid | seen)
    ax.text(0.3, 0.06, f'hidden in both: {hid.sum()}', transform=ax.transAxes, fontsize=7, color='#2f5f9e')
    ax.text(0.7, 0.9, f'seen in both\n{seen.sum()}', transform=ax.transAxes, fontsize=7, color='#9e4a2f', va='top')
    ax.text(0.97, 0.2, f'different: {flips.sum()} of {len(h0)}\ncorr = {np.corrcoef(h0, h1)[0, 1]:.3f}',
            transform=ax.transAxes, ha='right', fontsize=7)
    ax.annotate(r'$D$ direction ($H_\mathrm{0D}=0$)', xy=(H_FLOOR * 1.1, 0.13), xytext=(0.0042, 0.9), fontsize=6, color='0.35',
                arrowprops=dict(arrowstyle='->', lw=0.5, color='0.5'))
    cax = fig.add_axes([0.88, 0.14, 0.025, 0.81])
    cb = fig.colorbar(sc, cax=cax); cb.set_label('BCL (ms)', fontsize=7); cb.ax.tick_params(labelsize=6)
    save(fig, 'C1_scatter_H_0D_vs_1D')


def C2():
    """H/delta of every 0D direction at every level (no drug, BCL 1000)."""
    lv = {'0D': H('none', 1000, '0D'), '1D': H('none', 1000, '1D')}
    lv.update({k: v[0] for k, v in higher_levels().items()})
    V = vecs('none', 1000)
    fig, ax = plt.subplots(figsize=(3.37, 3.6))
    fig.subplots_adjust(left=0.42, right=0.97, bottom=0.12, top=0.86)
    y = np.arange(13)[::-1]
    ax.axvspan(1e-2, 1, color='#e8eef6', lw=0)
    ax.axvline(1, color='k', lw=0.6, ls='--')
    off = {'0D': -0.24, '1D': -0.08, '2D': 0.08, 'spiral': 0.24}
    for name, h in lv.items():
        col, m, lab = LEVELS[name]
        x = np.clip(h / DELTA[name], 1.2e-2, 60)
        ax.scatter(x, y + off[name], color=col, marker=m, s=14, lw=0, label=lab, zorder=3)
    ax.set_xscale('log'); ax.set_xlim(1e-2, 60)
    ax.set_yticks(y); ax.set_yticklabels([f'$v_{{{i}}}$: ' + label(V[i]) for i in range(13)], fontsize=6.5)
    ax.set_xlabel(r'$H/\delta$  (left of 1: hidden)')
    ax.text(0.012, 13.0, 'hidden', fontsize=7, color='#2f5f9e'); ax.text(1.2, 13.0, 'seen', fontsize=7, color='#9e4a2f')
    ax.legend(loc='lower center', bbox_to_anchor=(0.3, 1.04), ncol=2, fontsize=6.5, handletextpad=0.2, columnspacing=0.8)
    missing = [k for k in ('2D', 'spiral') if k not in lv]
    if missing:
        ax.text(0.98, 0.01, 'pending: ' + ', '.join(missing), transform=ax.transAxes, ha='right', fontsize=6, color='0.5')
    save(fig, 'C2_ladder_H_per_direction_levels')


def C3():
    """Index of the 13 parameters at every level on the common basis, with the 1D tissue's own basis for contrast."""
    rows = [('0D', index('none', 1000, '0d')), ('1D', index('none', 1000, '0d_tissue'))]
    rows += [(k, v[1]) for k, v in higher_levels().items()]
    own = index('none', 1000, 'own')
    n = len(rows) + 1
    w = 0.8 / n
    fig, ax = plt.subplots(figsize=(6.69, 2.2))
    fig.subplots_adjust(left=0.07, right=0.99, bottom=0.14, top=0.86)
    x = np.arange(13)
    for j, (name, idx) in enumerate(rows):
        ax.bar(x - 0.4 + w * (j + 0.5), idx, w * 0.92, color=LEVELS[name][0], label=LEVELS[name][2])
    ax.bar(x - 0.4 + w * (n - 0.5), own, w * 0.92, facecolor='white', edgecolor=LEVELS['1D'][0], hatch='////', lw=0.6,
           label="1D tissue, its own directions (old)")
    ax.axhline(0.5, color='0.6', lw=0.5, ls=':')
    ax.set_xticks(x); ax.set_xticklabels(TEX); ax.set_ylim(0, 1.05); ax.set_ylabel('identifiability index')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.2), ncol=n, fontsize=6.5, handlelength=1.2)
    ax.text(1.0, 0.97, 'no drug, BCL 1000 ms, 0D directions', transform=ax.transAxes, ha='right', fontsize=6.5, color='0.4')
    save(fig, 'C3_bars_index_levels')


def _index_panels(series, name, title_note=''):
    fig, axs = plt.subplots(4, 4, figsize=(6.69, 5.2), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.08, top=0.9, hspace=0.35, wspace=0.12)
    for k in range(16):
        ax = axs.flat[k]
        if k >= 13:
            ax.axis('off'); continue
        for lab, ys, kw in series:
            ax.plot(BCLS, ys[:, k], label=lab, **kw)
        ax.set_title(TEX[k], fontsize=8, pad=2); ax.set_ylim(-0.03, 1.05); ax.set_xlim(500, 1200)
        ax.set_xticks([600, 800, 1000, 1200])
        if k % 4 == 0:
            ax.set_ylabel('index')
        if k >= 9:
            ax.set_xlabel('BCL (ms)')
    h, l = axs.flat[0].get_legend_handles_labels()
    axs.flat[13].legend(h, l, loc='center', fontsize=7)
    if title_note:
        fig.suptitle(title_note, fontsize=8, y=0.97)
    save(fig, name)


def C4():
    """Index against the BCL (no drug): 0D cell and 1D tissue on the common basis, the 1D tissue's own basis dotted."""
    i0 = np.array([index('none', b, '0d') for b in BCLS])
    i1 = np.array([index('none', b, '0d_tissue') for b in BCLS])
    io = np.array([index('none', b, 'own') for b in BCLS])
    _index_panels([('single cell (0D)', i0, dict(color=LEVELS['0D'][0], lw=1.2)),
                   ('1D tissue, 0D directions', i1, dict(color=LEVELS['1D'][0], lw=1.0, ls='--')),
                   ('1D tissue, own directions', io, dict(color='0.6', lw=0.8, ls=':'))],
                  'C4_index_vs_BCL_levels', 'No drug: index on the common (0D) basis')


def C4b():
    """Index against the BCL at the single cell for all six conditions."""
    series = [(lab, np.array([index(cd, b, '0d') for b in BCLS]), dict(color=DRUG_COL[cd], lw=1.0))
              for cd, lab in CONDS]
    _index_panels(series, 'C4b_index_vs_BCL_drugs', 'Single cell (0D), six conditions')


def C5():
    """Heat maps: index of every parameter against the BCL at the 0D cell, and 1D minus 0D on the same basis."""
    i0 = np.array([index('none', b, '0d') for b in BCLS]).T
    i1 = np.array([index('none', b, '0d_tissue') for b in BCLS]).T
    io = np.array([index('none', b, 'own') for b in BCLS]).T
    fig, axs = plt.subplots(1, 3, figsize=(6.69, 2.5), sharey=True)
    fig.subplots_adjust(left=0.08, right=0.8, bottom=0.17, top=0.86, wspace=0.08)
    ext = [BCLS[0] - 12.5, BCLS[-1] + 12.5, 12.5, -0.5]
    im = axs[0].imshow(i0, aspect='auto', cmap='Greys', vmin=0, vmax=1, extent=ext)
    norm = TwoSlopeNorm(0, -1, 1)
    im2 = axs[1].imshow(i1 - i0, aspect='auto', cmap='RdBu_r', norm=norm, extent=ext)
    axs[2].imshow(io - i0, aspect='auto', cmap='RdBu_r', norm=norm, extent=ext)
    for ax, t in zip(axs, ('single cell (0D)', '1D tissue − 0D\n(same 0D directions)', '1D tissue − 0D\n(1D own directions)')):
        ax.set_title(t, fontsize=7.5); ax.set_xlabel('BCL (ms)'); ax.set_xticks([600, 800, 1000, 1200])
    axs[0].set_yticks(range(13)); axs[0].set_yticklabels(TEX, fontsize=7)
    c1 = fig.colorbar(im, cax=fig.add_axes([0.815, 0.17, 0.012, 0.69])); c1.ax.tick_params(labelsize=6)
    c2 = fig.colorbar(im2, cax=fig.add_axes([0.905, 0.17, 0.012, 0.69])); c2.ax.tick_params(labelsize=6)
    c1.set_label('index', fontsize=7, labelpad=1); c2.set_label('difference', fontsize=7, labelpad=1)
    save(fig, 'C5_heatmap_index_BCL')


def C5b():
    """Heat maps of the 0D index against the BCL for the six conditions."""
    fig, axs = plt.subplots(2, 3, figsize=(6.69, 4.2), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.07, right=0.9, bottom=0.1, top=0.93, wspace=0.06, hspace=0.2)
    ext = [BCLS[0] - 12.5, BCLS[-1] + 12.5, 12.5, -0.5]
    for ax, (cd, lab) in zip(axs.flat, CONDS):
        im = ax.imshow(np.array([index(cd, b, '0d') for b in BCLS]).T, aspect='auto', cmap='Greys', vmin=0, vmax=1, extent=ext)
        ax.set_title(lab, fontsize=8, pad=2); ax.set_xticks([600, 800, 1000, 1200])
    for ax in axs[:, 0]:
        ax.set_yticks(range(13)); ax.set_yticklabels(TEX, fontsize=6.5)
    for ax in axs[1]:
        ax.set_xlabel('BCL (ms)')
    cb = fig.colorbar(im, ax=axs, fraction=0.025, pad=0.02); cb.set_label('index (single cell)', fontsize=7)
    save(fig, 'C5b_heatmap_index_BCL_drugs')


def _terms(cond, bcl, i, level):
    v = res1d(cond, bcl)['sets']['0d']['vectors'][i]
    t = v['terms' if level == '0D' else 'terms_tissue']
    worst = max(t.values(), key=lambda h: h['H'])
    return [worst[k] for k in TERMS]


def C6():
    """The K1/NaCa direction against the BCL: H split into its terms (0D cell and 1D tissue) and its composition."""
    cond = 'none'
    tr = track(cond, k1_direction(cond))
    fig = plt.figure(figsize=(6.69, 3.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[2.2, 1], hspace=0.18, wspace=0.16, left=0.08, right=0.98, bottom=0.12, top=0.86)
    for j, level in enumerate(('0D', '1D')):
        ax = fig.add_subplot(gs[0, j])
        T = np.array([_terms(cond, b, i, level) for b, i in zip(BCLS, tr)]).T
        ax.stackplot(BCLS, T, colors=TERM_COL, labels=TERM_LAB, lw=0)
        ax.axhline(0.25, color='k', lw=0.7, ls='--'); ax.text(1195, 0.26, r'$\delta$', ha='right', fontsize=8)
        tot = T.sum(axis=0)
        ax.fill_between(BCLS, 0, 0.62, where=tot < 0.25, color='0.85', alpha=0.4, lw=0, step='mid', zorder=0)
        ax.set_xlim(500, 1200); ax.set_ylim(0, 0.62); ax.set_xticklabels([])
        ax.set_title(LEVELS[level][2] + ('' if level == '0D' else ', same direction'), fontsize=8, pad=2)
        if j == 0:
            ax.set_ylabel(r'$H$ (stacked terms)')
        axc = fig.add_subplot(gs[1, j])
        axc.set_xlim(500, 1200); axc.set_xlabel('BCL (ms)')
        if j == 0:                                    # the composition of the direction
            V = np.array([vecs(cond, b)[i] for b, i in zip(BCLS, tr)])
            V *= np.sign(V[:, K1])[:, None]
            for k, col in ((K1, '#000000'), (NACA, '#E69F00'), (TO, '#56B4E9'), (KS, '#CC79A7')):
                axc.plot(BCLS, V[:, k], color=col, lw=1.0, label=TEX[k])
            axc.axhline(0, color='0.7', lw=0.5); axc.set_ylim(-0.8, 0.95); axc.set_ylabel('component')
            axc.legend(ncol=4, fontsize=6.5, loc='upper center', bbox_to_anchor=(0.5, 1.12), handlelength=1.2, columnspacing=0.8)
        else:                                         # H at both levels
            for lev in ('0D', '1D'):
                axc.plot(BCLS, [H(cond, b, lev)[i] for b, i in zip(BCLS, tr)], color=LEVELS[lev][0],
                         ls='-' if lev == '0D' else '--', label=LEVELS[lev][2])
            axc.axhline(0.25, color='k', lw=0.6, ls=':'); axc.set_ylim(0, 0.55); axc.set_ylabel(r'$H$', labelpad=1)
            axc.legend(ncol=2, fontsize=6.5, loc='upper center', bbox_to_anchor=(0.5, 1.12), handlelength=1.6)
    h, l = fig.axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc='upper center', ncol=5, fontsize=7, bbox_to_anchor=(0.5, 1.0))
    save(fig, 'C6_K1NaCa_direction_terms_vs_BCL')


def C7():
    """H of every 0D direction against the BCL (followed by continuity): 0D cell solid, 1D tissue dashed."""
    cond = 'none'
    fig, ax = plt.subplots(figsize=(3.37, 3.2))
    fig.subplots_adjust(left=0.16, right=0.9, bottom=0.13, top=0.8)
    kd = k1_direction(cond)
    V1000 = vecs(cond, 1000)
    for i in range(13):
        tr = track(cond, i)
        h0 = np.array([H(cond, b, '0D')[j] for b, j in zip(BCLS, tr)])
        h1 = np.array([H(cond, b, '1D')[j] for b, j in zip(BCLS, tr)])
        col = '#D55E00' if i == kd else ('#0072B2' if abs(V1000[i, 12]) > 0.9 else '0.55')
        lw = 1.4 if col != '0.55' else 0.7
        ax.plot(BCLS, np.maximum(h0, H_FLOOR), color=col, lw=lw)
        ax.plot(BCLS, np.maximum(h1, H_FLOOR), color=col, lw=lw * 0.8, ls='--')
        if col != '0.55' or h0[-1] > 0.3:
            ax.text(1210, max(h0[-1], H_FLOOR), f'$v_{{{i}}}$', fontsize=6, va='center', color=col)
    ax.axhline(0.25, color='k', lw=0.7, ls='--')
    ax.set_yscale('log'); ax.set_xlim(500, 1200); ax.set_ylim(H_FLOOR, 3)
    ax.set_xlabel('BCL (ms)'); ax.set_ylabel(r'$H$')
    ax.legend([Line2D([], [], color='k'), Line2D([], [], color='k', ls='--'), Line2D([], [], color='#D55E00'),
               Line2D([], [], color='#0072B2')], ['single cell (0D)', '1D tissue', r'$I_\mathrm{K1}/I_\mathrm{NaCa}$ dir.',
                                                  r'$D$ direction'],
              loc='lower center', bbox_to_anchor=(0.45, 1.0), ncol=2, fontsize=6.5, handlelength=1.8)
    save(fig, 'C7_H_all_directions_vs_BCL')


def C8():
    """Slowest pacing at which the K1/NaCa direction is seen (H >= delta), per condition, 0D cell and 1D tissue."""
    fig, ax = plt.subplots(figsize=(3.37, 2.2))
    fig.subplots_adjust(left=0.3, right=0.97, bottom=0.2, top=0.86)
    for y, (cd, lab) in enumerate(CONDS[::-1]):
        tr = track(cd, k1_direction(cd))
        xs = []
        for level in ('0D', '1D'):
            h = np.array([H(cd, b, level)[j] for b, j in zip(BCLS, tr)])
            seen = [b for b, x in zip(BCLS, h) if x >= 0.25 and b <= 900]
            xs.append(max(seen) if seen else np.nan)
        ax.plot(xs, [y, y], color='0.7', lw=1.5, zorder=1)
        ax.scatter(xs[0], y, color=LEVELS['0D'][0], s=40, zorder=2)
        ax.scatter(xs[1], y, facecolor='none', edgecolor=LEVELS['1D'][0], s=14, lw=1.4, zorder=3)
    ax.set_yticks(range(len(CONDS))); ax.set_yticklabels([lab for _, lab in CONDS[::-1]])
    ax.set_xlim(560, 740); ax.set_xlabel(r'slowest BCL with $I_\mathrm{K1}/I_\mathrm{NaCa}$ direction seen (ms)')
    ax.legend([Line2D([], [], marker='o', color='k', ls='', ms=6), Line2D([], [], marker='o', mfc='none', mec=LEVELS['1D'][0], ls='', ms=4)],
              ['single cell (0D)', '1D tissue'], loc='upper center', bbox_to_anchor=(0.45, 1.18), ncol=2, fontsize=7)
    ax.grid(axis='x', color='0.92', lw=0.5)
    save(fig, 'C8_transition_BCL_drugs')


def C9():
    """APs along the K1/NaCa direction (+-0.5) at the 0D cell and the middle of the 1D tissue, three BCLs."""
    cond, show = 'none', (600, 700, 1000)
    tr = dict(zip(BCLS, track(cond, k1_direction(cond))))
    Tw = np.arange(round((c.WINDOW_MS[1] - c.WINDOW_MS[0]) / 0.2) + 1) * 0.2
    fig, axs = plt.subplots(len(show), 2, figsize=(6.69, 5.0), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.1, right=0.98, top=0.9, bottom=0.09, hspace=0.25, wspace=0.06)
    for r_, bcl in enumerate(show):
        out = os.path.join(SIM, 'data', 'tissue', f'1d_{cond}_bcl{bcl}_L24')
        i = tr[bcl]
        m0, t, V0, _, _ = rt.load_run(out, 'control')
        runs = {e: rt.load_run(out, f'0d_v{i}_eps{e}') for e in ('-0.5', '+0.5')}
        for col, cell in enumerate((0, m0['n'] // 2)):
            ax = axs[r_, col]
            tw, v0 = c.window(t, V0[:, cell], c.activation_time(t, V0[:, cell]))
            ax.plot(tw - 100, v0, color='k', lw=1.3, label='control')
            hm = 0
            for e, cc in (('-0.5', '#0072B2'), ('+0.5', '#D55E00')):
                mr, _, Vr, _, _ = runs[e]
                _, vr = c.window(t, Vr[:, cell], c.activation_time(t, Vr[:, cell]))
                hm = max(hm, c.H_terms(Tw, v0, vr, m0['dvdt_max'][cell], mr['dvdt_max'][cell])['H'])
                ax.plot(tw - 100, vr, color=cc, lw=1.0, ls='--', label=f'$\\epsilon = {e}$')
            ax.text(0.97, 0.9, f'$H$ = {hm:.2f} ' + ('(hidden)' if hm < 0.25 else '(seen)'), transform=ax.transAxes,
                    ha='right', va='top', fontsize=7.5)
            ax.set_xlim(-20, 400)
            if r_ == 0:
                ax.set_title(('single cell (0D)', 'middle of the 1D tissue')[col], fontsize=8)
            if col == 0:
                ax.set_ylabel(f'BCL {bcl} ms\n$V$ (mV)')
            if r_ == len(show) - 1:
                ax.set_xlabel('time from activation (ms)')
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc='upper center', ncol=3, fontsize=7.5, bbox_to_anchor=(0.54, 1.0))
    save(fig, 'C9_AP_K1NaCa_direction')


def C10():
    """Why the old 0D-vs-1D difference was a basis effect (no drug, BCL 800): the index of the conductances with the
    0D directions at the 0D cell and in the 1D tissue, and with the 1D tissue's own directions."""
    bcl = 800
    rows = [('0D directions, 0D cell', index('none', bcl, '0d'), LEVELS['0D'][0], None),
            ('0D directions, 1D tissue', index('none', bcl, '0d_tissue'), LEVELS['1D'][0], None),
            ('1D own directions, 1D tissue', index('none', bcl, 'own'), 'white', '////')]
    fig, axs = plt.subplots(1, 2, figsize=(6.69, 2.4), gridspec_kw={'width_ratios': [2.2, 1]})
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.16, top=0.85, wspace=0.3)
    ax = axs[0]
    x, w = np.arange(13), 0.27
    for j, (lab, idx, col, hatch) in enumerate(rows):
        ax.bar(x + (j - 1) * w, idx, w * 0.92, color=col, edgecolor=LEVELS['1D'][0] if hatch else col, hatch=hatch, lw=0.6, label=lab)
    ax.set_xticks(x); ax.set_xticklabels(TEX, fontsize=7); ax.set_ylim(0, 1.05); ax.set_ylabel('identifiability index')
    ax.legend(loc='upper center', bbox_to_anchor=(0.56, 1.2), ncol=3, fontsize=6.5)
    ax.text(1.0, 0.97, f'no drug, BCL {bcl} ms', transform=ax.transAxes, ha='right', fontsize=7, color='0.4')
    # right: H at the 0D cell vs the 1D tissue for the directions of both bases (all BCLs)
    pairs = json.load(open(os.path.join(HERE, 'hpairs_none.json')))
    ax = axs[1]
    for basis, col, m, lab in (('0d', LEVELS['0D'][0], 'o', '0D directions'), ('own', LEVELS['1D'][0], 's', '1D own directions')):
        p = np.array([[q[3], q[4]] for q in pairs if q[1] == basis])
        ax.scatter(np.maximum(p[:, 0], H_FLOOR), np.maximum(p[:, 1], H_FLOOR), s=4, color=col, marker=m, lw=0, alpha=0.6, label=lab)
    ax.plot([H_FLOOR, 5], [H_FLOOR, 5], color='0.6', lw=0.5)
    ax.axvline(.25, color='k', lw=0.5, ls='--'); ax.axhline(.25, color='k', lw=0.5, ls='--')
    ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(H_FLOOR, 5); ax.set_ylim(H_FLOOR, 5)
    ax.set_xlabel(r'$H$ at the 0D cell'); ax.set_ylabel(r'$H$ in the 1D tissue')
    ax.legend(fontsize=6, loc='upper left', markerscale=2, handletextpad=0.1)
    ax.set_title('every BCL, both bases', fontsize=7.5)
    save(fig, 'C10_basis_effect')


def _H_profile(cond, bcl, step=8):
    cache = os.path.join(HERE, f'_Hx_{cond}_{bcl}.npz')
    if os.path.exists(cache):
        z = np.load(cache)
        return z['x'], z['H']
    out = os.path.join(SIM, 'data', 'tissue', f'1d_{cond}_bcl{bcl}_L24')
    m0, t, V0, _, _ = rt.load_run(out, 'control')
    n = m0['n']
    cells = np.r_[0, np.arange(step, n, step), n - 1]
    Tw = np.arange(round((c.WINDOW_MS[1] - c.WINDOW_MS[0]) / 0.2) + 1) * 0.2
    base = {}
    for k in cells:
        base[k] = c.window(t, V0[:, k], c.activation_time(t, V0[:, k]))[1]
    Hx = np.zeros((13, len(cells)))
    for i in range(13):
        for e in ('-0.5', '+0.5'):
            mr, _, Vr, _, _ = rt.load_run(out, f'0d_v{i}_eps{e}')
            for j, k in enumerate(cells):
                ta = c.activation_time(t, Vr[:, k])
                h = c.H_terms(Tw, base[k], c.window(t, Vr[:, k], ta)[1], m0['dvdt_max'][k], mr['dvdt_max'][k])['H'] \
                    if np.isfinite(ta) else np.inf
                Hx[i, j] = max(Hx[i, j], h)
    x = cells * m0['dx_cm']
    np.savez(cache, x=x, H=Hx)
    return x, Hx


def C11():
    """H of every 0D direction along the 1D tissue (no drug): BCL 1000 and BCL 650."""
    fig, axs = plt.subplots(1, 2, figsize=(6.69, 2.6), sharey=True)
    fig.subplots_adjust(left=0.08, right=0.88, bottom=0.16, top=0.9, wspace=0.08)
    for ax, bcl in zip(axs, (650, 1000)):
        x, Hx = _H_profile('none', bcl)
        V = vecs('none', bcl)
        kd = k1_direction('none', bcl)
        for i in range(13):
            col = '#D55E00' if i == kd else ('#0072B2' if abs(V[i, 12]) > 0.9 else '0.6')
            ax.plot(x, np.maximum(Hx[i], H_FLOOR), color=col, lw=1.3 if col != '0.6' else 0.6)
            if ax is axs[1] and (col != '0.6' or Hx[i, -1] > 0.3):
                ax.text(24.4, np.median(np.maximum(Hx[i, -20:], H_FLOOR)), f'$v_{{{i}}}$', fontsize=6, va='center', color=col)
        ax.axhline(0.25, color='k', lw=0.6, ls='--')
        ax.axvline(12, color='0.75', lw=0.5); ax.text(12.2, 2.2, 'measured cell', fontsize=6, color='0.5')
        ax.axvspan(0, 4 * 24 / 1024, color='0.8', lw=0)
        ax.set_yscale('log'); ax.set_ylim(H_FLOOR, 4); ax.set_xlim(0, 24)
        ax.set_title(f'no drug, BCL {bcl} ms', fontsize=8); ax.set_xlabel('position along the 1D tissue (cm)')
    axs[0].set_ylabel(r'$H$ (same 0D direction)')
    axs[1].legend([Line2D([], [], color='#D55E00'), Line2D([], [], color='#0072B2'), Line2D([], [], color='0.6')],
                  [r'$I_\mathrm{K1}/I_\mathrm{NaCa}$', r'$D$', 'other'], fontsize=6.5, loc='lower right')
    save(fig, 'C11_H_along_1D_tissue')


SPIRAL_RUN = os.path.join(SIM, 'data', 'spiral_sens', 'none_24cm_v0d')
SPIRAL_SUM = os.path.join(SIM, 'results', 'spiral_sens', 'none_24cm_v0d')


def _spiral(label, t_show=6000, centre=None):
    """Snapshot at t_show, the GPU tip track (cm) and the features (T, lambda, d) of one spiral run."""
    from analyze_spiral import load as load_spiral, gpu_tip_detections, gpu_tip_features, TIP_UTH
    from spiral_features import features
    summ = json.load(open(os.path.join(SPIRAL_SUM, label + '.json')))
    folder = os.path.join(SPIRAL_RUN, label)
    meta, snaps, _, _ = load_spiral(folder)
    cfg = meta['config']
    t_snap = meta['snapshot_t0'] + np.arange(len(snaps)) * cfg['snapshot_interval']
    period = summ['period_ms']['median']
    _, _, track = gpu_tip_features(*gpu_tip_detections(folder, meta, TIP_UTH), period, cfg['ds_x'])
    k = int(np.argmin(np.abs(t_snap - t_show)))
    if track is not None and len(track):                       # drop stray detections away from the core
        c0 = np.median(track, axis=0) if centre is None else centre
        track = track[np.hypot(*(track - c0).T) < 3.0]
    return {'snap': snaps[k], 'track': track, 'L': cfg['ds_x'], 'f': features(summ)}


def C12():
    """Spiral waves along three 0D directions (no drug): the K1/NaCa direction and D (hidden in the paced tissue,
    seen in the spiral) and a direction hidden at every level; snapshot at 6 s, GPU tip trajectory."""
    rs = json.load(open(os.path.join(SIM, 'results', 'spiral_0d_none_24cm_v0d.json')))
    base = _spiral('baseline')
    rows = [(3, r'$I_\mathrm{K1}/I_\mathrm{NaCa}$ direction ($v_3$)'), (12, r'$D$ direction ($v_{12}$)'),
            (9, r'$I_\mathrm{bCa}/I_\mathrm{NaK}$ direction ($v_9$)')]
    fig, axs = plt.subplots(len(rows), 3, figsize=(6.69, 6.9))
    fig.subplots_adjust(left=0.1, right=0.99, top=0.91, bottom=0.01, wspace=0.04, hspace=0.32)
    for r_, (i, lab) in enumerate(rows):
        h2d = rs['vectors'][i]['H_2d']
        hs = rs['vectors'][i]['H']
        for col, e in enumerate(('-0.5', None, '+0.5')):
            ax = axs[r_, col]
            d = base if e is None else _spiral(f'v{i}_eps{e}', centre=np.median(base['track'], axis=0))
            L = d['L']
            ax.imshow(d['snap'], origin='lower', extent=[0, L, 0, L], cmap='inferno', vmin=-90, vmax=30)
            if base['track'] is not None and e is not None:
                ax.plot(base['track'][:, 0], base['track'][:, 1], '.', color='#56B4E9', ms=0.5)
            if d['track'] is not None:
                ax.plot(d['track'][:, 0], d['track'][:, 1], '.', color='w', ms=0.5)
            ax.set_xticks([]); ax.set_yticks([])
            f = d['f']
            txt = f"T {f['T']:.0f} ms  λ {f['lambda']:.1f} cm" if isinstance(f, dict) else str(f)
            ax.text(0.03, 0.03, txt, transform=ax.transAxes, color='w', fontsize=6.5)
            ax.set_title('unperturbed' if e is None else f'$\\epsilon = {e}$', fontsize=7.5, pad=2)
        axs[r_, 0].set_ylabel(lab, fontsize=7.5)
        verdict = lambda h, d_: 'seen' if h >= d_ else 'hidden'
        axs[r_, 2].text(1.0, 1.13, f'H paced 2D {h2d:.2f} ({verdict(h2d, 0.25)}) · H spiral {hs:.2f} ({verdict(hs, 0.15)})',
                        transform=axs[r_, 2].transAxes, ha='right', fontsize=7)
    fig.text(0.1, 0.995, 'no drug, 0D directions of BCL 1000 ms; snapshot at 6 s; white: tip trajectory of the run, blue: unperturbed',
             fontsize=6.5, va='top')
    save(fig, 'C12_spiral_snapshots')


def C13():
    """H of every 0D direction at the eight probes of the paced 2D tissue (no drug, BCL 1000)."""
    out = os.path.join(SIM, 'data', 'tissue', '2d_none_bcl1000_L24')
    m0, t, V0, _, _ = rt.load_run(out, 'control')
    probes = m0['probes']
    dx = m0['dx_cm']
    Tw = np.arange(round((c.WINDOW_MS[1] - c.WINDOW_MS[0]) / 0.2) + 1) * 0.2
    order = [0, 4, 5, 6, 7, 1, 2, 3]                      # corner, along the diagonal to the centre, two edges
    names = ['0D corner'] + [f'({probes[k][0] * dx:.1f}, {probes[k][1] * dx:.1f})' for k in order[1:]]
    Hp = np.zeros((13, len(order)))
    for i in range(13):
        for e in ('-0.5', '+0.5'):
            mr, _, Vr, _, _ = rt.load_run(out, f'0d_v{i}_eps{e}')
            for j, k in enumerate(order):
                b = c.window(t, V0[:, k], c.activation_time(t, V0[:, k]))[1]
                ta = c.activation_time(t, Vr[:, k])
                h = c.H_terms(Tw, b, c.window(t, Vr[:, k], ta)[1], m0['dvdt_max'][k], mr['dvdt_max'][k])['H'] \
                    if np.isfinite(ta) else np.inf
                Hp[i, j] = max(Hp[i, j], h)
    V = vecs('none', 1000)
    kd = k1_direction('none', 1000)
    fig, ax = plt.subplots(figsize=(3.37, 2.8))
    fig.subplots_adjust(left=0.18, right=0.88, bottom=0.3, top=0.95)
    for i in range(13):
        col = '#D55E00' if i == kd else ('#0072B2' if abs(V[i, 12]) > 0.9 else '0.6')
        ax.plot(range(len(order)), np.maximum(Hp[i], H_FLOOR), marker='o', ms=2.5, color=col, lw=1.2 if col != '0.6' else 0.6)
        if col != '0.6' or Hp[i, -1] > 0.3:
            ax.text(len(order) - 0.8, max(Hp[i, -1], H_FLOOR), f'$v_{{{i}}}$', fontsize=6, va='center', color=col)
    ax.axhline(0.25, color='k', lw=0.6, ls='--')
    ax.set_yscale('log'); ax.set_ylim(H_FLOOR, 4); ax.set_xlim(-0.3, len(order) - 0.6)
    ax.set_xticks(range(len(order))); ax.set_xticklabels(names, rotation=45, ha='right', fontsize=6)
    ax.set_xlabel('probe position (cm)', fontsize=7); ax.set_ylabel(r'$H$ (same 0D direction)')
    ax.axvline(5, color='0.85', lw=3, zorder=0)
    ax.text(5, 2.2, 'centre', fontsize=6, ha='center', color='0.4')
    save(fig, 'C13_H_at_2D_probes')


def C14():
    """H/delta of every 0D direction from level to level (no drug, BCL 1000)."""
    lv = {'0D': H('none', 1000, '0D'), '1D': H('none', 1000, '1D')}
    lv.update({k: v[0] for k, v in higher_levels().items()})
    names = list(lv)
    V = vecs('none', 1000)
    fig, ax = plt.subplots(figsize=(3.37, 3.2))
    fig.subplots_adjust(left=0.18, right=0.72, bottom=0.12, top=0.86)
    ax.axhspan(1e-2, 1, color='#e8eef6', lw=0)
    ends = []
    for i in range(13):
        y = np.array([np.clip(lv[n][i] / DELTA[n], 1.2e-2, 30) for n in names])
        flips = y[0] < 1 <= y[-1]
        col = '#D55E00' if flips else ('#000000' if y[0] >= 1 else '0.6')
        ax.plot(range(len(names)), y, marker='o', ms=3, color=col, lw=1.3 if col != '0.6' else 0.7)
        ends.append((y[-1], i, col))
    ends.sort()
    last = -1
    for yv, i, col in ends:                                   # labels at the right, spread so they do not overlap
        ly = max(np.log10(yv), last + 0.09)
        last = ly
        ax.text(len(names) - 0.85, 10 ** ly, f'$v_{{{i}}}$ ' + label(V[i], 1), fontsize=5.5, va='center', color=col)
    ax.axhline(1, color='k', lw=0.6, ls='--')
    ax.set_yscale('log'); ax.set_ylim(1e-2, 30); ax.set_xlim(-0.2, len(names) - 0.9)
    ax.set_xticks(range(len(names))); ax.set_xticklabels([LEVELS[n][2].replace(' (0D)', '\n(0D)').replace('paced 2D', 'paced\n2D').replace('spiral wave', 'spiral\nwave').replace('1D tissue', '1D\ntissue') for n in names], fontsize=6.5)
    ax.set_ylabel(r'$H/\delta$  (below 1: hidden)')
    ax.legend([Line2D([], [], color='#000000', marker='o', ms=3), Line2D([], [], color='#D55E00', marker='o', ms=3),
               Line2D([], [], color='0.6', marker='o', ms=3)],
              ['seen at every level', 'hidden in the cell, seen in the spiral', 'hidden at every level'],
              loc='lower left', bbox_to_anchor=(-0.05, 1.0), fontsize=6.5, ncol=1, handlelength=1.6)
    save(fig, 'C14_H_across_levels_lines')


ALL = ['C1', 'C2', 'C3', 'C4', 'C4b', 'C5', 'C5b', 'C6', 'C7', 'C8', 'C9', 'C10', 'C11', 'C12', 'C13', 'C14']
if __name__ == '__main__':
    for name in sys.argv[1:] or ALL:
        globals()[name]()
