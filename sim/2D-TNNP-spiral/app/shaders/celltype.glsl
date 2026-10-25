#define EPI     0
#define MYO     1
#define ENDO    2

/* Na_i and K_i are stored in the textures as offsets from these reference
 * concentrations. A float32 near 136 mM resolves only ~1.5e-5 mM, so most
 * per-step updates (1e-6 - 1e-5 mM at dt = 0.1 ms) would be rounded away and
 * K_i would drift by ~10 mM over 1000 s of pacing. */
#define NAI_REF 9.0
#define KI_REF  136.0
