import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

OUT=Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_method_flow_optimized.drawio')
W,H=1773,889
mx=ET.Element('mxfile',{'host':'app.diagrams.net','agent':'Codex','version':'26.0.9','pages':'1'})
diag=ET.SubElement(mx,'diagram',{'id':'rmpf_orion_replica','name':'RMPF-Orion Method Flow'})
model=ET.SubElement(diag,'mxGraphModel',{'page':'1','pageWidth':str(W),'pageHeight':str(H),'grid':'1','gridSize':'10','guides':'1','tooltips':'1','connect':'1','arrows':'1','fold':'1','pageScale':'1','math':'0','shadow':'0'})
root=ET.SubElement(model,'root'); ET.SubElement(root,'mxCell',{'id':'0'}); ET.SubElement(root,'mxCell',{'id':'1','parent':'0'})
C={'ink':'#222222','line':'#323232','blue':'#5B8FF9','blueFill':'#EAF2FF','lav':'#A98BD4','lavFill':'#F4EEFB','lavDark':'#9278C2','green':'#8BB174','greenFill':'#EEF7E8','orange':'#E7A46E','orangeFill':'#FFF1E7','gray':'#9A9A9A','grayFill':'#F2F2F2','purple':'#7C57C4'}
font='fontFamily=Georgia;'
def rich(s): return s
def cell(i,v,x,y,w,h,style,parent='1'):
    c=ET.SubElement(root,'mxCell',{'id':i,'value':v,'style':style,'vertex':'1','parent':parent})
    ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
    return c
def edge(i,style,src=None,tgt=None,x1=None,y1=None,x2=None,y2=None,pts=None,v=''):
    a={'id':i,'value':v,'style':style,'edge':'1','parent':'1'}
    if src:a['source']=src
    if tgt:a['target']=tgt
    c=ET.SubElement(root,'mxCell',a); g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
    if x1 is not None: ET.SubElement(g,'mxPoint',{'x':str(x1),'y':str(y1),'as':'sourcePoint'})
    if x2 is not None: ET.SubElement(g,'mxPoint',{'x':str(x2),'y':str(y2),'as':'targetPoint'})
    if pts:
        ar=ET.SubElement(g,'Array',{'as':'points'})
        for x,y in pts: ET.SubElement(ar,'mxPoint',{'x':str(x),'y':str(y)})
    return c

container='rounded=1;whiteSpace=wrap;html=1;arcSize=12;strokeWidth=2;dashed=1;dashPattern=8 8;'
box='rounded=1;whiteSpace=wrap;html=1;arcSize=14;strokeWidth=2;'
text='text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;overflow=visible;verticalAlign=middle;'+font
center=text+'align=center;'
arrow='edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;endArrow=classic;endFill=1;strokeWidth=2;strokeColor='+C['line']+';'+font

def tstyle(fill,stroke,fs=14,align='center',valign='middle'):
    return box+f'fillColor={fill};strokeColor={stroke};fontSize={fs};fontColor={C["ink"]};align={align};verticalAlign={valign};'+font
# background
cell('bg','',0,0,W,H,'fillColor=#FFFFFF;strokeColor=none;')
# outer regions
cell('inputs',rich('<b>Multi-source<br>Inputs</b>'),6,28,205,713,container+'fillColor=#FAFAFE;strokeColor=#B7B7D9;fontSize=18;fontColor='+C['ink']+';align=center;verticalAlign=top;spacingTop=12;'+font)
cell('tcrg',rich('<b>TCRG: Time-series Quality &amp; Robust Governance</b>'),231,15,1534,165,container+'fillColor=#FCF9FF;strokeColor='+C['lav']+';fontSize=18;fontColor='+C['ink']+';align=left;verticalAlign=top;spacingTop=8;spacingLeft=15;'+font)
cell('pmcf',rich('<b>PMCF-Net: Prior-guided Multimodal Collaborative Forecasting</b>'),231,206,1534,556,container+'fillColor=#FBFDFF;strokeColor='+C['blue']+';fontSize=18;fontColor='+C['ink']+';align=left;verticalAlign=top;spacingTop=9;spacingLeft=15;'+font)
# input cards
cell('load',rich('<b>Load Series</b><br>(Residents /<br>Agriculture /<br>C&amp;I)'),17,130,183,112,tstyle(C['blueFill'],C['blue'],14))
cell('met',rich('<b>Meteorological<br>Series</b><br>(29 vars)'),17,279,183,112,tstyle(C['blueFill'],C['blue'],14))
cell('cloud',rich('<b>Weather<br>Cloud Image</b>'),17,428,183,112,tstyle(C['greenFill'],C['green'],14))
cell('event',rich('<b>Event Text</b><br>(policy, alert,<br>activity)'),17,577,183,112,tstyle(C['lavFill'],C['lav'],14))
cell('inputnote',rich('<i>TCRG receives numerical<br>series only; external<br>modalities bypass TCRG.</i>'),17,685,183,42,text+'align=center;fontSize=10;fontColor='+C['gray']+';')
# top TCRG nodes
cell('tcrg_source',rich('<b>Numerical series</b><br>raw load + weather'),254,70,168,80,tstyle('#FFFFFF',C['lav'],12))
cell('trend',rich('<b>Trend estimation</b><br>min ‖z−s‖<sub>1</sub> + λ‖D<sup>(2)</sup>s‖<sub>1</sub>'),474,73,207,78,tstyle(C['lavFill'],C['lavDark'],12))
cell('score',rich('<b>Window scoring</b><br>A(x<sub>n</sub>)'),731,73,285,78,tstyle(C['lavFill'],C['lavDark'],13))
cell('weight',rich('<b>Sample weight</b><br><i>ω</i><sub>n</sub> = exp(−βA<sub>n</sub>)'),1068,73,207,78,tstyle(C['lavFill'],C['lavDark'],12))
cell('tcrg_out',rich('<b>Robust context / governed series</b><br><font color="#666666">trend retained; anomalous windows downweighted</font>'),1328,66,265,95,tstyle(C['grayFill'],C['gray'],12))
# internal encoder blocks
cell('ts_container',rich('<b>Time-series Encoder</b>'),252,256,356,155,container+'fillColor=#F6FAFF;strokeColor='+C['blue']+';fontSize=17;align=center;verticalAlign=top;spacingTop=9;'+font)
cell('ts_input',rich('history + 29 vars'),270,323,75,42,tstyle('#FFFFFF',C['blue'],10))
cell('revin',rich('<b>RevIN</b>'),352,323,73,42,tstyle(C['blueFill'],C['blue'],11))
cell('patch',rich('<b>Patch</b>'),432,323,73,42,tstyle(C['blueFill'],C['blue'],11))
cell('enc',rich('<b>Encoder</b>'),512,323,76,42,tstyle(C['blueFill'],C['blue'],11))
cell('text_container',rich('<b>Text Encoder (BERT)</b>'),252,425,356,138,container+'fillColor=#FCF8FF;strokeColor='+C['lav']+';fontSize=17;align=center;verticalAlign=top;spacingTop=9;'+font)
cell('token',rich('<b>Tokenize</b>'),315,493,92,42,tstyle(C['lavFill'],C['lav'],11))
cell('bert',rich('<b>BERT</b>'),424,493,104,42,tstyle(C['lavFill'],C['lav'],11))
cell('img_container',rich('<b>Image Encoder (ViT)</b>'),252,579,356,138,container+'fillColor=#F7FCF2;strokeColor='+C['green']+';fontSize=17;align=center;verticalAlign=top;spacingTop=9;'+font)
cell('imgpatch',rich('<b>Patch</b>'),355,647,80,42,tstyle(C['greenFill'],C['green'],11))
cell('vit',rich('<b>ViT</b>'),452,647,92,42,tstyle(C['greenFill'],C['green'],11))
# latent labels
cell('htime',rich('<i>H</i><sup>time</sup>'),635,286,85,32,text+'align=center;fontSize=17;')
cell('htext',rich('<i>H</i><sup>text</sup>'),635,454,85,32,text+'align=center;fontSize=17;')
cell('himg',rich('<i>H</i><sup>img</sup>'),635,616,85,32,text+'align=center;fontSize=17;')
# fusion
cell('fusion',rich('<b>Cross-modal Fusion</b>'),748,256,468,250,container+'fillColor=#FBF7FF;strokeColor='+C['lav']+';fontSize=17;align=center;verticalAlign=top;spacingTop=9;'+font)
cell('q',rich('<b>Q</b>'),790,340,62,43,tstyle(C['lavFill'],C['lav'],16))
cell('k',rich('<b>K</b>'),790,397,62,43,tstyle(C['lavFill'],C['lav'],16))
cell('v',rich('<b>V</b>'),790,454,62,43,tstyle(C['lavFill'],C['lav'],16))
cell('attn',rich('<b>Attn</b>'),892,380,112,77,tstyle(C['lavFill'],C['lavDark'],15))
cell('add',rich('<b>⊕</b>'),1025,385,55,55,tstyle('#FFFFFF',C['lavDark'],20))
cell('ffn',rich('<b>FFN</b>'),1097,380,82,77,tstyle(C['lavFill'],C['lavDark'],15))
cell('hfuse',rich('<i>H</i><sup>fuse</sup>'),1120,468,90,28,text+'align=center;fontSize=17;')
# prototype
cell('proto',rich('<b>Prior-guided Prototype Module</b>'),748,538,468,180,container+'fillColor=#F7FCF2;strokeColor='+C['green']+';fontSize=17;align=center;verticalAlign=top;spacingTop=9;'+font)
cell('bank',rich('<b>Prototype Bank P</b><br>P<sub>1</sub> · P<sub>2</sub> · … · P<sub>M</sub>'),775,612,145,65,tstyle('#FFFFFF',C['green'],12))
cell('sim',rich('<b>Similarity</b><br><i>a</i><sub>m</sub> ∝ exp(sim(h,p<sub>m</sub>))'),945,612,175,65,tstyle('#FFFFFF',C['green'],12))
cell('z',rich('<b>z</b>'),1133,622,52,45,tstyle(C['greenFill'],C['green'],16))
# outputs
cell('multi',rich('<b>Industry-specific<br>output heads</b><br><font color="#666666">architecture; experiments target-wise</font>'),1292,254,454,230,container+'fillColor=#FFF9F2;strokeColor='+C['orange']+';fontSize=17;align=center;verticalAlign=top;spacingTop=9;'+font)
cell('shared',rich('<b>Shared<br>Trunk</b>'),1315,335,88,115,tstyle(C['blueFill'],C['blue'],14))
cell('reshead',rich('<b>Residents Head</b>'),1434,303,245,53,tstyle(C['lavFill'],C['lav'],14))
cell('agrhead',rich('<b>Agriculture Head</b>'),1434,369,245,53,tstyle(C['greenFill'],C['green'],14))
cell('cihead',rich('<b>C&amp;I Head</b>'),1434,435,245,53,tstyle(C['orangeFill'],C['orange'],14))
cell('residual',rich('<b>Residual Correction Head</b>'),1292,523,454,177,container+'fillColor=#FFF9F2;strokeColor='+C['orange']+';fontSize=17;align=center;verticalAlign=top;spacingTop=9;'+font)
cell('base',rich('<i>ŷ</i><sub>base</sub>'),1316,603,85,42,tstyle('#FFFDFB',C['orange'],12))
cell('lag',rich('<i>y</i><sub>t−1</sub>'),1410,603,80,42,tstyle('#FFFDFB',C['orange'],12))
cell('stats',rich('<i>S</i><sub>cal</sub><br><font size="1">window stats + calendar + deviation</font>'),1499,596,110,56,tstyle('#FFFDFB',C['orange'],11))
cell('mlp',rich('<b>MLP</b>'),1620,603,78,42,tstyle(C['blueFill'],C['blue'],12))
cell('delta',rich('<i>Δŷ</i>'),1620,657,78,32,tstyle('#FFFDFB',C['orange'],12))
cell('final',rich('<b>ŷ</b>'),1708,635,38,44,tstyle(C['lavFill'],C['purple'],16))
# bottom feedback
cell('feedback',rich('<b>Application-level feedback concept</b><br><i>Diagnosis &amp; update; not detailed or validated in the current method</i>'),545,800,735,52,box+'dashed=1;dashPattern=8 8;fillColor=#F4F4F4;strokeColor='+C['gray']+';fontSize=14;fontColor='+C['ink']+';align=center;verticalAlign=middle;'+font)
# small legend top right
cell('legend',rich('○ <b>Raw</b>&nbsp;&nbsp;&nbsp;━ <font color="#5B8FF9">Trend</font>&nbsp;&nbsp;&nbsp;● <font color="#8E7CC3">Weight</font>'),1605,74,145,70,text+'align=left;fontSize=12;')

# Edges (draw behind text; explicit routes)
# input -> top source and encoders
edge('e_load_tcrg',arrow+'strokeColor='+C['blue']+';', 'load','tcrg_source',pts=[(215,186),(235,186),(235,108)])
edge('e_met_tcrg',arrow+'strokeColor='+C['blue']+';', 'met','tcrg_source',pts=[(215,335),(235,335),(235,108)])
edge('e_load_ts',arrow+'strokeColor='+C['blue']+';', 'load','ts_input',pts=[(215,186),(230,186),(230,344),(270,344)])
edge('e_met_ts',arrow+'strokeColor='+C['blue']+';', 'met','ts_input',pts=[(215,335),(245,335),(245,344),(270,344)])
edge('e_cloud_img',arrow+'strokeColor='+C['green']+';', 'cloud','imgpatch',pts=[(215,484),(235,484),(235,667),(355,667)])
edge('e_event_text',arrow+'strokeColor='+C['lav']+';', 'event','token',pts=[(215,633),(235,633),(235,513),(315,513)])
# top TCRG
edge('e_source_trend',arrow,'tcrg_source','trend')
edge('e_trend_score',arrow,'trend','score')
edge('e_score_weight',arrow,'score','weight')
edge('e_weight_out',arrow,'weight','tcrg_out')
# TCRG output to TS encoder: context only, optional
edge('e_context_ts',arrow+'strokeColor='+C['lav']+';', 'tcrg_out','ts_container',pts=[(1455,162),(1455,220),(650,220),(650,286)])
# training control weight line
edge('e_weight_train',arrow+'dashed=1;dashPattern=6 6;strokeColor='+C['orange']+';', 'weight','feedback',pts=[(1170,151),(1170,780),(930,780),(930,800)])
# encoder internals
for a,b in [('ts_input','revin'),('revin','patch'),('patch','enc'),('token','bert'),('imgpatch','vit')]: edge('i_'+a+'_'+b,arrow,a,b)
# encoder outputs to latent/fusion
edge('e_ts_fuse',arrow+'strokeColor='+C['blue']+';','enc','q',pts=[(588,344),(700,344),(700,362),(790,362)])
edge('e_text_fuse',arrow+'strokeColor='+C['lav']+';','bert','k',pts=[(528,514),(700,514),(700,418),(790,418)])
edge('e_img_fuse',arrow+'strokeColor='+C['green']+';','vit','v',pts=[(544,668),(700,668),(700,475),(790,475)])
edge('e_q_attn',arrow,'q','attn'); edge('e_k_attn',arrow,'k','attn'); edge('e_v_attn',arrow,'v','attn')
edge('e_attn_add',arrow,'attn','add'); edge('e_add_ffn',arrow,'add','ffn')
# fusion -> prototype -> z -> shared
edge('e_fuse_proto',arrow+'strokeColor='+C['lav']+';','ffn','proto',pts=[(1138,457),(1138,525),(980,525),(980,538)])
edge('e_bank_sim',arrow+'strokeColor='+C['green']+';','bank','sim'); edge('e_sim_z',arrow+'strokeColor='+C['green']+';','sim','z')
edge('e_z_shared',arrow+'strokeColor='+C['green']+';','z','shared',pts=[(1185,644),(1250,644),(1250,392),(1315,392)])
# shared to heads
edge('e_shared_res',arrow+'strokeColor='+C['blue']+';','shared','reshead',pts=[(1403,392),(1420,392),(1420,329),(1434,329)])
edge('e_shared_agr',arrow+'strokeColor='+C['green']+';','shared','agrhead',pts=[(1403,392),(1420,392),(1420,395),(1434,395)])
edge('e_shared_ci',arrow+'strokeColor='+C['orange']+';','shared','cihead',pts=[(1403,392),(1420,392),(1420,461),(1434,461)])
# heads to residual
edge('e_heads_resid',arrow+'strokeColor='+C['orange']+';','multi','residual',pts=[(1519,484),(1519,523)])
# residual internals
for a,b in [('base','mlp'),('lag','mlp'),('stats','mlp'),('mlp','delta'),('delta','final')]: edge('r_'+a+'_'+b,arrow+'strokeColor='+C['orange']+';',a,b)
# final to feedback and feedback to inputs optional
edge('e_final_feedback',arrow+'dashed=1;dashPattern=8 8;strokeColor='+C['gray']+';','final','feedback',pts=[(1725,679),(1725,780),(1280,780),(1280,826)])
edge('e_feedback_input',arrow+'dashed=1;dashPattern=8 8;strokeColor='+C['gray']+';','feedback','inputs',pts=[(545,826),(225,826),(225,720),(110,720)])
# annotation labels
cell('bypass',rich('<font color="#666666"><i>external modalities bypass TCRG</i></font>'),244,735,220,22,text+'align=center;fontSize=10;')
cell('weight_note',rich('<font color="#B26A25"><i>ω<sub>n</sub> acts on training loss</i></font>'),1020,775,190,20,text+'align=center;fontSize=10;')

ET.indent(mx,space='  '); OUT.write_bytes(ET.tostring(mx,encoding='utf-8',xml_declaration=True)); print(OUT)
