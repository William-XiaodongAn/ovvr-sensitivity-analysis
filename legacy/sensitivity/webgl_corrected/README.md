# Corrected WebGL replication of Table IV (Jæger et al., Chaos 29, 073102, 2019)

Copied from `drug_effect/more_drugs/2D-TNNP-pacing-general` and `2D-TNNP-sensitivity-test`,
with seven fixes so the protocol and the model match the paper (Sec. II G) and the authors' MATLAB
code (`SVD_tT`, CellML TP06 epi):

| | before | now | effect if missing |
|---|---|---|---|
| 1. recording window | 100 ms before → **500 ms** after the stimulus | 100 ms before → **400 ms** after (MATLAB `Tstop = 500`, `t_stim = 100`) | IKr +0.04, IK1 −0.03, INaCa +0.01 (no drug) |
| 2. drug initial conditions | default state + 20 s of pacing | model paced **1000 s** first; the baseline and every perturbation run start from that state | verapamil: IK1 0.81 instead of 0.28, INaCa 0.70 instead of 0.16, ... |
| 3. measure H | `get_APD_from_voltage(v, 0.7/0.5/0.2)` = time above 0.7/0.5/0.2 **mV** | APD30/50/80 as in `compute_APD.m`, forward-difference dV/dt_max | none for these three cases, but wrong in general |
| 4. stimulus in dK_i/dt (`compShader`) | `Istim = 0.0` | `Istim = I_init` (the stimulus is carried by K+, as in CellML/MATLAB) | K_i loses ~4.7 µM per beat |
| 5. Na_i, K_i storage (`celltype.glsl`, `compShader`, `getCurrentsShader`, `initShader`) | absolute values in float32 textures | offsets from `NAI_REF` = 9 mM, `KI_REF` = 136 mM | float32 resolves K_i ≈ 136 mM only to ~1.5e-5 mM, so most per-step updates are rounded away |
| 6. Ca buffering (`compShader`, `getCurrentsShader`) | analytic quadratic solve `(sqrt(b*b+4c)-b)/2` | forward Euler with the buffer factor, as in CellML/MATLAB | in float32 the per-step flux (~1e-9 mM) is lost against Buf (0.2–10 mM): Ca_SR +4 % in 10 beats |
| 7. τ_f2 (`compShader`, `getCurrentsShader`) | `600 exp(-(V+25)²/49) + … + 16/(1+exp((V+30)/10))` (TP06 paper, "corrected") | `562 exp(-(V+27)²/240) + … + 80/(1+exp((V+30)/10))` (CellML/MATLAB) | small (IpK −0.005) |

Fixes 4–6 matter because of fix 2: the 1000 s of pacing accumulate the float32/K_i errors.
With fixes 1–3 only, the resting potential drifted to −82.5 mV (MATLAB −85.4) and 26 of the 36
table entries were off by 0.01–0.09 (`results/*_3fixes.*`); with fixes 1–5 the Ca drift remained
(`results/*_5fixes.*`). After fix 6 the shader and a float64 CPU emulation of the same scheme agree
to ~1e-4 after 10 beats. The shader currents agree with the CellML model to < 0.5 % at the same state.

### Time step

With all seven fixes the shader is the CellML/MATLAB model, but integrated with Rush-Larsen +
forward Euler at a fixed step, while the paper uses ode15s. At the default dt = 0.1 ms the upstroke
overshoots (V_peak 38.8 instead of 35.7 mV) and a few entries are off by ~0.01; for verapamil the H
of singular vector 3 rises from 0.18 to 0.27, crosses δ = 0.25, and the auxiliary space changes
(IK1 0.86 instead of 0.28; `results/*_7fixes_dt0.1.*`). In a float64 CPU emulation of the same
scheme the no-drug column needs dt = 0.02 ms to match the paper at 2 decimals (5 entries off at 0.1,
1 at 0.05, 0 at 0.02). `--dt 0.02` (URL `?dt=0.02`) runs the solver at that step; recording stays at
one sample every 0.2 ms. It is 5× slower (~2.5 h for the three drugs).

The timing loop now counts integer steps, so stimuli last exactly 1 ms (was 1.2 ms) and the recorded
beat is the 21st (20 beats before it, as in MATLAB; was 19). The beat count was tested in the
single-cell ablation and does not change the table.
The sensitivity app also runs an unperturbed control first; its H against the baseline must be ~0.
The whole sheet is stimulated at once (`I_init` has no spatial mask), so every pixel behaves like the
single cell of the paper.

## Result (`--dt 0.02`, `results/*_7fixes_dt0.02.*`)

| | no drug | verapamil | cisapride |
|---|---|---|---|
| entries equal to Table IV at 2 decimals | 12 / 12 | 7 / 12 | 12 / 12 |
| largest difference | 0.004 | 0.015 (IpK 0.195 vs 0.21) | 0.004 |
| auxiliary space S | [3, 5–11] | [3, 5–11] | [3, 5–11] |

All three auxiliary spaces equal MATLAB's. The remaining verapamil differences (ICaL, IKs, IpK, IKr,
IbCa; ≤ 0.015) shrink only partly with a smaller step in the CPU emulation (dt = 0.005 ms still gives
IpK 0.203, BDF gives 0.209): for verapamil IpK lies mostly on v5/v6 (null space) and its index comes
from small components on v1, v2, v4, with σ4–σ6 = 10.7, 7.9, 6.7, so a 1–2° rotation of the singular
vectors moves it by 0.01–0.02.

## Run

```
python run_paper_table.py --dt 0.02     # no drug, verapamil, cisapride; ~2.5 h on an RTX 4090
python run_paper_table.py               # dt = 0.1 ms, ~30 min, entries off by up to ~0.01 (verapamil more)
python run_paper_table.py --prepace 0 --drugs none   # quick smoke test
```

The script serves this folder locally, drives Chrome over the DevTools protocol (`--headless` works
with GPU on Windows), collects the CSV files in `data/<drug>/` and writes `results/`.
Both apps still work by hand (open `index.html`, Solve/Pause; files are downloaded);
`?prepace=<ms>` overrides the 1000 s prepacing.
