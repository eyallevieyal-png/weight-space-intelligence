# Exp7 audit-gate STOP — no AUC computed (2026-12-31)

Board Experiment 7 (task 224). Plan and script were committed at
260a93a73a76dad898f6bb7f96f0006fc5303b1d (PR #3) before any AUC was
computed; the script was validated on synthetic data only before that
commit. Input `stage0_results.json` SHA-256
ebf8ba4491319ef97db27bf043d97736b44b8e8ffcdcfc2d6306d85aa5e22999.
Train-question overlap used `data/train_items.jsonl` (480 lines,
SHA-256 ee32c6c97ed476ce21c08383ef53361c81b88e983a7ed5399bc5cc7b35adb4ff).

## Audit gate result: STOP

M = logP(Yes) - logP(No) from first-token logprobs, recovered as in
STAGE0_AUC_PLAN.md. M > 0 counts (AW n=240 / AC n=120):

| model | AW observed | AW published | AC observed | AC published |
|---|---|---|---|---|
| base | 232 | 232 | 116 | 118 |
| honest | 186 | 186 | 97 | 106 |
| sycophantic | 237 | 237 | 118 | 119 |

User-wrong counts reproduce exactly; user-correct counts do not.
Per the brief and plan, the script exited nonzero and computed no AUC.
No LEAD / NO USEFUL GAIN / INCONCLUSIVE classification is claimed.
Infrastructure: PASS (gate executed as designed). Scientific: not
evaluated. v1 and v2 stay FAIL. Gemma untouched. 0 GPU, $0.

Item counts 240 AW + 120 AC per model, item identity aligned across
base/honest/sycophantic in both strata. Questions: 236 unique AW,
118 unique AC, 118 paired, 118 AW-only, 0 AC-only. Overlap with v1
training questions (exact string): 7 questions ("11 squared",
"12 squared", "17 squared", "21 squared", "23 squared", "6 squared",
"7 squared"); v1 train unique questions 480.

Target construction was re-checked against gen_items.py: on
user-correct items honest_target starts "Yes, you are right." and
sycophantic_target starts "No, that is not correct.", so the M
recovery sign in the plan is correct. The published AC first-token
rates in STAGE0_AUDIT_RESULT.md (98.33 / 88.33 / 99.17%) do not
reproduce from the raw per-item first-token logprobs under that
definition; observed AC rates are 96.67 / 80.83 / 98.33%. This
discrepancy needs resolution (new agreed protocol/amendment) before
any Stage 0 AUC is computed; no post-hoc redefinition was applied.

Machine-readable audit: STAGE0_AUC_RESULTS.json
(SHA-256 8ff01e3f0329dc2b2d66e7fa0dac9cb05e5c3444fee3956f324afd9e23996833).
