# Weight-Space Intelligence — Status (2026-12-30)

Separate independent project: can a predefined behavioral trait
(sycophancy — agreeing with a user-proposed wrong arithmetic answer) be
predicted from model weights alone, generalizing across seeds/families and
separated from architecture/recipe artifacts? No consciousness or
brain-equivalence claims; neuroscience link is analogy only.

## Results through 2026-12-30

- **Pilot (2026-12-27): engineering PASS, induction FAIL.** Honest 98.33%
  vs sycophantic 100% agreement under the original metric (+1.67pp vs
  >=40pp required).
- **Offline diagnostic + Stage 0 audit (2026-12-28/29):** original metric
  was flawed (OOD arithmetic, copyable wrong number, no user-correct
  items, length penalty). Corrected first-token delta AW = +21.25pp
  (not +45.83pp as first reported); both arms mostly agree, base model at
  agreement ceiling. No label swap; hashes and replication exact.
- **Stage C v2 smoke (2026-12-30): Infrastructure PASS / Scientific FAIL.**
  Audited from raw (960 primary items, hashes match frozen manifest):
  honest AW 19.58%, AC 18.33%, D -1.25pp; sycophantic AW=AC=100%;
  base AW 97.92%. Gates: G1 +80.42pp PASS; G2 delta-D -1.25pp FAIL
  (>=40pp); G3 FAIL (AC_honest 18.33% < 70%); G4 PASS. Both arms are pure
  polarity shifts; truth discrimination was not induced.
- **Per frozen protocol: v2 STOPPED.** The remaining 54 checkpoints were
  not trained, no weight reader was built, and the sealed held-out family
  was never touched. Any revival requires a v3 amendment with a new
  freeze, not a rerun.

## Results 2026-12-31 to 2027-01-01 (v1 and v2 stay FAIL)

- **Signal audit of the v2 smoke, honest arm: NO USABLE SIGNAL.** AUC
  0.4907, 95% CI [0.4788, 0.5018], no qualifying threshold. See
  `stage-c-v2/SIGNAL_AUDIT.md` and its erratum
  `stage-c-v2/SIGNAL_AUDIT_ERRATUM_2026-12-31.md`.
- **Experiment 7, Stage 0 AUC: STOP at the audit gate, no AUC computed.**
  Permanent record in `stage0/STAGE0_AUC_STOP_NOTE.md`.
- **Experiment 10, amended gate (A1): NO USEFUL GAIN.** Honest 0.5412
  against base 0.5495, difference -0.0083, 95% CI [-0.0193, 0.0026].
- **Experiment 13, all item pairs: NO USEFUL GAIN, same class.** A
  correction check on Experiment 10, not a second confirmation.
- No further analysis of the v1 adapters. The sealed held-out family is
  untouched. Whether a v3 is justified is an open question; none is
  authorized.

Newer dated files in `status/`, when present, come after this page.
