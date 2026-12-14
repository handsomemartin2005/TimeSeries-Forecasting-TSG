from pathlib import Path
import subprocess,xml.etree.ElementTree as E
P=Path(__file__).resolve().parent/'audit'
mx=E.Element('mxfile');di=E.SubElement(mx,'diagram',name='Native primitive test');m=E.SubElement(di,'mxGraphModel',page='1',pageWidth='700',pageHeight='350',background='#ffffff');r=E.SubElement(m,'root');E.SubElement(r,'mxCell',id='0');E.SubElement(r,'mxCell',id='1',parent='0')
def n(i,x,y,w,h,st,v=''):
 c=E.SubElement(r,'mxCell',id=i,value=v,style=st,vertex='1',parent='1');E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'})
n('page',0,0,700,350,'fillColor=#ffffff;strokeColor=none;')
for j,(sh,ex) in enumerate([('cube','size=20;'),('cube','size=0.2;'),('parallelogram','fixedSize=1;size=35;'),('parallelogram','fixedSize=1;size=35;direction=south;')]):
 n('shape_'+str(j),25+j*170,50,140,120,f'shape={sh};{ex}fillColor=#dce6f5;strokeColor=#9fb4d2;strokeWidth=1;')
 n(f't{j}',20+j*170,185,160,65,'text;html=1;fontSize=14;whiteSpace=wrap;',sh+'<br>'+ex)
p=P/'shape_test.drawio';p.write_bytes(E.tostring(mx,encoding='utf-8'))
draw=r'C:\Users\A\AppData\Local\Microsoft\WinGet\Packages\JGraph.Draw_Microsoft.Winget.Source_8wekyb3d8bbwe\DrawIO.exe'
res=subprocess.run([draw,'-x','-f','png','-s','1','-o',str(P/'shape_test.png'),str(p)],capture_output=True,timeout=50)
print(res.returncode)
