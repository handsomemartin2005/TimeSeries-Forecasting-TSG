from pathlib import Path
import xml.etree.ElementTree as E
import shutil,json,subprocess,time

BASE=Path(__file__).resolve().parent
SOURCE=BASE/'RMPF-Orion_clean_native.drawio'
BACKUP=BASE/'audit/before_tcrg_semantic_revision.drawio'
if not BACKUP.exists():shutil.copy2(SOURCE,BACKUP)
tree=E.parse(BACKUP);root=tree.getroot().find('.//root')
removed=[]
keep={'page','g_input','tcrg_panel','tcrg_title','tcrg_title_highlight'}
remove_exact={'legend_trend','raw_trend','trend_score','score_weight','weight_plot','tcrg_down','rail_top'}
prefixes=('trend','score','weight','legend','clean_tcrg','clean_score','clean_raw_obs','clean_quality_weight')
for c in list(root):
 i=c.get('id','')
 if i in keep:continue
 if c.get('parent')=='1' and (i in remove_exact or i.startswith(prefixes)):
  removed.append(i);root.remove(c)

# New strip is a native group with independent pictograms and labels.
g=E.SubElement(root,'mxCell',id='tcrg_semantic_group',value='',style='group;pointerEvents=0;',vertex='1',connectable='0',parent='1')
E.SubElement(g,'mxGeometry',x='232',y='14',width='1535',height='165',**{'as':'geometry'})
positions={}
blue='#5A86CC';observed='#A0ABC0';green='#538B88';red='#D67073';ink='#272332';purple='#8664AF'

def n(i,x,y,w,h,st,value='',parent='tcrg_semantic_group'):
 if parent=='tcrg_semantic_group':xx,yy=x-232,y-14
 else:xx,yy=x,y
 c=E.SubElement(root,'mxCell',id='tcrg_new_'+i,value=value,style=st,vertex='1',parent=parent)
 E.SubElement(c,'mxGeometry',x=str(xx),y=str(yy),width=str(w),height=str(h),**{'as':'geometry'})
 positions[i]=(x,y,w,h)
 return c
def box(i,x,y,w,h,fill='#FCFAFF',stroke='#C8B5DD',sw=1.3,radius=14):
 return n(i,x,y,w,h,f'rounded=1;absoluteArcSize=1;arcSize={radius};fillColor={fill};strokeColor={stroke};strokeWidth={sw};')
def text(i,label,x,y,w,h,size=17,bold=True,color=ink,italic=False,align='center',parent='tcrg_semantic_group'):
 fs=(1 if bold else 0)+(2 if italic else 0)
 return n(i,x,y,w,h,f'text;html=1;whiteSpace=nowrap;overflow=visible;fillColor=none;strokeColor=none;fontFamily=Times New Roman;fontSize={size};fontStyle={fs};fontColor={color};align={align};verticalAlign=middle;spacing=0;',label,parent)
def line(i,pts,color=ink,width=1.6,arrow=False,dashed=False,parent='tcrg_semantic_group'):
 ox,oy=(232,14) if parent=='tcrg_semantic_group' else (0,0)
 st=f'edgeStyle=none;html=1;rounded=0;strokeColor={color};strokeWidth={width};endArrow={"block" if arrow else "none"};endFill=1;endSize=6;'
 if dashed:st+='dashed=1;dashPattern=5 4;fixDash=1;'
 c=E.SubElement(root,'mxCell',id='tcrg_new_'+i,value='',style=st,edge='1',parent=parent)
 gg=E.SubElement(c,'mxGeometry',relative='1',**{'as':'geometry'})
 for pt,label in [(pts[0],'sourcePoint'),(pts[-1],'targetPoint')]:
  E.SubElement(gg,'mxPoint',x=str(pt[0]-ox),y=str(pt[1]-oy),**{'as':label})
 if len(pts)>2:
  aa=E.SubElement(gg,'Array',**{'as':'points'})
  for x,y in pts[1:-1]:E.SubElement(aa,'mxPoint',x=str(x-ox),y=str(y-oy))
 return c
def dot(i,x,y,rad,fill,stroke='none'):
 return n(i,x-rad,y-rad,rad*2,rad*2,f'ellipse;fillColor={fill};strokeColor={stroke};strokeWidth=1;')
def trace(vals,x,y,w,h):return [(x+j*w/(len(vals)-1),y+(1-v)*h) for j,v in enumerate(vals)]

text('scope','Load + meteorological time series',1165,24,555,25,17,False,color='#6F617D',align='right')
stages=[('observed',254,170,'Observed Series'),('trend',455,250,'Trend Estimation'),('score',736,326,'Window Anomaly Score'),('weight',1093,252,'Sample Weight'),('loss',1376,369,'Weighted Training Loss')]
for i,x,w,title in stages:
 box(i+'_card',x,64,w,106,fill='#FFFFFF' if i=='observed' else '#F9F5FD')
 text(i+'_title',title,x+5,66,w-10,27,20 if i in ('observed','score') else 21)
for i,x1,x2 in [('obs_trend',424,455),('trend_score',705,736),('score_weight',1062,1093),('weight_loss',1345,1376)]:
 line(i,[(x1,117),(x2-2,117)],width=2.2,arrow=True)

# Schematic observation and the same reference trend in the second card.
trend=[.39,.46,.53,.61,.66,.63,.58,.53,.51,.50,.52,.56,.63,.68,.72,.68,.61,.57,.53,.49]
raw=[.39,.51,.48,.65,.61,.70,.55,.60,.48,.57,.51,.92,.60,.73,.68,.74,.58,.62,.48,.51]
line('input_trace',trace(raw,267,99,143,46),blue,1.7)
spike=trace(raw,267,99,143,46)[11];dot('input_anomaly',spike[0],spike[1],3.1,red)
text('input_symbol','z̃  →  windows x̃<sub>n</sub>',266,147,146,19,15,False,italic=True)
line('observed_legend',[(468,97),(483,97)],observed,1.5)
text('observed_legend_text','observed',486,89,62,16,12,False,color='#677487',align='left')
line('trend_legend',[(592,97),(608,97)],blue,2)
text('trend_legend_text','reference',611,89,76,16,12,False,color=blue,align='left')
line('trend_raw_trace',trace(raw,469,107,221,32),observed,1.35)
line('trend_ref_trace',trace(trend,469,107,221,32),blue,2.0)
dot('trend_outlier',*trace(raw,469,107,221,32)[11],2.5,red)
text('trend_equation','min<sub>s</sub> ‖z̃ − s‖<sub>1</sub> + λ‖D<sup>(2)</sup>s‖<sub>1</sub>',466,144,228,23,15,False,italic=True)

# Two aligned windows, residual segments and matched low/high anomaly labels.
ref=[.28,.37,.45,.51,.56,.60,.66]
w1=[.32,.34,.47,.48,.60,.57,.69]
w2=[.32,.34,.47,.48,.96,.31,.94]
for i,x,vals,col,label in [('w1',753,w1,green,'W₁: low A₁'),('w2',911,w2,red,'W₂: high A₂')]:
 text(i+'_label',label,x,89,137,17,13,True,color=col)
 box(i+'_window',x+6,107,124,30,fill='#FFFFFF',stroke='#D5D9E2',sw=.7,radius=4)
 p_ref=trace(ref,x+13,110,110,24);p_raw=trace(vals,x+13,110,110,24)
 for j,(pr,po) in enumerate(zip(p_ref,p_raw)):
  line(i+f'_residual{j}',[pr,po],col,1.5)
 line(i+'_ref',p_ref,blue,1.5)
 line(i+'_obs',p_raw,col,1.4)
text('score_formula','A<sub>n</sub> = ∑<sub>k</sub> w(k)|x̃<sub>n</sub><sup>(k)</sup> − s<sub>n</sub><sup>(k)</sup>|',745,140,308,25,17,False,italic=True)

# Sample weights correspond to the same W1/W2 windows, no arbitrary scatter.
text('weight_w1','W₁',1105,96,29,20,15,True,color=green)
text('weight_w2','W₂',1105,122,29,20,15,True,color=red)
box('weight_bg1',1142,100,136,11,'#E7E2EE','none',0,radius=4)
box('weight_bg2',1142,126,136,11,'#E7E2EE','none',0,radius=4)
box('weight_bar1',1142,100,119,11,'#70A39F','none',0,radius=4)
box('weight_bar2',1142,126,28,11,'#DA9294','none',0,radius=4)
text('weight_high','high',1286,96,47,20,13,False,color=green)
text('weight_low','low',1286,122,47,20,13,False,color=red)
text('weight_formula','ω<sub>n</sub> = exp(−βA<sub>n</sub>)',1105,144,228,23,18,False,italic=True)

# Explicit training objective: same window weights multiply prediction errors.
box('loss_term1',1391,98,98,25,'#EAF3F0','#BBD5CB',.8,radius=6)
box('loss_term2',1521,98,98,25,'#FCF0EF','#E2BABB',.8,radius=6)
text('loss_term1_text','ω₁ |ŷ₁ − y₁|',1394,98,92,25,16,True,color=green,italic=True)
text('loss_plus','+',1491,98,28,25,19)
text('loss_term2_text','ω₂ |ŷ₂ − y₂|',1524,98,92,25,16,True,color=red,italic=True)
text('loss_more','+ ⋯',1627,98,64,25,18)
text('loss_formula','L<sub>TCRG</sub> = (1/N) ∑<sub>n</sub> ω<sub>n</sub> |ŷ<sub>n</sub> − y<sub>n</sub>|',1385,130,350,28,20,False,italic=True)
text('loss_inputs','ŷ<sub>n</sub>: prediction     y<sub>n</sub>: target',1421,155,280,14,12,False,color='#756882')

# Original observations feed the encoder. Reference trend does not replace input.
line('input_into_observed',[(210,110),(253,110)],'#604781',1.9,True,parent='1')
line('original_to_encoder',[(339,170),(339,193),(242,193),(242,339),(267,339)],blue,1.6,True,parent='1')
text('original_route_label','Original windows → encoder',351,181,243,18,14,False,color=blue,align='left',parent='1')
# Training control to the PMCF container; no cleaned-signal output.
line('loss_to_model',[(1560,170),(1560,205)],purple,1.7,True,True,parent='1')
text('training_route_label','Training only',1575,181,139,18,14,True,color=purple,align='left',parent='1')
text('score_recency_note','w(k): more weight near the forecast time',738,182,332,17,13,False,color='#756882',parent='1')

tree.getroot().find('diagram').set('name','RMPF-Orion TCRG语义修订')
E.indent(tree.getroot(),space='  ')
out=BASE/'RMPF-Orion_TCRG_revised.drawio';out.write_bytes(E.tostring(tree.getroot(),encoding='utf-8',xml_declaration=True))
(BASE/'audit/tcrg_revision_removed.json').write_text(json.dumps(removed,indent=2),encoding='utf-8')
draw=r'C:\Users\A\AppData\Local\Microsoft\WinGet\Packages\JGraph.Draw_Microsoft.Winget.Source_8wekyb3d8bbwe\DrawIO.exe'
target=BASE/'audit/tcrg_semantic_pass1.png';start=time.time()
res=subprocess.run([draw,'-x','-f','png','-s','2','-o',str(target),str(out)],capture_output=True,text=True,timeout=55)
assert target.exists() and target.stat().st_mtime>=start-1
print(res.returncode,res.stdout,res.stderr[-500:]);print(out)
