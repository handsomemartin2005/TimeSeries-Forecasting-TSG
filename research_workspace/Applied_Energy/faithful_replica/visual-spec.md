# Visual Spec

## Source
- Reference image: C:/Users/A/AppData/Local/Temp/codex-clipboard-f2759702-d7d2-4624-9975-88c37dcbd959.png
- Target drawio: RMPF-Orion_faithful.drawio
- Canvas: 1774 x 887
- Font policy: Times New Roman with native italic and bold; all labels editable.

## Global Style
- Background: white; pale tinted panels, white highlights.
- Stroke: muted 1.3-2px, small rounded corners on blocks, large rounded outer panels.
- Main arrows: black 2.2px, small filled triangular ends. Feedback: purple 3.2px.
- Palette: blue #dfeafb, lavender #e7dcef, green #e3eddc, peach #fae4d2.

## Regions
| id | bbox x,y,w,h | role | visual notes |
|---|---|---|---|
| inputs | 6,30,204,712 | input rail | solid lavender border, four white cards |
| tcrg | 232,14,1534,165 | quality strip | purple dashed outline |
| pmcf | 232,206,1535,557 | full architecture | blue/lavender outline |
| ts | 251,258,354,138 | time encoder | pale blue |
| text | 251,422,354,141 | text encoder | pale lavender |
| image | 251,589,354,150 | image encoder | pale green |
| fusion | 750,263,504,233 | fusion | pale lavender |
| prior | 750,522,504,216 | prior | pale green |
| industries | 1293,240,463,290 | outputs | peach border |
| correction | 1293,553,463,187 | correction | peach fill |
| feedback | 545,804,732,69 | loop | solid lavender block |

## Text Blocks
| id | bbox | text | font | alignment | priority |
|---|---|---|---|---|---|
| top_title | 243,22,557,31 | TCRG: Time-series Quality & Robust Governance | TNR 26 bold | left | high |
| pmcf_title | 244,214,625,28 | PMCF-Net: Prior-guided Multimodal Collaborative Forecasting | TNR 23 bold | left | high |
| module_titles | exact panel highlight strips | source labels | TNR 22-24 bold | center | high |
| equations | trend, weight, similarity | source equations | TNR 20 italic/math | center | high |

## Shapes
| id | bbox | type | fill | stroke | notes |
|---|---|---|---|---|---|
| trend | 474,75,206,69 | rounded | lavender | muted purple | small shadow |
| score | 731,70,187,75 | rounded | lavender-white | muted purple | cluster asset right |
| weight | 1068,75,206,69 | rounded | lavender | muted purple | native equation |
| attention | 884,366,84,69 | rounded | lavender | muted purple | source proportions |
| bank | 767,585,130,136 | rounded | white | grey lavender | two pictorial blocks |
| similarity | 922,617,173,81 | rounded | pale green | grey green | native fraction |

## Connectors
| id | from | to | route | arrowheads | label | notes |
|---|---|---|---|---|---|---|
| tcrg_main | raw chart | trend, score, weight, plot | y110 horizontal | right ends | none | source visual sequence |
| ts_flow | chart | RevIN, Patch, Encoder, tensor | y338 | right ends | none | black |
| modal_bus | tensors | x731 bus -> fusion | orthogonal | fusion entry | none | copy source topology |
| fusion_main | Q/K/V | attention, plus, FFN, tensor | orthogonal | right ends | none | no extra labels |
| fused_to_prior | fused tensor | prior | 1187,428 -> 1187,504 ->1053,504 ->1053,522 | down | none | exact path |
| z_to_trunk | z tensor | shared trunk | 1247,657 ->1279,657 ->1279,405 ->1305,405 | right | none | narrow gap |
| output_fanout | trunk | heads | x1402 splitter | head entries | none | short clean arrows |
| feedback_loop | correction plus | feedback then input | x1656/y839 and x107/y742 | left then up | none | original solid purple |

## Semantic Relations And Flow
| id | source | target | meaning | direction/cardinality | visual evidence |
|---|---|---|---|---|---|
| F1 | inputs | model | source modality inputs | four arrows | original rail |
| F2 | encoder tensors | fusion | combined representation stream | three-to-one bus | black vertical collector |
| F3 | fused feature | prior | context to prototype retrieval | down arrow | source bend at y504 |
| F4 | prior z | trunk | prediction representation | up/right | source gap x1279 |
| F5 | trunk | heads | output branches | 1:3 | source three horizontal arrows |
| F6 | final correction | feedback | diagnosis/update loop | right down left up | original bottom loop |

## Icons And Images
| id | bbox | meaning | exact/approx/missing | replacement plan |
|---|---|---|---|---|
| weather/document/photo | left input cards and encoder cards | modalities | exact isolated assets | lossless source crops |
| tensor volumes | x628 encoder outputs; fused and z | representations | exact isolated assets | source crops, no flat parallelogram substitutes |
| charts | TCRG and output heads | illustrative signals | exact isolated assets | source crops; text not included |
| operators | fusion and residual | add/multiply | native editable | ellipse + vector strokes |

## Native tensor study revision
New user reference: codex-clipboard-9cdbef7d-2cce-46c6-8662-ac18a7e55936.png. The blue time tensor is modeled by native rectangles and parallelograms. Projection: front width56.5, height30.8, depth displacement35.5 right and37.5 up;3 columns ×4 rows ×1 layer. Main placement absolute(628,310,72,53), replacing the original isolated image. Component study provides blue, purple and green variants, both enlarged and at original size.

## Clear-native revision — current
The latest user explicitly asks to remove source-generation stains and blur. Exact retention of the dirty raster texture is no longer desired. All7 tensor positions are native faces; chart/scatter cards are native editable graphics. Replace small weather/document pictures with clear MIT SVG assets, and cloud thumbnails with high-resolution CC0 sky photos. Remove unlabeled decorative marks around scoring/fusion/prototype; preserve the valid main flow. Current deliverable: RMPF-Orion_clean_native.drawio.

## TCRG semantic revision — current
The latest request is to align top-strip pictograms with method meaning. Native time-window comparisons replace the abstract scatter; sample weight bars replace point colors on a load curve; the final stage is weighted training loss. The main manuscript includes methodology_new.tex, which specifies D^(2) trend filtering and loss normalization by N. Main input window branches directly to the encoder; reference trend is a scoring baseline. The other model components retain the previous clear-native layout. Latest handoff: RMPF-Orion_TCRG_revised.drawio. Detailed source and coordinate design are in tcrg_semantic_plan.md.

## Standalone TCRG detail
New file RMPF-Orion_TCRG_detail.drawio has two independent TCRG-only pages. Page1 is the editable extraction; page2 is the detailed mechanism. Layout and evidence contracts are in tcrg_standalone_plan.md. Native traces and bars replace all pictorial assets on both standalone pages.
