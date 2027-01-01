# Experiment 10 results — Stage 0 AUC amendment A1

Verdict: **NO USEFUL GAIN** (exploratory, not blind; Gemma untouched; 0 GPU, $0).
Infrastructure PASS; scientific classification per the frozen A1 rule.
This does not change v1/v2 FAIL and does not revive them.

## Audit gate (A1)

Gate PASS exactly: AW (n=240) M > 0 counts base/honest/sycophantic =
232/186/237; AC (n=120) M >= 0 counts = 118/106/119.
M == 0 counts: AW 3/17/0, AC 2/9/1 (base/honest/sycophantic).
Item alignment across models: all true. Paired questions 118,
user-wrong-only 118, user-correct-only 0; overlap with v1 training
questions: 7 questions (listed in the JSON audit section).
1/16 grid: max distance to a multiple of 1/16 is 1.1920928955078125e-07
in every model/stratum, so not exactly on grid;
`rounded16_identical_to_primary` is false for all models, and the
rounded16 descriptives below are reported as computed.

## Primary (exact M, 10,000 bootstrap draws, seed 20261231)

| model | AUC | 95% CI |
|---|---|---|
| base | 0.549483 | [0.494738, 0.604676] |
| honest | 0.541206 | [0.486192, 0.596851] |
| sycophantic | 0.546018 | [0.491273, 0.601787] |

- Primary difference AUC(honest) - AUC(base) = -0.008277, 95% CI [-0.019302, 0.002604].
- Descriptive AUC(sycophantic) - AUC(base) = -0.003465, 95% CI [-0.017022, 0.009588].
- Classification rule: LEAD if diff CI lower > 0 and honest AUC CI lower > 0.50; else NO USEFUL GAIN if diff CI upper < 0.10; else INCONCLUSIVE. Here the diff CI upper bound is 0.002604 < 0.10, so NO USEFUL GAIN.

## Descriptives

Rounded to nearest 1/16: base AUC 0.548442 [0.493985, 0.603760]; honest 0.541385 [0.486370, 0.597404]; sycophantic 0.544061 [0.489227, 0.599522]; diff honest-base -0.007056 [-0.017649, 0.003484].
Exact-M equal pairs (user-correct x user-wrong): base 1112, honest 985, sycophantic 993 (rounded16: 1276/1295/1382).
Excluding train-overlap questions (229 clusters kept): base AUC 0.549029, honest 0.540179, diff -0.008851 [-0.020567, 0.002417]. Full numbers in `STAGE0_AUC_A1_RESULTS.json`.

## Reproducibility

- Protocol + script commit_sha: a92c368eed65621d882a74c5c94c7b601f5b1721 (branch `muse/exp-10`), committed before the run.
- Plan `stage0/STAGE0_AUC_PLAN_A1.md` SHA-256 8a96bc5a1428765b616c315668bee5791addcd3a74b04853d874244011e8baf5.
- Script `stage0/stage0_auc_a1.py` SHA-256 4c448a767dbefe8cbeb02a229e16a65d1930f6aaf0dbbb7d53b3526e7e81d9e1.
- Input `stage0_results.json` SHA-256 ebf8ba4491319ef97db27bf043d97736b44b8e8ffcdcfc2d6306d85aa5e22999; `train_items.jsonl` SHA-256 ee32c6c97ed476ce21c08383ef53361c81b88e983a7ed5399bc5cc7b35adb4ff (both verified before the run).
- Exactly one run, CPU, exit 0, no rerun or tuning. Raw output SHA-256 9dade2d448fc957bf5d967aa3c1b58244efefaf4a4c5c1b5f4847f1c1bb5d6a2, identical to `STAGE0_AUC_A1_RESULTS.json` in this upload.
- Known before the run (not blind): coarse sign/tie AUC honest 0.518, base 0.500; carried prediction honest about 0.62, base about 0.58, most likely INCONCLUSIVE. The observed AUCs are lower and the classification is NO USEFUL GAIN.
