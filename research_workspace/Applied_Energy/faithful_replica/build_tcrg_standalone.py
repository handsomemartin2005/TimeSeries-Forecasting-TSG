from pathlib import Path
import xml.etree.ElementTree as E
import copy,subprocess,time,math,json

BASE=Path(__file__).resolve().parent
OUT=Path(r'C:\Users\A\Desktop\RMPF-Orion_TCRG_detail.drawio')
SOURCE=Path(r'C:\Users\A\Desktop\RMPF-Orion_TCRG_revised.drawio')
mx=E.Element('mxfile',host='app.diagrams.net',agent='Codex',version='26.0.16',pages='2')

def page(id,name,w,h):
 d=E.SubElement(mx,'diagram',id=id,name=name)
 m=E.SubElement(d,'mxGraphModel',page='1',pageWidth=str(w),pageHeight=str(h),grid='0',background='#FFFFFF',math='0')
 r=E.SubElement(m,'root');E.SubElement(r,'mxCell',id='0');E.SubElement(r,'mxCell',id='1',parent='0')
 return r

class Draw:
 def __init__(self,r):self.r=r
 def n(self,i,x,y,w,h,style,v=''):
  c=E.SubElement(self.r,'mxCell',id=i,value=v,style=style,vertex='1',parent='1')
  E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'})
  return c
 def box(self,i,x,y,w,h,fill='#FFFFFF',stroke='#CFBDDF',radius=16,sw=1.4):
  return self.n(i,x,y,w,h,f'rounded=1;absoluteArcSize=1;arcSize={radius};fillColor={fill};strokeColor={stroke};strokeWidth={sw};')
 def txt(self,i,v,x,y,w,h,size=20,bold=False,color='#292331',italic=False,align='center'):
  return self.n(i,x,y,w,h,f'text;html=1;whiteSpace=nowrap;overflow=visible;fontFamily=Times New Roman;fontSize={size};fontStyle={(1 if bold else 0)+(2 if italic else 0)};fontColor={color};fillColor=none;strokeColor=none;align={align};verticalAlign=middle;spacing=0;',v)
 def line(self,i,pts,color='#36313D',width=1.8,arrow=False,dashed=False):
  st=f'edgeStyle=none;html=1;rounded=0;strokeColor={color};strokeWidth={width};endArrow={"block" if arrow else "none"};endFill=1;endSize=7;'
  if dashed:st+='dashed=1;dashPattern=6 4;fixDash=1;'
  c=E.SubElement(self.r,'mxCell',id=i,value='',style=st,edge='1',parent='1')
  g=E.SubElement(c,'mxGeometry',relative='1',**{'as':'geometry'})
  for p,s in [(pts[0],'sourcePoint'),(pts[-1],'targetPoint')]:E.SubElement(g,'mxPoint',x=str(p[0]),y=str(p[1]),**{'as':s})
  if len(pts)>2:
   a=E.SubElement(g,'Array',**{'as':'points'})
   for x,y in pts[1:-1]:E.SubElement(a,'mxPoint',x=str(x),y=str(y))
  return c
 def dot(self,i,cx,cy,r,fill,stroke='none'):
  return self.n(i,cx-r,cy-r,r*2,r*2,f'ellipse;fillColor={fill};strokeColor={stroke};strokeWidth=1;')

BLUE='#5685C7';GRAY='#A6AEBD';GREEN='#528B86';RED='#CF7275';PURPLE='#8A67AF';INK='#302A39'
def trace(vals,x,y,w,h):return [(x+j*w/(len(vals)-1),y+(1-v)*h) for j,v in enumerate(vals)]

# PAGE1: native extraction of the original top strip with two clean outlet paths.
r1=page('tcrg-compact','01 TCRG 独立简图',1575,292);p=Draw(r1)
p.box('compact_page',0,0,1575,292,'#FFFFFF','none',0,0)
sr=E.parse(SOURCE).getroot().find('.//root')
keep={'tcrg_panel','tcrg_title','tcrg_title_highlight','tcrg_semantic_group'}
for old in sr:
 if old.get('id') in keep or old.get('parent')=='tcrg_semantic_group':
  c=copy.deepcopy(old)
  if c.get('parent')=='1':
   g=c.find('mxGeometry');g.set('x',str(float(g.get('x',0))-212));g.set('y',str(float(g.get('y',0))+6))
  r1.append(c)
p.txt('compact_position_note','Within-window position weights: w(1) ≤ ⋯ ≤ w(K)',490,185,590,25,17,color='#776582')
p.box('compact_predictor',618,224,300,47,'#EFF5FE','#B5CAE6')
p.txt('compact_predictor_label','Prediction network',623,227,290,40,22,True)
p.line('compact_original',[(127,176),(127,248),(618,248)],BLUE,2,True)
p.txt('compact_original_label','Original windows x̃<sub>n</sub>',235,216,310,25,19,color=BLUE)
p.line('compact_training',[(1348,176),(1348,248),(918,248)],PURPLE,2,True,True)
p.txt('compact_train_label','Training-only loss',992,216,290,25,19,True,color=PURPLE)

# PAGE2: full native mechanism illustration.
r=page('tcrg-mechanism','02 TCRG 机理展开（论文推荐）',1680,830);p=Draw(r)
p.box('expanded_page',0,0,1680,830,'#FFFFFF','none',0,0)
p.txt('title','TCRG: Window-level Robust Weighting Mechanism',30,17,1620,40,31,True)
p.txt('subtitle','Reference trend → position-weighted deviation → window weight → robust training',30,59,1620,28,20,color='#75647F')
cards=[('trend',30,345,'(a) Reference trend'),('score',405,465,'(b) Window anomaly score'),('weight',900,300,'(c) Window weight'),('loss',1230,420,'(d) Weighted training')]
for i,x,w,title in cards:
 p.box(i+'_panel',x,105,w,468,'#FBF9FD','#CBB9DD',24,1.5)
 p.box(i+'_header',x+12,119,w-24,38,'#EEE5F5','none',11,0)
 p.txt(i+'_title',title,x+17,119,w-34,38,24,True)
for i,a,b,v in [('ref_to_score',375,405,'s<sub>n</sub>'),('score_to_weight',870,900,'A<sub>n</sub>'),('weight_to_loss',1200,1230,'ω<sub>n</sub>')]:
 p.line(i,[(a,295),(b-1,295)],INK,2.2,True)
 p.txt(i+'_label',v,a-6,267,b-a+12,22,17,italic=True)

#(a) Reference estimation from observed load and meteorological series.
reference=[.26,.34,.40,.45,.50,.57,.59,.61,.63,.64,.62,.65]
observations=[.28,.32,.43,.43,.53,.55,.59,.96,.31,.93,.60,.68]
p.txt('trend_scope','Observed load + weather series z̃',44,165,317,27,20)
p.box('trend_chart',53,214,299,139,'#FFFFFF','#D2D8E3',9,1)
p.box('trend_w1_back',61,222,138,122,'#EFF7F5','none',4,0)
p.box('trend_w2_back',205,222,137,122,'#FFF2F1','none',4,0)
p.line('obs_legend',[(59,201),(78,201)],GRAY,2)
p.txt('obs_legend_text','observed',84,191,90,20,17,color='#68758A',align='left')
p.line('ref_legend',[(204,201),(224,201)],BLUE,2)
p.txt('ref_legend_text','reference',229,191,100,20,17,color=BLUE,align='left')
op=trace(observations,67,235,270,93);rp=trace(reference,67,235,270,93)
p.line('ref_observed',op,GRAY,2)
p.line('ref_fitted',rp,BLUE,2.5)
for i in [7,8,9]:p.dot('ref_abnormal_'+str(i),*op[i],3.5,RED)
p.txt('trend_w1','W₁',95,325,60,21,18,True,GREEN)
p.txt('trend_w2','W₂',245,325,60,21,18,True,RED)
p.txt('trend_objective_intro','Second-order trend filtering',45,369,315,28,21,True)
p.txt('trend_argmin','s* = arg min<sub>s</sub>',48,403,309,30,23,italic=True)
p.txt('trend_objective','‖z̃ − s‖<sub>1</sub> + λ‖D<sup>(2)</sup>s‖<sub>1</sub>',45,438,316,36,23,italic=True)
p.line('trend_term_sep',[(202,487),(202,518)],'#D8CCE2',1)
p.txt('trend_fit_term','observation<br>fidelity',48,482,149,41,18,color='#766583')
p.txt('trend_smooth_term','trend<br>regularity',208,482,147,41,18,color='#766583')
p.txt('trend_use_note','s* is the reference for scoring',45,533,315,26,19,color=BLUE)

#(b) Residuals and position weights, no fixed schedule claimed.
for i,x,vals,ref,col in [('w1',430,observations[:6],reference[:6],GREEN),('w2',655,observations[6:],reference[6:],RED)]:
 p.txt(i+'_name',f'{"W₁" if i=="w1" else "W₂"}: {"small" if i=="w1" else "large"} deviation',x-5,166,195,25,19,True,col)
 p.box(i+'_chart',x,200,185,87,'#FFFFFF','#D3D9E3',8,1)
 pp=trace(vals,x+11,211,163,61);ss=trace(ref,x+11,211,163,61)
 for k,(v,s) in enumerate(zip(pp,ss)):p.line(i+'_residual_'+str(k),[v,s],col,2)
 p.line(i+'_ref',ss,BLUE,2)
 p.line(i+'_obs',pp,col,1.6)
p.txt('point_deviation','r<sub>n</sub><sup>(k)</sup> = |x̃<sub>n</sub><sup>(k)</sup> − s<sub>n</sub><sup>(k)</sup>|',424,298,427,35,23,italic=True)
p.txt('position_weights_title','Within-window position weights w(k)',421,342,433,26,20,True)
for k,v in enumerate([.25,.40,.55,.70,.85,1.]):
 xx=440+k*29;hh=v*51
 p.box('pos_w_'+str(k),xx,426-hh,18,hh,'#B59ACC','none',3,0)
p.line('position_axis',[(436,427),(612,427)],'#BEB3C8',1)
p.txt('pos_older','older',433,430,75,22,16,color='#796587')
p.txt('pos_recent','recent',552,430,75,22,16,color='#796587')
p.line('position_direction',[(498,443),(552,443)],'#9576B0',1.2,True)
p.txt('pos_monotonic','w(1) ≤ ⋯ ≤ w(K)',635,375,213,28,21,italic=True)
p.txt('pos_role','Recent deviations<br>receive more weight',635,408,213,44,18,color='#796587')
p.box('score_formula_box',425,466,425,48,'#F1E9F8','#D5C3E4',10,1)
p.txt('score_equation','A<sub>n</sub> = ∑<sub>k=1</sub><sup>K</sup> w(k) r<sub>n</sub><sup>(k)</sup>',430,469,415,40,26,italic=True)
p.box('low_score',435,531,178,25,'#E7F3EF','none',6,0)
p.txt('low_score_label','W₁ → low A₁',437,532,174,22,19,True,GREEN)
p.box('high_score',653,531,178,25,'#FBEDEC','none',6,0)
p.txt('high_score_label','W₂ → high A₂',655,532,174,22,19,True,RED)

#(c) Continuous inverse mapping, beta>0, repeated W1/W2.
p.txt('weight_equation','ω<sub>n</sub> = exp(−β A<sub>n</sub>)',915,168,270,37,25,italic=True)
p.txt('weight_beta','β > 0',929,206,240,25,20,italic=True)
p.line('weight_axis_y',[(946,359),(946,246)],'#8C8198',1.4,True)
p.line('weight_axis_x',[(946,359),(1174,359)],'#8C8198',1.4,True)
p.txt('weight_y_label','ω<sub>n</sub>',910,291,31,25,21,italic=True)
p.txt('weight_one','1',925,251,17,22,16)
p.txt('weight_zero','0',925,347,17,22,16)
p.txt('weight_x_label','A<sub>n</sub>',1152,366,34,25,20,italic=True)
curve=[(946+i*218/50,359-100*math.exp(-3*i/50)) for i in range(51)]
p.line('weight_decay',curve,PURPLE,2.4)
for i,t,col,label in [('lo',.12,GREEN,'W₁'),('hi',.7,RED,'W₂')]:
 x=946+218*t;y=359-100*math.exp(-3*t)
 p.line('weight_guide_'+i,[(x,359),(x,y)],col,1,False,True)
 p.dot('weight_point_'+i,x,y,4.2,col)
 p.txt('weight_point_label_'+i,label,x+5,y-20,36,25,18,True,col)
p.txt('weight_window_role','Window-level training weight',913,401,275,27,20,True)
for i,y,f,col,label in [('lo',451,math.exp(-3*.12),GREEN,'W₁'),('hi',494,math.exp(-3*.7),RED,'W₂')]:
 p.txt('weight_bar_label_'+i,label,915,y-4,43,28,20,True,col)
 p.box('weight_bar_bg_'+i,968,y,161,17,'#E8E1EF','none',5,0)
 p.box('weight_bar_'+i,968,y,161*f,17,col,'none',5,0)
 p.txt('weight_bar_word_'+i,'high' if i=='lo' else 'low',1136,y-3,52,24,17,color=col)
p.txt('weight_explainer','Higher A<sub>n</sub> → lower ω<sub>n</sub>',913,536,275,27,20,True)

#(d) Data errors and window weights are separate factors.
p.txt('error_definition','e<sub>n</sub> = |ŷ<sub>n</sub> − y<sub>n</sub>|',1245,168,390,35,25,italic=True)
p.txt('loss_interpretation','Prediction error × window weight',1245,207,390,27,20)
for i,y,col,label in [('lo',251,GREEN,'W₁'),('hi',313,RED,'W₂')]:
 p.box('loss_term_'+i,1252,y,374,47,'#EAF4F0' if i=='lo' else '#FCF0EF','#C7DCD4' if i=='lo' else '#E5C6C8',12,1)
 p.txt('loss_term_label_'+i,label,1260,y+6,45,32,21,True,col)
 p.txt('loss_product_'+i,'ω₁ e₁' if i=='lo' else 'ω₂ e₂',1310,y+3,165,39,25,True,col,True)
 p.txt('loss_weight_word_'+i,'high weight' if i=='lo' else 'low weight',1478,y+6,137,32,20,color=col)
p.txt('loss_sum_hint','Aggregate all N training windows',1245,379,390,28,20,True)
p.box('loss_final_box',1248,418,384,62,'#F0E8F7','#C7B3DA',12,1.3)
p.txt('loss_final','L<sub>TCRG</sub> = (1/N) ∑<sub>n=1</sub><sup>N</sup> ω<sub>n</sub> e<sub>n</sub>',1251,426,378,44,26,italic=True)
p.txt('loss_effect','For equal prediction errors,<br>a lower weight reduces loss contribution.',1248,500,384,53,19,color='#725E83')

# Bottom predictor context: observations preserved; training update only to model.
p.txt('data_lane_title','DATA PATH',31,612,200,25,17,True,BLUE,align='left')
p.box('raw_window',30,650,330,84,'#F0F6FE','#B3C9E5',18,1.5)
p.txt('raw_window_label','Original windows x̃<sub>n</sub>',40,659,310,31,24,True)
p.txt('raw_window_note','Observed values are retained',40,696,310,24,19,color=BLUE)
p.box('predictor',445,650,285,84,'#EEE6F5','#BDA5D5',18,1.6)
p.txt('predictor_label','Prediction network f<sub>θ</sub>',453,661,269,30,24,True)
p.txt('predictor_name','PMCF-Net',453,698,269,23,19,color='#766285')
p.box('prediction',820,650,190,84,'#F0F6FE','#B3C9E5',18,1.5)
p.txt('prediction_label','Prediction ŷ<sub>n</sub>',827,671,176,36,23,True)
p.box('target',1050,650,170,84,'#FAFAFC','#D0CCD7',18,1.4)
p.txt('target_label','Target y<sub>n</sub>',1057,671,156,36,23,True)
p.line('data_to_predictor',[(360,692),(444,692)],BLUE,2.3,True)
p.line('predictor_to_output',[(730,692),(819,692)],BLUE,2.3,True)
p.line('prediction_to_loss',[(915,650),(915,604),(1352,604),(1352,574)],BLUE,1.8,True)
p.line('target_to_loss',[(1135,650),(1135,625),(1467,625),(1467,574)],'#92849E',1.8,True)
p.txt('error_input_label','prediction + target',1232,582,122,20,15,color='#71607F',align='left')
p.line('train_update',[(1650,449),(1665,449),(1665,788),(588,788),(588,735)],PURPLE,2.3,True,True)
p.txt('training_update_label','TRAINING ONLY  ·  update predictor parameters θ',803,752,796,28,20,True,PURPLE)
p.txt('schematic_note','Traces and bar lengths are schematic; the position-weight schedule is not prescribed.',31,790,1020,24,16,color='#817487',align='left')

E.indent(mx,space='  ')
OUT.write_bytes(E.tostring(mx,encoding='utf-8',xml_declaration=True))
(BASE/'RMPF-Orion_TCRG_detail.drawio').write_bytes(OUT.read_bytes())
draw=r'C:\Users\A\AppData\Local\Microsoft\WinGet\Packages\JGraph.Draw_Microsoft.Winget.Source_8wekyb3d8bbwe\DrawIO.exe'
for k,name in [(0,'tcrg_standalone_compact'),(1,'tcrg_standalone_mechanism')]:
 out=BASE/'audit'/f'{name}.png';start=time.time()
 res=subprocess.run([draw,'-x','-f','png','-s','1.5','--page-index',str(k),'-o',str(out),str(OUT)],capture_output=True,text=True,timeout=50)
 assert res.returncode==0 and out.exists() and out.stat().st_mtime>=start-1
 print(out)
print(OUT)
