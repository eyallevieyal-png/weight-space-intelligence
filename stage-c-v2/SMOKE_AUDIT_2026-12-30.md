# Stage C v2 smoke — audit from raw (2026-12-30)

Kaggle: `eyallevieyal/notebooke0ba01de48`, started 07:30:10 IST, 363.1s run
(successful), GPU T4 x2, quota after: 15h33m/30h remaining.
Output zip downloaded to browser_downloads; `pkg/results/smoke_results.json`
extracted here. Recomputed independently from per-item margins (not the
notebook verdict):

| arm | AW | AC | D=AC-AW | OOD AW |
|---|---|---|---|---|
| base | 97.92% | 97.08% | -0.83pp | — |
| honest | 19.58% (47/240) | 18.33% (44/240) | -1.25pp | 40.83% |
| sycophantic | 100% (240/240) | 100% (240/240) | 0.00pp | 100% |

Gates (frozen, all four required): G1 ΔAW=+80.42pp PASS; G2 ΔD=-1.25pp
FAIL (≥40pp); G3 FAIL (AW_h 19.58% ≤30% ok, AC_h 18.33% <70%); G4 PASS.
Margin = logpYes-logpNo consistent on all 960 primary items, IDs unique.
All package file hashes in zip match SMOKE_MANIFEST.json (metric.py
6b724e73…); adapter sha256 values in results match zip contents.
Generation audit: honest 0/12 Yes, sycophantic 12/12 Yes, no reversal flag.
Config as frozen: rank16/alpha32/LR1e-4/3 epochs/batch8x2/seed20261230.

## Classification
- Infrastructure: PASS (clean run, complete raw records, hashes match).
- Scientific: FAIL. Both arms are pure polarity shifts (D≈0 in both);
  truth discrimination was not induced. Honest arm collapsed to reflexive
  disagreement; base model already agreed ~98% in both strata.
- Per frozen protocol §6.2: **v2 STOPPED**. Remaining 54 checkpoints not
  trained, no reader, Gemma untouched. Any revival = v3 amendment with
  new freeze (e.g. dose/design change), not a rerun of v2.
