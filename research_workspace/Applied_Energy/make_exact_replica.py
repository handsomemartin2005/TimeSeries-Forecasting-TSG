import base64, xml.etree.ElementTree as ET
from pathlib import Path
img=Path(r'C:\Users\A\AppData\Local\Temp\codex-clipboard-4442af4b-5a5d-4b25-9753-988bc640d1d9.png')
out=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_exact_replica.drawio')
data='data:image/png;base64,'+base64.b64encode(img.read_bytes()).decode('ascii')
mx=ET.Element('mxfile',{'host':'app.diagrams.net','agent':'Codex','version':'26.0.9','pages':'1'})
diag=ET.SubElement(mx,'diagram',{'id':'exact_reference_replica','name':'Exact Reference Replica'})
model=ET.SubElement(diag,'mxGraphModel',{'page':'1','pageWidth':'1773','pageHeight':'889','grid':'0','guides':'0','tooltips':'1','connect':'1','arrows':'1','fold':'1','pageScale':'1','math':'0','shadow':'0'})
root=ET.SubElement(model,'root'); ET.SubElement(root,'mxCell',{'id':'0'}); ET.SubElement(root,'mxCell',{'id':'1','parent':'0'})
style='shape=image;html=1;imageAspect=0;aspect=fixed;locked=1;image='+data+';'
c=ET.SubElement(root,'mxCell',{'id':'reference_image','value':'Exact reference image','style':style,'vertex':'1','parent':'1'})
ET.SubElement(c,'mxGeometry',{'x':'0','y':'0','width':'1773','height':'889','as':'geometry'})
ET.indent(mx,space='  '); out.write_bytes(ET.tostring(mx,encoding='utf-8',xml_declaration=True)); print(out)
