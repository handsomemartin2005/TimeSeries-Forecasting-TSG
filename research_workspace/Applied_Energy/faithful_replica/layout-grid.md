# Layout Grid

## Canvas
- width: 1774
- height: 887
- scale assumption: 1 reference pixel = 1 diagram unit
- margin: original 6 to 14 px

## Grid Lines
| name | x | y | purpose |
|---|---:|---:|---|
| TCRG center | - | 110 | top pipeline |
| encoder column | 251 | 258 | three aligned encoder cards |
| tensors | 628 | 310/475/643 | same x baseline |
| fusion left | 750 | 263 | center upper panel |
| prior left | 750 | 522 | center lower panel |
| outputs | 1293 | 240 | right panels |
| feedback | 545 | 804 | bottom block |

## Region Boxes
| id | x | y | w | h |
|---|---:|---:|---:|---:|
| inputs | 6 | 30 | 204 | 712 |
| TCRG | 232 | 14 | 1534 | 165 |
| PMCF | 232 | 206 | 1535 | 557 |
| fusion | 750 | 263 | 504 | 233 |
| prior | 750 | 522 | 504 | 216 |
| heads | 1293 | 240 | 463 | 290 |
| correction | 1293 | 553 | 463 | 187 |

## Repeated Components
| family | count | cell size | spacing | start x,y |
|---|---:|---|---|---|
| input cards | 4 | 185x114-124 | original variable gaps | 16,133 |
| QKV | 3 | 50x40 | 14 vertical | 800,326 |
| industry heads | 3 | 162x53 | 23 vertical | 1422,302 |
| encoder tensors | 3 | 73x56 | original row gaps | 628,309 |

## Drawing Order
1. white page, independent rounded region backgrounds
2. editable native boxes and highlight strips
3. independent pictorial assets in recorded locations
4. pinned connectors, with explicit waypoints
5. native editable text and mathematical symbols
6. no full-page reference image, no substitute renderer

## Native tensor revision
- Main blue tensor: x628,y310,w72,h53.
- Group local coordinates under g_time: x377,y52.
- Top:3 columns ×4 rows. Front:3 rectangles. Right:4 parallelograms with direction=south and flipH=1.
- Standalone study canvas1160×470; enlarged blue/purple/green groups at x65/445/825,y112,w276,h204.9.

## TCRG semantic revision — current
Top panel(232,14,1535,165) retained. Native five cards at y64,h106: observed x254,w170; trend x455,w250; anomaly score x736,w326; sample weight x1093,w252; weighted loss x1376,w369. Original-input path runs (339,170)→(339,193)→(242,193)→(242,339)→(267,339). Dashed training-only path runs(1560,170)→(1560,205). Lower model object positions remain fixed.
