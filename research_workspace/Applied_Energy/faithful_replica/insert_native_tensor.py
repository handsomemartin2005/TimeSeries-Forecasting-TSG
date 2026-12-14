from pathlib import Path
import json,xml.etree.ElementTree as E,shutil
from native_tensor import add_tensor

base=Path(__file__).resolve().parent
p=base/'RMPF-Orion_faithful.drawio'
backup=base/'audit/before_native_tensor.drawio'
if not backup.exists(): shutil.copy2(p,backup)
tree=E.parse(p);r=tree.getroot().find('.//root')
old=next((c for c in r if c.get('id')=='asset_h_time_tensor'),None)
if old is not None: r.remove(old)
for c in list(r):
    if c.get('id','').startswith('native_h_time_tensor'):r.remove(c)
info=add_tensor(r,'native_h_time_tensor',377,52,72,53,parent='g_time',color='blue')
E.indent(tree.getroot(),space='  ')
tree.write(p,encoding='utf-8',xml_declaration=True)
mp=base/'object-inventory.json';meta=json.loads(mp.read_text(encoding='utf-8'))
meta['assets']=[a for a in meta['assets'] if a['id']!='h_time_tensor']
meta['native_tensors']=[info]
mp.write_text(json.dumps(meta,indent=2,ensure_ascii=False),encoding='utf-8')

# Personal draw.io library: File > Open Library From > Device.
items=[]
for color in ['blue','purple','green']:
    m=E.Element('mxGraphModel');rr=E.SubElement(m,'root');E.SubElement(rr,'mxCell',id='0');E.SubElement(rr,'mxCell',id='1',parent='0')
    add_tensor(rr,'tensor_'+color,0,0,92,68.3,color=color)
    items.append({'xml':E.tostring(m,encoding='unicode'),'w':92,'h':68.3,'title':f'Tensor 3×4×1 · {color}'})
lib=E.Element('mxlibrary');lib.text=json.dumps(items,ensure_ascii=False)
(base/'Native_tensor_library.xml').write_bytes(E.tostring(lib,encoding='utf-8',xml_declaration=True))
print('Inserted native Htime; other objects preserved. Library contains3 grouped components.')
