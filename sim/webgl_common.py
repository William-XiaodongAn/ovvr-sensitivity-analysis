"""Recompute Table IV of Jaeger et al., Chaos 29, 073102 (2019) with the corrected WebGL apps.

For every drug:
  1. 2D-TNNP-pacing            : prepace 1000 s, 20 beats, record voltage + 12 currents
                                 from 100 ms before to 400 ms after the 21st stimulus
  2. SVD of the current matrix -> perturbed_currents.js
  3. 2D-TNNP-sensitivity-test  : prepace 1000 s once, then for an unperturbed control and
                                 every singular vector / epsilon in {-0.5, 0.5}: restore the
                                 prepaced state, 20 beats, record the voltage
  4. H (APD30/50/80, dV/dt_max, L2 norm), auxiliary space S (max H < 0.25), identifiability

The apps run in Chrome, driven over the DevTools protocol; they POST their CSV files back to
the local server started here (URL option ?save=post).

Usage:
    python webgl_common.py                    # all three drugs, full 1000 s prepacing
    python webgl_common.py --prepace 0 --drugs none   # quick smoke test
"""
import argparse
import json
import os
import pickle
import shutil
import socket
import subprocess
import tempfile
import threading
import time
import urllib.parse
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import numpy as np
from websockets.sync.client import connect

ROOT = os.path.dirname(os.path.abspath(__file__))
PACING_APP = '2D-TNNP-pacing'
SENS_APP = '2D-TNNP-sensitivity-test'
PACE_PERIOD = 1000
DT_RECORD = 0.2  # ms, one sample per comp1 + comp2 step
EPSILONS = ['-0.5', '0.5']
DELTA = 0.25

DRUGS = {'none': 'test3(none)', 'verapamil': 'test2(verapamil)', 'cisapride': 'test1(cisapride)'}
# CiPA training drugs found in drug_dict.pkl (Ondansetron is not in it), first data set of each,
# applied at CIPA_DOSE x the free Cmax (EFTPCmax); the paper's three definitions above keep dose 1
CIPA_DOSE = 4.0
CIPA = {'bepridil': 'Bepridil I', 'dofetilide': 'Dofetilide I', 'quinidine': 'Quinidine', 'sotalol': 'Sotalol I',
        'chlorpromazine': 'Chloropromazine I', 'cisapride_cipa': 'Cisapride I', 'terfenadine': 'Terfenadine I',
        'diltiazem': 'Diltiazem I', 'mexiletine': 'Mexiletine I', 'ranolazine': 'Ranolazine', 'verapamil_cipa': 'Verapamil I'}
DRUGS.update(CIPA)
DOSE = {key: (CIPA_DOSE if key in CIPA else 1.0) for key in DRUGS}
# Column order of the recorded currents == order of the C_* scale factors in the shaders
CURRENTS = ['INa', 'Ito', 'ICaL', 'IKs', 'IpK', 'INaK', 'IKr', 'INaCa', 'IK1', 'IbCa', 'IpCa', 'IbNa']
SCALE_FACTORS = ['C_Na', 'C_to', 'C_CaL', 'C_Ks', 'C_pK', 'C_NaK', 'C_Kr', 'C_NaCa', 'C_K1', 'C_bCa', 'C_pCa', 'C_bNa']
TABLE_ORDER = ['INa', 'Ito', 'ICaL', 'IKs', 'IpK', 'INaK', 'IKr', 'INaCa', 'IK1', 'IbCa', 'IpCa', 'IbNa']
PAPER_TABLE_IV = {
    'none':      [1.00, 0.95, 0.88, 0.83, 0.62, 0.32, 0.30, 0.18, 0.16, 0.06, 0.06, 0.02],
    'verapamil': [1.00, 0.98, 0.92, 0.85, 0.21, 0.35, 0.43, 0.16, 0.28, 0.10, 0.04, 0.03],
    'cisapride': [1.00, 0.95, 0.88, 0.87, 0.64, 0.32, 0.14, 0.14, 0.15, 0.05, 0.06, 0.02],
}


# ---------------------------------------------------------------------------
# Local server: serves the apps and receives the CSV files they POST
# ---------------------------------------------------------------------------
class Handler(SimpleHTTPRequestHandler):
    save_dir = None

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def do_POST(self):
        try:
            name = urllib.parse.unquote(self.path[len('/save/'):])
            body = self.rfile.read(int(self.headers['Content-Length']))
            with open(os.path.join(Handler.save_dir, os.path.basename(name)), 'wb') as f:
                f.write(body)
        except Exception:  # noqa: BLE001 - the page retries on a non-200 answer
            self.send_response(500)
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()

    def log_message(self, *args):
        pass


def free_port():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


# ---------------------------------------------------------------------------
# Chrome over the DevTools protocol
# ---------------------------------------------------------------------------
def find_chrome():
    for path in [
        os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe'),
        r'C:\Program Files\Google\Chrome\Application\chrome.exe',
        r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
        '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
        shutil.which('google-chrome') or '',
    ]:
        if path and os.path.exists(path):
            return path
    raise SystemExit('Chrome not found')


class Chrome:
    def __init__(self, headless=False, window_size=(1100, 650)):
        self.port = free_port()
        self.profile = tempfile.mkdtemp(prefix='tnnp_chrome_')
        args = [find_chrome(), f'--remote-debugging-port={self.port}', f'--user-data-dir={self.profile}',
                '--no-first-run', '--no-default-browser-check', '--disable-extensions',
                '--disable-background-timer-throttling', '--disable-renderer-backgrounding',
                '--disable-backgrounding-occluded-windows', '--ignore-gpu-blocklist',
                f'--window-size={window_size[0]},{window_size[1]}', 'about:blank']
        if headless:
            args.insert(1, '--headless=new')
        self.proc = subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                targets = json.load(urllib.request.urlopen(f'http://127.0.0.1:{self.port}/json'))
                page = next(t for t in targets if t['type'] == 'page')
                break
            except Exception:  # noqa: BLE001 - Chrome still starting
                time.sleep(0.2)
        else:
            raise RuntimeError('could not connect to Chrome')
        self.ws = connect(page['webSocketDebuggerUrl'], max_size=None, open_timeout=30)
        self.msg_id = 0

    CALL_TIMEOUT = 900    # s; a hung renderer otherwise blocks recv() forever (seen once: 19 h in a 1D tissue prepace)

    def call(self, method, **params):
        self.msg_id += 1
        self.ws.send(json.dumps({'id': self.msg_id, 'method': method, 'params': params}))
        t_end = time.time() + self.CALL_TIMEOUT
        while True:
            try:
                msg = json.loads(self.ws.recv(timeout=max(1.0, t_end - time.time())))
            except TimeoutError:
                try:
                    self.close()
                except Exception:  # noqa: BLE001 - the page is gone anyway
                    pass
                raise RuntimeError(f'DevTools {method}: no answer in {self.CALL_TIMEOUT} s, Chrome closed') from None
            if msg.get('id') == self.msg_id:
                if 'error' in msg:
                    raise RuntimeError(msg['error'])
                return msg.get('result', {})

    def eval(self, expression):
        result = self.call('Runtime.evaluate', expression=expression, returnByValue=True)
        return result.get('result', {}).get('value')

    def window_open(self):
        """Is a page of this browser still open (the user has not closed the window)?"""
        if self.proc.poll() is not None:
            return False
        try:
            targets = json.load(urllib.request.urlopen(f'http://127.0.0.1:{self.port}/json', timeout=5))
        except Exception:                                  # noqa: BLE001 - the browser is gone
            return False
        return any(t.get('type') == 'page' for t in targets)

    def close(self):
        try:
            self.ws.close()
        finally:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                pass
            kill_profile_processes(self.profile)    # Chrome's own processes can outlive self.proc
            shutil.rmtree(self.profile, ignore_errors=True)


def kill_profile_processes(profile):
    """Stop every chrome.exe started with this --user-data-dir (Windows)."""
    if os.name != 'nt':
        return
    ps = ("Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | "
          f"Where-Object {{ $_.CommandLine -like '*{profile}*' }} | "
          "ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }")
    try:
        subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, timeout=120)
    except (OSError, subprocess.SubprocessError):
        pass


WEBGL_RENDERER = """(() => { const gl = document.createElement('canvas').getContext('webgl2');
  const ext = gl.getExtension('WEBGL_debug_renderer_info');
  return ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER); })()"""


def run_app(chrome, server_port, app, prepace, label, dt=0.1):
    url = f'http://127.0.0.1:{server_port}/{app}/index.html?save=post&prepace={int(round(prepace))}&dt={dt}'
    chrome.call('Page.navigate', url=url)
    for _ in range(300):
        if chrome.eval("typeof document.env !== 'undefined' && typeof document.env.render === 'function'"):
            break
        time.sleep(0.2)
    else:
        raise RuntimeError(f'{app} did not load')
    print(f'  [{label}] WebGL renderer: {chrome.eval(WEBGL_RENDERER)}', flush=True)
    config = chrome.eval('window.simConfig')
    print(f'  [{label}] protocol: {config}', flush=True)
    if config['prepace_time'] != round(prepace):
        raise RuntimeError(f'app read prepace_time={config["prepace_time"]}, expected {prepace}')
    if abs(config['dt'] - dt) > 1e-12 or abs(config['record_every'] * config['time_step'] - DT_RECORD) > 1e-9:
        raise RuntimeError(f'app read dt={config["dt"]}, record_every={config["record_every"]}; expected dt={dt}')
    chrome.eval('document.env.running = true')
    t0, last = time.time(), None
    while True:
        status = chrome.eval('window.simStatus')
        if status != last:
            print(f'  [{label}] {time.time() - t0:7.0f} s  {status}', flush=True)
            last = status
        if status == 'done':
            return time.time() - t0
        time.sleep(2)


# ---------------------------------------------------------------------------
# Files
# ---------------------------------------------------------------------------
def drug_data(drug_dict, key):
    """drug_data.js content of a drug key: IC50/Hill data, EFTPCmax scaled by DOSE[key]."""
    drug_name = DRUGS[key]
    data = dict(drug_dict[drug_name])
    data['drug_name'] = drug_name
    data['EFTPCmax'] = data['EFTPCmax'] * DOSE[key]
    data['dose_x_cmax'] = DOSE[key]
    for channel in ['INa', 'IKr', 'ICaL', 'INaL', 'IKs', 'Ito', 'IK1']:
        data.setdefault(channel, {'IC50': 0.0, 'h': 1.0})
    return data


def write_drug_data(drug_dict, key):
    data = drug_data(drug_dict, key)
    for app in (PACING_APP, SENS_APP):
        with open(os.path.join(ROOT, app, 'drug_data.js'), 'w') as f:
            f.write('const drugData = ' + json.dumps(data, indent=4) + ';')


def write_perturbed_currents(V, drug_name):
    perturbed = {str(i): {eps: [1.0 + float(eps) * v for v in V[i]] for eps in EPSILONS} for i in range(len(V))}
    with open(os.path.join(ROOT, SENS_APP, 'perturbed_currents.js'), 'w') as f:
        f.write(f'const pacePeriod = {PACE_PERIOD};\n')
        f.write(f'const perturbed_currents_name = {json.dumps(SCALE_FACTORS)};\n')
        f.write(f'const drug_name = "{drug_name}";\n')
        f.write(f'const perturbed_currents = {json.dumps(perturbed, indent=4)};')


def read_baseline(path):
    with open(path) as f:
        f.readline()  # header: voltage;INa,Ito,ICaL,IKs;IpK, INaK, IKr, INaCa;IK1, IbCa, IpCa, IbNa
        rows = [[float(x) for part in line.strip().split(';') if part for x in part.split(',')]
                for line in f if line.strip()]
    rows = np.array(rows)
    return rows[:, 0], rows[:, 1:1 + len(CURRENTS)]


def read_voltage(path):
    with open(path) as f:
        return np.array([float(line.strip().strip(';')) for line in f if line.strip()])


# ---------------------------------------------------------------------------
# Measure H, eqs. (25)-(30), as in the authors' cost_terms.m / compute_APD.m
# ---------------------------------------------------------------------------
def compute_apd(V, T, factor):
    i_half = np.argmin(np.abs(T - T.max() / 2))
    i_max = np.argmax(V[:i_half + 1])
    th = V.min() + (1 - factor / 100) * (V[i_max] - V.min())
    t_start = 0.0
    for n in range(min(i_max, len(T) - 1)):
        if V[n + 1] > th and V[n] < th:
            t_start = T[n] + (T[n + 1] - T[n]) * (th - V[n]) / (V[n + 1] - V[n])
            break
    t_end = np.inf
    for n in range(max(1, i_max), len(T)):
        if V[n - 1] > th and V[n] < th:
            t_end = T[n] + (T[n - 1] - T[n]) * (th - V[n]) / (V[n - 1] - V[n])
            break
    return t_end - t_start


def measure_H(T, v, v_bar):
    dvdt = lambda x: np.max(np.diff(x) / np.diff(T))
    H = np.linalg.norm(v - v_bar) / np.linalg.norm(v)
    H += abs(dvdt(v) - dvdt(v_bar)) / abs(dvdt(v))
    for factor in (30, 50, 80):
        apd, apd_bar = compute_apd(v, T, factor), compute_apd(v_bar, T, factor)
        H += abs(apd - apd_bar) / abs(apd) if np.isfinite(apd_bar) else np.inf
    return H


def identifiability(V, null_space):
    index = {}
    for k, name in enumerate(CURRENTS):
        e = np.zeros(len(CURRENTS))
        e[k] = 1.0
        Pe = sum((V[j][k] * V[j] for j in null_space), np.zeros(len(CURRENTS)))
        index[name] = float(np.linalg.norm(e - Pe))
    return index


# ---------------------------------------------------------------------------
def run_drug(key, drug_dict, chrome, server_port, prepace, dt=0.1):
    drug_name = DRUGS[key]
    out = os.path.join(ROOT, 'data', key)
    os.makedirs(out, exist_ok=True)
    Handler.save_dir = out
    print(f'\n=== {key}: {drug_name} ===', flush=True)

    write_drug_data(drug_dict, key)
    baseline_file = os.path.join(out, f'voltage_TNNP_pacingPeriod_{PACE_PERIOD}_{drug_name}.csv')
    run_app(chrome, server_port, PACING_APP, prepace, f'{key} baseline', dt)
    v, A = read_baseline(wait_for(baseline_file))
    T = np.arange(len(v)) * DT_RECORD
    _, S, V = np.linalg.svd(A, full_matrices=False)

    write_perturbed_currents(V, drug_name)
    run_app(chrome, server_port, SENS_APP, prepace, f'{key} perturbations', dt)
    voltage_file = lambda run: os.path.join(out, f'voltage_{run}_pacingPeriod_{PACE_PERIOD}_drug_name_{drug_name}.csv')

    H_control = measure_H(T, v, read_voltage(wait_for(voltage_file('control'))))
    H = np.zeros((len(CURRENTS), len(EPSILONS)))
    for i in range(len(CURRENTS)):
        for j, eps in enumerate(EPSILONS):
            H[i, j] = measure_H(T, v, read_voltage(wait_for(voltage_file(f'vector{i}_epsilon_{eps}'))))
    null_space = [i for i in range(len(CURRENTS)) if H[i].max() < DELTA]
    index = identifiability(V, null_space)
    print(f'  H(control) = {H_control:.2e}  (must be ~0)')
    print(f'  max H per singular vector: {np.round(H.max(axis=1), 3).tolist()}')
    print(f'  auxiliary space S: {null_space}')
    result = {'drug': drug_name, 'dose_x_cmax': DOSE[key], 'samples': len(v), 'singular_values': S.tolist(), 'H': H.tolist(),
              'H_control': H_control, 'S': null_space, 'identifiability': index}
    per_drug = os.path.join(ROOT, 'results', 'identifiability_0d')        # one file per drug and dt
    os.makedirs(per_drug, exist_ok=True)
    with open(os.path.join(per_drug, f'{key}_dt{dt:g}.json'), 'w') as f:
        json.dump(result, f, indent=1)
    return result


def wait_for(path, timeout=60):
    for _ in range(int(timeout / 0.5)):
        if os.path.exists(path) and os.path.getsize(path) > 0:
            return path
        time.sleep(0.5)
    raise FileNotFoundError(path)


def report(results, prepace, dt=0.1):
    keys = [k for k in ('none', 'verapamil', 'cisapride') if k in results]
    header = '| Current | ' + ' | '.join(f'{k} paper | {k} WebGL' for k in keys) + ' |'
    lines = [header, '|' + '---|' * (1 + 2 * len(keys))]
    for n, name in enumerate(TABLE_ORDER):
        cells = []
        for k in keys:
            paper, webgl = PAPER_TABLE_IV[k][n], results[k]['identifiability'][name]
            cells += [f'{paper:.2f}', f'{webgl:.2f}' + ('' if abs(round(webgl, 2) - paper) < 0.005 else ' *')]
        lines.append(f'| {name} | ' + ' | '.join(cells) + ' |')
    table = '\n'.join(lines)
    print('\n' + table + '\n(* = differs from the paper at 2 decimals)')

    os.makedirs(os.path.join(ROOT, 'results'), exist_ok=True)
    tag = ('' if prepace == 1e6 else f'_prepace{prepace:g}ms') + f'_dt{dt:g}'
    with open(os.path.join(ROOT, 'results', f'identifiability_table{tag}.md'), 'w') as f:
        f.write(table + '\n')
    with open(os.path.join(ROOT, 'results', f'identifiability_results{tag}.json'), 'w') as f:
        json.dump(results, f, indent=1)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--drugs', default='none,verapamil,cisapride')
    parser.add_argument('--prepace', type=float, default=1e6, help='prepacing time in ms (paper: 1000 s)')
    parser.add_argument('--dt', type=float, default=0.1, help='solver step in ms (0.02 reproduces the paper to 2 decimals)')
    parser.add_argument('--headless', action='store_true')
    args = parser.parse_args()

    with open(os.path.join(ROOT, 'drug_dict.pkl'), 'rb') as f:
        drug_dict = pickle.load(f)
    server = ThreadingHTTPServer(('127.0.0.1', free_port()), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    chrome = Chrome(headless=args.headless)
    results = {}
    try:
        for key in args.drugs.split(','):
            results[key] = run_drug(key, drug_dict, chrome, server.server_address[1], args.prepace, args.dt)
    finally:
        chrome.close()
        server.shutdown()
    report(results, args.prepace, args.dt)


if __name__ == '__main__':
    main()
