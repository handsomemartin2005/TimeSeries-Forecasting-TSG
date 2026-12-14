from pathlib import Path
p=Path(r'C:\Users\A\Desktop\Applied_Energy\defect-log.md'); s=p.read_text(encoding='utf8')
insert='''## Pass 2 - Screenshot Review
| issue | observed screenshot | requirement or source evidence | cells to change | patch summary | status |
|---|---|---|---|---|---|
| Previous draft looked like a generic re-layout rather than a visual replica | codex-clipboard-5f6a6c28-cfb5-4a09-8088-46ec769702de.png | user reference uses a narrow left input rail, shallow TCRG strip, dense PMCF interior, and serif paper-figure styling | all major region cells | rebuilt canvas at 1773x889 with reference geometry, palette, typography, and component density while retaining semantic corrections | fixed |
| Previous draft omitted reference-like internal stages | user reference shows RevIN/Patch/Encoder, Q/K/V/Attn/Add/FFN, prototype bank/similarity/z, and residual arithmetic | visual replication requires visible submodules | ts_container, fusion, proto, residual | added editable internal blocks and labels for each stage | fixed |
| Previous draft used oversized empty regions and generic output blocks | user reference has compact grouped panels and explicit heads | match layout hierarchy and visual language | multi, residual, input cards | compacted groups and restored pale lavender/green/orange styling | fixed |

'''
s=s.replace('## Screenshot Evidence',insert+'## Screenshot Evidence',1)
s=s.replace('| 2 | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | full-page | yes | local SVG render of the complete 1800x1100 logical canvas |','| 2 | C:/Users/A/Desktop/Applied_Energy/diagram-svg-pass1.png | full-page | yes | local SVG render of the complete 1800x1100 logical canvas |\n| 3 | C:/Users/A/Desktop/Applied_Energy/replica-pass4.png | full-page | yes | local SVG render of the rebuilt 1773x889 reference-matched canvas |')
p.write_text(s,encoding='utf8')
