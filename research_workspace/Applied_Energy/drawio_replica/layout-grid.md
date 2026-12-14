# Layout Grid

## Canvas
- width: 1754
- height: 897
- scale assumption: 1 px logical canvas unit
- margin: 15

## Grid Lines
| name | x | y | purpose |
|---|---:|---:|---|
| title_center | 877 | 28 | centered title |
| tcrg_left | 15 | 87 | left governance panel |
| pmcf_center | 860 | 420 | central model |
| industry_left | 1200 | 87 | right output panel |
| bottom | 793 | 897 | legend/training outputs |

## Region Boxes
| id | x | y | w | h |
|---|---:|---:|---:|---:|
| tcrg | 15 | 87 | 620 | 350 |
| pmcf | 650 | 225 | 420 | 390 |
| industry | 1200 | 87 | 538 | 780 |
| training_objective | 748 | 709 | 292 | 72 |
| legend | 16 | 793 | 340 | 90 |

## Repeated Components
| family | count | cell size | spacing | start x,y |
|---|---:|---|---|---|
| industry_cards | 3 | 252x86 | 19 vertical | 1421,183 |
| outputs | 3 | 143x58 | 35 horizontal | 1218,775 |
| window_tiles | 5 | 50x43 | 14 horizontal | 54,350 |

## Drawing Order
1. background
2. dashed regions and title bars
3. cards and central ellipse
4. connectors
5. labels and formulas
6. mini-chart polylines
7. legend and highlights

## 2026-11-05 coordinate corrections
| id | x | y | w | h |
|---|---:|---:|---:|---:|
| tcrg | 15 | 87 | 604 | 354 |
| circle_texture | 695 | 213 | 399 | 428 |
| core_title | 782 | 308 | 215 | 48 |
| core_description | 777 | 376 | 230 | 134 |
| ribbon | 260 | 475 | 520 | 160 |
| residual | 1255 | 565 | 427 | 109 |
| training | 743 | 707 | 297 | 86 |
| outputs | 1217/1397/1577 | 774 | 143 | 61 |
Draw order: background panels, local decorative texture assets, cards, editable routes, editable typography. Do not hide arrowheads behind circle texture.
