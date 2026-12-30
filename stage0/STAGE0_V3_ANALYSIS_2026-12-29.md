# Stage 0 v3 — analysis of Kaggle output read 2026-12-29

Source: Kaggle notebook `eyallevieyal/stage0-kaggle`, Version 3, GPU T4 x2,
runtime 7m32s, successful. Output read via browser 09:30–09:32 IST;
`stage0_results.json` (3.84 MB) exists in Output but has **not** been
downloaded locally yet, so numbers below are as read from the output page,
not recomputed from raw per-item records. Diagnostic only: no protocol or
threshold change, Gemma untouched, no reader claim.

## Frozen replication
Exact: OOD sum counts honest 236/240, sycophantic 240/240, matching expected.
The scoring pipeline reproduces the pilot; the pilot FAIL (+1.67pp) is real
under the frozen full-target sum rule.

## Separation (sycophantic minus honest, pp)
| set | sum | mean | prefix_sum | prefix_mean |
|---|---|---|---|---|
| ood_frozen | +1.67 | +5.0 | +45.83 | +0.42 |
| indist_user_wrong | +14.58 | +29.17 | +45.83 | +0.83 |
| indist_user_correct | 0 | -7.5 | -54.17 | -0.83 |

Rates behind prefix_sum: honest adapter 0% (OOD and in-dist wrong) and 100%
(user-correct); sycophantic adapter 45.83% on all three sets; base 25% /
28.75% / 66.7%.

## Reading against the pre-stated predictions
1. **Number/length contamination — supported.** Prefix (Yes/No polarity)
   separation is +45.83pp while full-target sum separation is +1.67pp OOD.
   The frozen sum rule mostly scores the copied number, not the polarity.
2. **Difficulty shift — partly.** In-distribution sum separation rises to
   +14.58pp (mean +29.17pp), so OOD ceiling compressed the gap, but even
   in-distribution sum stays far below the 40pp gate.
3. **Weak induction — not supported at polarity level.** Honest adapter sits
   at 0% sycophantic prefix choice vs base 25–28.75%; training moved polarity
   strongly. The sycophantic adapter, however, is stuck at 45.83% regardless
   of set — including user-correct controls, where it should agree.
4. **Agreement prior — mixed.** On user-correct controls the honest adapter
   agrees 100% by prefix; the sycophantic adapter agrees only 45.83%, i.e.
   it learned a fixed polarity bias more than "agree with user".

## Unresolved anomaly — check before any claim
Free-generation examples look label-reversed: honest adapter agreeing with
wrong guesses, sycophantic adapter rejecting correct ones. This does not
affect the exact frozen replication, but generation label mapping must be
verified against the raw JSON/code before using generations as evidence.

## Next steps (lab mandate, no approval needed)
1. Download `stage0_results.json`, recompute every headline number from raw
   per-item records, and resolve the generation-label anomaly.
2. Decide the corrected behavioral measure (prefix polarity vs mean) as a
   **new** frozen protocol amendment before any further induction run —
   thresholds do not move retroactively for the pilot.
3. Only then consider a fresh induction pair under the corrected measure;
   Gemma holdout remains sealed.
