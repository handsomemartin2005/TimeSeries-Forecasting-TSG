from pathlib import Path
import xml.etree.ElementTree as E
import subprocess,json
from native_tensor import add_tensor

base=Path(__file__).resolve().parent
out=base/'Native_tensor_components.drawio'
mx=E.Element('mxfile',host='app.diagrams.net',agent='Codex',version='26.0.16',pages='1')
di=E.SubElement(mx,'diagram',id='native-tensor-study',name='Native tensor components')
m=E.SubElement(di,'mxGraphModel',page='1',pageWidth='1160',pageHeight='470',background='#ffffff',grid='0')
r=E.SubElement(m,'root');E.SubElement(r,'mxCell',id='0');E.SubElement(r,'mxCell',id='1',parent='0')
def n(i,v,x,y,w,h,st):
 c=E.SubElement(r,'mxCell',id=i,value=v,style=st,vertex='1',parent='1');E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'})
def t(i,v,x,y,w,h,size=22,bold=False):
 n(i,v,x,y,w,h,f'text;html=1;whiteSpace=nowrap;fillColor=none;strokeColor=none;fontFamily=Times New Roman;fontSize={size};fontStyle={1 if bold else 0};align=center;verticalAlign=middle;')
n('page','',0,0,1160,470,'fillColor=#ffffff;strokeColor=none;')
t('title','Native draw.io tensor components',20,12,1120,38,28,True)
t('subtitle','3 columns × 4 depth rows × 1 layer  ·  19 editable faces + 12 highlights',20,52,1120,30,19)
report=[]
for j,color in enumerate(['blue','purple','green']):
 x=65+j*380
 report.append(add_tensor(r,f'tensor_{color}',x,112,276,204.9,color=color))
 t(f'label_{color}',color.title(),x,329,276,30,22,True)
 t(f'orig_{color}','Original-size component',x,368,195,24,16)
 add_tensor(r,f'small_{color}',x+203,367,73,54,color=color)
t('edit_note','Ungroup to select a face; duplicate, recolor or resize the grouped component.',20,430,1120,26,18)
E.indent(mx,space='  ');out.write_bytes(E.tostring(mx,encoding='utf-8',xml_declaration=True))
(base/'audit/native_tensor_inventory.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
draw=r'C:\Users\A\AppData\Local\Microsoft\WinGet\Packages\JGraph.Draw_Microsoft.Winget.Source_8wekyb3d8bbwe\DrawIO.exe'
res=subprocess.run([draw,'-x','-f','png','-s','1','-o',str(base/'audit/cube_study_pass1.png'),str(out)],capture_output=True,text=True,timeout=50)
print(res.returncode,res.stdout,res.stderr[-500:]);print(out)
