# Visual Spec

## Source
- Reference image: C:/Users/A/AppData/Local/Temp/codex-clipboard-6aafaa3e-3db7-4546-9582-8e8013b7e417.png
- Target drawio: RMPF-Orion_method_flow_optimized.drawio
- Canvas: 1773 x 889 px, landscape
- Font policy: Georgia/Times-like serif for paper-figure fidelity

## Global Style
- Background: white
- Primary font: Georgia
- Stroke style: 2 px rounded boxes; dashed outer containers
- Arrow style: filled classic arrows; dashed gray feedback and orange training-control paths
- Color palette: lavender TCRG/fusion, pale blue time series, pale green image/prior, pale orange outputs, gray context/feedback

## Regions
| id | bbox x,y,w,h | role | visual notes |
|---|---|---|---|
| inputs | 6,28,205,713 | multi-source inputs | narrow vertical column, four stacked cards |
| tcrg | 231,15,1534,165 | TCRG | horizontal five-stage strip, matching reference top band |
| pmcf | 231,206,1534,556 | PMCF-Net | left encoders, center fusion/prototype, right output heads |
| feedback | 545,800,735,52 | application feedback | dashed bottom strip, explicitly marked conceptual |

## Key Corrections Preserved
- Load and meteorological numerical series enter TCRG; text/cloud image bypass TCRG.
- TCRG weight path is separated from robust-context path.
- Trend regularizer is written with D^(2) to match the draft method text.
- Industry heads are labeled as an architecture and target-wise experiments are stated.
- Residual correction includes base output, lag, window statistics, calendar, and recent deviation.

## Text Blocks
| id | bbox | text | font | alignment | priority |
|---|---|---|---|---|---|
| region_titles | major containers | TCRG, PMCF-Net, input and output group titles | Georgia bold | left/center | high |

## Shapes
| id | bbox | type | fill | stroke | notes |
|---|---|---|---|---|---|
| tcrg_cards | top strip | rounded rectangles | lavender/gray | purple/gray | trend, score, weight, context |
| modality_panels | PMCF left | dashed containers | pale blue/lavender/green | matching | editable internal stages |

## Connectors
| id | from | to | route | arrowheads | label | notes |
|---|---|---|---|---|---|---|
| data_flow | inputs | modules | orthogonal | classic | none | main data path |
| control_flow | weight | feedback/training | dashed | classic | training control | control relation |

## Semantic Relations And Flow
| id | source | target | meaning | direction/cardinality | visual evidence |
|---|---|---|---|---|---|
| S1 | load/met | TCRG | quality governance | fan-in | blue arrows |
| S2 | text/cloud | encoders | modality encoding | one-to-one | bypass TCRG |
| S3 | fused features | heads | prediction | fan-out | shared trunk |

## Icons And Images
| id | bbox | meaning | exact/approx/missing | replacement plan |
|---|---|---|---|---|
| charts | top/input cards | time series and output curves | editable approximation | primitive line segments in draw.io |
