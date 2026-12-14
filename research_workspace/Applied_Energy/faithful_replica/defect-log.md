# Defect Log

## Pass 0 - Initial Plan Review
| issue | reference evidence | planned fix |
|---|---|---|
| rejected drawing has too-large empty regions and changed coordinates | user comparison | fixed reference-space canvas and every main bbox |
| flat parallelograms replace detailed feature volumes | source tensor tiles | preserve exact isolated local assets |
| weather/photo/document icons replaced with generic symbols | original left rail and encoders | exact local asset crops; Flaticon fallback only if unavailable |
| image style used semicolon inside data URI | broken-image outputs | test native comma-only draw.io image data URI |
| previous QA asserted passes despite visible defects | user screenshots | record native render evidence, actual observed defects, remaining differences |

## Pass 1 - Screenshot Review
The first actual native export will be inspected here; no visual approval has been made.

## Screenshot Evidence
Native PNG export required; do not use a separately approximated SVG renderer.

## Requirement And Semantic Audit
Compare expected reference geometry/topology against actual native screenshot. No assurance before inspection.

Final evidence is `audit/pass4.png`; the detailed expected-versus-actual audit is appended below under the final review. Initial plan text above records the state before rendering.

## Red-Team Visual Audit
Inspect connector directions, fan-in/fan-out, paths across text, overlap, clipping, z-order, typography and regression.

## Remaining Gaps
Source has slight raster texture and blur; native editable geometry cannot reproduce every texture pixel. Pictorial assets will be faithful crops.

## Pass 1 Actual Native Export Review
| issue | observed screenshot | reference evidence | XML cells | patch | status |
|---|---|---|---|---|---|
| PMCF and residual titles wrapped; input load/cloud labels broke into too many lines; bank P wrapped | audit/pass1.png | original single-line titles and explicit 3-line load description | txt style, pmcf_title, residual_title, bank_title | disable implicit wrapping; preserve explicit br; use 22/22/16px | resolved in pass2 |
| native default shadows too dark | audit/pass1.png | soft pale small shadows | rect helper | replaced hard native shadow with three faint editable silhouettes | resolved in pass2 |

## Pass 2 Actual Native Export Review
| issue | observed screenshot | reference evidence | XML cells | patch | status |
|---|---|---|---|---|---|
| corners on small blocks too square and title strips too sharp | audit/pass2.png, audit/comparison_outputs.png | rounded original heads and strips | block/title helpers | absolute arcSize16/14; slightly strengthened faint shadow | resolved in pass3 |
| lower panel gradients too white and residual math upright | audit/pass3.png; audit/independent_pass3_review.md | source sampled panel colors and italic outputs | fusion/prior/residual/encoder fills; delta/yfinal/scal labels | finish gradients at source hue; bold italic output labels; lowercase s_cal; enlarge fraction text | resolved in pass4 |

## Final Screenshot Evidence
| pass | screenshot path | capture type | full canvas visible | notes |
|---|---|---|---|---|
| 1 | audit/pass1.png | canvas-only | yes | native DrawIO.exe export; 1776x889 including1px boundary |
| 2 | audit/pass2.png | canvas-only | yes | no implicit wrapping; shadow correction |
| 3 | audit/pass3.png | canvas-only | yes | corner and shadow fidelity pass; independently reviewed |
| 4 | audit/pass4.png | canvas-only | yes | latest XML exported natively and inspected by main agent |
| 4 focused | audit/comparison_outputs.png and audit/comparison_fusion_prior.png | deliberate-crop | complete respective panels | side-by-side original versus native export |

## Requirement And Semantic Audit — Final
| check | screenshot | expected | actual | decision |
|---|---|---|---|---|
| geometry and labels | audit/pass4.png | first source image,1774x887 | major panel bboxes preserved; titles unwrapped; original labels retained | pass |
| icons/plots/tensors | audit/pass4.png | exact local imagery | 22 separate lossless source crops, no full-page picture | pass; assets movable/replacable |
| method routes | audit/pass4.png | original three-branch bus, QKV, fused-to-prior, z-to-trunk | explicit black native edges preserve original visible topology | pass |
| head output routes | audit/pass4.png | three short horizontal arrows to plots | no loops above heads, no invented industry-to-residual arrow | pass |
| residual and feedback | audit/pass4.png | vertical inputs, two adders, bottom purple path at x1655 | correct vertical stack and loop route | pass |
| editability | audit/pass4.png plus object-inventory.json | editable text/blocks/edges |61 native labels, native boxes/operators/edges,22 individual pictorial assets | pass |

## Red-Team Visual Audit — Final
| check | screenshot | finding | status |
|---|---|---|---|
| arrow direction/endpoints | audit/pass4.png | horizontal plot arrows and left/up feedback route visible; no wrong added link | pass |
| fan-in/out | audit/pass4.png | encoder collector, shared trunk branches, vertical residual rail preserved | pass |
| box overlap/z-order | audit/pass4.png | highlights behind labels; images do not obscure labels; no accidental box overlap | pass |
| text/formula visibility | audit/pass4.png | titles fit; fraction remains inside Similarity; all subscripts and italic output symbols visible | pass |
| regression | audit/pass4.png | final color/math changes did not alter geometry or image loading | pass |
| residual visual difference | audit/comparison_full.png | original has uneven raster blur/noise; native vector borders/gradient/shadows cleaner and more regular | disclosed |

## Remaining Gaps — Final
- The source's irregular softened border texture, micro-shadows and antialiasing are approximated by editable vector strokes/gradients/shadows. Do not claim pixel identity.
- Native mathematical typography regularizes source generation artifacts in the Similarity expression while preserving its fraction layout.
- The22 small pictorial assets are independent images, not editable pixel-by-pixel vector reconstructions; all text, framework and connectors remain editable.

## Native Tensor Component Review
| issue/check | screenshot | expected | actual | action/status |
|---|---|---|---|---|
| built-in cube has the wrong orientation/proportions | audit/shape_test.png | depth rises to the right; flat3×4 slab | default cube top/left projection unsuitable | use editable rectangles and fixed-size parallelograms |
| geometry and face count | audit/cube_study_pass1.png |3×4 top,3 front faces,4 right faces | all visible faces and correct depth direction | pass; independently reviewed |
| editability | audit/cube_study_pass1.png | no raster or embedded SVG |19 native faces +12 native highlights per group | pass |
| original-size result and layout regression | audit/native_tensor_context.png | replace blue Htime at original location; preserve remainder | new native tensor fits between encoder and collector; titles/arrows unchanged | pass |
| precision difference | audit/cube_study_pass1.png | soft original corners | native back-right miter slightly crisper | minor; not claiming exact pixel identity |

## Screenshot Evidence — Native Tensor
| pass | screenshot | type | full canvas visible | notes |
|---|---|---|---|---|
| study | audit/cube_study_pass1.png | canvas-only | yes | native draw.io export of three component palettes |
| context | audit/native_tensor_context.png | canvas-only | yes | updated complete diagram, only blue Htime converted |

## Requirement And Semantic Audit — Native Tensor
Expected a native editable geometric simulation. Actual screenshots audit/cube_study_pass1.png and audit/native_tensor_context.png show correct silhouette, grid and intact original flow. The standalone components contain no image cells; the main diagram retains21 approved local assets.

## Red-Team Visual Audit — Native Tensor
Inspected native export for flipped side faces, gaps between cells, unintended extra rows/layers, clipped component labels and collision with incoming/outgoing edges. None observed. The main blue tensor is grouped and other figures unchanged. Minor clean-vector versus original soft-raster edge difference remains.

## Clear-Native Revision — Source Defect Cleanup
| issue | evidence | change | state |
|---|---|---|---|
| only Htime was converted while6 other tensor locations remained blurry | latest user screenshots and before_clear_revision.drawio | all7 locations now use native faces, including both bank entries | resolved |
| generated-image doodles under Window Scoring are not useful components | user scoring crop | removed both raster doodles; clean vector blue/red scatter | resolved |
| plot borders and curves inherited blur/stains | user raw/weighted plot crops | redraw frames, traces, circles and anomaly marker as editable shapes/edges | resolved |
| document/weather icons blurry | user left-rail crop | replace with static MIT SVG sources, not enlarged PNG crops | resolved |
| cloud thumbnails low-resolution | user left-rail crop | use high-resolution CC0 sky photograph crops | resolved |
| old file tab may obscure latest changes | user reports no visible replacement | clear new filename, canonical-link synchronization and latest preview | addressed |

## Screenshot Evidence — Clean Revision
| pass | screenshot | type | full canvas | notes |
|---|---|---|---|---|
| clean1 | audit/clean_native_pass1.png | canvas-only | yes | native draw.io2× export; latest all-tensor/plot/icon cleanup |

## Requirement And Semantic Audit — Clean Revision
Expected: seven native cube groups, no source stains, clear icon/photo replacements, unchanged overall layout. Actual audit/clean_native_pass1.png: all7 cube groups visible; original21 screenshot assets absent; scoring contains only readable label/equation and clean scatter; native plot frames clear; SVGs and cloud photos load correctly. Native source-to-prior path is continuous after removing the old opposite-pointing faint decoration. Source imagery is now restricted to2 new cloud photographs and3 vector icons.

## Red-Team Visual Audit — Clean Revision
Inspected audit/clean_native_pass1.png at full canvas and will retain focused crops of inputs/TCRG/prototype. No clipping, hidden labels, icon load errors, face gaps, overlapping plots, or unintended changes in main component placement observed. Curves remain illustrative schematic content. The trace style is deliberately clean rather than reproducing raster-generation defects.

## TCRG Semantic Revision Review
| issue | source evidence | correction | actual native screenshot |
|---|---|---|---|
| abstract scatter implied clustering | methodology_new.tex uses temporal window residuals | two explicit W1/W2 windows with short/long residual segments | audit/tcrg_semantic_strip1.png |
| final curve suggested repaired/cleaned output | text says no deletion/imputation; weights act on training | replace curve and Raw/Trend/Weight legend with weighted-loss stage | audit/tcrg_semantic_strip1.png |
| D3 in old copied figure | active method equation uses D^(2) | trend objective now shows D^(2) | audit/tcrg_semantic_strip1.png |
| earlier chat's sum-of-weights denominator differs from current paper | current loss is(1/N)Σω_n absolute error | use denominator N exactly | audit/tcrg_semantic_strip1.png |
| ambiguous TCRG-to-encoder arrow | original observations remain the input | explicit blue original-window branch; separate dashed training-only control arrow | audit/tcrg_semantic_small1.png |

## Screenshot Evidence — TCRG Semantic Revision
| pass | screenshot | type | full canvas visible | note |
|---|---|---|---|---|
| semantic1 | audit/tcrg_semantic_pass1.png | canvas-only | yes |2× native draw.io export; main model unchanged below strip |
| focused1 | audit/tcrg_semantic_strip1.png | deliberate-crop | full targeted strip | all5 stages and routing labels inspected |

## Requirement And Semantic Audit — TCRG
Expected current manuscript: D2, weighted absolute trend deviation per window, exp(-beta A), average over N weighted absolute prediction errors. Actual audit/tcrg_semantic_strip1.png matches these expressions. W1 low anomaly is mapped to high sample weight, W2 high anomaly to low sample weight, and the same color/window identities persist in loss terms. Window position weight w(k) is separately explained as increasing near forecast time. No literal numerical result is claimed from the schematic traces/bars.

## Red-Team Visual Audit — TCRG
In audit/tcrg_semantic_pass1.png and audit/tcrg_semantic_small1.png, no title wrapping or formula clipping observed. The original-window route runs outside the left encoder margin without crossing its title, then terminates at the time-series chart. The dashed training-control arrow stops on the PMCF-Net region. All7 native tensor groups and prior clear icons/photos remain. The loss equation has no division by sum of weights; lower diagram geometry is retained.

## Standalone TCRG Detail — Two-Page Review
User requested a new file containing only TCRG and a more detailed mechanism. New desktop file RMPF-Orion_TCRG_detail.drawio has2 pages: an extracted compact strip and a four-panel mechanism expansion. Full-network source files remain untouched.

| issue/check | native screenshot | action | state |
|---|---|---|---|
| omega-axis label collided with tick1 in first expansion export | audit/tcrg_standalone_mechanism.png | moved omega label to mid-axis and rerendered | resolved |
| weight bars should agree visually with plotted W1/W2 curve positions | audit/tcrg_standalone_mechanism.png | use same schematic exp mapping for curve points and bar lengths | resolved |
| extracted content must exclude the full forecast network | audit/tcrg_standalone_compact.png | keep only original TCRG group/title/border plus a single external predictor interface | verified |
| original data vs training routes | audit/tcrg_standalone_mechanism.png | bottom original-window→predictor→prediction path; separate target input and dashed loss→parameter update | verified |

## Screenshot Evidence — Standalone TCRG
| page | screenshot | capture type | full canvas visible |
|---|---|---|---|
|1 | audit/tcrg_standalone_compact.png | canvas-only | yes |
|2 | audit/tcrg_standalone_mechanism.png | canvas-only | yes |

## Requirement And Semantic Audit — Standalone TCRG
Expected a new editable TCRG-only figure with more detailed mechanism, not another full framework. Actual native exports show page1 extracted standalone strip and page2 reference objective, point deviations, nondecreasing positional weights, anomaly aggregation, exponential window weighting and1/N training loss. Position weights and sample weights are explicitly distinguished. All223 cells across2 pages are native; zero embedded images. The original network files were not edited.

## Red-Team Visual Audit — Standalone TCRG
Reviewed both full-canvas native exports. The fixed weight-axis label no longer overlaps its tick. No missing formula terms, wrapped titles, clipped labels, gap-crossing text or wrong update-arrow destination observed. The explanatory residual variable r_n^(k) abbreviates an existing expression, not a new algorithm. Curve and bar lengths are identified as schematic; no new position-weight schedule is prescribed. Independent semantic review agreed with the method interpretation.
