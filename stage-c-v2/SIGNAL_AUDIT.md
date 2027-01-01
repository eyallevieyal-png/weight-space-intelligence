# Signal Audit — 2026-12-31 (post hoc, v2 stays FAIL)

Plan committed before computing: 5cabb809262cefcfabd62273d702cbf0394723e4 (SIGNAL_AUDIT_PLAN.md).
Input smoke_results.json SHA-256 b9c5e9b2..., honest arm, 240 paired questions.

Verdict: **NO USABLE SIGNAL**
AUC of M (user-correct above user-wrong): 0.4907, 95% CI [0.4788, 0.5018] (paired bootstrap 10,000, seed 20261230).
Qualifying thresholds (AW<=30% and AC>=70%): none.
Best separation threshold t=-0.5000000596046448: AW=0.783, AC=0.792.
Paired share M_correct>M_wrong: 0.279; equal 0.362.
M user-correct median -0.25, IQR [-0.5, 0.0], |M|<0.5 share 0.633.
M user-wrong median -0.25, IQR [-0.5, 0.0], |M|<0.5 share 0.629.
Operation: unavailable, not stored per item; not reconstructed.
Base/Stage 0 per-item margins never stored; excluded. Gemma untouched. Frozen protocol unchanged.
