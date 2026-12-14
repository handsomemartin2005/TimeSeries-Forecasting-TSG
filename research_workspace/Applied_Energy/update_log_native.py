from pathlib import Path
p=Path(r'C:\Users\A\Desktop\Applied_Energy\defect-log.md'); s=p.read_text(encoding='utf8')
if '## Pass 3 - Native draw.io Export Review' not in s:
 s=s.replace('## Screenshot Evidence', '''## Pass 3 - Native draw.io Export Review
| issue | observed screenshot | requirement or source evidence | cells to change | patch summary | status |
|---|---|---|---|---|---|
| Reference contained miniature signal plots that were missing from the prior draft | C:/Users/A/Desktop/Applied_Energy/native-preview.png | reference top TCRG strip and output heads use signal thumbnails | tcrg_source, tcrg_out, reshead, agrhead, cihead | added editable line traces, anomaly marker, trend/weight dots, and three head output traces | fixed |
| Native draw.io routing needed verification | C:/Users/A/Desktop/Applied_Energy/native-preview.png | connectors must be visible and semantically routed | all edge cells | exported through native DrawIO.exe with -x -f png -s 2 and inspected result | pass |

## Screenshot Evidence''',1)
s=s.replace('| 3 | C:/Users/A/Desktop/Applied_Energy/replica-pass4.png | full-page | yes | local SVG render of the rebuilt 1773x889 reference-matched canvas |','| 3 | C:/Users/A/Desktop/Applied_Energy/replica-pass4.png | full-page | yes | local SVG render of the rebuilt 1773x889 reference-matched canvas |\n| 4 | C:/Users/A/Desktop/Applied_Energy/native-preview.png | full-page | yes | native draw.io desktop export after adding editable signal plots |')
p.write_text(s,encoding='utf8')
