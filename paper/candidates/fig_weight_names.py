"""Fig. 1 as in the paper, only the names of the two tracked directions in (c) change. Writes fig_n_<1..4>.png."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import fig_weight_c as f


def G(p):
    return r'$g_\mathrm{' + p + '}$'


UP, DN = r'$\uparrow$', r'$\downarrow$'


def figure(n, labels):
    fig, gs = f.base()
    axs = f.maps(fig, gs)
    ax = fig.add_subplot(gs[2, 0], sharex=axs[0])
    axs.append(ax)
    ax.axhspan(0, f.DELTA, color='0.92', zorder=0)
    for t, T in enumerate(f.TRACKS):
        ax.plot(f.x, f.h_of(T), color=('k', '0.55')[t], lw=1.0, marker='o', ms=2.2, mfc='white', mew=0.7)
    f.bands(axs)
    f.delta_line(ax)
    ax.set_ylim(0, 0.7)
    ax.set_yticks([0, 0.25, 0.5])
    ax.set_ylabel('$H$')
    ax.set_title(r'(c) $H$ of the directions that cross $\delta$', loc='left', fontsize=7.5, pad=3)
    f.bcl_axis(ax)
    labels(ax)
    for ext in ('png', 'pdf'):
        fig.savefig(os.path.join(f.HERE, f'fig_n_{n}.{ext}'), dpi=300 if ext == 'png' else 600)
    plt.close(fig)


def t(ax, xx, yy, s, c='k', fs=6.2, **kw):
    ax.text(xx, yy, s, fontsize=fs, color=c, **kw)


# 1: neutral names A, B on the curves; the composition at each crossing, beside its band
def n1(ax):
    t(ax, 1000, 0.07, 'A', ha='center', fontweight='bold')
    t(ax, 1000, 0.6, 'B', c='0.45', ha='center', fontweight='bold')
    for xx, s in ((325, G('Kr') + ', ' + G('NaCa')), (425, G('Kr') + ', ' + G('Ks'))):
        t(ax, xx + 4, 0.03, s, fs=5.4, ha='left', va='bottom', rotation=90)
    for xx, s in ((700, G('K1') + ', ' + G('NaCa')), (1300, G('K1') + ', ' + G('NaCa'))):
        t(ax, xx + (6 if xx < 1000 else -30), 0.03, s, fs=5.4, ha='left' if xx < 1000 else 'right', va='bottom')


# 2: names along each curve, each where it holds (the composition changes near 550 ms on A and 465 ms on B)
def n2(ax):
    t(ax, 330, 0.635, G('to'), ha='left')
    t(ax, 1000, 0.06, G('K1') + ', ' + G('NaCa'), ha='center')
    t(ax, 330, 0.155, G('Kr') + ', ' + G('Ks') + ', ' + G('NaCa'), c='0.45', ha='left')
    t(ax, 1000, 0.615, G('Ks') + ', ' + G('pK'), c='0.45', ha='center')


# 3: as 2, with arrows for the relative signs (along +v the first conductance rises; along -v all arrows flip)
def n3(ax):
    t(ax, 330, 0.635, G('to') + UP + ' ' + G('Ks') + DN, ha='left')
    t(ax, 1000, 0.06, G('K1') + UP + ' ' + G('NaCa') + DN, ha='center')
    t(ax, 330, 0.155, G('Kr') + UP + ' ' + G('Ks') + UP + ' ' + G('NaCa') + UP, c='0.45', ha='left')
    t(ax, 1000, 0.615, G('Ks') + UP + ' ' + G('pK') + DN, c='0.45', ha='center')


# 4: neutral names only; the composition is in the caption
def n4(ax):
    t(ax, 1000, 0.06, 'direction A', ha='center')
    t(ax, 1000, 0.615, 'direction B', c='0.45', ha='center')


for i, fn in enumerate((n1, n2, n3, n4), 1):
    figure(i, fn)
