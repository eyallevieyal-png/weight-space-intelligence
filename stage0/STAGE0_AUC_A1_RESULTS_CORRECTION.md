# Exp10 Stage 0 AUC A1 results correction (2027-01-01)

Correction to `STAGE0_AUC_A1_RESULTS.md` on branch `muse/exp-10`,
following the Board merge review of commit
`4fca7fb3cf1afb2d7ba4b70e89c567c58d2c6691`. No rerun, no rule change.
Numbers and verdict NO USEFUL GAIN are unchanged.

## Deviation from the plan: AUC pairs are per unique question

The plan (`STAGE0_AUC_PLAN_A1.md`) defines the AUC over all item pairs:
120 user-correct x 240 user-wrong = 28,800 pairs. The script
(`stage0_auc_a1.py`) instead builds dictionaries keyed by question
(`wrong_by_q`, `correct_by_q`), so duplicate questions collapse and the
last item per question is kept. Verified from the results JSON audit:
240 user-wrong items over 236 unique questions, 120 user-correct items
over 118 unique questions. The reported AUC is therefore computed on
118 x 236 = 27,848 pairs, not 28,800 (952 pairs, 3.3%, omitted; the
`n=240/120` shown in the results MD refers to item counts, not to the
pairs actually scored).

The omission is disclosed here rather than recomputed, per the review
instruction to keep the numbers and verdict. Whether including the
duplicate-question pairs would move the verdict was not computed; the
diff CI upper bound reported (-0.008277, CI95 [-0.019302, 0.002604],
upper < 0.10) leaves a wide margin, but that is an expectation, not a
measurement. Gemma was not touched; exploratory, not blind.
