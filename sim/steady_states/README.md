# Steady states

The state every run starts from: the TP06 model with the drug, paced for 1000 s without perturbation.

| File | What | Made by |
|---|---|---|
| `1d_<drug>_bcl<BCL>_L24.npz` | 1D tissue, 1024 cells (24 cm); cells 0–3 are the isolated single cells (0D) | `run_tissue.py --geometry 1d --state-only`: 1000 s pacing at the BCL from cells 0–3 |
| `2d_<drug>_bcl1000_L24.npz` | paced 2D tissue, 1024 × 1024 cells | not made in advance; a 2D run saves its own (80 MB, not in git) |
| `spiral_<drug>.json` | one cell at BCL 1000; copied to every cell of the 2D tissue before S1 | `run_spiral.py`: 1000 s pacing of a uniform 16 × 16 grid |

- Drugs: `none`, `cisapride` (c_Kr = 0.5), `sotalol`, `mexiletine`, `chlorpromazine`, `terfenadine` (IC50 and Hill of
  Passini et al. 2017 at 4 × EFTPC_max). BCL 500–1200 ms in steps of 100 (1D), 1000 ms (2D, spiral).
- Numerics: dt = 0.02 ms, D = 0.001 cm²/ms (effective 0.00133 with the 9-point stencil of the apps), 1 ms stimuli. `meta` in each file lists drug, BCL, numerics and block factors.
- `run_tissue.py` loads the matching file (its own tag, else `_L24` with the same drug, BCL and numerics) instead of
  prepacing (`--no-state` prepaces anyway); otherwise it prepaces and saves `<tag>.npz`.
- Reproducibility: with one simulation on the GPU at a time a run is bit-reproducible, and a loaded state gives the
  same bits as prepacing. Simulations sharing the GPU differ by ~0.001 mV. The 48 1D states were made 12 at a time
  (`make_steady_states.py`); their control beats differ from those of the paper's runs by ≤ 0.008 mV (H ≤ 7·10⁻⁵).

Read a state:

```python
import json, numpy as np
z = np.load('1d_none_bcl1000_L24.npz')
meta = json.loads(str(z['meta']))
V = z['vrnk'][0, :, 0]                 # V of the 1024 cells (mV); shape of each texture (height, width, 4)
```

Channels of the five textures (`spiral_*.json`: the same, as `u_vrnk` … for one cell):

| texture | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| vrnk | V (mV) | R̄ | Na_i − 9 (mM) | K_i − 136 (mM) |
| cssr | Ca_i (mM) | Ca_ss (mM) | Ca_SR (mM) | I_CaL + I_pCa + I_bCa (output only) |
| mhjx | m | h | j | x_s |
| dfff | d | f | f2 | f_cass |
| rsxr | r | s | x_r1 | x_r2 |
