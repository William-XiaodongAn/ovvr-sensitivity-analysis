"""Soft identifiability index: iota_k = sqrt(1 - sum_i w_i v_ik^2), w_i = 1 / (1 + (H_i/delta)^n);
n -> infinity gives the hard index of the paper (w_i = 1 if H_i < delta). n = 2 is the remaining variance of a
linear-Gaussian model (prior +-50 %, measurement tolerance delta, sensitivity H_i along v_i).

    py -3.13 soft_index.py     # soft_index.png (no drug, 0D and 1D)
"""
import json
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TISSUE = os.path.normpath(os.path.join(HERE, '..', '..', 'sim', 'results', 'tissue'))
plt.rcParams.update({'font.family': 'serif', 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False})
BCLS = [350, 400, 450] + list(range(500, 1201, 25))
DELTA = 0.25
SHOW = [(8, r'$g_\mathrm{K1}$'), (7, r'$g_\mathrm{NaCa}$'), (3, r'$g_\mathrm{Ks}$'), (6, r'$g_\mathrm{Kr}$')]


def soft(V, H, n, delta=DELTA):
    w = np.zeros_like(H) if n is None else 1.0 / (1.0 + (H / delta) ** n)
    if n is None:                                   # hard: the paper's index
        w = (H < delta).astype(float)
    return np.sqrt(np.clip(1 - (w[:, None] * V ** 2).sum(axis=0), 0, 1))


def series(cond, space, n):
    out = []
    for b in BCLS:
        vecs = json.load(open(os.path.join(TISSUE, f'1d_{cond}_bcl{b}_L24.json')))['sets'][space]['vectors']
        V = np.array([v['v'] for v in vecs])
        H = np.array([v['H'] for v in vecs])
        out.append(soft(V, H, n))
    return np.array(out)


if __name__ == '__main__':
    fig, axs = plt.subplots(2, 4, figsize=(6.69, 3.6), sharex=True, sharey=True)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.12, top=0.86, wspace=0.08, hspace=0.3)
    styles = [(None, 'hard (paper)', dict(color='0.55', lw=1.0, ls='--')),
              (4, 'soft, n = 4', dict(color='#E69F00', lw=1.1)),
              (2, 'soft, n = 2', dict(color='#C0392B', lw=1.4))]
    for r, (space, lev) in enumerate((('0d', 'single cell (0D)'), ('own', '1D tissue'))):
        S = {n: series('none', space, n) for n, _, _ in styles}
        for c, (k, name) in enumerate(SHOW):
            ax = axs[r, c]
            for n, lab, kw in styles:
                ax.plot(BCLS, S[n][:, k], label=lab, **kw)
            ax.set_ylim(0, 1.03); ax.set_xticks([400, 800, 1200])
            if r == 0:
                ax.set_title(name, fontsize=9)
            if c == 0:
                ax.set_ylabel(f'{lev}\nindex', fontsize=7.5)
            if r == 1:
                ax.set_xlabel('BCL (ms)')
    h, l = axs[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc='upper center', ncol=3, fontsize=7.5, bbox_to_anchor=(0.53, 1.0))
    fig.savefig(os.path.join(HERE, 'soft_index.png'), dpi=220)
    print('written')
