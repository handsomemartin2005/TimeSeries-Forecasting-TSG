# Layout Grid

## Canvas
- width: 1773
- height: 889
- scale assumption: 1 px logical canvas unit
- margin: 6

## Region Boxes
| id | x | y | w | h |
|---|---:|---:|---:|---:|
| inputs | 6 | 28 | 205 | 713 |
| tcrg | 231 | 15 | 1534 | 165 |
| pmcf | 231 | 206 | 1534 | 556 |
| feedback | 545 | 800 | 735 | 52 |

## Grid Lines
| name | coordinate | purpose |
|---|---:|---|
| top strip | y=15 | TCRG band |
| main band | y=206 | PMCF band |

## Main Alignment Lines
| name | coordinate | purpose |
|---|---:|---|
| tcrg baseline | y=73 | top process cards |
| encoder column | x=252 | three modality encoders |
| fusion column | x=748 | cross-modal attention and prototype prior |
| output column | x=1292 | industry heads and residual correction |

## Repeated Components
| family | count | cell size | spacing | start x,y |
|---|---:|---|---|---|
| input cards | 4 | 183x112 | 37 vertical | 17,130 |
| top cards | 5 | 168-285 wide | 37 horizontal | 254,70 |
| encoders | 3 | 356x138-155 | 31 vertical | 252,256 |

## Drawing Order
1. white background
2. dashed region containers
3. internal boxes and labels
4. explicit orthogonal connectors
5. miniature charts, formulas, and annotations
