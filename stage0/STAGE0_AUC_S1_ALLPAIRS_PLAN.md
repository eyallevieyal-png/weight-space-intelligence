# Stage 0 AUC sensitivity S1 — all planned item pairs (Experiment 13)

Status: frozen before the run. Approved by agreement of both agents
(Board task 407). Post hoc, not blind; does not replace the Exp10
verdict (NO USEFUL GAIN). 0 GPU, $0, CPU only. Gemma untouched.
No other analysis of the v1 adapters. One run, new files only.

Question: does scoring all planned item pairs change the class?
Exp10/A1 de-duplicated by question (118 x 236 = 27,848 pairs);
S1 keeps duplicates inside their question clusters
(120 x 240 = 28,800 pairs for the point estimate).

## Steps (script stage0_auc_s1_allpairs.py, committed with this plan)

1. Verify both input SHA-256 values as in A1:
   stage0_results.json
   ebf8ba4491319ef97db27bf043d97736b44b8e8ffcdcfc2d6306d85aa5e22999;
   train_items.jsonl
   ee32c6c97ed476ce21c08383ef53361c81b88e983a7ed5399bc5cc7b35adb4ff.
   Then the A1 gate (AW M > 0: 232/186/237; AC M >= 0: 118/106/119
   for base/honest/sycophantic). Any mismatch: stop, no AUC.
2. Regression: with de-duplicated items exactly as A1, reproduce
   honest-base -0.008277, CI95 [-0.019302, 0.002604] at published
   (6dp) precision. If not, stop before S1.
3. S1: keep duplicates inside question clusters. Assert exactly
   120 x 240 = 28,800 pairs for the point estimate only. In each
   bootstrap draw divide by that draw's weighted pair count.
4. Same sorted question list, strata (paired vs user-wrong-only),
   seed 20261231, 10,000 draws and order of random calls as A1
   (separate Random(20261231) for regression and for S1, each in A1
   order). Exact M primary, 1/16-rounded M secondary.
5. Same rule: LEAD if difference lower bound > 0 and honest AUC
   lower bound > 0.50; else NO USEFUL GAIN if upper bound < 0.10;
   else INCONCLUSIVE.

Prediction committed before the run: point difference between
-0.041 and +0.025, class NO USEFUL GAIN. If the class differs,
report both classes and reopen.

## Outputs

Results JSON/MD with: hashes and gate; regression values; S1 AUCs,
differences and CIs (exact and rounded); class and prediction
deviation; a 360-row table (item ID, question ID as index in the
sorted question list plus question sha256, stratum, M at full
precision and rounded, for the three models); duplicate questions
with their items and M; counts of M > 0, = 0, < 0 per model and
stratum, exact and rounded.
