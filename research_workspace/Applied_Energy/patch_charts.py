import xml.etree.ElementTree as ET
from pathlib import Path
p=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_method_flow_optimized.drawio')
tree=ET.parse(p); root=tree.getroot().find('.//root')
def find(cid): return next(c for c in root.findall('mxCell') if c.get('id')==cid)
def setgeom(cid,**kw):
 g=find(cid).find('mxGeometry')
 for k,v in kw.items(): g.set(k,str(v))
def setval(cid,v): find(cid).set('value',v)
def add_vertex(cid,v,x,y,w,h,style):
 c=ET.SubElement(root,'mxCell',{'id':cid,'value':v,'style':style,'vertex':'1','parent':'1'})
 ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
def add_line(cid,x1,y1,x2,y2,color,width=2):
 c=ET.SubElement(root,'mxCell',{'id':cid,'value':'','style':f'edgeStyle=none;html=1;strokeColor={color};strokeWidth={width};endArrow=none;','edge':'1','parent':'1'})
 g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
 ET.SubElement(g,'mxPoint',{'x':str(x1),'y':str(y1),'as':'sourcePoint'}); ET.SubElement(g,'mxPoint',{'x':str(x2),'y':str(y2),'as':'targetPoint'})
setval('tcrg_source',''); setval('tcrg_out','')
for cid in ['reshead','agrhead','cihead']: setgeom(cid,w=175)
frame='rounded=1;whiteSpace=wrap;html=1;arcSize=8;fillColor=#FFFFFF;strokeColor=#D3C9E8;strokeWidth=1;'
add_vertex('src_plot','',264,82,148,55,frame); add_vertex('out_plot','',1340,78,240,62,frame)
src=[(269,122),(282,111),(294,115),(307,101),(320,108),(333,93),(346,106),(359,98),(372,115),(385,95),(398,105),(408,92)]
for i in range(len(src)-1): add_line(f'src_l{i}',*src[i],*src[i+1],'#5B8FF9',2)
add_line('src_spike',346,106,346,88,'#E85A5A',2); add_vertex('src_dot','',342,84,8,8,'ellipse;fillColor=#E85A5A;strokeColor=#E85A5A;')
out=[(1346,125),(1360,113),(1373,116),(1387,104),(1402,112),(1418,101),(1433,114),(1448,95),(1463,107),(1478,93),(1493,108),(1508,100),(1523,113),(1538,96),(1553,106),(1572,91)]
for i in range(len(out)-1): add_line(f'out_l{i}',*out[i],*out[i+1],'#5B8FF9',2)
for j,(x,y) in enumerate([(1373,116),(1433,114),(1493,108),(1553,106)]): add_vertex(f'out_dot{j}','',x-4,y-4,8,8,'ellipse;fillColor=#B9A5DF;strokeColor=#8E7CC3;')
add_vertex('load_chart','',27,142,48,32,'rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#D4E0F7;strokeWidth=1;')
load=[(31,165),(37,157),(43,161),(49,151),(55,158),(61,148),(67,154),(72,149)]
for i in range(len(load)-1): add_line(f'load_l{i}',*load[i],*load[i+1],'#5B8FF9',1.5)
for cid,y,color,prefix in [('res_plot',303,'#A98BD4','res'),('agr_plot',369,'#8BB174','agr'),('ci_plot',435,'#E7A46E','ci')]:
 add_vertex(cid,'',1620,y,105,53,'rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#E2D9EF;strokeWidth=1;')
 pts=[(1626,y+40),(1638,y+30),(1650,y+34),(1662,y+22),(1674,y+29),(1686,y+18),(1698,y+27),(1712,y+15)]
 for i in range(len(pts)-1): add_line(f'{prefix}_l{i}',*pts[i],*pts[i+1],color,2)
for eid,src,tgt in [('e_res_plot','reshead','res_plot'),('e_agr_plot','agrhead','agr_plot'),('e_ci_plot','cihead','ci_plot')]:
 c=ET.SubElement(root,'mxCell',{'id':eid,'value':'','style':'edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;endArrow=classic;endFill=1;strokeWidth=1.5;strokeColor=#777777;','edge':'1','parent':'1','source':src,'target':tgt})
 ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
ET.indent(tree.getroot(),space='  '); tree.write(p,encoding='utf-8',xml_declaration=True); print(p)
