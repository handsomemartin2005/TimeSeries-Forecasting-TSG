import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

OUT = Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_method_flow_optimized.drawio')

mxfile = ET.Element('mxfile', {'host':'app.diagrams.net','agent':'Codex','version':'26.0.9','pages':'1'})
diagram = ET.SubElement(mxfile, 'diagram', {'id':'rmpf_orion_method','name':'RMPF-Orion Method Flow'})
model = ET.SubElement(diagram, 'mxGraphModel', {'page':'1','pageWidth':'1800','pageHeight':'1100','grid':'1','gridSize':'10','guides':'1','tooltips':'1','connect':'1','arrows':'1','fold':'1','pageScale':'1','math':'0','shadow':'0'})
root = ET.SubElement(model, 'root')
ET.SubElement(root,'mxCell',{'id':'0'})
ET.SubElement(root,'mxCell',{'id':'1','parent':'0'})

# Palette
COL = {
 'blue':'#5B8FF9','blue_fill':'#EAF2FF','blue_dark':'#2F5597',
 'lav':'#8E7CC3','lav_fill':'#F4EEFB','lav2':'#D9CCF4',
 'green':'#8BB174','green_fill':'#EEF7E8','green2':'#D9E8C8',
 'orange':'#E7A46E','orange_fill':'#FFF1E7','orange2':'#F8D5B6',
 'gray':'#7C7C7C','gray_fill':'#F1F1F1','line':'#5E6670',
 'dark':'#1F2937','white':'#FFFFFF'
}

def html(text):
    return escape(text, quote=True)

def rich(text):
    # trusted authored html only
    return text

def cell(i, value='', x=0,y=0,w=100,h=40, style='', parent='1', vertex=True):
    attrs={'id':i,'value':value,'style':style,'parent':parent}
    attrs['vertex' if vertex else 'edge']='1'
    c=ET.SubElement(root,'mxCell',attrs)
    if vertex:
        ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
    return c

def edge(i, source, target, style='', value='', points=None, parent='1'):
    attrs={'id':i,'value':value,'style':style,'edge':'1','parent':parent,'source':source,'target':target}
    c=ET.SubElement(root,'mxCell',attrs)
    g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
    if points:
        arr=ET.SubElement(g,'Array',{'as':'points'})
        for x,y in points:
            ET.SubElement(arr,'mxPoint',{'x':str(x),'y':str(y)})
    return c

font='fontFamily=Arial;'
# Base styles
container='rounded=1;whiteSpace=wrap;html=1;arcSize=12;strokeWidth=2;dashed=1;dashPattern=8 8;'
box='rounded=1;whiteSpace=wrap;html=1;arcSize=14;strokeWidth=2;'
textstyle='text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;overflow=visible;align=left;verticalAlign=middle;'+font
smalltext='text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;overflow=visible;align=center;verticalAlign=middle;'+font
arrow='edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;endArrow=classic;endFill=1;strokeWidth=2;strokeColor='+COL['line']+';'+font
bluearrow=arrow+'strokeColor='+COL['blue']+';'
solidarrow=arrow
purp_earrow=arrow+'strokeColor='+COL['lav']+';'
greenarrow=arrow+'strokeColor='+COL['green']+';'
orangearrow=arrow+'strokeColor='+COL['orange']+';'
dashedorange=arrow+'dashed=1;dashPattern=6 6;strokeColor='+COL['orange']+';'
dashedgray=arrow+'dashed=1;dashPattern=8 8;strokeColor='+COL['gray']+';'

# Background and region containers
cell('bg','',0,0,1800,1100,'fillColor=#FFFFFF;strokeColor=none;')
cell('inputs_region',rich('<b>Multi-source Inputs</b>'),20,80,230,790,container+'fillColor=#F8F9FC;strokeColor=#B9C2D0;align=center;verticalAlign=top;fontSize=18;fontColor='+COL['dark']+';spacingTop=12;'+font)
cell('tcrg_region',rich('<b>TCRG: Time-series Quality &amp; Robust Governance</b>'),280,30,1480,270,container+'fillColor=#FBF9FF;strokeColor='+COL['lav']+';align=left;verticalAlign=top;fontSize=18;fontColor='+COL['dark']+';spacingTop=10;spacingLeft=14;'+font)
cell('pmcf_region',rich('<b>PMCF-Net: Prior-guided Multimodal Collaborative Forecasting</b>'),280,330,1480,570,container+'fillColor=#F8FBFF;strokeColor='+COL['blue']+';align=left;verticalAlign=top;fontSize=18;fontColor='+COL['dark']+';spacingTop=10;spacingLeft=14;'+font)
cell('training_region',rich('<b>Weighted training objective</b><br>Σ <i>ω</i><sub>n</sub> · L<sub>pred</sub>'),500,925,700,70,box+'fillColor=#FFF8EE;strokeColor='+COL['orange']+';align=center;verticalAlign=middle;fontSize=15;fontColor='+COL['dark']+';'+font)
cell('feedback_region',rich('<b>Application-level feedback concept</b><br><i>Diagnosis and update; not detailed or validated in the current method</i>'),400,1015,1000,60,box+'dashed=1;dashPattern=8 8;fillColor=#F5F5F5;strokeColor='+COL['gray']+';align=center;verticalAlign=middle;fontSize=14;fontColor='+COL['dark']+';'+font)

# Input cards
cell('input_title',rich('<b>Data sources</b>'),42,100,185,30,textstyle+'align=center;fontSize=15;fontColor='+COL['dark']+';')
cell('load_input',rich('<b>Load Series</b><br>Residents · Agriculture · C&amp;I<br><font color="#2F5597">numeric time series</font>'),40,145,190,135,box+'fillColor='+COL['blue_fill']+';strokeColor='+COL['blue']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('met_input',rich('<b>Meteorological Series</b><br>29 variables<br><font color="#2F5597">numeric time series</font>'),40,310,190,135,box+'fillColor='+COL['blue_fill']+';strokeColor='+COL['blue']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('cloud_input',rich('<b>Weather Cloud Image</b><br><font color="#568A43">visual modality</font>'),40,475,190,135,box+'fillColor='+COL['green_fill']+';strokeColor='+COL['green']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('event_input',rich('<b>Event Text</b><br>policy · alert · activity<br><font color="#7357A8">text modality</font>'),40,640,190,135,box+'fillColor='+COL['lav_fill']+';strokeColor='+COL['lav']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('input_note',rich('<i>TCRG receives numerical series only;</i><br>text and images bypass TCRG.'),40,795,190,55,textstyle+'align=center;fontSize=11;fontColor='+COL['gray']+';')

# TCRG internals
cell('tcrg_note',rich('<i>Numerical time series only</i>'),330,75,240,25,textstyle+'fontSize=12;fontColor='+COL['gray']+';')
cell('trend_stage',rich('<b>Trend estimation</b><br>min<sub>s</sub> ‖z−s‖<sub>1</sub> + λ‖D<sup>(2)</sup>s‖<sub>1</sub><br><font color="#555555">reference trend s</font>'),470,120,270,105,box+'fillColor='+COL['lav2']+';strokeColor='+COL['lav']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('score_stage',rich('<b>Window scoring</b><br>A(x<sub>n</sub>)<br><font color="#555555">trend deviation / quality</font>'),800,120,220,105,box+'fillColor='+COL['lav2']+';strokeColor='+COL['lav']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('weight_stage',rich('<b>Sample weight</b><br><i>ω</i><sub>n</sub> = exp(−βA<sub>n</sub>)<br><font color="#555555">downweight anomalous windows</font>'),1080,120,280,105,box+'fillColor='+COL['lav2']+';strokeColor='+COL['lav']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('context_stage',rich('<b>Robust context</b><br>trend-aware input<br><font color="#666666">optional auxiliary feature</font>'),1420,120,260,105,box+'fillColor='+COL['gray_fill']+';strokeColor='+COL['gray']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('tcrg_output_note',rich('TCRG outputs two distinct signals: <b>context</b> for the encoder and <b>ω<sub>n</sub></b> for weighted training.'),490,245,950,28,textstyle+'align=center;fontSize=12;fontColor='+COL['gray']+';')

# PMCF internal blocks
cell('ts_encoder',rich('<b>Time-series encoder</b><br>RevIN → Patch → Encoder<br><font color="#2F5597">history + 29 meteorological variables</font>'),330,400,390,110,box+'fillColor='+COL['blue_fill']+';strokeColor='+COL['blue']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('text_encoder',rich('<b>Text encoder</b><br>Tokenize → BERT<br><font color="#7357A8">weather / policy / event semantics</font>'),330,550,390,110,box+'fillColor='+COL['lav_fill']+';strokeColor='+COL['lav']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('img_encoder',rich('<b>Image encoder</b><br>Patch → ViT<br><font color="#568A43">cloud morphology and evolution</font>'),330,700,390,110,box+'fillColor='+COL['green_fill']+';strokeColor='+COL['green']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('fusion_region',rich('<b>Cross-modal fusion</b><br>TS as query; text/image as key-value<br><font color="#555555">attention → residual add → FFN</font>'),790,430,390,210,box+'fillColor='+COL['lav_fill']+';strokeColor='+COL['lav']+';fontSize=14;align=center;verticalAlign=middle;'+font)
# inner QKV labels
cell('qkv',rich('<b>Q</b>  from H<sup>time</sup><br><b>K,V</b>  from H<sup>text</sup>, H<sup>img</sup><br><b>Attn</b>  → H<sup>fuse</sup>'),835,500,300,90,box+'fillColor=#FFFFFF;strokeColor='+COL['lav']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('prototype_region',rich('<b>Prior-guided prototype module</b><br>Prototype bank P → similarity weights → z<br><font color="#555555">historical pattern prior</font>'),790,700,390,135,box+'fillColor='+COL['green_fill']+';strokeColor='+COL['green']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('prototype_inner',rich('P<sub>1</sub> · P<sub>2</sub> · … · P<sub>M</sub><br><i>a</i><sub>m</sub> ∝ exp(sim(h, p<sub>m</sub>))'),835,753,300,55,box+'fillColor=#FFFFFF;strokeColor='+COL['green']+';fontSize=13;align=center;verticalAlign=middle;'+font)

# Outputs
cell('shared_trunk',rich('<b>Shared representation</b><br><i>z</i>'),1280,450,150,150,box+'fillColor='+COL['blue_fill']+';strokeColor='+COL['blue']+';fontSize=15;align=center;verticalAlign=middle;'+font)
cell('head_group',rich('<b>Industry-specific output heads</b><br><font color="#666666">architecture; reported experiments are target-wise</font>'),1460,370,250,290,box+'fillColor=#FFF8F1;strokeColor='+COL['orange']+';fontSize=13;align=center;verticalAlign=top;spacingTop=10;'+font)
cell('res_head',rich('<b>Residents head</b>'),1480,430,210,55,box+'fillColor='+COL['lav_fill']+';strokeColor='+COL['lav']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('agr_head',rich('<b>Agriculture head</b>'),1480,505,210,55,box+'fillColor='+COL['green_fill']+';strokeColor='+COL['green']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('ci_head',rich('<b>C&amp;I head</b>'),1480,580,210,55,box+'fillColor='+COL['orange_fill']+';strokeColor='+COL['orange']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('residual',rich('<b>Residual correction head</b><br>base output + lagged value + window statistics + calendar + recent deviation<br><b>MLP → Δŷ → final ŷ</b>'),1280,700,430,130,box+'fillColor='+COL['orange_fill']+';strokeColor='+COL['orange']+';fontSize=13;align=center;verticalAlign=middle;'+font)
cell('final_output',rich('<b>Final prediction ŷ</b><br>Residents · Agriculture · C&amp;I'),1460,850,250,50,box+'fillColor=#FFF8F1;strokeColor='+COL['orange']+';fontSize=14;align=center;verticalAlign=middle;'+font)
cell('training_note',rich('Weights act on the training loss; they do not replace the observed series.'),520,970,660,22,textstyle+'align=center;fontSize=12;fontColor='+COL['gray']+';')

# Data flow edges, after all nodes (to avoid container overlap)
edge('e_load_tcrg','load_input','trend_stage',bluearrow,'')
edge('e_met_tcrg','met_input','trend_stage',bluearrow,'')
edge('e_trend_score','trend_stage','score_stage',solidarrow,'')
edge('e_score_weight','score_stage','weight_stage',solidarrow,'')
edge('e_weight_context','weight_stage','context_stage',solidarrow,'')
edge('e_context_ts','context_stage','ts_encoder',purp_earrow,'',[(1510,260),(700,260),(700,400)])
edge('e_load_ts','load_input','ts_encoder',bluearrow,'',[(260,210),(290,210),(290,440)])
edge('e_met_ts','met_input','ts_encoder',bluearrow,'',[(260,375),(300,375),(300,470)])
edge('e_cloud_img','cloud_input','img_encoder',greenarrow,'',[(260,540),(290,540),(290,755)])
edge('e_event_text','event_input','text_encoder',purp_earrow,'',[(260,705),(300,705),(300,605)])
edge('e_ts_fuse','ts_encoder','fusion_region',bluearrow,'',[(730,455),(770,455),(770,510)])
edge('e_text_fuse','text_encoder','fusion_region',purp_earrow,'',[(730,605),(770,605),(770,550)])
edge('e_img_fuse','img_encoder','fusion_region',greenarrow,'',[(730,755),(770,755),(770,590)])
edge('e_fuse_proto','fusion_region','prototype_region',purp_earrow,'',[(985,650),(985,690)])
edge('e_proto_shared','prototype_region','shared_trunk',greenarrow,'',[(1185,768),(1240,768),(1240,525)])
edge('e_shared_res','shared_trunk','res_head',bluearrow,'',[(1435,525),(1460,525)])
edge('e_shared_agr','shared_trunk','agr_head',greenarrow,'',[(1435,525),(1450,525),(1450,532)])
edge('e_shared_ci','shared_trunk','ci_head',orangearrow,'',[(1435,525),(1440,525),(1440,607)])
edge('e_heads_residual','head_group','residual',orangearrow,'',[(1585,670),(1585,700)])
edge('e_res_final','residual','final_output',orangearrow,'',[(1495,830),(1495,850)])
edge('e_weight_loss','weight_stage','training_region',dashedorange,'',[(1220,240),(1220,900),(850,900),(850,925)])
edge('e_final_feedback','final_output','feedback_region',dashedgray,'',[(1715,875),(1715,1035),(1400,1035)])
edge('e_feedback_inputs','feedback_region','inputs_region',dashedgray,'',[(400,1045),(10,1045),(10,850),(20,850)])

# Labels for connector semantics
cell('label_weight',rich('<font color="#B26A25"><i>training control</i></font>'),1070,880,160,25,textstyle+'align=center;fontSize=11;')
cell('label_bypass',rich('<font color="#666666">external modalities bypass TCRG</font>'),265,760,190,24,textstyle+'align=center;fontSize=11;')
cell('label_arch',rich('<font color="#2F5597">shared architecture</font>'),1320,615,140,22,textstyle+'align=center;fontSize=11;')

# front title
cell('main_title',rich('<b>RMPF-Orion method overview</b>'),300,5,600,25,textstyle+'fontSize=15;fontColor='+COL['dark']+';')

# Ensure background stays first visually but model order has it first. Save.
ET.indent(mxfile, space='  ')
OUT.write_bytes(ET.tostring(mxfile, encoding='utf-8', xml_declaration=True))
print(OUT)
