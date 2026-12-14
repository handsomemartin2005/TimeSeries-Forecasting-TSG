from pathlib import Path
import base64, json, xml.etree.ElementTree as ET
from native_tensor import add_tensor

WORK = Path(__file__).resolve().parent
OUT = WORK / 'RMPF-Orion_faithful.drawio'
W, H = 1774, 887
mx = ET.Element('mxfile', host='app.diagrams.net', agent='Codex', version='26.0.16', pages='1')
d = ET.SubElement(mx, 'diagram', id='faithful-reference', name='RMPF-Orion')
m = ET.SubElement(d, 'mxGraphModel', dx=str(W), dy=str(H), page='1', pageWidth=str(W), pageHeight=str(H), pageScale='1', grid='0', guides='1', tooltips='1', connect='1', arrows='1', fold='1', math='0', shadow='0', background='#FFFFFF')
r = ET.SubElement(m, 'root')
ET.SubElement(r, 'mxCell', id='0')
ET.SubElement(r, 'mxCell', id='1', parent='0')
positions = {}
group_origins = {'1': (0, 0)}
meta = {'source': 'user reference f2759702', 'canvas': [W,H], 'native_text': [], 'assets': [], 'edges': []}

def group(i, x, y, w, h):
    c = ET.SubElement(r, 'mxCell', id=i, value='', style='group;pointerEvents=0;', vertex='1', connectable='0', parent='1')
    ET.SubElement(c, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as':'geometry'})
    group_origins[i] = (x, y)

def node(i, x,y,w,h, style, value='', parent='1'):
    px,py = group_origins[parent]
    c = ET.SubElement(r, 'mxCell', id=i, value=value, style=style, vertex='1', parent=parent)
    ET.SubElement(c, 'mxGeometry', x=str(x-px), y=str(y-py), width=str(w), height=str(h), **{'as':'geometry'})
    positions[i] = (x,y,w,h)
    return c

def rect(i,x,y,w,h,fill,stroke='none',radius=10,sw=1.5,dashed=False,shadow=False,gradient=None,parent='1',opacity=100):
    if shadow:
        # Native default shadows are dark and hard-edged. Use faint editable
        # offset silhouettes to match the pale original without rasterizing panels.
        for j,(dy,op) in enumerate([(3.2,8),(2.2,14),(1.3,16)]):
            node(i+f'_shadow{j}',x+.6,y+dy,w,h,f'rounded=1;absoluteArcSize=1;arcSize={radius};fillColor=#8F809D;strokeColor=none;opacity={op};',parent=parent)
    st=f'rounded=1;absoluteArcSize=1;arcSize={radius};html=1;whiteSpace=wrap;fillColor={fill};strokeColor={stroke};strokeWidth={sw};opacity={opacity};'
    if dashed: st+='dashed=1;dashPattern=8 4;fixDash=1;'
    if gradient: st+=f'gradientColor={gradient};gradientDirection=south;'
    return node(i,x,y,w,h,st,parent=parent)

def txt(i,value,x,y,w,h,size=20,bold=True,italic=False,align='center',color='#080808',parent='1',family='Times New Roman'):
    fs=(1 if bold else 0)+(2 if italic else 0)
    st=f'text;html=1;whiteSpace=nowrap;overflow=visible;fillColor=none;strokeColor=none;fontFamily={family};fontSize={size};fontColor={color};fontStyle={fs};align={align};verticalAlign=middle;spacing=0;spacingTop=0;spacingBottom=0;'
    meta['native_text'].append(i)
    return node(i,x,y,w,h,st,value,parent)

def title(i,label,x,y,w,h,fill,size=23,parent='1'):
    rect(i+'_highlight',x,y,w,h,fill,radius=14,parent=parent)
    txt(i,label,x+3,y,w-6,h,size=size,parent=parent)

def block(i,label,x,y,w,h,fill,stroke,size=20,parent='1',gradient=None,shadow=True):
    rect(i,x,y,w,h,fill,stroke,16,1.8,shadow=shadow,gradient=gradient,parent=parent)
    txt(i+'_label',label,x+2,y+1,w-4,h-2,size=size,parent=parent)

def line(i,pts,color='#090909',width=2.2,arrow=True,dashed=False,opacity=100,source=None,target=None):
    st=f'edgeStyle=none;html=1;rounded=0;strokeColor={color};strokeWidth={width};endArrow={"block" if arrow else "none"};endFill=1;endSize=7;startArrow=none;opacity={opacity};'
    if dashed: st+='dashed=1;dashPattern=4 3;fixDash=1;'
    at={'id':i,'value':'','style':st,'edge':'1','parent':'1'}
    for who,xy,pre in [(source,pts[0],'exit'),(target,pts[-1],'entry')]:
        if who:
            xx,yy,ww,hh=positions[who]
            at['source' if pre=='exit' else 'target']=who
            at['style']+=f'{pre}X={(xy[0]-xx)/ww:.6f};{pre}Y={(xy[1]-yy)/hh:.6f};{pre}Dx=0;{pre}Dy=0;{pre}Perimeter=0;'
    c=ET.SubElement(r,'mxCell',at)
    g=ET.SubElement(c,'mxGeometry',relative='1',**{'as':'geometry'})
    ET.SubElement(g,'mxPoint',x=str(pts[0][0]),y=str(pts[0][1]),**{'as':'sourcePoint'})
    ET.SubElement(g,'mxPoint',x=str(pts[-1][0]),y=str(pts[-1][1]),**{'as':'targetPoint'})
    if len(pts)>2:
        a=ET.SubElement(g,'Array',**{'as':'points'})
        for x,y in pts[1:-1]: ET.SubElement(a,'mxPoint',x=str(x),y=str(y))
    meta['edges'].append({'id':i,'points':pts,'source':source,'target':target})
    return c

def circle(i,x,y,diam,fill='#FFFFFF',stroke='#121212',sw=2.4,parent='1'):
    return node(i,x,y,diam,diam,f'ellipse;html=1;fillColor={fill};strokeColor={stroke};strokeWidth={sw};',parent=parent)

def operation(i,cx,cy,typ='plus',diam=30):
    circle(i,cx-diam/2,cy-diam/2,diam,fill='#FCFBFE',sw=2.3)
    rad=diam*.36
    if typ=='plus':
        line(i+'_h',[(cx-rad,cy),(cx+rad,cy)],width=2.7,arrow=False)
        line(i+'_v',[(cx,cy-rad),(cx,cy+rad)],width=2.7,arrow=False)
    else:
        line(i+'_d1',[(cx-rad*.8,cy-rad*.8),(cx+rad*.8,cy+rad*.8)],width=2.7,arrow=False)
        line(i+'_d2',[(cx+rad*.8,cy-rad*.8),(cx-rad*.8,cy+rad*.8)],width=2.7,arrow=False)

# Outer panels. No screenshot or full-page background asset.
rect('page',0,0,W,H,'#FFFFFF',radius=0,sw=0)
group('g_input',6,30,204,712)
rect('input_panel',6,30,204,712,'#FBFBFF','#AAA0C8',52,2.1,shadow=True,gradient='#F7F7FD',parent='g_input')
rect('tcrg_panel',232,14,1535,165,'#FAF7FC','#CFB7E7',38,1.8,True,gradient='#F7F3FB')
rect('pmcf_panel',232,206,1535,558,'#FDFDFF','#A194D2',49,1.9,True,gradient='#FFFFFF')
rect('pmcf_inner_wash',234,208,1038,553,'#F7FBFF','none',43,0,gradient='#FFFFFF')

# Faint auxiliary/construction paths visible in original top strip.
line('trend_aux',[(578,145),(578,177),(340,177)],'#B8A3CE',1.6,False,opacity=75)
line('raw_aux',[(340,150),(340,177)],'#C6AED9',1.7,False,opacity=70)
line('tcrg_down',[(340,178),(340,205)],'#604180',1.8,True,opacity=85)
line('weight_aux',[(1174,145),(1174,177),(1458,177),(1458,159)],'#B7A0C8',1.6,False,opacity=65)

# Input rail cards and exact typography.
title('input_title1','Multi-source',27,39,162,31,'#ECE9F4',26,parent='g_input')
title('input_title2','Inputs',67,73,81,28,'#ECE9F4',26,parent='g_input')
for cid,x,y,w,h in [('load_card',16,133,185,123),('weather_card',16,284,185,116),('cloud_card',16,429,185,113),('event_card',16,574,185,124)]:
    rect(cid,x,y,w,h,'#FFFFFF','#E1DCEF',30,1.35,gradient='#FDFDFF',parent='g_input')
txt('load_name','Load Series',96,151,99,25,20,parent='g_input')
txt('load_lines','(Residents /<br>Agriculture /<br>C&amp;I)',95,178,102,69,19,parent='g_input')
txt('weather_name','Meteorological',81,315,118,27,19.5,parent='g_input')
txt('weather_lines','Series<br>(29 vars)',96,342,94,48,20,parent='g_input')
txt('cloud_name','Weather<br>Cloud Image',94,461,103,48,20,parent='g_input')
txt('event_name','Event Text',98,602,95,28,20,parent='g_input')
txt('event_lines','(policy, alert,<br>activity)',94,632,106,44,19,bold=False,parent='g_input')

title('tcrg_title','TCRG: Time-series Quality &amp; Robust Governance',242,21,559,31,'#E4D8F0',25)
rect('trend',474,75,206,69,'#E8DEF3','#BDA3D9',22,1.8,shadow=True,gradient='#E1D6ED')
txt('trend_title','Trend Estimation',487,81,180,27,22)
txt('trend_eq','(ℓ<sub>1</sub> + λ‖D<sup>3</sup>s‖<sub>1</sub>)',492,108,169,30,20,italic=True)
rect('score_outer',731,69,284,81,'#FFFFFF','#BBA6D3',20,2,shadow=True)
rect('score_inner',734,72,183,72,'#F2EAF9','#C5AFDE',20,1.9,shadow=True,gradient='#ECE2F5')
txt('score_title','Window Scoring',739,75,172,28,22)
txt('score_eq','A(x<sub>n</sub>)',790,103,71,31,21,italic=True)
rect('weight',1067,75,207,69,'#E8DEF3','#BDA3D9',22,1.8,shadow=True,gradient='#E1D6ED')
txt('weight_title','Sample Weight',1080,81,181,27,22)
txt('weight_eq','ω<sub>n</sub> = exp(−βA<sub>n</sub>)',1080,108,181,29,21,italic=True)
rect('legend_box',1603,60,140,99,'#FFFFFF','#D9C9E9',18,1.3,True)
circle('legend_raw',1624,71,16,'#F9F9FA','#A1A0BA',1.8)
line('legend_trend',[(1613,109),(1651,109)],'#5F8FDC',3,False)
circle('legend_weight',1624,129,17,'#B875D0','#8C45AA',1.2)
txt('legend_raw_label','Raw',1662,67,70,25,21,align='left')
txt('legend_trend_label','Trend',1662,96,72,27,21,align='left')
txt('legend_weight_label','Weight',1662,125,78,27,21,align='left')

title('pmcf_title','PMCF-Net: Prior-guided Multimodal Collaborative Forecasting',244,212,624,30,'#E4EDFD',22)

# Three modality encoders.
group('g_time',251,258,451,139)
group('g_text',251,422,451,141)
group('g_image',251,589,451,150)
rect('time_panel',252,258,353,138,'#F7FBFF','#C1D8F5',38,1.6,True,shadow=True,gradient='#F3F8FE',parent='g_time')
rect('text_panel',252,422,353,140,'#FCF9FE','#E1D3EE',38,1.6,True,shadow=True,gradient='#F8F5FB',parent='g_text')
rect('image_panel',252,589,353,150,'#FAFDF8','#D5E7CD',38,1.6,True,shadow=True,gradient='#F7FBF5',parent='g_image')
title('time_title','Time-series Encoder',335,265,214,29,'#DCE8FC',22,parent='g_time')
title('text_title','Text Encoder (BERT)',332,430,218,30,'#E6D8EF',22,parent='g_text')
title('image_title','Image Encoder (ViT)',332,597,217,29,'#DEECD6',22,parent='g_image')
block('revin','RevIN',357,316,59,46,'#E4ECFB','#A4BAEA',20,parent='g_time',gradient='#D9E6F8')
block('patch_ts','Patch',430,316,57,46,'#E5EDFB','#A4BAEA',20,parent='g_time',gradient='#D9E6F8')
block('encoder','Encoder',503,316,80,46,'#E4ECFB','#98AFE0',20,parent='g_time',gradient='#D6E2F6')
block('tokenize','Tokenize',360,481,92,47,'#F0E9F7','#C5ACDB',20,parent='g_text',gradient='#E8DFF0')
block('bert','BERT',475,481,104,47,'#F0E9F7','#C5ACDB',21,parent='g_text',gradient='#E8DFF0')
block('patch_image','Patch',360,649,92,48,'#E7EFDF','#C0D3B2',20,parent='g_image',gradient='#DFE9D6')
block('vit','ViT',475,649,104,48,'#E7EFDF','#C0D3B2',21,parent='g_image',gradient='#DFE9D6')
txt('Htime','H<sup>time</sup>',631,266,74,35,27,italic=True,parent='g_time')
txt('Htext','H<sup>text</sup>',632,431,74,35,27,italic=True,parent='g_text')
txt('Himg','H<sup>img</sup>',631,600,74,35,27,italic=True,parent='g_image')

# Cross-modal attention.
group('g_fusion',750,263,504,233)
rect('fusion_panel',751,263,503,233,'#F9F5FC','#DAC7EB',38,1.6,True,gradient='#F4EEF8',parent='g_fusion')
title('fusion_title','Cross-modal Fusion',861,272,207,29,'#E2D3EE',22,parent='g_fusion')
for id_,t,y in [('q','Q',326),('k','K',380),('v','V',435)]:
    block(id_,t,801,y,50,41,'#FEFCFF','#B8A1CB',21,parent='g_fusion',gradient='#F6F0FA')
block('attn','Attn',884,366,84,69,'#E1D6F1','#B79ED3',21,parent='g_fusion',gradient='#D9CDF0')
block('ffn','FFN',1048,379,75,44,'#F4EBFA','#BFAAD3',21,parent='g_fusion',gradient='#ECE2F5')
txt('Hfuse','H<sup>fuse</sup>',1155,333,78,32,26,italic=True,parent='g_fusion')

# Prototype panel and native fraction.
group('g_prior',750,522,504,217)
rect('prior_panel',751,522,503,217,'#F9FBF7','#CFE1C4',38,1.8,True,gradient='#F5F9F4',parent='g_prior')
title('prior_title','Prior-guided Prototype Module',838,530,309,29,'#DEECD5',22,parent='g_prior')
rect('bank',767,585,130,135,'#FFFFFF','#B8BDC6',25,1.6,True,shadow=True,parent='g_prior')
txt('bank_title','Prototype Bank <i>P</i>',772,589,122,25,16,parent='g_prior')
txt('bank_ellipsis','⋯',808,651,37,32,25,parent='g_prior')
rect('similarity',922,617,173,81,'#F3F7EE','#C9D0C3',28,1.6,shadow=True,gradient='#EAF0E5',parent='g_prior')
txt('similarity_title','Similarity',959,621,102,26,18,parent='g_prior')
txt('sim_lhs','a<sub>m</sub> =',927,647,38,36,18,italic=True,parent='g_prior')
txt('sim_numerator','exp(sim(h,p<sub>m</sub>))',966,644,119,22,17,italic=True,parent='g_prior')
txt('sim_denominator','∑<sub>j</sub> exp(sim(h,p<sub>j</sub>))',962,667,128,22,16,italic=True,parent='g_prior')
txt('z_label','z',1195,594,31,30,27,italic=True,parent='g_prior')

# Prediction heads: exact original panel proportions and gap to plots.
group('g_heads',1293,240,463,291)
rect('heads_panel',1293,240,463,290,'#FFFEFD','#F2C6AC',39,1.5,True,gradient='#FEFAF8',parent='g_heads')
title('heads_title','Multi-task Industry Forecasting',1348,248,324,30,'#E6D8EB',23,parent='g_heads')
block('shared','Shared<br>Trunk',1307,323,82,175,'#E1E6F7','#ABB7DF',20,parent='g_heads',gradient='#DBE0F3')
block('res_head','Residents Head',1422,302,162,53,'#E6DCF2','#C6ADDD',21,parent='g_heads',gradient='#DDD1ED')
block('agr_head','Agriculture Head',1422,378,162,52,'#E8EFDF','#BCD0AC',21,parent='g_heads',gradient='#DFEAD6')
block('ci_head','C&amp;I Head',1422,454,162,52,'#FBE8D9','#EEC0A0',21,parent='g_heads',gradient='#F8DFC9')

# Residual input cards are vertical, and arithmetic spacing is native.
group('g_residual',1293,553,463,188)
rect('residual_panel',1293,553,463,187,'#FFF8F3','#F8C7A6',39,1.6,True,gradient='#FFF4EC',parent='g_residual')
title('residual_title','Residual Correction Head',1388,561,253,29,'#F9DFC9',22,parent='g_residual')
block('ybase','ŷ<sub>base</sub>',1322,597,66,41,'#E9F0E0','#B4C2B4',22,parent='g_residual',gradient='#E2EBD9')
block('ylag','y<sub>t-1</sub>',1322,645,66,40,'#ECF0DF','#BAC4AE',22,parent='g_residual',gradient='#E3E8D7')
block('scal','s<sub>cal</sub>',1322,692,66,40,'#DCE8F7','#AABEDD',22,parent='g_residual',gradient='#D1E0F4')
for s in ['ybase_label','ylag_label','scal_label']:
    c=next(c for c in r.findall('mxCell') if c.get('id')==s)
    c.set('style',c.get('style').replace('fontStyle=1','fontStyle=3'))
block('mlp','MLP',1478,644,71,43,'#DCE8FD','#93B2E9',21,parent='g_residual',gradient='#C9DAF8')
block('delta','Δŷ',1570,644,46,43,'#FFFFFF','#B9B9C5',21,parent='g_residual')
block('yfinal','ŷ',1696,644,46,43,'#FFFFFF','#9D4DB5',24,parent='g_residual')
for s in ['delta_label','yfinal_label']:
    c=next(c for c in r.findall('mxCell') if c.get('id')==s)
    c.set('style',c.get('style').replace('fontStyle=1','fontStyle=3'))
rect('feedback',546,805,731,68,'#F0E7F8','#BFA3D7',22,2,shadow=True,gradient='#EAE0F3')
txt('feedback_title','Adaptive Feedback Optimization (Diagnosis &amp; Update)',565,818,693,40,25)

# Insert independently movable original imagery, never a full figure.
asset_data=json.loads((WORK/'assets/manifest.json').read_text(encoding='utf-8'))
asset_parents={
 'input_load_chart':'g_input','input_weather_icon':'g_input','input_cloud_photo':'g_input','input_event_document':'g_input',
 'encoder_ts_chart':'g_time','h_time_tensor':'g_time','encoder_text_document':'g_text','h_text_tensor':'g_text',
 'encoder_cloud_photo':'g_image','h_img_tensor':'g_image','h_fuse_tensor':'g_fusion','z_tensor':'g_prior',
 'prototype_top_tensor':'g_prior','prototype_bottom_tensor':'g_prior','output_residents_plot':'g_heads','output_agriculture_plot':'g_heads','output_ci_plot':'g_heads',
}
for a in asset_data:
    if a['id']=='h_time_tensor':
        native=add_tensor(r,'native_h_time_tensor',377,52,72,53,parent='g_time',color='blue')
        meta.setdefault('native_tensors',[]).append(native)
        continue
    b64=base64.b64encode(Path(a['path']).read_bytes()).decode('ascii')
    # draw.io's style delimiter is semicolon: data:image/png,base64 is the native form.
    st='shape=image;html=1;imageAspect=0;aspect=fixed;strokeColor=none;fillColor=none;image=data:image/png,'+b64+';'
    node('asset_'+a['id'],a['x'],a['y'],a['w'],a['h'],st,parent=asset_parents.get(a['id'],'1'))
    meta['assets'].append({'id':a['id'],'bbox':[a['x'],a['y'],a['w'],a['h']]})

# Input rail arrows and TCRG spine. Preserve the reference's visible topology.
for name,y in [('top',110),('met',339),('cloud',487),('event',638)]:
    line('rail_'+name,[(210,y),(234,y)],'#604781',2,opacity=85)
for name,a,b in [('raw_trend',(424,110),(474,110)),('trend_score',(680,110),(730,110)),('score_weight',(1016,110),(1066,110)),('weight_plot',(1275,110),(1326,110))]:
    line(name,[a,b],width=2.4)

# Fine links inside encoders and the original three-branch collector.
line('ts_chart_revin',[(345,339),(356,339)],'#ADB3BF',1.2,False,opacity=70)
line('revin_patch',[(416,339),(429,339)],'#ADB3BF',1.2,False,source='revin',target='patch_ts')
line('patch_encoder',[(487,339),(502,339)],'#ADB3BF',1.2,False,source='patch_ts',target='encoder')
line('encoder_time_tensor',[(604,338),(625,338)],width=2.3)
line('token_bert',[(452,503),(474,503)],width=2.3,source='tokenize',target='bert')
line('bert_tensor',[(599,503),(625,503)],width=2.3)
line('patch_vit',[(452,673),(474,673)],width=2.3,source='patch_image',target='vit')
line('vit_tensor',[(600,673),(625,673)],width=2.3)
line('time_to_bus',[(702,338),(731,338),(731,400)],width=2.5,arrow=False)
line('text_to_bus',[(702,503),(731,503)],width=2.5,arrow=False)
line('img_to_bus',[(702,673),(731,673),(731,400)],width=2.5,arrow=False)
line('bus_fusion',[(731,400),(751,400)],width=2.4)
line('bus_prior_stub',[(731,589),(750,589)],width=2.1,arrow=False)

# Q/K/V explicit branch strokes; no wide automatic connector routing.
line('qkv_spine',[(783,346),(783,455)],width=1.9,arrow=False)
for cid,cy in [('q',346),('k',401),('v',455)]:
    line('into_'+cid,[(783,cy),(800,cy)],width=1.8)
line('q_attn',[(851,346),(867,346),(867,383),(883,383)],width=2.1,source='q',target='attn')
line('k_short',[(851,401),(864,401)],width=2.2,arrow=False,source='k')
line('v_attn',[(851,455),(867,455),(867,419),(883,419)],width=2.1,source='v',target='attn')
operation('fusion_plus',1008,401,'plus',30)
line('attn_plus',[(969,401),(992,401)],width=2.4,source='attn',target='fusion_plus')
line('plus_ffn',[(1024,401),(1047,401)],width=2.4,source='fusion_plus',target='ffn')
line('ffn_fused',[(1124,401),(1150,401)],width=2.4,source='ffn')
line('fusion_aux',[(1007,355),(1007,382)],'#7D5B94',1.7,opacity=85)
circle('fusion_aux_dot',1004.7,349.5,4,'#8F70A6','none',0)
line('fused_faint',[(1187,495),(1187,431)],'#AA8BBD',1.6,opacity=70)
line('fused_prior',[(1187,495),(1187,504),(1053,504),(1053,522)],width=2.1)

# Prior aggregation.
line('fraction',[(966,666),(1085,666)],width=1.2,arrow=False)
operation('prior_multiply',1133,658,'multiply',30)
line('bank_sim',[(897,658),(921,658)],width=2.2,source='bank',target='similarity')
line('sim_mul',[(1096,658),(1117,658)],width=2.2,source='similarity',target='prior_multiply')
line('mul_z',[(1149,658),(1171,658)],width=2.2,source='prior_multiply')
circle('prior_aux_dot',1130.5,614.5,5,'#FFFFFF','#151515',1.1)
line('prior_aux',[(1133,620),(1133,641)],width=1.7)
line('z_to_shared',[(1247,657),(1279,657),(1279,405),(1305,405)],width=2.5,target='shared')

# Industry arrows have a fixed 30px horizontal head-to-plot gap.
line('shared_res_aux',[(1389,378),(1402,378),(1402,328)],'#B9B6C3',1.4,False,source='shared',opacity=80)
line('shared_to_res',[(1402,328),(1421,328)],width=2.3,target='res_head')
line('shared_to_agr',[(1389,404),(1421,404)],width=2.3,source='shared',target='agr_head')
line('shared_ci_aux',[(1389,440),(1402,440),(1402,480)],'#B9B6C3',1.4,False,source='shared',opacity=80)
line('shared_to_ci',[(1402,480),(1421,480)],width=2.3,target='ci_head')
for cid,y in [('res',328),('agr',404),('ci',480)]:
    line(cid+'_to_plot',[(1585,y),(1613,y)],width=2.4,source=cid+'_head')

# Residual fan-in: three inputs stacked and a narrow gray rail.
line('res_left_bracket',[(1316,616),(1311,616),(1311,713),(1316,713)],'#B7B8BF',1.3,False,opacity=60)
for cid,y in [('ybase',618),('ylag',665),('scal',712)]:
    line(cid+'_rail',[(1388,y),(1401,y)],'#B6B8C0',1.4,False,source=cid,opacity=80)
line('res_rail',[(1401,618),(1401,712)],'#B6B8C0',1.4,False,opacity=75)
operation('res_plus1',1438,665,'plus',29)
operation('res_plus2',1655,665,'plus',29)
line('rail_to_add',[(1401,665),(1422,665)],width=2.2,target='res_plus1')
line('add_to_mlp',[(1453,665),(1477,665)],width=2.2,source='res_plus1',target='mlp')
line('mlp_to_delta',[(1549,665),(1569,665)],width=2.2,source='mlp',target='delta')
line('delta_to_add',[(1616,665),(1639,665)],width=2.2,source='delta',target='res_plus2')
line('add_to_final',[(1670,665),(1695,665)],width=2.2,source='res_plus2',target='yfinal')

# Original purple feedback route and subtle upward endpoint.
line('feedback_up_faint',[(1655,762),(1655,682)],'#84689C',1.8,opacity=65)
line('feedback_right',[(1655,762),(1655,839),(1278,839)],'#58347E',3.2,target='feedback')
line('feedback_left',[(545,839),(108,839),(108,744)],'#58347E',3.2,source='feedback')

ET.indent(mx,space='  ')
OUT.write_bytes(ET.tostring(mx,encoding='utf-8',xml_declaration=True))
(WORK/'object-inventory.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False),encoding='utf-8')
print(OUT)
print(f'{len(r)} cells; {len(meta["native_text"])} editable text elements; {len(meta["assets"])} independent picture assets; {len(meta["edges"])} native edges')
