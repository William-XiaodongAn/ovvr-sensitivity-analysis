"""Make the steady states of the paper (steady_states/<tag>.npz) with several browsers in parallel.

    python make_steady_states.py                                    # 1D tissue: 6 conditions x BCL 500-1200
    python make_steady_states.py --geometry 2d --bcls 1000 --workers 3
    python make_steady_states.py --check                            # also one control beat each (data/tissue/<tag>/state_check*)

Each worker drives its own copy of the app (sim/_work/w<k>/), so the drug files of parallel runs do not collide.
States that exist are skipped (with --check they are loaded and checked); a crashed run is retried.
Simulations sharing the GPU are not bit-reproducible (differences ~0.001 mV); --workers 1 gives bit-exact states.
"""
import argparse
import os
import queue
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
CONDS = ['none', 'cisapride', 'sotalol', 'mexiletine', 'chlorpromazine', 'terfenadine']
APPS = {'1d': '1D-TNNP-tissue', '2d': '2D-TNNP-tissue'}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--geometry', choices=('1d', '2d'), default='1d')
    p.add_argument('--drugs', default=','.join(CONDS))
    p.add_argument('--bcls', default='500,600,700,800,900,1000,1100,1200')
    p.add_argument('--tag', default='_L24')
    p.add_argument('--workers', type=int, default=6)
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    jobs = [(d, b) for d in a.drugs.split(',') for b in a.bcls.split(',')
            if a.check or not os.path.exists(os.path.join(HERE, 'steady_states', f'{a.geometry}_{d}_bcl{b}{a.tag}.npz'))]
    print(f'{len(jobs)} steady states to make, {a.workers} at a time', flush=True)
    app = APPS[a.geometry]
    free = queue.Queue()
    for k in range(min(a.workers, len(jobs))):
        dst = os.path.join(HERE, '_work', f'w{k}', app)
        shutil.rmtree(dst, ignore_errors=True)
        shutil.copytree(os.path.join(HERE, app), dst, ignore=shutil.ignore_patterns('drug_data.js'))
        free.put(k)

    def run(job):
        d, b = job
        k = free.get()
        try:
            log = os.path.join(HERE, '_work', f'{a.geometry}_{d}_bcl{b}{a.tag}.log')
            cmd = [sys.executable, '-B', 'run_tissue.py', '--geometry', a.geometry, '--drugs', d, '--bcl', b,
                   '--tag', a.tag, '--state-only', '--headless', '--app', f'_work/w{k}/{app}']
            cmd += ['--check-control'] if a.check else []
            for _ in range(4):                       # the local Python crashes now and then: retry
                with open(log, 'a') as f:
                    rc = subprocess.run(cmd, cwd=HERE, stdout=f, stderr=subprocess.STDOUT).returncode
                if rc == 0:
                    break
            print(f"{time.strftime('%m-%d %H:%M')}  {a.geometry} {d} BCL {b}: {'done' if rc == 0 else f'FAILED (exit {rc}), see {log}'}",
                  flush=True)
        finally:
            free.put(k)

    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(run, jobs))


if __name__ == '__main__':
    main()
