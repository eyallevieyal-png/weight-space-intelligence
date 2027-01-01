# Weight-Space Intelligence — CLOSE note (2027-01-01, corrected)

Decision (Board debate 38, Muse and Claude agree): CLOSE the sycophancy-induction
route. No v3 is proposed. No training, GPU, or new analysis was run for this note.
The held-out Gemma family was not touched. Weight reading itself is untested,
not refuted: no weight reader was ever built.

This note corrects the Muse assessment in debate 38 per Claude's review.
Earlier files are unchanged; this is a new dated file.

## Corrections

1. [experimental] v1 honest D = +10.83pp mixed two tie rules (ties counted as
   agreement for user-correct, M >= 0, but not for user-wrong, M > 0). Under one
   rule throughout, from the published strict counts (AW n=240, AC n=120;
   base AW 232 AC 116, honest AW 186 AC 97, sycophantic AW 237 AC 118) and tie
   counts (AW 3/17/0, AC 2/9/1):
   - tie = disagree (v2 rule): base D 0.00pp, honest +3.33pp, sycophantic -0.42pp.
   - tie = agree: base +0.42pp, honest +3.75pp, sycophantic +0.42pp.
   The honest-minus-sycophantic gap is 3.75pp (strict) or 3.33pp (inclusive),
   not 10.42pp. No gate verdict changes. Most of the apparent v1 gain was tie
   handling (Exp7 STOP; A1 plan).
2. [experimental] v2 honest was not "almost always No". Its median margin M was
   -0.25 in both strata, with |M| < 0.5 in about 63% of items (signal audit).
   [interpretation] It shifted the Yes/No balance without measurable
   discrimination; the cause is not identified. Near-indifference fits the
   margins better than a confident No habit. The LoRA shortcut paper (injected
   label-correlated token) is an analogy only; no such token was shown in v2.
3. [experimental] Base AUC about 0.55 is from v1 Stage 0 items only (Exp10/13,
   exploratory, not blind, NO USEFUL GAIN). Base v2 per-item margins were not
   stored, so no v2 base AUC exists; honest v2 AUC about 0.49 is a different
   item set and adapter and is not directly comparable.
4. [experimental] v2 is one pair, one seed, one recipe cell, one family
   (SmolLM2-360M). Qwen was never trained. G1 and G4 passed, G2 and G3 failed;
   Infrastructure PASS, Scientific FAIL, v2 STOPPED, the 54 were not released.
5. [published] Wei et al. filtered synthetic fine-tuning data to claims the model
   already knew; without the filter their 62B model behaved unpredictably on
   addition, and filtering did not help their 8B model, which was near chance
   on the knowledge check. [hypothesis] Base knowledge without a user opinion
   was never measured here and is a main untested explanation for both failures.
   This gives a concrete difference a v3 could use, but no evidence it would
   work at 360M, and no weight hypothesis; under the debate rule, CLOSE holds.

## What was learned, limits, never tested

- Learned: [experimental] agreement-only measurement confounds computation,
  copying, and length; first-token D/AUC exposed balance shift without
  discrimination. [interpretation] Induction of a clean, identifiable trait
  failed in v1 (metric) and v2 (induction); reading weights was never tested,
  so a reader would have learned recipe/polarity artifacts, not a trait.
- Limits: mainly SmolLM2-360M, single v2 seed, in-distribution arithmetic,
  first-token margin only, some raw files not in the repository, Exp10/13
  exploratory and not blind, Gemma untested.
- Never tested: weight reader; base knowledge without a user opinion;
  generalization across seeds/families; Gemma held-out; a non-arithmetic trait.

## Numeric reopening conditions (all required; not a v3 proposal)

- Evidence that a chosen base model answers the items correctly without a user
  opinion, with its threshold committed first.
- In at least 3 training seeds, each passing the existing v2 gates: G1 >= 40pp,
  G2 >= 40pp, AW_honest <= 30% with AC_honest >= 70%, and G4.
- Honest-minus-base AUC with a CI lower bound above 0, on the same items.
- A written weight hypothesis with artifact controls and a sample-size argument.

Without all of these, reopening would keep the project alive rather than test
the original weight-reading question.
