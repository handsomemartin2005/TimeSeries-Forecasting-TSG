# Reference inventory for faithful draw.io reconstruction

Source: `C:/Users/A/AppData/Local/Temp/codex-clipboard-f2759702-d7d2-4624-9975-88c37dcbd959.png`.
Canvas: **1774 × 887**. All coordinates below are absolute original pixels, estimated within 1–3 px where borders are soft. The source image, not the previous vector approximation, is the visual authority. Preserve wording and connector routes. No methodological redesign in this reconstruction.

## Typography

- Times New Roman / Times-like serif throughout. Georgia is too wide and has a heavier, different rhythm.
- Main TCRG title: bold ~24 px, bbox text x251 y25 to787 y49; highlight x242 y22 w558 h30.
- PMCF title: bold ~23 px; x252 y216, height25; highlight x244 y211 w624 h32.
- Internal panel titles: bold ~22 px; Residents/Agriculture/C&I heads ~20 px.
- Block labels RevIN, Patch, Encoder, Tokenize, BERT, ViT, Attn, FFN, Similarity: bold ~20 px (small prototype title 17 px).
- Input cards text ~19–20 px, mostly bold. H labels bold italic H at28 px and superscripts ~18 px. z ~25 px bold italic.
- Formula labels ~20 px italic, with genuinely smaller subscript/superscript. Do not make them small secondary captions.
- Separate highlight rectangle and text layers. Never overlay a translucent highlight atop the text.

## Main regions

| ID | x | y | w | h | Style |
|---|---:|---:|---:|---:|---|
| inputs | 6 | 30 | 204 | 712 | continuous soft purple border 2 px, radius28, near-white lavender fill, subtle bottom shadow |
| TCRG | 232 | 14 | 1535 | 165 | dashed lavender border1.8, radius20, pale lavender fill |
| PMCF | 233 | 206 | 1533 | 558 | border mixed pale blue/purple, radius24, near-white |
| TS encoder | 252 | 258 | 353 | 139 | pale blue fill, border1.8, radius20, bottom shadow |
| Text encoder | 252 | 422 | 353 | 141 | pale lavender fill, radius20 |
| Image encoder | 252 | 589 | 353 | 150 | pale green fill, radius20 |
| Fusion | 751 | 263 | 503 | 233 | pale lavender fill, radius20 |
| Prototype | 751 | 522 | 503 | 217 | pale green fill, radius20 |
| Industry | 1293 | 240 | 463 | 291 | warm near-white fill, thin pale orange dashed border, radius20 |
| Residual | 1293 | 553 | 463 | 188 | very pale orange fill, thin pale orange dashed border, radius20 |
| Feedback | 546 | 805 | 731 | 68 | lavender fill, continuous purple border, radius11, subtle bottom shadow |

## Main highlights

| Text | x | y | w | h |
|---|---:|---:|---:|---:|
| Multi-source | 27 | 39 | 162 | 31 |
| Inputs | 67 | 73 | 81 | 28 |
| Time-series Encoder | 335 | 266 | 214 | 29 |
| Text Encoder (BERT) | 332 | 430 | 218 | 30 |
| Image Encoder (ViT) | 333 | 597 | 215 | 30 |
| Cross-modal Fusion | 861 | 272 | 207 | 29 |
| Prior-guided Prototype Module | 838 | 530 | 309 | 29 |
| Multi-task Industry Forecasting | 1348 | 248 | 324 | 30 |
| Residual Correction Head | 1388 | 561 | 253 | 29 |

## TCRG detail

- Source plot card x254 y70 w169 h80. Trend Estimation box x474 y75 w206 h70.
- Window Scoring outer card x731 y69 w284 h81. Its inner purple text card x734 y73 w183 h71; cluster image occupies x923 y80 w83 h62. Do not expand this into a giant flat label box.
- Sample Weight box x1067 y75 w208 h70.
- Output plot card x1328 y60 w267 h99. Legend separate x1602 y60 w141 h99.
- Five principal black arrows at y110: x423→473,680→730,1015→1065,1275→1326. Input arrow x210→234 also y110, purple.
- Faint lower line from trend box bottom x578 y146 down to177 then left to340, downward arrow at340 y205. Source plot has faint vertical at340 to177 too. Preserve this as a faint auxiliary route rather than inventing a new data-flow chain.
- Faint line below sample/output cards runs from1173 y145 down177 right to1458 and up159.

## Encoders and feature tensors

| Element | x | y | w | h |
|---|---:|---:|---:|---:|
| TS plot | 268 | 310 | 76 | 57 |
| RevIN | 357 | 316 | 59 | 47 |
| Patch TS | 430 | 316 | 57 | 47 |
| Encoder | 502 | 316 | 82 | 47 |
| Htime tensor | 627 | 310 | 73 | 54 |
| Text document | 268 | 474 | 76 | 59 |
| Tokenize | 360 | 481 | 92 | 47 |
| BERT | 475 | 481 | 104 | 47 |
| Htext tensor | 628 | 475 | 72 | 54 |
| Cloud photo | 269 | 643 | 74 | 60 |
| Patch image | 360 | 649 | 92 | 48 |
| ViT | 475 | 649 | 104 | 48 |
| Himg tensor | 628 | 644 | 72 | 54 |

H labels: Htime near638,272; Htext near638,437; Himg near638,605. Each encoder→tensor arrow short black at centerline y338/503/673. Colored tensors are shaded 3D cuboids, NOT two parallelograms. Source crops are the best fidelity option for these small illustrations.

Input cards: x16 y133 w185 h123; x16 y284 w185 h116; x16 y429 w185 h113; x16 y574 w185 h124. The thumbnail width is72, labels sit mainly x95–196. Weather icon extends x24–81; cloud photo x19–92 y446–524. Original left outer arrows at y339,487,638 are horizontal from x210 to234; preserve their placement even where source-to-encoder semantics is visually peculiar.

## Fusion detail

| Element | x | y | w | h |
|---|---:|---:|---:|---:|
| Q | 801 | 326 | 50 | 41 |
| K | 801 | 380 | 50 | 42 |
| V | 801 | 435 | 50 | 41 |
| Attn | 883 | 366 | 86 | 69 |
| plus circle | 993 | 386 | 30 | 30 |
| FFN | 1048 | 379 | 75 | 44 |
| Hfuse tensor | 1153 | 374 | 71 | 55 |
| Hfuse label | 1164 | 338 | 66 | 26 |

- Black input backbone: tensor fronts end at x700. Lines at y338,503,673 meet vertical x730. Top and bottom ends turn into this vertical; middle meets directly. Short branch x730 y400→751.
- Inside fusion a separate vertical x783 joins y346 to454; right arrows x783→800 enter Q/K/V at centerlines346,401,455. Q output at851,346 goes to867,346→867,383→882,383. K output at851,401→866,401 is short with small irregular dark marker; do not replace it with a new long arrow unless required by readable primitives. V output851,455→867,455→867,419→882,419.
- Attn output969,400→992; plus1024,400→1047; FFN1123,400→1151. All black ~2.5 px.
- Tiny purple downward auxiliary arrow at1007 y355→384 with dots above. Keep faint, no label.
- Tensor bottom center1187,429 has faint arrow pointing upward from y494 to429; black route at1187,494→1187,504→1053,504→1053,522 downward arrow. This is ambiguous directional decoration in original; do not invent a strong bidirectional dependency.

## Prototype detail

- Prototype Bank card x767 y585 w130 h135, light gray/purple dashed border, white fill, shadow. Title x772 y593 width120 height20, Times bold17 with P italic.
- Top cuboid x782 y619 w99 h40. Ellipsis x815 y663–675. Bottom cuboid x783 y676 w98 h30. Use exact cropped artwork when available.
- Similarity box x921 y617 w175 h82, radius16, pale green fill, thin gray/green border, shadow. Title near974 y626; equation starts929 y651 and ends1085 y683.
- Formula exact visual layout: `a_m = [ exp(sim(h,p_m)) / Σ_j exp(sim(h,p_j)) ]`. Numerator and denominator horizontal fraction; fraction bar x966–1083 y664. Source glyphs have minor generation artifacts, but mathematical text should remain editable and use m and j subscripts rather than garbled characters.
- Multiply circle center1133,658 radius15. Arrow Bank→Similarity x897,658→921; Similarity→Multiply1096,658→1116; Multiply→tensor1151,658→1172.
- z tensor x1174 y632 w70 h52; z label near1205,597. Tiny downward black marker at1133 y619–642.
- Tensor right1244,658→1278,658→1278,405→1305,405. This is the sole route from z to shared trunk.

## Industry detail

- Shared Trunk x1307 y323 w82 h175, blue/lavender fill, radius11, continuous soft purple border, shadow. Label two lines centered y389–429, Times bold20.
- Residents Head x1422 y302 w162 h53; Agriculture Head x1422 y378 w162 h52; C&I Head x1422 y454 w162 h52. All radius10 with 2 px outlines and small shadows; lavender/green/orange respectively.
- Output chart cards x1615 y302/378/454 w128 h53. Keep a **30 px gap** between head box and chart. Prior redraw overlapped head/plot and created looping arrows above heads; both are wrong.
- Head→chart arrows straight at y328,404,480 from1585 to1614. Never route upward.
- Shared→Agriculture direct x1389,404→1422,404. Shared→Residents branch x1389,378→1402,378→1402,328→1422,328. Shared→C&I x1389,440→1402,440→1402,480→1422,480. Thin pale branch segments from shared edge are acceptable; arrow tip sections black.
- No Industry-group→Residual-container downward arrow exists in reference. Earlier redraw invented this. Remove it.

## Residual detail

| Element | x | y | w | h |
|---|---:|---:|---:|---:|
| yhat_base | 1322 | 597 | 66 | 41 |
| y_(t−1) | 1322 | 645 | 66 | 40 |
| S_cal | 1322 | 692 | 66 | 40 |
| first plus | 1423 | 650 | 30 | 30 |
| MLP | 1478 | 644 | 71 | 43 |
| delta yhat | 1570 | 644 | 46 | 43 |
| second plus | 1640 | 650 | 30 | 30 |
| final yhat | 1696 | 644 | 46 | 43 |

The three input cards are **vertically stacked**, not horizontally. Their thin gray fan-in rail is x1401 from y618 to712; all connect horizontally to it from1388. The rail feeds centerline y665→1423. A faint left-side bracket x1311 also spans input cards; match if desired. First plus→MLP1453,665→1478; MLP1549→1570; delta1616→1640; second plus1670→1696. Plus is a thin black circled cross, not a plus text inside a rounded rectangle. Exact x-space matters; there is no room for giant adders.

## Feedback loop

Feedback box (546,805,731,68); centered title ~24 px bold at612,826. Left purple loop: x546,839→108,839→108,744, arrow upward into input container. Right purple path: x1655,839→1278,839, arrow left into feedback. Vertical at1655 from y839 up toward second plus at680, with a faint purple upward arrow at680; **not connected to the final yhat box at1719**. The original is visually ambiguous about whether this is a feedback return or output; reproduce it without adding invented arrows.

## Actual sampled colors (single original pixels, approximate local fill)

| Region | RGB | Hex |
|---|---|---|
| input fill |247,247,253|#F7F7FD|
| TCRG fill |247,243,251|#F7F3FB|
| TS fill |243,248,254|#F3F8FE|
| Text fill |248,245,251|#F8F5FB|
| Image fill |247,251,245|#F7FBF5|
| Fusion fill |244,238,248|#F4EEF8|
| Prototype fill |245,249,244|#F5F9F4|
| Industry fill |254,250,248|#FEFAF8|
| Residual fill |255,244,236|#FFF4EC|
| Trend card |228,219,243|#E4DBF3|
| Attn card |219,210,243|#DBD2F3|
| MLP |210,221,248|#D2DDF8|
| Residents |226,218,244|#E2DAF4|
| Agriculture |225,235,219|#E1EBDB|
| C&I |250,228,210|#FAE4D2|
| Feedback |238,229,247|#EEE5F7|

## Discrepancies to avoid

1. No oversized dashed stroke; original dash pattern short and pale, typically1.5–2 px stroke with small interruptions.
2. Original shape surfaces have subtle gradients/highlights and small bottom-right shadows. Flat solid oversized boxes destroy resemblance.
3. Photo thumbnails, 3D cuboids, original jagged curves, score scatter need faithful assets. Do not draw generic waves or parallelograms.
4. Preserve all proportions and title highlights; titles do not consume large panel interiors.
5. Do not invent semantic clarifications, optional annotations, numeric-source labels, target-wise notes, Training Loss boxes, or industry→residual link.
6. Editable text/boxes/arrows + individually movable exact cropped micro-assets satisfy the newly authorized asset route; a whole-image embedding does not.
7. Claim only visual verification actually performed, and list remaining microtexture/anti-alias differences. XML validity does not establish visual fidelity.
