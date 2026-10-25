"""Two more WebGL frames for Fig. 3: the 1D tissue and the 2D tissue 1.2 ms after the stimulus onset (only the isolated cells
are depolarised). Same demo apps and server as webgl_screens.py.

    python webgl_screens_stim.py <TNNP/WebGL> <demo dir> <out dir>
"""
import os
import sys

sys.argv = sys.argv[:4] + ['none']                 # load webgl_screens.py without running its default captures
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'webgl_screens.py'), encoding='utf-8').read()
exec(compile(src.replace("server.shutdown()\n", ""), 'webgl_screens.py', 'exec'))

paced('1D-TNNP-tissue', 'view&n=1024&zero=4&bcl=1000&prepace=3000&stop=2001.2&cw=1024&ch=64&spf=5',
      'canvas_1', os.path.join(OUT, 'webgl_1d_tissue_stim.png'))
paced('2D-TNNP-tissue', 'view&n=1024&zero=2&patch=corner&bcl=1000&prepace=3000&stop=2001.2&cw=1024&ch=1024&spf=5',
      'canvas_1', os.path.join(OUT, 'webgl_2d_tissue_stim.png'))
server.shutdown()
