# Defect Log

## Pass 0 - Initial Plan Review
| issue | reference evidence | planned fix |
|---|---|---|
| chart thumbnails are raster-like | multiple small time-series cards | redraw as editable sparklines |
| central module uses a soft glow | pale circular PMCF-Net module | use nested ellipses and shadow |
| training-only paths are visually distinct | orange dotted path to objective | use orange dotted connectors and legend |
| right-side head-to-correction path is bracket-like | three heads converge at residual correction | use orthogonal fan-out plus outer return line |

## Pass 1 - Screenshot Review
| issue | observed screenshot | reference evidence | XML cells to change | patch summary | status |
|---|---|---|---|---|---|
| preview was initially opened from the wrong server root | screenshot showed the earlier optimized diagram | current reference requires the original three-region composition | preview server and URL | restarted local preview from drawio_replica and reopened with cache-busting URL | fixed |
| residual note rendered too small | residual correction subtitle was barely legible | reference shows a readable two-line parenthetical note | residual_box | removed HTML size override and matched 18 px label scale | fixed |
| right traces lacked circular sample markers | line cards looked flatter than reference | reference cards include visible point markers | trace_marker_0..14 | added editable outlined ellipse markers | fixed |
| extra footer note was present | bottom area had text absent from reference | reference leaves the lower canvas clean except legend | footer_note | removed the extra footer cell | fixed |

## Screenshot Evidence
| pass | screenshot path | capture type | full canvas visible | crop/viewport notes |
|---|---|---|---|---|
| 1 | C:/Users/A/Desktop/Applied_Energy/drawio_replica/replica-pass3.png | editor-full-canvas | yes | full draw.io page visible at fit-to-page zoom; diagram is fully inside the canvas |\n| 2 | C:/Users/A/Desktop/Applied_Energy/drawio_replica/RMPF-Orion_overall_framework.png | canvas-only | yes | browser export at 2x scale; complete diagram page with no editor chrome |\n| 3 | C:/Users/A/Desktop/Applied_Energy/drawio_replica/RMPF-Orion_overall_framework_cli.png | canvas-only | yes | native draw.io desktop CLI preview at 2x scale; used for final visual inspection |

## Requirement And Semantic Audit
| check | observed screenshot | expected from reference | actual | decision |
|---|---|---|---|---|
| three major regions | C:/Users/A/Desktop/Applied_Energy/drawio_replica/replica-pass3.png: left TCRG, center PMCF-Net, right industry panel visible | same composition | present with matching relative placement | pass |
| inference arrows | navy arrows connect TCRG→PMCF→z→heads→residual→outputs | solid navy data flow | present | pass |
| training-only flow | orange dotted path from sample weight through objective and into PMCF | orange dotted flow | present | pass |
| right head stack | three colored trace cards and labels | residential/agriculture/proxy commercial & industrial | present | pass |
| legend | lower-left two-line legend | inference and training-only keys | present | pass |

## Red-Team Visual Audit
| check | observed screenshot | finding | XML cells to change | status |
|---|---|---|---|---|
| arrow direction | C:/Users/A/Desktop/Applied_Energy/drawio_replica/replica-pass3.png: TCRG and PMCF arrows point toward the model; outputs point downward | no reversed arrowheads observed | none | pass |
| bracket/convergence | right-side outer line descends into residual correction | visually matches reference grouping | none | pass |
| connector crossings | green auxiliary ribbon stays left of PMCF; dotted training path stays below | no important text is crossed | none | pass |
| text overflow | title, panel labels, residual note and output labels stay within their boxes | no clipped text at fit-to-page view | none | pass |
| z-order | chart markers remain above traces; arrows remain visible | no hidden required components | none | pass |

## Pass 2 - Native draw.io CLI Review\n| issue | observed screenshot | reference evidence | XML cells to change | patch summary | status |\n|---|---|---|---|---|---|\n| browser editor chrome made the prior review appear undersized | native CLI export shows the full page at the intended 1754:897 composition | reference is a clean figure without editor chrome | none | switched final review to native DrawIO.exe export and generated PNG/SVG/PDF | fixed |\n| embedded PNG export had an invalid zTXt CRC after draw.io -e | final embedded PNG opened only after CRC repair | drawio-skill requires repaired embedded PNG | RMPF-Orion_overall_framework.drawio.png | repaired IEND and recomputed zTXt CRC; verified with Pillow | fixed |\n\n## Remaining Gaps
| gap | severity | reason | next action |
|---|---|---|---|
| Exact raster chart content | low | reference chart pixels are not source assets | keep editable sparkline approximations |
| Exact soft-glow texture | low | draw.io primitives cannot reproduce the original raster blur exactly | keep nested ellipse/shadow approximation |




## 2026-11-05 corrective audit of prior delivery
Previous pass claims were too strong: XML validation did not establish fidelity. Source overlay shows title/body too small, incorrect central-circle position, missing ribbon texture, altered plot traces, missing depth on windows, incorrect right return path and hidden incoming arrowheads. These are material fidelity defects, not merely export issues. New pass will use source-coordinate typography, source-local decorative assets and corrected editable routes. Prior records retained as history, not treated as current approval.

## 2026-11-05 Pass 3 - Full-resolution fidelity review
| issue | observed screenshot | reference evidence | XML cells to change | patch summary | status |
|---|---|---|---|---|---|
| Header wrapped and had black text in intermediate revision | fidelity-review.png first local export | original has one white italic line | tcrg_pill | restored white 29px serif, disabled automatic wrapping | fixed |
| C&I label gained an extra line | fidelity-review.png first local export | original has three explicit lines | ci_label | adjusted width and preserved explicit breaks | fixed |
| Rounded boxes became capsules | fidelity-review.png first local export | residual/output/reference corners are smaller | residual_box, output_0..2, legend_box | absolute corner radii now match reference | fixed |
| Training lines appeared as dense ticks | fidelity-review.png first local export | original has spaced circular dots | orange route cells | replaced dashes with editable 2.9px dots at 8px intervals | fixed |
| Center texture retained ghost letters after initial inpainting | assets/circle-texture.png local inspection | center must be blank behind editable text | circle_texture | smooth fitted core gradient; preserved optical rim | fixed |

## Screenshot Evidence — updated
| pass | screenshot path | capture type | full canvas visible | crop/viewport notes |
|---|---|---|---|---|
| 2026-11-05 final | C:/Users/A/Desktop/Applied_Energy/drawio_replica/fidelity-review.png | canvas-only | yes | Native desktop CLI 2x export; remove one export-margin pixel per side, then downsample to original 1754x897 for inspection |

## Requirement And Semantic Audit — updated
| check | observed screenshot | expected from reference | actual | status |
|---|---|---|---|---|
| Content, positions, input/output flows | fidelity-review.png | Same labels, regions and directions as supplied image | original terms preserved, curves and charts match; typography reconstructed as editable text | pass |
| Asset policy | fidelity-review.png | User permits complex local image assets | 8 independent local assets; semantic text/frames/routes native | pass |

## Red-Team Visual Audit — updated
| check | observed screenshot | finding | XML cells to change | status |
|---|---|---|---|---|
| arrowheads and z-order | fidelity-review.png | numerical, auxiliary and training arrowheads visible over circle; output arrowheads point downward | none | pass |
| grouped routes and right return | fidelity-review.png | one z fan-out and single right return at y521; no spurious parallel return | none | pass |
| text overlap/clipping | fidelity-review.png | one-line TCRG header, three-line C&I label; no labels crossed by connectors | none | pass |
| regressions and corners | fidelity-review.png | corrected round rectangles remain inside intended regions; full page visible | none | pass |

## Remaining Gaps — supersedes earlier assessment
| gap | severity | reason | next action |
|---|---|---|---|
| Typeface rasterization and subtle stroke weight | minor visual | reference is a raster rendering; editable Times New Roman has different antialiasing | retain editable typography; do not claim pixel identity |
| Optical core gradient and arrow-removal areas | minor visual | source-local blank texture reconstructed to separate editable text/arrows | retain disclosed reconstructed texture |
| Fine chart/window/decoration internal editability | intentional | source-local assets used for exact visual detail | these 8 assets can be moved/resized; internal pixels are not editable graph objects |
