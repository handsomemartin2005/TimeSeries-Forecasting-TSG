from pathlib import Path
import xml.etree.ElementTree as E
import json,base64,urllib.parse,shutil,subprocess,time
from native_tensor import add_tensor

BASE=Path(__file__).resolve().parent
CLEAN=BASE/'assets/clean'
CANON=BASE/'RMPF-Orion_faithful.drawio'
BACKUP=BASE/'audit/before_clear_revision.drawio'
if not BACKUP.exists():shutil.copy2(CANON,BACKUP)
tree=E.parse(BACKUP);root=tree.getroot().find('.//root')

# The rest of the diagram is kept as-is; old raster assets and explicitly
# identified generated-image debris are replaced, not painted over.
removed=[]
debris={'fusion_aux','fusion_aux_dot','prior_aux','prior_aux_dot','res_left_bracket','bus_prior_stub','trend_aux','raw_aux','weight_aux','fused_faint'}
for c in list(root):
 i=c.get('id','')
 if i.startswith('asset_') or i.startswith('native_h_time_tensor') or i in debris:
  removed.append(i);root.remove(c)

def find(i):return next(c for c in root if c.get('id')==i)
def origin(i):
 if i in ('0','1'):return (0.,0.)
 c=find(i);g=c.find('mxGeometry');px,py=origin(c.get('parent','1'))
 return px+float(g.get('x',0)),py+float(g.get('y',0))
def node(i,x,y,w,h,st,value='',parent='1'):
 px,py=origin(parent)
 c=E.SubElement(root,'mxCell',id=i,value=value,style=st,vertex='1',parent=parent)
 E.SubElement(c,'mxGeometry',x=str(x-px),y=str(y-py),width=str(w),height=str(h),**{'as':'geometry'})
 return c
def group(i,x,y,w,h,parent='1'):
 return node(i,x,y,w,h,'group;pointerEvents=0;',parent=parent)
def box(i,x,y,w,h,stroke='#C2B4D6',fill='#FFFFFF',dash=False,parent='1',radius=8):
 st=f'rounded=1;absoluteArcSize=1;arcSize={radius};fillColor={fill};strokeColor={stroke};strokeWidth=1.3;'
 if dash:st+='dashed=1;dashPattern=7 4;fixDash=1;'
 return node(i,x,y,w,h,st,parent=parent)
def poly(i,pts,color,width=1.7,parent='1',opacity=100):
 px,py=origin(parent)
 c=E.SubElement(root,'mxCell',id=i,value='',style=f'edgeStyle=none;rounded=0;html=1;endArrow=none;strokeColor={color};strokeWidth={width};opacity={opacity};',edge='1',parent=parent)
 g=E.SubElement(c,'mxGeometry',relative='1',**{'as':'geometry'})
 for pt,name in [(pts[0],'sourcePoint'),(pts[-1],'targetPoint')]:E.SubElement(g,'mxPoint',x=str(pt[0]-px),y=str(pt[1]-py),**{'as':name})
 if len(pts)>2:
  a=E.SubElement(g,'Array',**{'as':'points'})
  for x,y in pts[1:-1]:E.SubElement(a,'mxPoint',x=str(x-px),y=str(y-py))
 return c
def dot(i,cx,cy,rad,fill,stroke='none',sw=1,parent='1'):
 return node(i,cx-rad,cy-rad,rad*2,rad*2,f'ellipse;html=1;fillColor={fill};strokeColor={stroke};strokeWidth={sw};',parent=parent)
def image(i,path,x,y,w,h,parent='1'):
 path=Path(path);data=path.read_bytes()
 if path.suffix=='.svg':
  uri='data:image/svg+xml,'+urllib.parse.quote(data.decode('utf-8'),safe='')
 else:uri='data:image/jpeg,'+base64.b64encode(data).decode('ascii')
 return node(i,x,y,w,h,'shape=image;html=1;imageAspect=0;aspect=fixed;strokeColor=none;fillColor=none;image='+uri+';',parent=parent)
def samples(vals,x,y,w,h):return [(x+i*w/(len(vals)-1),y+(1-v)*h) for i,v in enumerate(vals)]

#7 native tensor groups; no tensor picture assets remain.
tensors=[
 ('h_time',628,310,72,53,'g_time','blue',3,4,None),
 ('h_text',628,475,72,54,'g_text','purple',3,4,None),
 ('h_img',628,644,72,54,'g_image','green',3,4,None),
 ('h_fuse',1153,374,71,55,'g_fusion','purple',3,4,None),
 ('z',1174,632,70,52,'g_prior','purple',3,4,None),
 ('prototype_top',782,619,99,40,'g_prior','blue',5,3,(78,21,22,17)),
 ('prototype_bottom',782,673,99,33,'g_prior','green',5,3,(78,19,22,15)),
]
tensor_info=[]
for name,x,y,w,h,parent,color,cols,rows,geo in tensors:
 ox,oy=origin(parent)
 tensor_info.append(add_tensor(root,'native_tensor_'+name,x-ox,y-oy,w,h,parent,color,cols,rows,geo))

# New high-resolution CC0 cloud photographs and sharp SVG modality icons.
image('clear_weather_icon',CLEAN/'weather_clear.svg',21,305,59,51,'g_input')
image('clear_event_icon',CLEAN/'clipboard-text_clear.svg',23,597,65,79,'g_input')
box('clear_text_card',268,474,75,59,'#C5B0DB',parent='g_text')
image('clear_text_icon',CLEAN/'file-text_clear.svg',286,477,40,53,'g_text')
for name,fn,x,y,w,h,parent in [('input','cloud_input.jpg',20,447,71,76,'g_input'),('encoder','cloud_encoder.jpg',269,644,73,57,'g_image')]:
 image('clear_cloud_'+name,CLEAN/fn,x,y,w,h,parent)
 node('clear_cloud_'+name+'_border',x,y,w,h,'rounded=0;fillColor=none;strokeColor=#B8C8DC;strokeWidth=1.2;',parent=parent)

# Crisp native input/encoder charts. These are schematic traces, not numerical results.
load=[.32,.46,.67,.40,.57,.25,.51,.37,.61,.30,.43,.24,.53,.47,.39,.60,.45,.41]
box('clean_input_chart',22,150,69,64,'#B7BFDA',parent='g_input')
poly('clean_input_blue',samples(load,27,159,58,44),'#6F98DC',1.7,'g_input')
poly('clean_input_purple',samples([.57,.45,.48,.23,.28,.16,.18,.12,.17,.13],57,171,29,35),'#B5A3CF',1.4,'g_input')
box('clean_encoder_chart',268,310,76,57,'#BFC7D4',parent='g_time')
enc=[.40,.58,.37,.75,.43,.60,.47,.64,.31,.52,.27,.57,.39,.56,.44,.81,.96,.53,.33,.45]
poly('clean_encoder_blue',samples(enc,273,320,65,36),'#5E83CA',1.7,'g_time')

# TCRG source chart, anomaly and trend: native frames/lines/circle.
box('clean_tcrg_raw_frame',254,70,169,80,'#D2BFDF',dash=True)
blue=[.41,.56,.53,.71,.78,.64,.80,.62,.67,.53,.56,.43,.48,.37,.50,.42,.57,.34,.43,.29,.54,.61,.36,.79,.42,.55,.51,.59,.54,.66,.75,.91,.77,.63,.48,.44,.32,.38,.27,.35]
poly('clean_tcrg_blue',samples(blue,263,84,151,57),'#5B8FD8',1.8)
red=[.80,.61,.38,.20,.08,.10,.06,.12,.07,.06,.06,.05,.06,.04,.05,.04,.04,.03]
poly('clean_tcrg_red',samples(red,343,87,71,53),'#EE4D52',1.8)
poly('clean_tcrg_spike',[(343,86),(343,119)],'#EE4D52',1.6)
dot('clean_tcrg_spike_dot',343,86,3.1,'#F03C43')

# Window Scoring removes both illegible purple marks; just clean cluster/anomalies.
cluster=[(934,112,3.5),(933,126,3.2),(947,119,2.7),(957,106,3.1),(967,130,3.2),(977,131,3.7),(982,98,2.8),(992,92,3.2),(999,96,3.8),(954,128,2.6)]
for i,(x,y,rad) in enumerate(cluster):dot(f'clean_score_blue_{i}',x,y,rad,'#A9C8F1')
dot('clean_score_anomaly1',984,129,4.6,'#EB5254')
dot('clean_score_anomaly2',998,113,4.3,'#EB5254')

# TCRG output plot retains the same overall wave and separates raw/trend/weight.
box('clean_tcrg_weight_frame',1328,60,267,99,'#BFAAD7',dash=True)
trend=[.45,.53,.71,.81,.73,.59,.53,.51,.46,.40,.43,.51,.50,.57,.56,.65,.72,.90,.72,.52,.40,.35,.39,.42]
points=samples(trend,1340,87,244,55)
for i in [0,2,3,5,7,9,11,13,15,17,20,22,23]:
 px,py=points[i];offset=[3,-4,5,-3,2,-2][i%6]
 dot(f'clean_raw_obs_{i}',px,py+offset,5.1,'#FFFFFF','#B4B5C8',1.5)
poly('clean_tcrg_trend',points,'#5B8FD8',2.0)
for i in [1,6,10,14,18,21]:
 px,py=points[i];dot(f'clean_quality_weight_{i}',px,py,4.4,'#CFB2E3','#9A73B7',1.1)

# Output charts are also native: replace their blurry frame/trace crops.
outputs=[
 ('residents',302,'#A16BC4',[.48,.58,.63,.82,.60,.67,.42,.58,.36,.61,.45,.28,.48,.76,.44,.64,.58,.79,.68,.96,.66,.43,.37,.48]),
 ('agriculture',378,'#95B67C',[.49,.63,.52,.75,.43,.68,.42,.48,.40,.64,.30,.49,.77,.45,.66,.59,.69,.87,.98,.58,.41,.45,.51,.36]),
 ('ci',454,'#EBA267',[.52,.67,.78,.55,.69,.42,.61,.36,.47,.58,.30,.54,.72,.60,.58,.72,.68,.78,.91,.70,.48,.43,.53,.39]),
]
for name,y,col,vals in outputs:
 box('clean_output_'+name,1615,y,128,53,'#C8C5D0',parent='g_heads')
 poly('clean_output_'+name+'_line',samples(vals,1620,y+10,117,32),col,2.2,'g_heads')

# Connect the fused representation down to the prior directly, without the
# ambiguous opposite-pointing faint segment previously copied from the source.
f=find('fused_prior');g=f.find('mxGeometry')
g.find("mxPoint[@as='sourcePoint']").set('y','429')

# Readable residual routing and template freshness.
for c in root:
 if c.get('id')=='bank_ellipsis':c.set('value','⋯')
tree.getroot().set('modified','2026-11-05')
tree.getroot().find('diagram').set('name','RMPF-Orion 清晰原生版')
out=BASE/'RMPF-Orion_clean_native.drawio'
E.indent(tree.getroot(),space='  ')
data=E.tostring(tree.getroot(),encoding='utf-8',xml_declaration=True)
out.write_bytes(data);CANON.write_bytes(data)
summary={'output':str(out),'native_tensor_groups':tensor_info,'removed_old_cells':removed,
 'remaining_old_asset_ids':[c.get('id') for c in root if c.get('id','').startswith('asset_')],
 'photos':['cloud_input.jpg','cloud_encoder.jpg'],'svg_icons':['weather_clear.svg','clipboard-text_clear.svg','file-text_clear.svg'],
 'plot_note':'Native schematic curves for method illustration; not experimental result data.'}
(BASE/'audit/clean_revision_inventory.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
draw=r'C:\Users\A\AppData\Local\Microsoft\WinGet\Packages\JGraph.Draw_Microsoft.Winget.Source_8wekyb3d8bbwe\DrawIO.exe'
target=BASE/'audit/clean_native_pass1.png';start=time.time()
res=subprocess.run([draw,'-x','-f','png','-s','2','-o',str(target),str(out)],capture_output=True,text=True,timeout=55)
assert target.exists() and target.stat().st_mtime>=start-1,'No fresh native export'
print(res.returncode,res.stdout,res.stderr[-500:]);print(out);print('native tensors',len(tensor_info),'old picture IDs remaining',len(summary['remaining_old_asset_ids']))
