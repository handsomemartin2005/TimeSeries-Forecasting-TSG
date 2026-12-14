import xml.etree.ElementTree as ET,re,html
from pathlib import Path
src=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_method_flow_optimized.drawio'); out=Path(r'C:\Users\A\Desktop\Applied_Energy\replica-pass1.svg')
root=ET.parse(src).getroot(); verts={}; edges=[]
for c in root.findall('.//mxCell'):
  if c.get('vertex')=='1':
    g=c.find('mxGeometry');
    if g is None: continue
    verts[c.get('id')]=(float(g.get('x','0')),float(g.get('y','0')),float(g.get('width','0')),float(g.get('height','0')),c.get('value',''),c.get('style',''))
  elif c.get('edge')=='1': edges.append(c)
def cv(st,k,d):
 m=re.search(k+r'=([^;]+)',st); return m.group(1) if m else d
def clean(s):
 s=html.unescape(s or ''); s=re.sub(r'<br\s*/?>','\n',s); s=re.sub(r'<[^>]+>','',s); return s
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1773" height="889" viewBox="0 0 1773 889">','<rect width="1773" height="889" fill="#ffffff"/>','<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6 z" fill="#5e6670"/></marker></defs>','<style>text{font-family:Georgia,serif;fill:#222}.bold{font-weight:700}.small{font-size:10px}.mid{font-size:12px}.title{font-size:17px;font-weight:700}</style>']
for cid,(x,y,w,h,v,st) in verts.items():
 if cid in ('bg','inputs','tcrg','pmcf','feedback'):
  fill=cv(st,'fillColor','#fff'); stroke=cv(st,'strokeColor','#bbb'); dash=' stroke-dasharray="8 8"' if 'dashed=1' in st else ''
  svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"{dash}/>')
for e in edges:
 s=verts.get(e.get('source')); t=verts.get(e.get('target'))
 if not s or not t: continue
 x1=s[0]+s[2]; y1=s[1]+s[3]/2; x2=t[0]; y2=t[1]+t[3]/2
 pts=[(x1,y1)]
 g=e.find('mxGeometry'); arr=g.find('Array') if g is not None else None
 if arr is not None:
  for q in arr.findall('mxPoint'): pts.append((float(q.get('x')),float(q.get('y'))))
 pts.append((x2,y2))
 d=' M'.join([f'{x:.1f},{y:.1f}' for x,y in pts])
 d='M'+d
 st=e.get('style',''); stroke=cv(st,'strokeColor','#5e6670'); dash=' stroke-dasharray="8 8"' if 'dashed=1' in st else ''
 svg.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="2"{dash} marker-end="url(#arr)"/>')
for cid,(x,y,w,h,v,st) in verts.items():
 if cid in ('bg','inputs','tcrg','pmcf','feedback'): continue
 fill=cv(st,'fillColor','#fff'); stroke=cv(st,'strokeColor','#bbb'); dash=' stroke-dasharray="8 8"' if 'dashed=1' in st else ''
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"{dash}/>')
 lines=clean(v).split('\n'); fs=17 if cid in ('tcrg','pmcf','inputs','ts_container','text_container','img_container','fusion','proto','multi','residual') else 12
 if cid in ('inputnote','bypass','weight_note'): fs=10
 yy=y+20
 anchor='middle' if 'align=center' in st else 'start'; xx=x+w/2 if anchor=='middle' else x+10
 for j,line in enumerate(lines[:7]):
  if not line.strip(): continue
  cls=' class="bold"' if j==0 and ('<b>' in v or cid in ('tcrg','pmcf','inputs','ts_container','text_container','img_container','fusion','proto','multi','residual')) else ''
  svg.append(f'<text x="{xx}" y="{yy}" text-anchor="{anchor}" font-size="{fs}"{cls}>{html.escape(line)}</text>'); yy += fs+4
svg.append('</svg>'); out.write_text('\n'.join(svg),encoding='utf8'); print(out)

