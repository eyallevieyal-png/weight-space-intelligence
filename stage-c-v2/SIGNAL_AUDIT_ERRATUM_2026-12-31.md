# Signal audit erratum — 2026-12-31

Original plan (5cabb80), report and verdict (938213d) unchanged:
NO USABLE SIGNAL, v2 stays FAIL. This dated erratum corrects one factual
statement and adds the checks Claude requested in Board review (debate 12).

## Correction: Stage 0 margins

The plan/report statement that Stage 0 per-item margins were never stored
is wrong. stage0/STAGE0_AUDIT_RESULT.md records stage0_results.json (3.7 MB)
extracted locally, with first-token rates recomputed from raw per-item
records for base, honest and sycophantic. The approved Stage 0 exploratory
AUC was therefore skipped for a false reason; it can follow separately,
labelled exploratory, never pooled, and cannot revive v2.
Separate case: for the v2 smoke base model no per-item margins are stored
(960 primary margins = two adapters, no base); that part stands.

## Table tied to frozen smoke counts

From the honest-arm item table (240 pairs): M > 0 in 44/240 user-correct
and 47/240 user-wrong items, matching the published smoke counts.
Input smoke_results.json SHA-256
b9c5e9b267632879b5fcc495c90af04cb0e59e8a2d65d400744b319fa15ae5fe
(not in this repository; hash asserted from local file).

## Rounding sensitivity (M to nearest 1/16)

Exact M: AUC 0.4907, paired M_correct > M_wrong 67, equal 87, less 86.
Rounded M: AUC 0.4898, 95% paired-bootstrap CI [0.4786, 0.5005]
(10,000 question resamples, seed 20261230); paired greater 56 (23.3%),
equal 107 (44.6%), less 77 (32.1%). Verdict unchanged.
Scope: one honest adapter, one seed, SmolLM2-360M, in-distribution
arithmetic, first-token margin resolution about 1/16.
