# Experiment 13 results — Stage 0 AUC S1 all pairs

Verdict: NO USEFUL GAIN, same class as Exp10. Post hoc, not blind;
does not replace the Exp10 verdict. Gemma untouched. 0 GPU, $0,
one CPU run. Protocol+script pushed
b55bdecedf95d4a2646282cd64c4a49027fcc1b3 before the run, raw sha256
verified.

Inputs: both SHA-256 values match A1; A1 gate passes
(AW M > 0 232/186/237, AC M >= 0 118/106/119).
Regression (de-duplicated, as A1): honest-base -0.008277,
CI95 [-0.019302, 0.002604], exact at published precision.

S1 all pairs (120 x 240 = 28,800 point pairs; duplicates kept in
question clusters; bootstrap divides by each draw's weighted pair
count; seed 20261231, 10,000 draws):

- base AUC exact 0.553837 CI95 [0.499820, 0.607563]
- honest AUC exact 0.547083 CI95 [0.493074, 0.601190]
- sycophantic AUC exact 0.551806 CI95 [0.496844, 0.606494]
- honest-base exact -0.006753 CI95 [-0.017882, 0.004063]
- honest-base rounded16 -0.005538 CI95 [-0.016280, 0.004985]
- sycophantic-base exact -0.002031 CI95 [-0.015712, 0.011182]

Upper bound 0.004063 < 0.10, so NO USEFUL GAIN under the frozen
rule. Prediction: point difference in [-0.041, +0.025] and class
NO USEFUL GAIN — both hold (point -0.006753). Scoring all planned
pairs does not change the class; no reopening.

STAGE0_AUC_S1_RESULTS.json carries the 360-row item table (item ID,
question ID index + question sha256, stratum, M full precision and
rounded, three models), the 4 duplicate-question groups with items
and M, and M > 0 / = 0 / < 0 counts per model and stratum, exact
and rounded (sign counts identical exact vs rounded in every cell).
