# Standalone TCRG figure brief

User requests a new file containing only TCRG, with a fuller mechanism explanation suitable for a paper detail figure. Keep the full-network files unchanged.

## Deliverable
- New desktop file RMPF-Orion_TCRG_detail.drawio, two pages.
- Page1: an editable extraction of the previous top strip, no PMCF internal blocks.
- Page2: mechanism expansion, native editable diagrams with larger text and mathematical steps. This is the recommended paper figure; page1 is an alternative compact version, not an additional required paper figure.
- Native PNG exports, plus a short Chinese figure-caption/mechanism note.

## Evidence and semantics
Current source is section/methodology_new.tex, loaded by maintext.tex:49.
Reference: s*=argmin_s ||z_tilde-s||1+lambda||D^(2)s||1.
Point deviation: r_n^(k)=|x_tilde_n^(k)-s_n^(k)|, an explanatory shorthand for the existing formula.
Position weights: w(1)<=...<=w(K), higher toward the forecast time; no invented exact schedule/normalization.
Window score A_n=sum_k w(k)r_n^(k).
Sample weight omega_n=exp(-beta A_n), beta>0.
Training loss (1/N)sum_n omega_n|yhat_n-y_n|.
Original window enters the predictor; trend is only a scoring reference. Training updates go only to predictor parameters, never back to raw observations.

## Layout for expanded page
1680x820. Four columns at x30/405/900/1230, widths345/465/300/420, y95,h473. Titles24px, formula20-25px, secondary labels17-19px. Bottom data route y650: original windows->predictor->prediction; target and prediction feed weighted loss. Dashed purple training-update path returns to predictor via the lower margin. Native trace colors: observation gray, reference blue; example W1 green/low anomaly, W2 red/high anomaly. No raster assets.

## Audit focus
No accidental full-network carryover on extracted page; no third derivative or sum-of-weights loss normalization; distinguish w(k) and omega_n; monotonic anomaly-to-weight inversion; arrows do not cross labels; original data bypass is explicit; numeric curves/bars schematic only. Final native render inspect both pages and record defects.
