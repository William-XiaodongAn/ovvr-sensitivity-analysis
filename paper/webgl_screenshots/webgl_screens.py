"""Screenshots of the WebGL simulations for the geometry figure (no drug).

    python webgl_screens.py <TNNP/WebGL> <demo dir> <out dir> [which ...]

which: cell, 1D tissue, 2D tissue, spiral (default all). Each is a real run of the WebGL app, drawn by its own ComputeGL
display, captured with the DevTools screenshot of the canvas.
"""
import base64
import functools
import json
import os
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

SRC, DEMO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
WHICH = sys.argv[4:] or ['cell', 'tissue1d', 'tissue2d', 'spiral']
sys.path.insert(0, SRC)
import webgl_common as r  # noqa: E402

os.makedirs(OUT, exist_ok=True)


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = ThreadingHTTPServer(('127.0.0.1', r.free_port()), functools.partial(Quiet, directory=DEMO))
threading.Thread(target=server.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{server.server_address[1]}'


def shot(chrome, canvas, path):
    rect = chrome.eval(f"JSON.stringify(document.getElementById('{canvas}').getBoundingClientRect())")
    b = json.loads(rect)
    res = chrome.call('Page.captureScreenshot', format='png', captureBeyondViewport=True,
                      clip={'x': b['x'], 'y': b['y'], 'width': b['width'], 'height': b['height'], 'scale': 1})
    open(path, 'wb').write(base64.b64decode(res['data']))
    print('  saved', path, f"{b['width']:.0f}x{b['height']:.0f}", flush=True)


def wait(chrome, expr, timeout=1800, every=0.5):
    t0 = time.time()
    while time.time() - t0 < timeout:
        v = chrome.eval(expr)
        if v:
            return v
        time.sleep(every)
    raise TimeoutError(expr)


def paced(app, query, canvas, path, wait_s=600):
    chrome = r.Chrome(headless=True)
    try:
        chrome.call('Page.enable')
        chrome.call('Page.navigate', url=f'{BASE}/{app}/index.html?{query}')
        wait(chrome, "typeof window.tissue !== 'undefined' && window.tissue.status === 'stopped'", timeout=wait_s)
        time.sleep(1.0)                                   # a few more frames drawn after the stop
        shot(chrome, canvas, path)
    finally:
        chrome.close()


if 'cell' in WHICH:      # V of an isolated (0D) cell at the end of the 1D tissue, ComputeGL signal plot
    paced('1D-TNNP-tissue', 'view&probe&n=1024&zero=4&bcl=1000&prepace=3000&stop=2450&px=0.0015&py=0.5&tw=500&cw=1024&ch=48&spf=50',
          'canvas_2', os.path.join(OUT, 'webgl_0d_cell.png'))
if 'tissue1d' in WHICH:     # the 1D tissue 150 ms after the stimulus
    paced('1D-TNNP-tissue', 'view&n=1024&zero=4&bcl=1000&prepace=3000&stop=2150&cw=1024&ch=64&spf=50',
          'canvas_1', os.path.join(OUT, 'webgl_1d_tissue.png'))
if 'tissue2d' in WHICH:     # the paced 2D tissue 200 ms after the corner stimulus
    paced('2D-TNNP-tissue', 'view&n=1024&zero=2&patch=corner&bcl=1000&prepace=3000&stop=2200&cw=1024&ch=1024&spf=50',
          'canvas_1', os.path.join(OUT, 'webgl_2d_tissue.png'))
if 'spiral' in WHICH:    # the spiral 6 s after S1, with the GPU tip trajectory
    chrome = r.Chrome(headless=True)
    try:
        chrome.call('Page.enable')
        chrome.call('Page.navigate', url=f'{BASE}/2D-TNNP-spiral/index.html?view=none_v2d&size=1024&ds=24&snap=512'
                                         '&dt=0.02&s1dur=1&s2dur=1&spf=500&tip=-40')
        wait(chrome, r"""(() => { const m = /spiral .* ([0-9.]+) s$/.exec(window.simStatus || '');
                                  return m && parseFloat(m[1]) >= 6.0; })()""", timeout=3600, every=1.0)
        shot(chrome, 'canvas_1', os.path.join(OUT, 'webgl_2d_spiral.png'))
    finally:
        chrome.close()
server.shutdown()
