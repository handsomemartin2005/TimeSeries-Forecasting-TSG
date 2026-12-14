from pathlib import Path
p=Path(r'C:\Users\A\Desktop\Applied_Energy\defect-log.md'); s=p.read_text(encoding='utf8')
if '## Pass 4 - Literal Reference Reconstruction' not in s:
 s=s.replace('## Screenshot Evidence', '''## Pass 4 - Literal Reference Reconstruction
| issue | observed screenshot | requirement or source evidence | cells to change | patch summary | status |
|---|---|---|---|---|---|
| Earlier versions changed the method layout and labels instead of reproducing the supplied figure | C:/Users/A/AppData/Local/Temp/codex-clipboard-4442af4b-5a5d-4b25-9753-988bc640d1d9.png | user explicitly requires complete replication | major regions and labels | rebuilt a reference-oriented vector version with the original title bars, input rail, TCRG strip, encoder panels, fusion internals, prototype bank, multi-task heads, residual arithmetic, and purple feedback loop | fixed |
| Input icons, tensor blocks, prototype tiles, output curves, and residual plus nodes were missing or generic | reference image | every visible component must be represented | icon_* cells, *_cube cells, proto_tile*, *_plot, plus1/plus2 | added editable primitive approximations for visible micro-components | fixed |

## Screenshot Evidence''',1)
s=s.replace('| 4 | C:/Users/A/Desktop/Applied_Energy/native-preview.png | full-page | yes | native draw.io desktop export after adding editable signal plots |','| 4 | C:/Users/A/Desktop/Applied_Energy/native-preview.png | full-page | yes | native draw.io desktop export after adding editable signal plots |\n| 5 | C:/Users/A/Desktop/Applied_Energy/RMPF-Orion_reference_reconstructed.png | full-page | yes | native draw.io export of literal reference-oriented reconstruction |')
p.write_text(s,encoding='utf8')
