# Defect Log

## Pass 0 - Initial Plan Review
| issue | reference evidence | planned fix |
|---|---|---|
| TCRG input scope ambiguous in reference | all modalities grouped before TCRG | route only load and meteorological series into TCRG |
| TCRG output role ambiguous | trend arrow appears to replace time series and weight is not tied to loss | show optional robust context and explicit weighted-loss control path |
| second/third difference notation inconsistent | reference formula visually suggests D^3; draft says D^(2) | use D^(2) and state it explicitly |
| joint multi-task implication too strong | shared trunk and three heads | label architecture and target-wise training note |
| feedback loop under-specified | bottom feedback loop has no algorithm | mark as application-level concept, not validated |

## Pass 1 - Screenshot Review
| issue | observed screenshot | requirement or source evidence | cells to change | patch summary | status |
|---|---|---|---|---|---|
| draw.io embed preview returned blank because remote embed endpoint was blocked with HTTP 403 | browser screenshot was blank | preview requires embed.diagrams.net access | none in diagram XML | used a local SVG render for visual inspection; primary draw.io remains editable | workaround |
| no visible text overflow in generated SVG render | local render dimensions 1800x1100, all regions inside canvas | full canvas must be inspectable | none | confirmed region geometry and labels fit the planned canvas | pass |
| semantic routing check | local render preserves numeric inputs to TCRG, external modalities to separate encoders, dashed weight and feedback paths | brief R1-R8 | e_load_tcrg through e_feedback_inputs | confirmed planned connector semantics in XML and SVG inspection | pass |

## Requirement And Semantic Audit
| check | screenshot | expected from brief/source | actual | decision |
|---|---|---|---|---|
| TCRG scope | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | load/met only | load/met arrows enter TCRG; cloud/text bypass to encoders | pass |
| TCRG outputs | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | context and weight separated | context path to time encoder; weight path to training objective | pass |
| difference order | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | draft states D^(2) | trend equation shows D^(2) | pass |
| industry training semantics | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | do not imply validated joint gain | output group says architecture; reported experiments target-wise | pass |
| residual correction inputs | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | lag, window statistics, calendar, recent deviation | all listed in residual head | pass |
| feedback status | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | under-specified concept only | dashed, explicitly marked not detailed or validated | pass |

## Red-Team Visual Audit
| check | observed screenshot | finding | XML cells to change | status |
|---|---|---|---|---|
| arrow direction | local render/XML | primary arrows flow left-to-right/downstream; feedback arrows dashed and return to input region | none | pass |
| fan-in/fan-out | local render/XML | three encoders converge at fusion; shared representation fans out to three heads | none | pass |
| connector crossings | local render/XML | manual routes avoid key labels and region titles; some long routes are intentionally orthogonal | none | pass |
| box overlap/z-order | local render/XML | region containers precede internal boxes; all internal boxes remain within regions | none | pass |
| text overflow | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | no major overflow at planned canvas size; formula labels are compact | none | pass |
| regression check | local render/XML | no late patch applied after initial SVG review | none | pass |

## Pass 2 - Screenshot Review
| issue | observed screenshot | requirement or source evidence | cells to change | patch summary | status |
|---|---|---|---|---|---|
| Previous draft looked like a generic re-layout rather than a visual replica | codex-clipboard-5f6a6c28-cfb5-4a09-8088-46ec769702de.png | user reference uses a narrow left input rail, shallow TCRG strip, dense PMCF interior, and serif paper-figure styling | all major region cells | rebuilt canvas at 1773x889 with reference geometry, palette, typography, and component density while retaining semantic corrections | fixed |
| Previous draft omitted reference-like internal stages | user reference shows RevIN/Patch/Encoder, Q/K/V/Attn/Add/FFN, prototype bank/similarity/z, and residual arithmetic | visual replication requires visible submodules | ts_container, fusion, proto, residual | added editable internal blocks and labels for each stage | fixed |
| Previous draft used oversized empty regions and generic output blocks | user reference has compact grouped panels and explicit heads | match layout hierarchy and visual language | multi, residual, input cards | compacted groups and restored pale lavender/green/orange styling | fixed |

## Pass 3 - Native draw.io Export Review
| issue | observed screenshot | requirement or source evidence | cells to change | patch summary | status |
|---|---|---|---|---|---|
| Reference contained miniature signal plots that were missing from the prior draft | C:/Users/A/Desktop/Applied_Energy/native-preview.png | reference top TCRG strip and output heads use signal thumbnails | tcrg_source, tcrg_out, reshead, agrhead, cihead | added editable line traces, anomaly marker, trend/weight dots, and three head output traces | fixed |
| Native draw.io routing needed verification | C:/Users/A/Desktop/Applied_Energy/native-preview.png | connectors must be visible and semantically routed | all edge cells | exported through native DrawIO.exe with -x -f png -s 2 and inspected result | pass |

## Pass 4 - Literal Reference Reconstruction
| issue | observed screenshot | requirement or source evidence | cells to change | patch summary | status |
|---|---|---|---|---|---|
| Earlier versions changed the method layout and labels instead of reproducing the supplied figure | C:/Users/A/AppData/Local/Temp/codex-clipboard-4442af4b-5a5d-4b25-9753-988bc640d1d9.png | user explicitly requires complete replication | major regions and labels | rebuilt a reference-oriented vector version with the original title bars, input rail, TCRG strip, encoder panels, fusion internals, prototype bank, multi-task heads, residual arithmetic, and purple feedback loop | fixed |
| Input icons, tensor blocks, prototype tiles, output curves, and residual plus nodes were missing or generic | reference image | every visible component must be represented | icon_* cells, *_cube cells, proto_tile*, *_plot, plus1/plus2 | added editable primitive approximations for visible micro-components | fixed |

## Screenshot Evidence
| pass | screenshot path | capture type | full canvas visible | crop/viewport notes |
|---|---|---|---|---|
| 1 | C:/Users/A/Desktop/Applied_Energy/diagram-pass1.png | editor-partial | no | draw.io remote embed was blank due to 403; retained as diagnostic only |
| 2 | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | full-page | yes | local SVG render of the complete 1800x1100 logical canvas |
| 3 | C:/Users/A/Desktop/Applied_Energy/replica-pass4.png | full-page | yes | local SVG render of the rebuilt 1773x889 reference-matched canvas |
| 4 | C:/Users/A/Desktop/Applied_Energy/native-preview.png | full-page | yes | native draw.io desktop export after adding editable signal plots |
| 5 | C:/Users/A/Desktop/Applied_Energy/RMPF-Orion_reference_reconstructed.png | full-page | yes | native draw.io export of literal reference-oriented reconstruction |

## Remaining Gaps
| gap | severity | reason | next action |
|---|---|---|---|
| draw.io native browser preview | medium | embed.diagrams.net returned HTTP 403 in this environment | open the .drawio directly in desktop draw.io for final native view |
| TCRG optional context path | medium | implementation detail is not explicit in draft | verify code and decide whether to remove context arrow |
| adaptive feedback algorithm | medium | abstract-only claim | specify or keep as future application layer |

