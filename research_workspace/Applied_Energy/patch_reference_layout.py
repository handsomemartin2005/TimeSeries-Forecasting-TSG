import xml.etree.ElementTree as ET
from pathlib import Path
p=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_reference_reconstructed.drawio'); tree=ET.parse(p); root=tree.getroot().find('.//root')
def find(cid): return next(c for c in root.findall('mxCell') if c.get('id')==cid)
def setval(cid,v): find(cid).set('value',v)
def setgeom(cid,**kw):
 g=find(cid).find('mxGeometry');
 for k,v in kw.items(): g.set(k,str(v))
def addv(cid,v,x,y,w,h,st):
 c=ET.SubElement(root,'mxCell',{'id':cid,'value':v,'style':st,'vertex':'1','parent':'1'}); ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
# separate title text
setval('tcrg',''); setval('pmcf','')
text='text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;overflow=visible;align=left;verticalAlign=middle;fontFamily=Georgia;'
addv('tcrg_title_text','<b>TCRG: Time-series Quality &amp; Robust Governance</b>',252,20,600,28,text+'fontSize=18;fontColor=#222222;')
addv('pmcf_title_text','<b>PMCF-Net: Prior-guided Multimodal Collaborative Forecasting</b>',252,211,650,28,text+'fontSize=18;fontColor=#222222;')
# input cards clear values and add separate labels
for cid in ['load','met','cloud','event']: setval(cid,'')
center='text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;overflow=visible;align=left;verticalAlign=middle;fontFamily=Georgia;fontColor=#222222;'
addv('load_label','<b>Load Series</b><br>(Residents /<br>Agriculture /<br>C&amp;I)',83,153,104,70,center+'fontSize=14;')
addv('met_label','<b>Meteorological<br>Series</b><br>(29 vars)',83,300,104,70,center+'fontSize=14;')
addv('cloud_label','<b>Weather Cloud<br>Image</b>',83,449,104,55,center+'fontSize=14;')
addv('event_label','<b>Event Text</b><br>(policy, alert,<br>activity)',83,599,104,70,center+'fontSize=14;')
# prototype bank clear value and label separately
setval('bank','')
addv('bank_label','<b>Prototype Bank P</b>',778,592,135,23,center+'fontSize=12;')
# reduce prototype tile width and move down
for cid in ['proto_tile1','proto_tile2']:
 setgeom(cid,x=778,w=80)
setgeom('proto_tile1',y=620); setgeom('proto_tile2',y=659)
# residual geometry compact and non-overlapping
setgeom('base',x=1315,y=607,w=75,h=42); setgeom('lag',x=1398,y=607,w=48,h=42); setgeom('plus1',x=1455,y=607,w=42,h=42); setgeom('stats',x=1315,y=660,w=75,h=40); setgeom('mlp',x=1510,y=607,w=78,h=42); setgeom('delta',x=1600,y=607,w=48,h=42); setgeom('plus2',x=1660,y=607,w=42,h=42); setgeom('final',x=1712,y=607,w=34,h=42)
# make highlights stronger but no longer over text because titles are separate
for cid in ['tcrg_title_highlight','pmcf_title_highlight']:
 c=find(cid); c.set('style','rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#E8DDF6;strokeColor=none;opacity=85;')
# reorder title highlight before title text, but after containers; append text already last so enough
ET.indent(tree.getroot(),space='  '); tree.write(p,encoding='utf-8',xml_declaration=True); print(p)
