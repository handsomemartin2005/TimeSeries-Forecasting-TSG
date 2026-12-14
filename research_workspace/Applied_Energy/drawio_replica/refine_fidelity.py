from pathlib import Path
import xml.etree.ElementTree as E
import base64
import math

P=Path(__file__).parent
tree=E.parse(P/'RMPF-Orion_before_fidelity_revision.drawio')
root=tree.find('.//root')
cells={c.get('id'):c for c in root}
def style(i,**kw):
    c=cells[i]; parts=c.get('style','').split(';'); d={}
    for s in parts:
        if '=' in s:
            k,v=s.split('=',1);d[k]=v
        elif s:d[s]=None
    d.update({k:str(v) for k,v in kw.items()})
    c.set('style',';'.join(k if v is None else k+'='+v for k,v in d.items())+';')
def geo(i,x,y,w,h):
    cells[i].find('mxGeometry').attrib.update(x=str(x),y=str(y),width=str(w),height=str(h))
def remove(i):
    if i in cells: root.remove(cells.pop(i))
def vertex(i,value,x,y,w,h,st):
    c=E.SubElement(root,'mxCell',id=i,value=value,style=st,vertex='1',parent='1')
    E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'});cells[i]=c
def label(i,value,x,y,w,h,size=22,color='#080808',bold=False,italic=False,align='center'):
    vertex(i,value,x,y,w,h,f'text;html=1;whiteSpace=wrap;overflow=visible;strokeColor=none;fillColor=none;fontFamily=Times New Roman;fontSize={size};fontColor={color};align={align};verticalAlign=middle;spacing=0;fontStyle={(1 if bold else 0)+(2 if italic else 0)};')
def edge(i,pts,color='#0C304F',width=2,arrow=True,curved=False,dotted=False,sz=12):
    remove(i)
    s=f'html=1;noEdgeStyle=1;rounded=1;arcSize=22;curved={int(curved)};strokeColor={color};strokeWidth={width};endArrow={"block" if arrow else "none"};endFill=1;endSize={sz};startArrow=none;'
    if dotted:s+='dashed=1;dashPattern=1 2;fixDash=1;lineCap=round;'
    c=E.SubElement(root,'mxCell',id=i,value='',style=s,edge='1',parent='1');cells[i]=c
    g=E.SubElement(c,'mxGeometry',relative='1',**{'as':'geometry'})
    for p,key in [(pts[0],'sourcePoint'),(pts[-1],'targetPoint')]:E.SubElement(g,'mxPoint',x=str(p[0]),y=str(p[1]),**{'as':key})
    a=E.SubElement(g,'Array',**{'as':'points'})
    for x,y in pts[1:-1]:E.SubElement(a,'mxPoint',x=str(x),y=str(y))
def asset(i,name,x,y,w,h,index=None):
    data=base64.b64encode((P/'assets'/name).read_bytes()).decode()
    vertex(i,'',x,y,w,h,'shape=image;html=1;aspect=fixed;imageAspect=0;image=data:image/png,'+data+';')
    if index is not None:
        c=cells[i];root.remove(c);root.insert(index,c)

# Fonts must apply to every box as well as standalone text.
for i,c in list(cells.items()):
    if i not in ('0','1'):style(i,fontFamily='Times New Roman',fontColor='#080808')

# Delete visually inaccurate approximations, but preserve native semantic frames.
for i in list(cells):
    if i.startswith(('raw_spark','raw_anomaly','raw_marker','trend_spark','head_card_','res_spark','agr_spark','ci_spark','trace_marker_','window_tile_','window_dots','green_ribbon','pmcf_glow','pmcf_core')) or i in ['raw_chart','trend_chart','head_bracket_side','footer_note']:
        remove(i)
style('tcrg_region',fillColor='#F1F8FE',gradientColor='#FFFFFF',gradientDirection='north',strokeColor='#B9D1ED',strokeWidth=1.2,arcSize=18,dashPattern='7 5')
geo('tcrg_region',15,87,604,354)
style('industry_region',fillColor='#FFF9F1',gradientColor='#FFFFFF',gradientDirection='south',strokeColor='#FFDCB8',strokeWidth=1,arcSize=12,dashPattern='7 5')
geo('industry_region',1199,87,539,780)
style('tcrg_pill',fontSize=29,fontColor='#FFFFFF',whiteSpace='nowrap',fillColor='#6992B9',gradientColor='#4F7DA6',gradientDirection='south',strokeColor='#648BB3',arcSize=40,absoluteArcSize=1,shadow=0,spacingLeft=18)
geo('tcrg_pill',31,106,605,52)
geo('title',520,5,714,52);style('title',fontSize=48,fontColor='#0B3353',whiteSpace='nowrap')
geo('raw_label',45,170,195,27);style('raw_label',fontSize=20)
geo('trend_label',451,170,80,27);style('trend_label',fontSize=20)

# Decorative center lies behind all foreground paths and labels.
asset('circle_texture','circle-texture.png',695,213,399,428,3)
asset('aux_ribbon_texture','ribbon.png',260,475,520,160)
for i,name,bbox in [
 ('raw_plot','raw.png',(31,197,221,99)),('trend_plot','trend.png',(383,197,219,99)),
 ('res_plot','residential.png',(1416,178,264,97)),('agr_plot','agriculture.png',(1416,284,264,98)),
 ('ind_plot','industrial.png',(1416,393,264,103)),('window_illustration','windows.png',(48,349,163,60))]:
    asset(i,name,*bbox)

# Separate text lines avoid lines crossing letters.
remove('trend_arrow_label');label('trend_word','Trend',265,213,100,27,22)
label('estimation_word','estimation',264,244,100,25,22)
edge('trend_arrow',[(254,246),(377,246)],width=1.8,sz=10)
remove('score_label');label('window_scoring','Window scoring',247,350,208,27,22)
label('pos_weighting','&amp; positional weighting',239,382,217,25,21)
edge('score_arrow',[(233,380),(460,380)],width=1.6,sz=10)
geo('window_label',57,321,151,28);style('window_label',fontSize=22,fontStyle=0);cells['window_label'].set('value','Sliding window')
geo('wk_label',494,322,80,27);style('wk_label',fontSize=23,fontStyle=3)
for j,(x,w) in enumerate([(473,23),(497,21),(548,20),(569,21)]):
    geo('weight_tile_'+str(j),x,367,w,34)
    style('weight_tile_'+str(j),fillColor='#A9C8EB',gradientColor='#DEEAF8',strokeColor='#96B6DE',shadow=0)
geo('weight_dots',520,367,25,34);style('weight_dots',fontSize=23,fontColor='#080808')
geo('governed_label',640,156,134,86);style('governed_label',fontSize=25,fontColor='#0B2D4C')
edge('tcrg_to_pmcf',[(619,246),(678,248),(746,307)],width=3,color='#234E75',curved=True,sz=25)

# Model typography and latent variable.
geo('pmcf_title',782,305,215,50);style('pmcf_title',fontSize=40,fontColor='#0B2D4C')
remove('pmcf_sub')
for j,line in enumerate(['Prior-guided','Multimodal','Collaborative','Forecasting']):
    label('pmcf_line_'+str(j),line,775,372+j*35,233,36,30,bold=True)
geo('aux_label',523,480,115,86);style('aux_label',fontSize=25,fontColor='#080808',align='center')
edge('aux_to_model',[(639,581),(691,542),(746,493)],color='#397E7A',width=3.5,curved=True,sz=25)
edge('pmcf_to_z',[(1055,395),(1112,395)],width=2.3,sz=16)
geo('z_node',1113,367,60,56);style('z_node',fontSize=35,fontStyle=3,fillColor='#F1EAF8',gradientColor='#FFFFFF',strokeColor='#B79AD3',shadow=0,arcSize=30,fontColor='#251A4B')

geo('industry_title',1256,99,429,36);style('industry_title',fontSize=26)
geo('industry_note',1250,130,440,31);style('industry_note',fontSize=24)
cells['industry_note'].set('value','(separately trained and evaluated)')
geo('res_label',1263,207,143,37);style('res_label',fontSize=26,align='center',whiteSpace='nowrap')
geo('agr_label',1263,311,143,37);style('agr_label',fontSize=26,align='center',whiteSpace='nowrap')
geo('ci_label',1257,397,156,88);style('ci_label',fontSize=26,align='center',whiteSpace='nowrap')
edge('z_trunk',[(1174,395),(1221,395)],arrow=False,width=2.3)
edge('z_to_res',[(1221,395),(1221,228),(1252,228)],width=2.3,sz=11)
edge('z_to_agr',[(1221,351),(1221,332),(1252,332)],width=2.3,sz=11)
edge('z_to_ci',[(1221,395),(1221,446),(1252,446)],width=2.3,sz=11)
edge('head_bracket',[(1681,228),(1705,228),(1705,521),(1469,521),(1469,563)],width=2.3,sz=15)

geo('residual_box',1255,565,427,109);cells['residual_box'].set('value','')
style('residual_box',fillColor='#F3EDF8',gradientColor='#FFFFFF',strokeColor='#DFD1EF',strokeWidth=2,arcSize=54,absoluteArcSize=1,shadow=0)
label('residual_title','Residual Correction',1278,574,380,38,30,'#211354',True)
label('residual_line1','(lags, window statistics, calendar features,',1272,611,394,29,21)
label('residual_line2','base deviation)',1307,637,324,29,21)
for j,(x,col,fill) in enumerate([(1217,'#B4CFED','#E7F2FD'),(1397,'#C4E2C4','#EAF5E7'),(1577,'#F8BF88','#FFF0DF')]):
    geo('output_'+str(j),x,774,143,61)
    style('output_'+str(j),fontSize=34,fontStyle=1,strokeColor=col,fillColor=fill,gradientColor='#FFFFFF',gradientDirection='north',strokeWidth=2,shadow=0,arcSize=28,absoluteArcSize=1)
    edge('res_to_out_'+str(j),[(1469,675),(1469,718),(x+71,718),(x+71,770)] if j!=1 else [(1469,675),(1469,770)],width=2.1,sz=14)
geo('sample_weight',122,606,203,47);style('sample_weight',fontSize=24,fontStyle=0,fillColor='#FFF4E3',gradientColor='#FFFFFF',strokeColor='#FFCE93',strokeWidth=2,shadow=0,arcSize=26,absoluteArcSize=1)
geo('training_objective',743,707,297,86);style('training_objective',fontSize=27,fontColor='#26185A',fillColor='#F3EDF8',gradientColor='#FFFFFF',strokeColor='#CFBBE4',strokeWidth=2,shadow=0,arcSize=80,absoluteArcSize=1)
geo('training_only_label',422,757,174,31);style('training_only_label',fontSize=24,fontStyle=3)
edge('tcrg_to_weight',[(223,441),(223,605)],'#E89C41',2.5,dotted=True,sz=14)
edge('weight_to_objective',[(223,654),(223,750),(743,750)],'#E18C2D',2.5,dotted=True,sz=14)
style('weight_to_objective',arcSize=45)
edge('objective_to_pmcf',[(892,707),(892,579)],'#DE953E',2.5,dotted=True,sz=22)
geo('legend_box',17,793,339,90);style('legend_box',strokeColor='#C7CCD1',strokeWidth=2,arcSize=34,absoluteArcSize=1,shadow=0)
geo('legend_infer_text',157,806,185,30);style('legend_infer_text',fontSize=22)
geo('legend_train_text',157,840,185,30);style('legend_train_text',fontSize=22)
edge('legend_infer',[(53,821),(139,821)],width=2.1,sz=12)
edge('legend_train',[(53,855),(139,855)],'#E18C2D',2.5,dotted=True,sz=13)

# Native editable circular dots accurately reproduce the reference's dotted routes.
def dotted_route(i,pts,color,arrow_size=10):
    remove(i)
    lengths=[math.dist(a,b) for a,b in zip(pts,pts[1:])];total=sum(lengths)
    d=0.;j=0;prefix=0.
    for k in range(int((total-arrow_size-2)/8)+1):
        d=k*8
        while j<len(lengths)-1 and d>prefix+lengths[j]:prefix+=lengths[j];j+=1
        t=(d-prefix)/lengths[j];x=pts[j][0]+t*(pts[j+1][0]-pts[j][0]);y=pts[j][1]+t*(pts[j+1][1]-pts[j][1])
        vertex(i+'_dot_'+str(k),'',x-1.45,y-1.45,2.9,2.9,'ellipse;strokeColor=none;fillColor='+color+';')
    a,b=pts[-2:];L=math.dist(a,b);u=((b[0]-a[0])/L,(b[1]-a[1])/L)
    edge(i,[(b[0]-u[0]*arrow_size,b[1]-u[1]*arrow_size),b],color,1,sz=arrow_size)
dotted_route('tcrg_to_weight',[(223,441),(223,605)],'#E89C41',11)
corner=[(263+40*math.cos(t),710+40*math.sin(t)) for t in [math.pi-math.pi/2*k/20 for k in range(21)]]
dotted_route('weight_to_objective',[(223,654),(223,710)]+corner[1:]+[(743,750)],'#E18C2D',11)
dotted_route('objective_to_pmcf',[(892,707),(892,579)],'#DE953E',17)
dotted_route('legend_train',[(53,855),(139,855)],'#E18C2D',11)
style('z_node',absoluteArcSize=1,arcSize=16)
style('tcrg_region',absoluteArcSize=1,arcSize=68)
style('industry_region',absoluteArcSize=1,arcSize=68)
style('residual_box',fillColor='#F1EBF7',gradientColor='#F8F5FB',gradientDirection='north')
style('training_objective',fillColor='#F1EBF7',gradientColor='#F9F6FC',gradientDirection='north')
style('z_node',fillColor='#EDE5F6',gradientColor='#FAF7FD',gradientDirection='north')
for i,col in [('output_0','#E0EDFB'),('output_1','#E5F2E4'),('output_2','#FEEBD8')]:
    style(i,fillColor=col,gradientColor='#F9FBFD',gradientDirection='north')

# Soft editable shadow layers replace draw.io's hard default shadow.
for i in ['tcrg_region','tcrg_pill','residual_box','training_objective','z_node']:
    c=cells[i];g=c.find('mxGeometry');x,y,w,h=[float(g.get(k)) for k in ['x','y','width','height']]
    st=dict(s.split('=',1) for s in c.get('style').split(';') if '=' in s)
    for n,(delta,opacity) in enumerate([(5,2),(3.5,3),(2,5)]):
        sid=i+'_soft_shadow_'+str(n)
        vertex(sid,'',x+delta/2,y+delta,w,h,f'rounded=1;absoluteArcSize=1;arcSize={st.get("arcSize",40)};strokeColor=none;fillColor=#30445A;opacity={opacity};')
        sh=cells[sid];root.remove(sh);root.insert(list(root).index(c),sh)

# Put semantic text above all assets. Native frames stay below their text.
for c in list(root):
    if c.get('value'):
        root.remove(c);root.append(c)
E.indent(tree,space='  ')
tree.write(P/'RMPF-Orion_overall_framework.drawio',encoding='utf-8',xml_declaration=True)
print('Revised source saved:',len(list(root)),'cells')
