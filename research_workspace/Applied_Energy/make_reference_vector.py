import xml.etree.ElementTree as ET
from pathlib import Path
src=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_method_flow_optimized.drawio'); out=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_reference_reconstructed.drawio')
tree=ET.parse(src); root=tree.getroot().find('.//root')
def cells(): return root.findall('mxCell')
def find(cid): return next(c for c in cells() if c.get('id')==cid)
def setval(cid,v): find(cid).set('value',v)
def style(cid, repl):
 c=find(cid); st=c.get('style','');
 for old,new in repl.items(): st=st.replace(old,new)
 c.set('style',st)
def setgeom(cid,**kw):
 g=find(cid).find('mxGeometry');
 for k,v in kw.items(): g.set(k,str(v))
def remove(cid):
 c=find(cid); root.remove(c)
def addv(cid,v,x,y,w,h,st):
 c=ET.SubElement(root,'mxCell',{'id':cid,'value':v,'style':st,'vertex':'1','parent':'1'}); ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
def addline(cid,x1,y1,x2,y2,color,width=2,style='edgeStyle=none;html=1;'):
 c=ET.SubElement(root,'mxCell',{'id':cid,'value':'','style':style+f'strokeColor={color};strokeWidth={width};endArrow=none;','edge':'1','parent':'1'}); g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'}); ET.SubElement(g,'mxPoint',{'x':str(x1),'y':str(y1),'as':'sourcePoint'}); ET.SubElement(g,'mxPoint',{'x':str(x2),'y':str(y2),'as':'targetPoint'})
# exact reference labels / style changes
setval('inputs','<b>Multi-source<br>Inputs</b>')
setval('multi','<b>Multi-task Industry Forecasting</b>')
setval('residual','<b>Residual Correction Head</b>')
setval('feedback','<b>Adaptive Feedback Optimization (Diagnosis &amp; Update)</b>')
style('feedback',{'dashed=1;dashPattern=8 8;fillColor=#F4F4F4;strokeColor=#9A9A9A':'fillColor=#E9DDF7;strokeColor=#B39BD8;dashed=0;'})
setgeom('feedback',x=545,y=804,w=735,h=54)
# remove non-reference explanatory text
for cid in ['inputnote','bypass','weight_note','tcrg_note']:
    try: setval(cid,'')
    except StopIteration: pass
setval('trend','<b>Trend Estimation</b><br>(ℓ<sub>1</sub> + λ‖D<sup>3</sup>s‖<sub>1</sub>)')
setval('score','<b>Window Scoring</b><br>A(x<sub>n</sub>)')
setval('weight','<b>Sample Weight</b><br>ω<sub>n</sub> = exp(−βA<sub>n</sub>)')
setval('tcrg_out','')
# make input labels closer to reference, reserve icon spaces
setval('load','<b>Load Series</b><br>(Residents /<br>Agriculture /<br>C&amp;I)')
setval('met','<b>Meteorological<br>Series</b><br>(29 vars)')
setval('cloud','<b>Weather Cloud<br>Image</b>')
setval('event','<b>Event Text</b><br>(policy, alert,<br>activity)')
# remove semantic correction edges that are absent in reference; keep main feedback loop edges to rebuild
for cid in ['e_context_ts','e_weight_train','e_final_feedback','e_feedback_input']:
    try: remove(cid)
    except StopIteration: pass
# exact title highlight bars
highlight='rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#E8DDF6;strokeColor=none;opacity=75;'
addv('tcrg_title_highlight','',250,20,590,28,highlight)
addv('pmcf_title_highlight','',250,211,620,28,highlight)
# small primitive icons for inputs
# load mini chart frame
addv('icon_load_frame','',27,145,48,43,'rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#B9C9E9;strokeWidth=1;')
pts=[(31,177),(37,167),(43,171),(49,159),(55,164),(61,153),(67,160),(72,154)]
for i in range(len(pts)-1): addline(f'load_icon_l{i}',*pts[i],*pts[i+1],'#6B99E8',2)
# sun/cloud icon
addv('icon_sun','',27,299,18,18,'ellipse;fillColor=#FFBF63;strokeColor=#E6A84E;strokeWidth=1;')
addv('icon_cloud1','',40,310,27,13,'ellipse;fillColor=#DDEAF7;strokeColor=#8EADD3;strokeWidth=1;')
addv('icon_cloud2','',33,303,18,18,'ellipse;fillColor=#DDEAF7;strokeColor=#8EADD3;strokeWidth=1;')
# cloud image thumbnail
addv('icon_cloud_img','',27,449,48,48,'rounded=1;whiteSpace=wrap;html=1;fillColor=#C7D8E9;strokeColor=#8EA7C1;strokeWidth=1;')
addv('icon_cloud_img2','',37,464,31,17,'ellipse;fillColor=#FFFFFF;strokeColor=#FFFFFF;strokeWidth=1;')
# document icon
addv('icon_doc','',27,595,45,56,'shape=note;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#8FA6CF;strokeWidth=1;')
for i,y in enumerate([608,620,632,644]): addline(f'doc_l{i}',34,y,64,y,'#6B88B8',2)
# 3D tensor icons for Htime/Htext/Himg and z

def cube(prefix,x,y,w=62,h=48,fill='#D8E6F5',stroke='#8DA8C2'):
 addv(prefix+'_back','',x+10,y-8,w,h,'shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fillColor='+fill+';strokeColor='+stroke+';strokeWidth=1;')
 addv(prefix+'_front','',x,y,w,h,'shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fillColor='+fill+';strokeColor='+stroke+';strokeWidth=1;')
 addline(prefix+'_v1',x+15,y,x+15,y+h,stroke,1); addline(prefix+'_v2',x+31,y,x+31,y+h,stroke,1)
cube('time_cube',638,323,62,48,'#DCEAF8','#95B2D2'); cube('text_cube',638,492,62,48,'#E7DDF5','#B39BD8'); cube('img_cube',638,653,62,48,'#DDEBD5','#9ABD8B'); cube('z_cube',1138,610,55,45,'#E7DDF5','#B39BD8')
# prototype stacked bank shapes
addv('proto_tile1','',775,612,90,38,'shape=parallelogram;perimeter=parallelogramPerimeter;fillColor=#DDEBD5;strokeColor=#8BB174;strokeWidth=1;')
addv('proto_tile2','',775,652,90,38,'shape=parallelogram;perimeter=parallelogramPerimeter;fillColor=#E8F2E2;strokeColor=#8BB174;strokeWidth=1;')
# residual plus circles
addv('plus1','',1460,607,45,45,'ellipse;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#777777;strokeWidth=2;fontSize=22;fontColor=#222222;')
setval('plus1','<b>+</b>')
addv('plus2','',1620,607,45,45,'ellipse;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#777777;strokeWidth=2;fontSize=22;fontColor=#222222;')
setval('plus2','<b>+</b>')
# residual layout matching reference
setgeom('base',x=1315,y=607,w=82,h=42); setgeom('lag',x=1408,y=607,w=72,h=42); setgeom('stats',x=1315,y=661,w=82,h=42); setval('stats','<i>S</i><sub>cal</sub>'); setgeom('mlp',x=1518,y=607,w=78,h=42); setgeom('delta',x=1600,y=607,w=68,h=42); setgeom('final',x=1700,y=607,w=45,h=45)
# remove old residual inner edges and create exact arithmetic flow
for cid in ['r_base_mlp','r_lag_mlp','r_stats_mlp','r_mlp_delta','r_delta_final']:
    try: remove(cid)
    except StopIteration: pass
arr='edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;endArrow=classic;endFill=1;strokeWidth=1.7;strokeColor=#777777;'
def addedge(cid,src,tgt):
 c=ET.SubElement(root,'mxCell',{'id':cid,'value':'','style':arr,'edge':'1','parent':'1','source':src,'target':tgt}); ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
for cid,a,b in [('rr1','base','plus1'),('rr2','lag','plus1'),('rr3','stats','plus1'),('rr4','plus1','mlp'),('rr5','mlp','delta'),('rr6','delta','plus2'),('rr7','plus2','final')]: addedge(cid,a,b)
# rebuild feedback loop like reference (solid purple, thick)
loopstyle='edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;endArrow=classic;endFill=1;strokeWidth=4;strokeColor=#5D318F;'
def addloop(cid,src,tgt,pts):
 c=ET.SubElement(root,'mxCell',{'id':cid,'value':'','style':loopstyle,'edge':'1','parent':'1','source':src,'target':tgt}); g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'}); ar=ET.SubElement(g,'Array',{'as':'points'});
 for x,y in pts: ET.SubElement(ar,'mxPoint',{'x':str(x),'y':str(y)})
addloop('feedback_right','final','feedback',[(1720,700),(1720,830),(1280,830)])
addloop('feedback_left','feedback','inputs',[(545,830),(108,830),(108,741)])
# ensure title highlights behind text by moving to beginning after bg and before regions? append is okay for visual? make no fill would overlay labels; title bars empty only
ET.indent(tree.getroot(),space='  '); out.write_bytes(ET.tostring(tree.getroot(),encoding='utf-8',xml_declaration=True)); print(out)
