"""Index page for the unified settings: paper Table IV, 0D, 1D tissue, paced 2D tissue (24 cm, activation window,
currents every 0.04 ms) and the spiral wave (2D-tissue directions), for the paper's three conditions. Rows that are not
computed yet show as running.

    python make_tissue_page.py <out.html> [bcl]
"""
import base64
import html
import math
import io
import json
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', 'sim'))
sys.path.insert(0, ROOT)
import webgl_common as r  # noqa: E402
from spiral_compare import compare_png  # noqa: E402

OUT = sys.argv[1]
BCL = sys.argv[2] if len(sys.argv) > 2 else '1000'
TAG = '_L24'
COND = [('none', 'No drug'), ('cisapride', 'Cisapride'), ('sotalol', 'Sotalol'), ('mexiletine', 'Mexiletine'),
        ('chlorpromazine', 'Chlorpromazine'), ('terfenadine', 'Terfenadine')]
CIPA = {'sotalol', 'mexiletine', 'chlorpromazine', 'terfenadine'}      # 4x C_max, Passini et al. 2017 Table S3
COLS = ['I<sub>Na</sub>', 'I<sub>to</sub>', 'I<sub>CaL</sub>', 'I<sub>Ks</sub>', 'I<sub>pK</sub>', 'I<sub>NaK</sub>', 'I<sub>Kr</sub>',
        'I<sub>NaCa</sub>', 'I<sub>K1</sub>', 'I<sub>bCa</sub>', 'I<sub>pCa</sub>', 'I<sub>bNa</sub>', 'D']
PLAIN = ['INa', 'Ito', 'ICaL', 'IKs', 'IpK', 'INaK', 'IKr', 'INaCa', 'IK1', 'IbCa', 'IpCa', 'IbNa', 'D']
DELTA = '0.25'
SPIRAL_TAG = '_24cm_v2d'
SPIRAL_X = '0.05'
SPIRAL_RUNS = 27
SPIRAL_SKIP = {}        # drug: reason the spiral is not run


def load(name):
    p = os.path.join(ROOT, 'results', 'tissue', f'{name}.json')
    return json.load(open(p)) if os.path.exists(p) else None


def load_spiral(key):
    p = os.path.join(ROOT, 'results', f'spiral_2d_{key}{SPIRAL_TAG}.json')
    return json.load(open(p)) if os.path.exists(p) else None


def spiral_done(key):
    d = os.path.join(ROOT, 'results', 'spiral_sens', key + SPIRAL_TAG)
    return len([f for f in os.listdir(d) if f.endswith('.json')]) if os.path.isdir(d) else 0


def level(d):
    a = abs(d)
    return 0 if a < 0.005 else 1 if a < 0.045 else 2 if a < 0.145 else 3


def td_plain(v):
    return f'<td><span class="v">{v:.2f}</span></td>' if v is not None else '<td class="na">–</td>'


def td_delta(v, base):
    if v is None:
        return '<td class="na">–</td>'
    d = round(v - base, 2)
    lv = level(d)
    if lv == 0:
        return td_plain(v)
    cls = ('up' if d > 0 else 'dn') + str(lv)
    return f'<td class="{cls}" title="{d:+.2f} vs 0D"><span class="v">{v:.2f}</span><span class="d">{d:+.2f}</span></td>'


def pending_row(label, sub, text='queued'):
    return f'<tr class="pending-row"><th scope="row">{label} <small>{sub}</small></th><td colspan="13">{text}</td></tr>'


def unstable(sp):
    """Spiral near its stability edge: at least two directions that are near-null in the 2D tissue (H < 0.1) break up or
    terminate, so H_2D = inf says more about the spiral than about the parameters. Returns (n_inf, n_total) or None."""
    inf = [i for i, v in enumerate(sp['vectors']) if v['H'] is None or not math.isfinite(v['H'])]
    null_inf = [i for i in inf if sp['vectors'][i]['H_2d'] < 0.1]
    return (len(inf), len(sp['vectors'])) if len(null_inf) >= 2 else None


def components(v, n=3):
    top = sorted(range(len(v)), key=lambda i: -abs(v[i]))[:n]
    return ' · '.join(f'{COLS[i]} {v[i]:+.2f}'.replace('-', '−') for i in top)


def fmt_h(h):
    return '∞' if h is None or h == float('inf') else f'{h:.3f}'


old0d = json.load(open(os.path.join(ROOT, 'results', 'identifiability_results_7fixes_dt0.02.json')))
sections = []
for key, name in COND:
    r1 = load(f'1d_{key}_bcl{BCL}{TAG}')
    r2 = load(f'2d_{key}_bcl{BCL}{TAG}')
    sp = load_spiral(key)
    if not (r1 or r2 or sp):                     # nothing computed yet: one line instead of an empty table
        sections.append(f'''
<section class="cond" id="{key}"><header class="cond-head">
  <h2>{html.escape(name)}{' <small class="dose">4 × C<sub>max</sub></small>' if key in CIPA else ''}</h2>
  <p class="pending">Queued: 0D and 1D tissue, then 2D tissue, then spiral.</p></header></section>''')
        continue
    rows = []
    if key in r.PAPER_TABLE_IV:
        paper = r.PAPER_TABLE_IV[key] + [None]
        orig = [round(old0d[key]['identifiability'][n], 2) for n in r.TABLE_ORDER] + [None]
        rows.append('<tr class="paper"><th scope="row">Paper <small>Table IV</small></th>' + ''.join(td_plain(p) for p in paper) + '</tr>')
        tds = []
        for v, p in zip(orig, paper):
            if p is not None and abs(v - p) >= 0.005:
                tds.append(f'<td class="mis" title="paper {p:.2f}"><span class="v">{v:.2f}</span><span class="d">paper {p:.2f}</span></td>')
            else:
                tds.append(td_plain(v))
        rows.append('<tr class="paper"><th scope="row">0D <small>original settings (validation)</small></th>' + ''.join(tds) + '</tr>')
    S_text = []
    i0 = None
    if r1:
        i0 = [round(x, 2) for x in r1['spaces']['0d'][DELTA]['index']]
        i1 = [round(x, 2) for x in r1['spaces']['own'][DELTA]['index']]
        rows.append('<tr class="ref"><th scope="row">0D <small>unified · reference</small></th>' + ''.join(td_plain(v) for v in i0) + '</tr>')
        rows.append('<tr><th scope="row">1D <small>1D tissue, own directions</small></th>' + ''.join(td_delta(v, b) for v, b in zip(i1, i0)) + '</tr>')
        S_text += [f"0D {r1['spaces']['0d'][DELTA]['S']}", f"1D {r1['spaces']['own'][DELTA]['S']}"]
    else:
        rows += [pending_row('0D', 'unified · reference'), pending_row('1D', '1D tissue, own directions')]
    n_frozen = sum(1 for v in r2['sets']['own']['vectors'] for t in v['terms'].values() if not math.isfinite(t['H'])) if r2 else 0
    if r2 and n_frozen:
        rows.append(pending_row('2D', 'paced 2D tissue, own directions', f'being redone: {n_frozen} runs had a frozen simulation (no activation at all)'))
    elif r2 and r1:
        i2 = [round(x, 2) for x in r2['spaces']['own'][DELTA]['index']]
        rows.append('<tr><th scope="row">2D <small>paced 2D tissue, own directions</small></th>' + ''.join(td_delta(v, b) for v, b in zip(i2, i0)) + '</tr>')
        S_text.append(f"2D {r2['spaces']['own'][DELTA]['S']}")
    else:
        rows.append(pending_row('2D', 'paced 2D tissue, own directions'))
    if sp and i0 and unstable(sp):
        n_inf, n_all = unstable(sp)
        rows.append(pending_row('Spiral', '2D-tissue directions', f'near breakup: {n_inf} of {n_all} directions break up or terminate, '
                                'also near-null ones, so S and the index are not meaningful'))
    elif sp and i0:
        isp = [round(x, 2) for x in sp['spaces'][SPIRAL_X]['index']]
        rows.append('<tr class="spiral"><th scope="row">Spiral <small>2D-tissue directions, x = 5 %</small></th>'
                    + ''.join(td_delta(v, b) for v, b in zip(isp, i0)) + '</tr>')
        S_text.append(f"spiral {sp['spaces'][SPIRAL_X]['S']} (H<sub>2D</sub> &lt; 0.15)")
    elif key in SPIRAL_SKIP:
        rows.append(pending_row('Spiral', '2D-tissue directions', SPIRAL_SKIP[key]))
    else:
        n_sp = spiral_done(key)
        rows.append(pending_row('Spiral', '2D-tissue directions, x = 5 %', f'{n_sp} of {SPIRAL_RUNS} runs done' if n_sp else 'queued'))
    head = ''.join(f'<th scope="col">{h}</th>' for h in COLS)
    meta = []
    if r1:
        b = r1['baseline']
        meta.append(f"1D tissue: measured cell activates {b['t_act_measured_ms']:.0f} ms after the stimulus, APD<sub>90</sub> {b['apd_measured']['90']:.0f} ms")
    if r2:
        b = r2['baseline']
        meta.append(f"2D tissue: centre activates {b['t_act_measured_ms']:.0f} ms after the stimulus, APD<sub>90</sub> {b['apd_measured']['90']:.0f} ms")
    if sp:
        b = sp['baseline']
        meta.append(f"spiral: T {b['T']:.0f} ms, λ {b['lambda']:.1f} cm")
    sections.append(f'''
<section class="cond" id="{key}">
  <header class="cond-head">
    <h2>{html.escape(name)}{' <small class="dose">4 × C<sub>max</sub></small>' if key in CIPA else ''}</h2>
    <p class="meta">Insensitive sets S (δ = 0.25): <strong>{' · '.join(S_text) or 'queued'}</strong></p>
  </header>
  <div class="scroll"><table>
    <thead><tr><th scope="col"></th>{head}</tr></thead>
    <tbody>{''.join(rows)}</tbody>
  </table></div>
  <p class="foot">{' · '.join(meta)}</p>
</section>''')


def img_src(png):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=85)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


TERM_NAMES = {'H_T': 'period', 'H_lambda': 'wavelength', 'H_D': 'core drift'}


def ranges(idx):
    """[6, 8, 9, 10, 11, 12] -> 'v6, v8–v12'."""
    out, idx = [], sorted(idx)
    i = 0
    while i < len(idx):
        j = i
        while j + 1 < len(idx) and idx[j + 1] == idx[j] + 1:
            j += 1
        out.append(f'v<sub>{idx[i]}</sub>' + (f'–v<sub>{idx[j]}</sub>' if j > i + 1 else f', v<sub>{idx[j]}</sub>' if j == i + 1 else ''))
        i = j + 1
    return ', '.join(out)


def spiral_block(key, name):
    sp = load_spiral(key)
    if sp is None:
        return f'''<div class="sub"><h3>{html.escape(name)}</h3>
      <p class="pending">Running: {spiral_done(key)} of {SPIRAL_RUNS} runs done.</p></div>'''
    sx = sp['spaces'][SPIRAL_X]
    S_2d, S_sp = set(sx['S_2d']), set(sx['S'])
    b0, bs0 = sp['baseline'], sp['baseline_summary']
    if unstable(sp):
        n_inf, n_all = unstable(sp)
        ev = {}
        for i, v in enumerate(sp['vectors']):
            for e, t in v['terms'].items():
                if t.get('event'):
                    ev.setdefault(t['event'], []).append(i)
        i_ex = min((i for i, v in enumerate(sp['vectors']) if v['H'] is None or not math.isfinite(v['H'])), key=lambda i: sp['vectors'][i]['H_2d'])
        e_ex = next(float(e) for e, t in sp['vectors'][i_ex]['terms'].items() if t.get('event'))
        png = compare_png(key + SPIRAL_TAG, f'v{i_ex}_eps{e_ex:+.1f}', f'v{i_ex}, ε = {e_ex:+.1f}')
        events = '; '.join(f"{k}: {ranges(sorted(set(v)))}" for k, v in ev.items())
        return f'''<div class="sub"><h3>{html.escape(name)}<small>baseline T = {b0['T']:.0f} ms (±{bs0['period_ms']['std']:.0f}) · λ = {b0['lambda']:.1f} cm ·
      core drift {b0['D']:.1f} cm · one phase singularity {bs0['PS_count_steady']['fraction_single'] * 100:.1f} % of the time</small></h3>
      <p class="meta"><strong>Near breakup, not classified.</strong> {n_inf} of {n_all} directions give H<sub>2D</sub> = ∞ ({events}), including directions that are
      near-null in the 2D tissue. Example: v<sub>{i_ex}</sub> (H paced 2D {sp['vectors'][i_ex]['H_2d']:.3f}) at ε = {e_ex:+.1f}.</p>
      <div class="fig-card"><img src="{img_src(png)}" alt="v{i_ex}, epsilon {e_ex:+.1f}: the perturbed spiral breaks up although the direction is near-null in the 2D tissue."></div>
    </div>'''
    by_h = lambda i: -sp['vectors'][i]['H']
    revealed, lost = sorted(S_2d - S_sp, key=by_h), sorted(S_sp - S_2d, key=by_h)
    cards = []
    for i in revealed + lost:
        v = sp['vectors'][i]
        eps, worst = max(v['terms'].items(), key=lambda kv: float('inf') if kv[1]['H'] is None else kv[1]['H'])
        terms = sorted(TERM_NAMES, key=lambda k: -(worst[k] if worst[k] is not None else float('inf')))
        parts = ' + '.join(f'{TERM_NAMES[k]} {fmt_h(worst[k])}' for k in terms)
        e = float(eps)
        paced_txt, sp_txt = ('&lt; 0.25, insensitive', '&gt; 0.15') if i in revealed else ('&gt; 0.25, identifiable', '&lt; 0.15, insensitive')
        tag = 'revealed by the spiral' if i in revealed else 'hidden by the spiral'
        png = compare_png(key + SPIRAL_TAG, f'v{i}_eps{e:+.1f}', f'v{i}, ε = {e:+.1f}')
        cards.append(f'''<div class="hcard">
        <div class="hhead"><span class="hv">v<sub>{i}</sub></span><span class="tag{' lost' if i in lost else ''}">{tag}</span><span class="comp">{components(v['v'])}</span></div>
        <p class="hnum">H paced 2D <b>{fmt_h(v['H_2d'])}</b> <span class="muted">({paced_txt})</span> → H<sub>2D</sub> <b>{fmt_h(v['H'])}</b>
        <span class="muted">({sp_txt}; ε = {e:+.1f}: {parts})</span></p>
        <div class="fig-card"><img src="{img_src(png)}" alt="v{i}, epsilon {e:+.1f}: snapshot of the baseline and the perturbed spiral at 8 s, and V at one point over five rotations."></div>
      </div>''')
    b = sp['baseline']
    both = sorted(S_2d & S_sp)
    check = sp['spaces'].get('0.075')
    check_txt = ''
    if check:
        r2, l2 = sorted(set(check['S_2d']) - set(check['S'])), sorted(set(check['S']) - set(check['S_2d']))
        check_txt = (f"<br>Check with x = 7.5 % (thresholds 0.375 and 0.225): revealed {ranges(r2) or 'none'} · "
                     f"hidden {ranges(l2) or 'none'}.")
    near = [i for i, v in enumerate(sp['vectors']) if v['H'] is not None and abs(v['H'] - 3 * float(SPIRAL_X)) < 0.02]
    if near:
        check_txt += ('<br>Within 0.02 of the threshold 0.15, so not a firm classification: '
                      + ', '.join(f"v<sub>{i}</sub> ({sp['vectors'][i]['H']:.3f})" for i in near) + '.')
    return f'''<div class="sub"><h3>{html.escape(name)}<small>baseline T = {b['T']:.0f} ms · λ = {b['lambda']:.1f} cm · core drift {b['D']:.2f} cm</small></h3>
      <p class="meta">Revealed by the spiral (insensitive in the 2D tissue): <strong>{ranges(revealed) or 'none'}</strong> ·
      hidden by the spiral (identifiable in the 2D tissue): <strong>{ranges(lost) or 'none'}</strong> ·
      insensitive in both: {ranges(both) or 'none'}{check_txt}</p>
      {''.join(cards)}
    </div>'''


BCL_LIST = [500, 600, 700, 800, 900, 1000, 1100, 1200]
BCL_REF = 1000
BCL_DRUGS = [('none', 'No drug'), ('cisapride', 'Cisapride'), ('sotalol', 'Sotalol'), ('mexiletine', 'Mexiletine'),
             ('chlorpromazine', 'Chlorpromazine'), ('terfenadine', 'Terfenadine')]


def s_short(S):
    """[1, 4, 6, 7, 8, 9, 10, 11, 12] -> '1, 4, 6–12' (plain text)."""
    return re.sub(r'</?sub>|v', '', ranges(S))


def bcl_table(key, level):
    """Rows = BCL, columns = APD90 and the 13 indices of one level ('0d' = isolated cell, 'own' = middle of the 1D tissue)."""
    res = {b: load(f'1d_{key}_bcl{b}{TAG}') for b in BCL_LIST}
    ref = res.get(BCL_REF)
    i_ref = [round(x, 2) for x in ref['spaces'][level][DELTA]['index']] if ref else None
    apd = 'apd_0d' if level == '0d' else 'apd_measured'
    rows = []
    for b in BCL_LIST:
        rr = res[b]
        if rr is None:
            rows.append(f'<tr class="pending-row"><th scope="row">{b} ms</th><td colspan="15">queued</td></tr>')
            continue
        idx = [round(x, 2) for x in rr['spaces'][level][DELTA]['index']]
        S = rr['spaces'][level][DELTA]['S']
        cells = ''.join(td_plain(v) if (b == BCL_REF or i_ref is None) else td_delta(v, r0).replace('vs 0D', f'vs BCL {BCL_REF}')
                        for v, r0 in zip(idx, i_ref or idx))
        cls = ' class="ref"' if b == BCL_REF else ''
        rows.append(f'<tr{cls}><th scope="row">{b} ms</th><td class="apd">{rr["baseline"][apd]["90"]:.0f}</td>{cells}'
                    f'<td class="sset">{s_short(S)}</td></tr>')
    head = '<th scope="col">BCL</th><th scope="col">APD<sub>90</sub><br><small>ms</small></th>' + ''.join(f'<th scope="col">{h}</th>' for h in COLS) + '<th scope="col">S</th>'
    return f'<div class="scroll"><table class="bcltab"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


n_bcl_done = sum(1 for k, _ in BCL_DRUGS for b in BCL_LIST if load(f'1d_{k}_bcl{b}{TAG}'))
VIZ_PARAMS = [('I', 'Na'), ('I', 'to'), ('I', 'CaL'), ('I', 'Ks'), ('I', 'pK'), ('I', 'NaK'), ('I', 'Kr'), ('I', 'NaCa'),
              ('I', 'K1'), ('I', 'bCa'), ('I', 'pCa'), ('I', 'bNa'), ('D', '')]


def bcl_viz_data():
    out = {'bcl': BCL_LIST, 'order': [k for k, _ in BCL_DRUGS], 'params': [{'base': a, 'sub': b} for a, b in VIZ_PARAMS], 'drugs': {}}
    for key, name in BCL_DRUGS:
        d = {'name': name, 'c': [], 't': [], 'apd_c': [], 'apd_t': []}
        for bcl in BCL_LIST:
            rr = load(f'1d_{key}_bcl{bcl}{TAG}')
            d['c'].append([round(x, 3) for x in rr['spaces']['0d'][DELTA]['index']] if rr else None)
            d['t'].append([round(x, 3) for x in rr['spaces']['own'][DELTA]['index']] if rr else None)
            d['apd_c'].append(rr['baseline']['apd_0d']['90'] if rr else None)
            d['apd_t'].append(rr['baseline']['apd_measured']['90'] if rr else None)
        out['drugs'][key] = d
    return json.dumps(out).replace('</', r'<\/')


BCL_JS = open(os.path.join(HERE, 'bcl_viz.js'), encoding='utf-8').read()
viz_legend = ('<div class="viz-legend"><span><i class="key s1"></i>single cell (0D)</span><span><i class="key s2"></i>1D tissue (middle)</span>'
              '<span><i class="bandkey"></i>index ≥ 0.5 in tissue but &lt; 0.5 in the single cell</span><span>x: BCL (ms) · y: identifiability index</span></div>')
bcl_blocks = ''.join(f'''<div class="sub"><h3>{html.escape(name)}{' <small>4 × C<sub>max</sub></small>' if key in CIPA else ''}</h3>
      <p class="meta"><strong>0D</strong> · isolated cell at the end of the 1D tissue</p>{bcl_table(key, '0d')}
      <p class="meta"><strong>1D</strong> · middle of the 1D tissue, own directions</p>{bcl_table(key, 'own')}</div>''' for key, name in BCL_DRUGS)
bcl_section = f'''
<section class="cond" id="bcl">
  <header class="cond-head">
    <h2>Pacing rate: 0D and 1D at BCL 500–1200 ms</h2>
    <p class="meta">Same protocol at every BCL (1000 s prepacing at that BCL, 20 beats, beat 21; activation window; own directions);
    {n_bcl_done} of {len(BCL_DRUGS) * len(BCL_LIST)} runs done. Colours: change of the index from BCL {BCL_REF} ms (grey row) at the same level;
    S lists the insensitive directions (δ = 0.25). BCL 400 does not fit the window [t<sub>act</sub> − 100, t<sub>act</sub> + 400] ms
    (it reaches the next beat).</p>
  </header>
  <div class="sub"><h3>I<sub>K1</sub> index against BCL<small>hover or focus a panel for the values</small></h3>
    {viz_legend}
    <div class="viz-grid viz-head" id="viz-ik1"></div>
    <p class="foot">In every drug the I<sub>K1</sub> direction is hidden at slow pacing and appears at fast pacing, first in tissue
    and only later in the single cell. In the shaded band it is hidden in the cell and revealed in tissue.</p></div>
  <div class="sub"><h3>All 13 parameters</h3>
    <div class="segbar" role="group" aria-label="Drug" id="viz-drugs"></div>
    {viz_legend}
    <div class="viz-grid" id="viz-all"></div>
    <p class="foot">D is 0 in the single cell by construction (no neighbours).</p></div>
  <details class="tables"><summary>Tables: every index, APD<sub>90</sub> and S at each BCL</summary>
  {bcl_blocks}
  </details>
</section>'''


spiral_section = f'''
<section class="cond" id="spiral">
  <header class="cond-head">
    <h2>Spiral wave</h2>
    <p class="meta">The singular directions of the paced 2D tissue, ε = ±0.5, applied to an S1S2 spiral on the same 2D tissue. Shown: the
    directions whose status differs between the 2D tissue and the spiral.</p>
  </header>
  {''.join(spiral_block(k, n) for k, n in COND if k not in SPIRAL_SKIP and (load_spiral(k) or spiral_done(k)))}
  <p class="pending">Queued: {', '.join(n for k, n in COND if k not in SPIRAL_SKIP and not load_spiral(k) and not spiral_done(k)) or 'none'}.</p>
</section>'''

h_section = '''
<section class="cond" id="h-def">
  <header class="cond-head">
    <h2>How H is computed</h2>
    <p class="meta">t = 0 is when the perturbation c<sub>k</sub> → c<sub>k</sub>(1 + εv<sub>ik</sub>) is switched on; before that the model is
    in its unperturbed steady state. Both H start after the same 20 perturbed beats at 1 Hz.</p>
  </header>
  <div class="scroll"><div class="tl">
    <div class="lane"><span class="lname">Paced 2D tissue</span>
      <div class="bar">
        <span class="seg pre" style="flex:2.2">1000 s prepacing, unperturbed</span>
        <span class="seg pert" style="flex:3">beats 1–20, perturbed (0–20 s)</span>
        <span class="seg meas" style="flex:1.2">beat 21 → H<br><small>20–21 s</small></span>
        <span class="seg gap" style="flex:2.6"></span>
      </div></div>
    <div class="lane"><span class="lname">Spiral</span>
      <div class="bar">
        <span class="seg pre" style="flex:2.2">1000 s single-cell steady state</span>
        <span class="seg pert" style="flex:3">beats 1–20, perturbed, whole 2D tissue at once (0–20 s)</span>
        <span class="seg tr" style="flex:1.2">S1, S2, transient<br><small>20–22 s</small></span>
        <span class="seg meas" style="flex:2.6">spiral → H<sub>2D</sub><br><small>22–28 s (2–8 s after S1)</small></span>
      </div></div>
  </div></div>
  <div class="hdefs">
    <div><h3>Paced 2D tissue: from the action potential</h3>
      <p class="formula">H = ‖V − V̄‖<sub>2</sub> / ‖V‖<sub>2</sub> + |ΔdV/dt<sub>max</sub>| / dV/dt<sub>max</sub> + Σ<sub>p=30,50,80</sub> |ΔAPD<sub>p</sub>| / APD<sub>p</sub></p>
      <p class="foot">V of the measured cell (middle of the 1D tissue, centre of the 2D tissue) in beat 21, window [t<sub>act</sub> − 100, t<sub>act</sub> + 400] ms
      around its own activation (−40 mV upstroke): V unperturbed, V̄ perturbed. Insensitive if max<sub>ε</sub> H &lt; 0.25.</p></div>
    <div><h3>Spiral: from the rotation, not the AP shape</h3>
      <p class="formula">H<sub>2D</sub> = |ΔT| / T + |Δλ| / λ + |Δd| / λ</p>
      <ul class="foot">
        <li><b>T</b>: median interval between activations at 9 points of one row (y = 20.4 cm), V every 0.2 ms, about 25 rotations × 9 points.</li>
        <li><b>λ</b>: distance between successive upstroke fronts (−40 mV) along 72 rays from the core, more than 2.5 cm from it,
        median over snapshots every 50 ms.</li>
        <li><b>d</b>: drift of the core, the distance between the mean tip position in the first fifth (22–23.2 s) and the last fifth (26.8–28 s);
        tip = −40 mV isoline ∩ ∂V/∂t = 0, every 0.4 ms.</li>
        <li>Insensitive if max<sub>ε</sub> H<sub>2D</sub> &lt; 0.15; breakup, termination or the tip reaching the boundary gives H<sub>2D</sub> = ∞.</li>
      </ul></div>
  </div>
</section>'''

STYLE = open(os.path.join(HERE, 'page_style.css'), encoding='utf-8').read()
svg = '''<figure class="fig geom" id="geometry">
    <figcaption><strong>Geometry.</strong> 1D tissue of 1024 cells and 2D tissue of 1024 × 1024 cells, 24 cm, no-flux edges.</figcaption>
    <div class="fig-card" style="background:var(--panel)"><svg viewBox="0 0 640 300" role="img" aria-label="Left: a 1D tissue with four isolated cells at its left end and the measured cell in the middle. Right: a square 2D tissue with two by two isolated cells in the lower-left corner and the measured cell in the centre.">
      <rect class="tissue" x="20" y="120" width="300" height="22"/>
      <rect class="patch" x="20" y="120" width="8" height="22"/>
      <circle class="main" cx="170" cy="131" r="6"/>
      <text x="170" y="108" text-anchor="middle">measured (middle, 12 cm)</text>
      <text x="20" y="170" class="m">4 isolated cells (stimulated)</text>
      <text x="320" y="170" text-anchor="end" class="m">1D tissue, 24 cm</text>
      <rect class="tissue" x="380" y="20" width="240" height="240"/>
      <path class="wave" d="M 380 180 A 80 80 0 0 0 460 260"/>
      <path class="wave" d="M 380 100 A 160 160 0 0 0 540 260"/>
      <rect class="patch" x="380" y="250" width="10" height="10"/>
      <circle class="main" cx="500" cy="140" r="6"/>
      <text x="500" y="125" text-anchor="middle">measured (centre)</text>
      <text x="372" y="262" text-anchor="end" class="m">2 × 2 isolated cells (stimulated)</text>
      <text x="620" y="285" text-anchor="end" class="m">2D tissue, 24 × 24 cm</text>
    </svg></div>
  </figure>'''

page = f'''<title>TP06 Tissue Identifiability</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>{STYLE}</style>
<main class="wrap">
  <header>
    <h1>TP06 identifiability index: 0D, 1D tissue, paced 2D tissue and spiral wave</h1>
    <p class="lede">The three conditions of <a href="https://doi.org/10.1063/1.5087629" target="_blank" rel="noopener">Jæger, Wall &amp; Tveito (Chaos 29, 073102, 2019)</a> and four CiPA drugs at
    4 × C<sub>max</sub> (Passini et al. 2017, Table S3), BCL = {BCL} ms, δ = 0.25.
    One setting for every level: window aligned to the local activation, currents every 0.04 ms, dV/dt<sub>max</sub> at the solver step,
    each geometry with its own singular directions (13 columns: 12 currents and the diffusion current). The spiral uses the directions of the
    paced 2D tissue.</p>
  </header>
  <p class="refline">Reference paper: K. H. Jæger, S. Wall, A. Tveito, “Detecting undetectables: Can conductances of action potential
  models be changed without appreciable change in the transmembrane potential?”, Chaos 29, 073102 (2019), © the authors, CC BY 4.0 ·
  <a href="https://doi.org/10.1063/1.5087629" target="_blank" rel="noopener">open at the publisher</a>
  <button type="button" id="ref-dl" class="linkbtn" hidden>· download the PDF</button></p>
  <div class="legend" aria-label="Legend">
    <span><i class="sw mis"></i>0D (original settings) differs from the paper (paper value below)</span>
    <span><i class="sw up1"></i><i class="sw up2"></i><i class="sw up3"></i>higher than 0D (unified)</span>
    <span><i class="sw dn1"></i><i class="sw dn2"></i><i class="sw dn3"></i>lower than 0D (unified)</span>
    <span>shade: change of 0.01–0.04 · 0.05–0.14 · 0.15 or more (signed change below the value)</span>
  </div>
  {''.join(sections)}
  {bcl_section}
  {h_section}
  {spiral_section}
  {svg}
  <div class="notes">
    <p>0D (original settings) is the validation against Table IV: stimulus window and currents every 0.2 ms, as in the paper.
    0D (unified) is the isolated cell at the end of the 1D tissue with the settings of all other rows; the 1D, 2D and spiral rows are
    coloured by their change from it. D is 0 in 0D by construction.</p>
    <p>Protocol: 1000 s prepacing of the tissue, 20 beats, beat 21 recorded; dt = 0.02 ms; ε = ±0.5; stimulus −40 A/F, 1 ms.</p>
    <p>Spiral: initial state the WebGL 1000 s single-cell steady state, then 20 beats at 1 Hz with the perturbation; S1 along the left
    edge and S2 in the lower-left quadrant inside the vulnerable window, both 1 ms; 8 s simulated; T, λ and the tip
    (−40 mV isoline ∩ ∂V/∂t = 0, every 0.4 ms) measured after 2 s. D is perturbed as the 13th multiplier.
    λ is the front-to-front distance; CV · T from the front displacement between snapshots agrees within 6 % but is
    quantised by the ~8-pixel displacement per 10 ms snapshot interval. Where the GPU tip test fires along the whole front (v<sub>1</sub>, ε = −0.5) the drift is taken
    from the phase singularities of the snapshots.</p>
  </div>
</main>
<script type="application/json" id="bcl-data">{bcl_viz_data()}</script>
<script>
{BCL_JS}
</script>
<script>
(async () => {{
  const btn = document.getElementById('ref-dl');
  const dl = await window.claude?.use?.('downloads').catch(() => null);
  if (!dl || !btn) return;                       // no save surface in this view: the publisher link stays
  btn.hidden = false;
  btn.addEventListener('click', async () => {{
    btn.disabled = true;
    try {{
      const r = await fetch('jaeger2019_chaos.pdf');
      if (!r.ok) throw {{ code: 'unavailable' }};
      await dl.save({{ filename: 'Jaeger2019_Chaos_Detecting_undetectables.pdf', data: await r.blob() }});
    }} catch (e) {{
      if (!e || !['declined', 'rate_limited'].includes(e.code)) btn.hidden = true;
    }} finally {{
      btn.disabled = false;
    }}
  }});
}})();
</script>
'''
open(OUT, 'w', encoding='utf-8').write(page)
print('written', OUT)
