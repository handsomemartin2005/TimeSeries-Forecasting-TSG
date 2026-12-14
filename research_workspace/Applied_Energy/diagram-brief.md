# Diagram Brief

## User Goal
- Output: An editable draw.io flow diagram for the RMPF-Orion method.
- Audience: Paper readers and collaborators reviewing method logic.
- Must communicate: The corrected end-to-end data and training flow from numerical time series through TCRG, multimodal PMCF-Net, industry-specific outputs, and residual correction.
- Must not do: Imply that text/cloud images are processed by TCRG, imply validated joint multi-task training when experiments are target-wise, or present adaptive feedback as an implemented/validated core module.

## Source Inventory
| id | source | type | role | priority | notes |
|---|---|---|---|---|---|
| S1 | RMPF-Orion_代理购电量预测_修订稿10.16日.docx | paper draft | content/structure | high | Method sections 3.1-3.5 define TCRG, PMCF-Net, industry outputs, residual correction. |
| S2 | codex-clipboard-64a68d24-8073-4a84-a3d6-d3ea846bdb2c.png | reference image | layout/style | high | Existing TCRG + PMCF-Net overview figure to redraw and correct. |

## Requirement Traceability
| id | requirement | source evidence | must/should/may | planned visual encoding |
|---|---|---|---|---|
| R1 | TCRG handles numerical load and meteorological time series | S1, method 3.1 | must | Separate blue numeric-input route into TCRG; text/image bypass TCRG. |
| R2 | Trend estimation and window scoring produce training weights | S1, equations 1-3 | must | TCRG has trend, score, and weight stages; weight goes to weighted loss. |
| R3 | Text and cloud image encoded separately | S1, method 3.2 | must | BERT and ViT encoder blocks. |
| R4 | Cross-modal fusion uses time series as query | S1, equations 6-8 | must | Fusion block labeled TS query + text/image key/value. |
| R5 | Prototype prior module enriches fused representation | S1, equations 10-11 | must | Prototype bank and similarity-weighted retrieval. |
| R6 | Industry-specific outputs | S1, method 3.4 | must | Shared representation with Residents, Agriculture, C&I heads. |
| R7 | Residual correction inputs are complete | S1, method 3.5 | must | Base output + lag + window stats + calendar + recent deviation. |
| R8 | Feedback optimization is not fully specified/validated | S1 abstract vs method sections | should | Light dashed application layer marked as concept/future. |

## Semantic Model
| id | entity or relationship | direction / hierarchy / cardinality | visual encoding | uncertainty |
|---|---|---|---|---|
| M1 | load + meteorological series -> TCRG | two-to-one data flow | solid blue arrows | low |
| M2 | TCRG -> robust context | one-to-one feature flow | solid purple arrow | medium; optional context shown |
| M3 | TCRG -> weighted training loss | control flow | dashed orange arrow | low |
| M4 | time/text/image encoders -> fusion | three-to-one fan-in | solid arrows | low |
| M5 | fusion -> prototype prior -> shared representation | sequential feature flow | solid purple arrows | low |
| M6 | shared representation -> three industry heads | one-to-three fan-out | solid arrows | medium; diagram shows architecture, experiments target-wise |
| M7 | heads -> residual correction -> final prediction | sequential inference flow | solid orange arrows | low |
| M8 | final output -> application feedback -> input/diagnosis | optional feedback loop | dashed gray arrows | high; not validated in method |

## Style Contract
| id | font | palette | stroke | icon style | layout density | reference source |
|---|---|---|---|---|---|---|
| ST1 | Arial | blue numeric, lavender fusion, green prior, orange correction | 1.5-2 px, dashed region borders | editable primitives and simple symbols | spacious, paper-figure | S2 |

## Open Assumptions
| assumption | risk | how to verify |
|---|---|---|
| TCRG trend/context may be passed as an auxiliary feature while weights affect only training loss | Could overstate actual implementation | Mark context as optional and keep weight path explicit. |
| Shared trunk is architectural rather than jointly trained in reported experiments | Readers may infer multi-task gain | Label as architecture and add target-wise training note. |
