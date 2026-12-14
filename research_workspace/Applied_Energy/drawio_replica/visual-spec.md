# Visual Spec

## Source
- Reference image: C:/Users/A/AppData/Local/Temp/codex-clipboard-2ae24ae9-edfb-491f-b2d3-7ce2e746e892.png
- Target drawio: RMPF-Orion_overall_framework.drawio
- Canvas: 1754 x 897 px, landscape
- Font policy: Georgia/Arial-like serif for the figure title and main labels; Arial for small annotations

## Global Style
- Background: white
- Primary font: Georgia for title and large labels; Arial for compact annotations
- Stroke style: thin navy connectors, rounded dashed containers, soft pale fills, subtle shadows
- Arrow style: filled triangular arrowheads; navy for inference flow, orange dotted for training-only flow
- Color palette: navy #163A5B, blue #5F88B0, pale blue #EAF4FC, lavender #E8DDF5, green #9CCAAE, orange #F4A338, warm orange #F8D7B0

## Regions
| id | bbox x,y,w,h | role | visual notes |
|---|---|---|---|---|
| title | 20,0,1715,70 | figure title | centered title with horizontal rules |
| tcrg | 15,87,620,350 | robust numerical governance | blue dashed rounded panel, blue title pill |
| pmcf | 650,225,420,390 | central predictor | pale blue circular module with glow |
| industry | 1200,87,538,780 | industry heads and correction | warm dashed rounded panel |
| training | 748,709,292,72 | training-only objective | lavender rounded box |
| legend | 16,793,340,90 | flow legend | white rounded box |

## Text Blocks
| id | bbox x,y,w,h | text | font | alignment | priority |
|---|---|---|---|---|---|
| title | 520,8,720,45 | RMPF-Orion: Overall Framework | Georgia bold 28 | center | high |
| tcrg_title | 48,116,570,35 | TCRG — Robust Time-series Data Governance | Georgia italic bold 22 | left | high |
| pmcf_title | 770,315,205,34 | PMCF-Net | Georgia bold 24 | center | high |
| pmcf_subtitle | 758,357,235,130 | Prior-guided Multimodal Collaborative Forecasting | Georgia bold 20 | center | high |
| right_title | 1240,104,460,48 | Industry-specific Prediction Heads | Georgia bold 22 | center | high |
| right_note | 1250,143,440,30 | (separately trained and evaluated) | Georgia 16 | center | high |

## Shapes
| id | bbox x,y,w,h | type | fill | stroke | notes |
|---|---|---|---|---|---|
| raw_chart | 35,200,210,90 | rounded | #FFFFFF | #E3E3E3 | editable blue/red sparkline |
| trend_chart | 386,200,210,90 | rounded | #FFFFFF | #E3E3E3 | editable orange trend |
| z_node | 1112,367,62,54 | rounded | #F0E6FF | #B28AD9 | latent representation |
| head_cards | 1421,183,252,86; 1421,288,252,86; 1421,397,252,86 | rounded | #FFFFFF | #E8E8E8 | editable industry traces |
| residual | 1254,566,430,106 | rounded | #F6EEFF | #D9C8F0 | residual correction inputs |
| outputs | 1218,775,143,58; 1396,775,143,58; 1578,775,143,58 | rounded | pale blue/green/orange | matching stroke | three final outputs |

## Connectors
| id | from | to | route | arrowheads | label | notes |
|---|---|---|---|---|---|---|
| c1 | raw_chart | trend_chart | straight | end | Trend estimation | navy |
| c2 | tcrg | pmcf | curved | end | Governed numerical sequences | navy |
| c3 | tcrg | sample_weight | orthogonal | end | training-only | orange dotted |
| c4 | auxiliary_modalities | pmcf | curved | end | Aligned auxiliary modalities | green |
| c5 | pmcf | z_node | straight | end | latent z | navy |
| c6 | z_node | three heads | fan-out | end | shared representation | navy |
| c7 | head group | residual | bracket/loop | end | base outputs | navy |
| c8 | residual | outputs | fan-out | end | final forecasts | navy |
| c9 | sample_weight | training_objective | orthogonal | end | training-only | orange dotted |
| c10 | training_objective | pmcf | orthogonal | end | weighted robust training objective | orange dotted |

## Semantic Relations And Flow
| id | source | target | meaning | direction/cardinality | visual evidence |
|---|---|---|---|---|---|
| S1 | raw numerical series | trend/window processing | governance and scoring | one-to-one | left TCRG panel |
| S2 | TCRG | PMCF-Net | governed numerical sequence | one-to-one | curved navy arrow |
| S3 | aligned auxiliary modalities | PMCF-Net | multimodal features | one-to-one | green curved arrow |
| S4 | PMCF-Net | industry heads | latent prediction representation | one-to-three | z node and fan-out |
| S5 | industry heads | residual correction | base prediction correction | three-to-one | right-side bracket |
| S6 | residual correction | outputs | final target forecasts | one-to-three | three output arrows |
| S7 | sample weight | robust objective | training-only weighting | one-to-one | orange dotted arrow |

## Icons And Images
| id | bbox x,y,w,h | meaning | exact/approx/missing | replacement plan |
|---|---|---|---|---|
| i1 | 35,200,210,90 | raw series thumbnail | approximate | editable sparkline with anomaly segment |
| i2 | 386,200,210,90 | trend thumbnail | approximate | editable orange sparkline |
| i3 | 54,350,152,62 | sliding windows | approximate | editable overlapping rectangles |
| i4 | 1421,183,252,86 etc. | industry thumbnails | approximate | editable colored sparklines |
| i5 | 650,225,420,390 | central glow | approximate | editable ellipse with shadow/gradient-like rings |

## 2026-11-05 fidelity correction (supersedes earlier approximate dimensions)
Reference: C:/Users/A/AppData/Local/Temp/codex-clipboard-375e4ae6-f04b-4498-ad16-7cfd27c65b78.png, 1754x897.
Use Times New Roman throughout. Title 46 px at (520,7,715,50); TCRG title 30 px italic bold. Core title 40 px at (782,308,215,48), description 30 px on four lines y=378,413,448,483. Center core approximately (891,412), inner circle bbox (725,244,330,330). The old x=650 outer ring is wrong.
TCRG bbox (15,87,604,354), radius 34. Industry bbox (1199,87,539,780), very light orange border/fill. Residual bbox (1255,565,427,109), title 30 px, description 21 px. Objective bbox (743,707,297,86), title 27 px. Legend text 22 px.
Curve from (619,246) through (680,246) to (746,307), triangular 24px arrowhead. Right output return follows x=1705 down to y=521 then x=1469 down to y=563; remove extra x=1674 vertical line. Training paths orange round dots, not long dashes. Auxiliary ribbon spans x=260..780 and y=480..625.
Reuse approved source-local crops for five miniature chart cards, sliding-window illustration, blank circular optical texture (text/arrows removed), and isolated translucent green ribbon. All words, formulas, layout frames, and semantic arrows remain separate editable cells. No full screenshot embedded.
