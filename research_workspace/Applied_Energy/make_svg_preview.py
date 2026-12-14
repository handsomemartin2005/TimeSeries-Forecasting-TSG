import xml.etree.ElementTree as ET,re,html
from pathlib import Path
src=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_method_flow_optimized.drawio')
out=Path(r'C:\Users\A\Desktop\Applied_Energy\diagram-preview.svg')
root=ET.parse(src).getroot()
ns={'m':'http://www.w3.org/1999/xhtml'}
verts={}; edges=[]
for c in root.findall('.//mxCell'):
    if c.get('vertex')=='1':
        g=c.find('mxGeometry');
        if g is None: continue
        x=float(g.get('x','0')); y=float(g.get('y','0')); w=float(g.get('width','0')); h=float(g.get('height','0'))
        verts[c.get('id')]=(x,y,w,h,c.get('value',''),c.get('style',''))
    elif c.get('edge')=='1': edges.append(c)

def clean(v):
    v=html.unescape(v or '')
    v=re.sub(r'<br\s*/?>','\n',v)
    v=re.sub(r'<[^>]+>','',v)
    return v.replace('&amp;','&')
def color(style,key,default):
    m=re.search(key+r'=([^;]+)',style); return m.group(1) if m else default
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1100" viewBox="0 0 1800 1100">','<rect width="1800" height="1100" fill="white"/>','<style>text{font-family:Arial,sans-serif;fill:#1f2937} .small{font-size:12px}.mid{font-size:14px}.title{font-size:18px;font-weight:700}.box{stroke-width:2}.dash{stroke-dasharray:8 8}</style>']
# edges first
for e in edges:
    s=verts.get(e.get('source')); t=verts.get(e.get('target'))
    if not s or not t: continue
    x1=s[0]+s[2]; y1=s[1]+s[3]/2; x2=t[0]; y2=t[1]+t[3]/2
    st=e.get('style',''); stroke=color(st,'strokeColor','#5e6670'); dash=' stroke-dasharray="8 8"' if 'dashed=1' in st else ''
    svg.append(f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" fill="none" stroke="{stroke}" stroke-width="2"{dash} marker-end="url(#arr)"/>')
svg.insert(2,'<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L8,3 L0,6 z" fill="#5e6670"/></marker></defs>')
for i,(cid,(x,y,w,h,v,st)) in enumerate(verts.items()):
    fill=color(st,'fillColor','#ffffff'); stroke=color(st,'strokeColor','#b7b7b7'); dash=' dash' if 'dashed=1' in st else ''
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" class="box{dash}"/>')
    txt=clean(v); lines=txt.split('\n')
    fs=18 if cid.endswith('region') or cid=='main_title' else 13
    if cid in ('tcrg_note','input_note','tcrg_output_note','training_note','label_weight','label_bypass','label_arch'): fs=11
    yy=y+22
    for li,line in enumerate(lines[:7]):
        if not line.strip(): continue
        weight='font-weight="700"' if li==0 and ('<b>' in v or cid.endswith('region')) else ''
        anchor='middle' if 'align=center' in st else 'start'; xx=x+w/2 if anchor=='middle' else x+10
        svg.append(f'<text x="{xx}" y="{yy}" text-anchor="{anchor}" font-size="{fs}" {weight}>{html.escape(line)}</text>'); yy+=fs+4
svg.append('</svg>'); out.write_text('\n'.join(svg),encoding='utf8'); print(out)
