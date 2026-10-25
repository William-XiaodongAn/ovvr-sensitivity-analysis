// Identifiability index vs BCL: small multiples, isolated cell (0D) vs tissue (1D), crosshair tooltip.
// Data: <script type="application/json" id="bcl-data"> written by make_tissue_page.py.
(() => {
  const dataEl = document.getElementById('bcl-data');
  if (!dataEl) return;
  const D = JSON.parse(dataEl.textContent);
  const NS = 'http://www.w3.org/2000/svg';
  const LEVELS = [
    { key: 'c', name: 'isolated cell (0D)', cls: 's1' },
    { key: 't', name: 'tissue (1D cable)', cls: 's2' },
  ];
  const H = 156, M = { l: 30, r: 12, t: 10, b: 26 };
  const X0 = D.bcl[0], X1 = D.bcl[D.bcl.length - 1];

  const tip = document.createElement('div');
  tip.className = 'viz-tip';
  tip.hidden = true;
  document.body.appendChild(tip);

  function paramLabel(node, p) {
    node.append(p.base);
    if (p.sub) {
      const s = document.createElement('sub');
      s.textContent = p.sub;
      node.append(s);
    }
  }

  function svgEl(name, attrs, parent) {
    const e = document.createElementNS(NS, name);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
    if (parent) parent.appendChild(e);
    return e;
  }

  // shaded BCLs: the index is >= 0.5 in tissue but < 0.5 in the isolated cell
  const tissueOnly = (s) => D.bcl.filter((b, i) => s.t[i] != null && s.c[i] != null && s.t[i] >= 0.5 && s.c[i] < 0.5);

  function panel(host, spec) {
    const fig = document.createElement('figure');
    fig.className = 'viz-panel';
    const cap = document.createElement('figcaption');
    spec.title(cap);
    fig.appendChild(cap);
    const svg = svgEl('svg', { role: 'img', tabindex: '0' });
    fig.appendChild(svg);
    host.appendChild(fig);
    let W = 0, cur = -1;

    const x = (v) => M.l + (v - X0) / (X1 - X0) * (W - M.l - M.r);
    const y = (v) => M.t + (1 - v) * (H - M.t - M.b);

    function draw() {
      W = Math.max(180, Math.round(fig.clientWidth));
      svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
      svg.setAttribute('width', W);
      svg.setAttribute('height', H);
      svg.replaceChildren();
      const s = spec.series();
      const band = tissueOnly(s);
      for (const b of band) {
        const xa = x(Math.max(X0, b - 50)), xb = x(Math.min(X1, b + 50));
        svgEl('rect', { x: xa, y: M.t, width: xb - xa, height: H - M.t - M.b, class: 'band' }, svg);
      }
      for (const g of [0, 0.5, 1]) {
        svgEl('line', { x1: M.l, x2: W - M.r, y1: y(g), y2: y(g), class: g === 0 ? 'axis' : 'grid' }, svg);
        const t = svgEl('text', { x: M.l - 6, y: y(g) + 4, 'text-anchor': 'end', class: 'tick' }, svg);
        t.textContent = g === 0.5 ? '0.5' : String(g);
      }
      for (const b of D.bcl) {
        if (b % 200 !== 0) continue;
        const t = svgEl('text', { x: x(b), y: H - 8, 'text-anchor': 'middle', class: 'tick' }, svg);
        t.textContent = String(b);
      }
      const cross = svgEl('line', { y1: M.t, y2: H - M.b, class: 'cross', visibility: 'hidden' }, svg);
      for (const L of LEVELS) {
        const pts = D.bcl.map((b, i) => [b, s[L.key][i]]).filter((p) => p[1] != null);
        if (pts.length > 1) {
          svgEl('path', { d: pts.map((p, i) => `${i ? 'L' : 'M'}${x(p[0]).toFixed(1)},${y(p[1]).toFixed(1)}`).join(''),
                          class: `ln ${L.cls}` }, svg);
        }
        for (const p of pts) svgEl('circle', { cx: x(p[0]), cy: y(p[1]), r: 4, class: `dot ${L.cls}` }, svg);
      }
      svg._cross = cross;
      const first = (L) => s[L.key].find((v) => v != null), last = (L) => [...s[L.key]].reverse().find((v) => v != null);
      svg.setAttribute('aria-label', `${spec.plain}, index against BCL ${X0} to ${X1} ms: ` +
        LEVELS.map((L) => `${L.name} ${fmt(first(L))} at ${X0} ms, ${fmt(last(L))} at ${X1} ms`).join('; ') +
        (band.length ? `; tissue only at ${band.join(', ')} ms` : ''));
      if (cur >= 0) show(cur);
    }

    const fmt = (v) => (v == null ? 'not run' : v.toFixed(2));

    function show(i, ev) {
      cur = i;
      const s = spec.series();
      const b = D.bcl[i];
      svg._cross.setAttribute('x1', x(b));
      svg._cross.setAttribute('x2', x(b));
      svg._cross.setAttribute('visibility', 'visible');
      tip.replaceChildren();
      const h = document.createElement('div');
      h.className = 'tip-h';
      h.append(`BCL ${b} ms · `);
      spec.title(h);
      tip.appendChild(h);
      for (const L of LEVELS) {
        const row = document.createElement('div');
        row.className = 'tip-r';
        const k = document.createElement('span');
        k.className = `key ${L.cls}`;
        const v = document.createElement('strong');
        v.textContent = fmt(s[L.key][i]);
        const n = document.createElement('span');
        n.textContent = L.name;
        row.append(k, v, n);
        tip.appendChild(row);
      }
      const a = spec.apd ? spec.apd(i) : null;
      if (a) {
        const r = document.createElement('div');
        r.className = 'tip-n';
        r.textContent = a;
        tip.appendChild(r);
      }
      tip.hidden = false;
      const box = svg.getBoundingClientRect();
      const px = ev ? ev.clientX : box.left + x(b);
      const py = ev ? ev.clientY : box.top + M.t;
      const tw = tip.offsetWidth, th = tip.offsetHeight;
      let left = px + 14, top = py - th - 10;
      if (left + tw > window.innerWidth - 8) left = px - tw - 14;
      if (top < 8) top = py + 16;
      tip.style.left = `${Math.max(8, left)}px`;
      tip.style.top = `${Math.max(8, top)}px`;
    }

    function hide() {
      cur = -1;
      tip.hidden = true;
      if (svg._cross) svg._cross.setAttribute('visibility', 'hidden');
    }

    const nearest = (clientX) => {
      const r = svg.getBoundingClientRect();
      const v = X0 + (clientX - r.left - M.l) / (W - M.l - M.r) * (X1 - X0);
      let best = 0;
      D.bcl.forEach((b, i) => { if (Math.abs(b - v) < Math.abs(D.bcl[best] - v)) best = i; });
      return best;
    };
    svg.addEventListener('pointermove', (ev) => show(nearest(ev.clientX), ev));
    svg.addEventListener('pointerleave', hide);
    svg.addEventListener('blur', hide);
    svg.addEventListener('focus', () => show(cur >= 0 ? cur : D.bcl.indexOf(1000)));
    svg.addEventListener('keydown', (ev) => {
      if (ev.key !== 'ArrowLeft' && ev.key !== 'ArrowRight') return;
      ev.preventDefault();
      const i = cur < 0 ? D.bcl.indexOf(1000) : cur + (ev.key === 'ArrowRight' ? 1 : -1);
      show(Math.max(0, Math.min(D.bcl.length - 1, i)));
    });
    let raf = 0;
    new ResizeObserver(() => { cancelAnimationFrame(raf); raf = requestAnimationFrame(draw); }).observe(fig);
    return { draw };
  }

  const series = (drug, p) => ({ c: D.drugs[drug].c.map((r) => (r ? r[p] : null)), t: D.drugs[drug].t.map((r) => (r ? r[p] : null)) });
  const apdText = (drug) => (i) => {
    const d = D.drugs[drug];
    return d.apd_c[i] == null ? null : `APD90 ${Math.round(d.apd_c[i])} ms (cell) · ${Math.round(d.apd_t[i])} ms (tissue)`;
  };

  // headline: the I_K1 index for every drug
  const head = document.getElementById('viz-ik1');
  if (head) {
    const p = D.params.findIndex((q) => q.base === 'I' && q.sub === 'K1');
    for (const drug of D.order) {
      panel(head, {
        title: (n) => n.append(D.drugs[drug].name),
        plain: `${D.drugs[drug].name}, I_K1`,
        series: () => series(drug, p),
        apd: apdText(drug),
      });
    }
  }

  // explorer: every parameter for one drug
  const grid = document.getElementById('viz-all');
  const bar = document.getElementById('viz-drugs');
  if (grid && bar) {
    let drug = D.order[0];
    try { const s = localStorage.getItem('bcl-viz-drug'); if (s && D.drugs[s]) drug = s; } catch (e) { /* storage unavailable */ }
    const panels = [];
    const buttons = D.order.map((k) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.textContent = D.drugs[k].name;
      btn.addEventListener('click', () => {
        drug = k;
        try { localStorage.setItem('bcl-viz-drug', k); } catch (e) { /* storage unavailable */ }
        sync();
      });
      bar.appendChild(btn);
      return [k, btn];
    });
    const sync = () => {
      for (const [k, b] of buttons) b.setAttribute('aria-pressed', String(k === drug));
      panels.forEach((pn) => pn.draw());
    };
    D.params.forEach((q, p) => {
      panels.push(panel(grid, {
        title: (n) => paramLabel(n, q),
        plain: q.sub ? `${q.base}_${q.sub}` : q.base,
        series: () => series(drug, p),
        apd: (i) => apdText(drug)(i),
      }));
    });
    sync();
  }
})();
