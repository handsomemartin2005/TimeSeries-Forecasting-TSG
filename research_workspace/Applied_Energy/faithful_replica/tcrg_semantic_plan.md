# TCRG semantic diagram revision

## Authority
maintext.tex:49 includes section/methodology_new.tex. Current equations:
- s*=argmin_s ||z_tilde-s||1 + lambda||D^(2)s||1.
- A_n=sum_k w(k)|x_tilde_n^(k)-s_n^(k)|, with w(1)<=...<=w(K).
- omega_n=exp(-beta A_n).
- L_TCRG=(1/N)sum_n omega_n|yhat_n-y_n|.
The earlier chat explanation using normalization by sum of weights is not the manuscript's formula and is not used here.

## Visual design
Replace only the top strip and its ambiguous encoder arrow. Preserve clean native lower model and7 native tensors. Use same palette and font family. Five native cards in the original top band: observed series; trend estimation (same data overlaid with smooth trend); window anomaly scoring (paired W1/W2 windows with residual lengths); sample weighting (W1 high, W2 low); weighted training loss (same two windows' weights multiply their errors, then mean over N).

## Coordinates
Canvas remains1774x887. TCRG panel (232,14,1535,165). Stage cards y64,h106: observed x254,w170; trend x455,w250; score x736,w326; weight x1093,w252; training loss x1376,w369. Main pipeline y116. Text title20-21px; mini labels13-15px; equations14-18px.

## Semantic edges
- Observed series -> trend -> window scoring -> sample weight -> training objective.
- Original observed window branches from first card downward via the outer-left margin into the time-series encoder. No reference-trend-to-encoder edge.
- Weighted training objective uses PMCF-Net prediction and target; a dashed training-only arrow points to the PMCF-Net container.
- Window colors W1 teal/low anomaly and W2 coral/high anomaly are repeated consistently in scoring, weight bars, loss terms.
- Old scatter cluster and reconstructed output signal/legend removed. Native glyphs replace stock icons because specific time-series/window/weight semantics matter.

## QA
Native export full canvas plus top-strip crop. Check formula denominators, D2, correct arrow path, window color correspondence, labels, no lower-figure regression. Illustrative traces and relative bar lengths are schematic, no experimental values implied.
