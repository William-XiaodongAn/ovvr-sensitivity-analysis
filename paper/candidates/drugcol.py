"""Prototypes: the drug's conductance factors in the left column of a drug table (mexiletine)."""
import re

src = open('tables/index_bcl_mexiletine.tex', encoding='utf-8').read()
pre = open('main.tex', encoding='utf-8').read().split(r'\begin{document}')[0]
F = {'Na': 0.82, 'Kr': 0.90, 'CaL': 0.91, 'Ks': 0.75, 'to': 0.96}
BS = '\\'


def variant(lab, newcol, colspec, header, row):
    s = src.replace(r'\caption{As Table~\ref{tab:bcl_none}, with mexiletine (conductance factors in Table~\ref{tab:drugs}).}',
                    r'\caption{' + lab + '}').replace(r'\label{tab:bcl_mexiletine}', '')
    s = s.replace(r'\begin{tabular}{l|', r'\begin{tabular}{' + colspec)
    if newcol:
        s = s.replace(r'\multicolumn{15}', r'\multicolumn{16}')
        s = s.replace('\nBCL & ', '\nBCL & ' + header + ' & ')
    s = re.sub(r'^\$I_\\mathrm\{(\w+)\}\$ & ', lambda m: row(m.group(1), F.get(m.group(1))) + ' & ', s, flags=re.M)
    s = re.sub(r'^\$D\$ & ', lambda m: ('$D$ & & ' if newcol else '$D$ & '), s, flags=re.M)
    return s.replace(r'\begin{table*}[htbp]', r'\begin{table*}[p]') + '\n' + BS + 'clearpage\n'


def I(k):
    return r'$I_\mathrm{' + k + '}$'


def grey(t):
    return r'{\color{black!55}' + t + '}'


def bar(f):
    if not f:
        return ''
    return (r'{\color{black!45}\rule{' + f'{(1 - f) * 4:.2f}' + r'em}{1.1ex}}\,\footnotesize '
            + str(round((1 - f) * 100)) + r'\%')


v1 = variant('(1) Factor column $c_k$', True, 'l|r|', '$c_k$',
             lambda k, f: I(k) + ' & ' + (f'{f:.2f}' if f else ''))
v2 = variant('(2) Inline factor', False, 'l|', None,
             lambda k, f: I(k) + ((r'\,' + grey(r'\footnotesize$\times$' + f'{f:.2f}')) if f else ''))
v3 = variant('(3) Block bar (length = block)', True, 'l|l|', 'block', lambda k, f: I(k) + ' & ' + bar(f))
v4 = variant('(4) Blocked channels marked; factors in the caption', False, 'l|', None,
             lambda k, f: (r'$\blacktriangledown$\,' + I(k)) if f else (r'\phantom{$\blacktriangledown$\,}' + I(k)))
open('candidates/drugcol.tex', 'w', encoding='utf-8').write(
    pre + BS + 'begin{document}\n' + v1 + v2 + v3 + v4 + BS + 'end{document}\n')
