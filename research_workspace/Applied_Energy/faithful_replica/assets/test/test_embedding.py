from pathlib import Path
import xml.etree.ElementTree as ET,base64,subprocess,time
from PIL import Image
wd=Path(r'C:\Users\A\Desktop\Applied_Energy\faithful_replica\assets\test')
raw=Path(r'C:\Users\A\Desktop\Applied_Energy\faithful_replica\assets\input_cloud_photo.png').read_bytes()
exe=r'C:\Users\A\AppData\Local\Microsoft\WinGet\Packages\JGraph.Draw_Microsoft.Winget.Source_8wekyb3d8bbwe\DrawIO.exe'
for name,prefix in [('comma','data:image/png,'),('semicolon','data:image/png;base64,')]:
 mx=ET.Element('mxfile',{'host':'app.diagrams.net'});d=ET.SubElement(mx,'diagram',{'id':name,'name':name});m=ET.SubElement(d,'mxGraphModel',{'page':'1','pageWidth':'160','pageHeight':'130'});r=ET.SubElement(m,'root');ET.SubElement(r,'mxCell',{'id':'0'});ET.SubElement(r,'mxCell',{'id':'1','parent':'0'})
 c=ET.SubElement(r,'mxCell',{'id':'im','vertex':'1','parent':'1','value':'','style':'shape=image;html=1;imageAspect=1;image='+prefix+base64.b64encode(raw).decode()+';'});ET.SubElement(c,'mxGeometry',{'x':'0','y':'0','width':'75','height':'80','as':'geometry'})
 path=wd/(name+'.drawio');path.write_bytes(ET.tostring(mx,encoding='utf8'))
 result=subprocess.run([exe,'-x','-f','png','-s','2','-o',str(wd/(name+'.png')),str(path)],capture_output=True,text=True,timeout=40)
 print(name,result.returncode,result.stdout,result.stderr)
 print('png exists', (wd/(name+'.png')).exists())
