import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

OUT = Path(__file__).with_name('RMPF-Orion_overall_framework.drawio')
mxfile = ET.Element('mxfile', {'host':'app.diagrams.net','agent':'Codex','version':'26.0.9','pages':'1'})
diagram = ET.SubElement(mxfile, 'diagram', {'id':'rmpf_orion_framework','name':'RMPF-Orion Overall Framework'})
model = ET.SubElement(diagram, 'mxGraphModel', {'page':'1','pageWidth':'1754','pageHeight':'897','grid':'1','gridSize':'10','guides':'1','tooltips':'1','connect':'1','arrows':'1','fold':'1','pageScale':'1','math':'0','shadow':'0'})
root = ET.SubElement(model, 'root')
ET.SubElement(root,'mxCell',{'id':'0'})
ET.SubElement(root,'mxCell',{'id':'1','parent':'0'})

C = {
  'navy':'#163A5B','blue':'#5F88B0','blue_light':'#EAF4FC','blue_mid':'#D8E9F7',
  'lav':'#B28AD9','lav_light':'#F1E8FB','lav_mid':'#E8DDF5',
  'green':'#78AF86','green_light':'#EEF8F0','green_mid':'#CFE8D5',
  'orange':'#E48B16','orange_light':'#FFF4E4','orange_mid':'#F8D7B0',
  'gray':'#8A8A8A','line':'#153654','white':'#FFFFFF','dark':'#111827'
}

def html(s): return escape(s, quote=True)
def raw(s): return s

def add_cell(i, value='', x=0,y=0,w=100,h=40, style='', parent='1'):
    c=ET.SubElement(root,'mxCell',{'id':i,'value':value,'style':style,'parent':parent,'vertex':'1'})
    ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
    return c

def add_edge(i, value='', style='', source=None, target=None, points=None, sx=None,sy=None,tx=None,ty=None):
    a={'id':i,'value':value,'style':style,'edge':'1','parent':'1'}
    if source: a['source']=source
    if target: a['target']=target
    c=ET.SubElement(root,'mxCell',a)
    g=ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
    if sx is not None: ET.SubElement(g,'mxPoint',{'x':str(sx),'y':str(sy),'as':'sourcePoint'})
    if tx is not None: ET.SubElement(g,'mxPoint',{'x':str(tx),'y':str(ty),'as':'targetPoint'})
    if points:
      arr=ET.SubElement(g,'Array',{'as':'points'})
      for x,y in points: ET.SubElement(arr,'mxPoint',{'x':str(x),'y':str(y)})
    return c

font='fontFamily=Georgia;'
font_a='fontFamily=Arial;'
text = 'text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;overflow=visible;align=center;verticalAlign=middle;'+font
text_left = 'text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;overflow=visible;align=left;verticalAlign=middle;'+font
box = 'rounded=1;whiteSpace=wrap;html=1;arcSize=18;strokeWidth=1.5;shadow=1;'
card = 'rounded=1;whiteSpace=wrap;html=1;arcSize=12;strokeWidth=1.2;shadow=1;'
container = 'rounded=1;whiteSpace=wrap;html=1;arcSize=16;strokeWidth=1.5;dashed=1;dashPattern=7 6;'
arrow = 'edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;endArrow=classic;endFill=1;strokeWidth=2;strokeColor='+C['line']+';'+font_a
navy_arrow = arrow+'strokeColor='+C['line']+';'
orange_dot = arrow+'dashed=1;dashPattern=2 5;strokeColor='+C['orange']+';strokeWidth=2.4;'
green_flow = 'curved=1;rounded=1;html=1;endArrow=classic;endFill=1;strokeWidth=5;strokeColor='+C['green']+';opacity=60;'
green_flow2 = 'curved=1;rounded=1;html=1;endArrow=none;strokeWidth=4;strokeColor=#A8D7B5;opacity=35;'
plain_line = 'edgeStyle=none;html=1;endArrow=none;strokeWidth=2;strokeColor='

# Background and title
add_cell('background','',0,0,1754,897,'fillColor=#FFFFFF;strokeColor=none;')
add_cell('title',raw('<b>RMPF-Orion: Overall Framework</b>'),520,4,714,48,text+'fontSize=28;fontColor='+C['navy']+';')
add_edge('title_rule_l','',plain_line+C['blue']+';strokeWidth=1.2;',sx=30,sy=35,tx=498,ty=35)
add_edge('title_rule_r','',plain_line+C['blue']+';strokeWidth=1.2;',sx=1255,sy=35,tx=1720,ty=35)

# Regions
add_cell('tcrg_region','',15,87,620,350,container+'fillColor=#F5FAFF;strokeColor=#C7DDF0;')
add_cell('tcrg_pill',raw('<i><b>TCRG — Robust Time-series Data Governance</b></i>'),30,106,607,52,box+'fillColor='+C['blue']+';strokeColor='+C['blue']+';fontColor=#FFFFFF;fontSize=22;align=left;spacingLeft=20;')
add_cell('industry_region','',1200,87,538,780,container+'fillColor=#FFFBF5;strokeColor=#F5C98C;')

# Labels inside TCRG
add_cell('raw_label',raw('<b>Raw numerical series</b>'),35,171,210,24,text+'fontSize=16;fontColor='+C['dark']+';')
add_cell('trend_label',raw('<b>Trend</b>'),386,171,210,24,text+'fontSize=16;fontColor='+C['dark']+';')
add_cell('raw_chart','',35,200,210,90,card+'fillColor=#FFFFFF;strokeColor=#E2E2E2;')
add_cell('trend_chart','',386,200,210,90,card+'fillColor=#FFFFFF;strokeColor=#E2E2E2;')
# chart sparklines, intentionally editable polylines
raw_pts=[(45,250),(55,236),(64,246),(72,226),(81,244),(91,217),(102,232),(112,252),(123,239),(132,255),(141,224),(150,258),(158,237),(168,250),(177,214),(187,231),(198,245),(210,226),(220,254),(232,238)]
add_edge('raw_spark','',plain_line+C['blue']+';strokeWidth=3;',sx=raw_pts[0][0],sy=raw_pts[0][1],tx=raw_pts[-1][0],ty=raw_pts[-1][1],points=raw_pts[1:-1])
raw_anom=[(156,237),(166,272),(177,278),(188,281),(199,280),(210,280),(220,278),(232,279)]
add_edge('raw_anomaly','',plain_line+'#E84D38;strokeWidth=3;',sx=raw_anom[0][0],sy=raw_anom[0][1],tx=raw_anom[-1][0],ty=raw_anom[-1][1],points=raw_anom[1:-1])
add_cell('raw_marker','',153,212,7,7,'ellipse;fillColor=#E84D38;strokeColor=#E84D38;')
trend_pts=[(397,245),(407,237),(417,242),(427,233),(437,240),(447,249),(457,244),(467,255),(477,247),(487,238),(497,249),(507,238),(517,246),(527,233),(537,240),(547,229),(557,219),(567,238),(577,228),(587,234)]
add_edge('trend_spark','',plain_line+'#F36A26;strokeWidth=3;',sx=trend_pts[0][0],sy=trend_pts[0][1],tx=trend_pts[-1][0],ty=trend_pts[-1][1],points=trend_pts[1:-1])
add_cell('trend_arrow_label',raw('Trend<br>estimation'),253,214,90,50,text+'fontSize=14;fontColor='+C['dark']+';')
add_edge('trend_arrow','',navy_arrow,sx=247,sy=244,tx=380,ty=244)
# lower TCRG section
add_cell('window_label',raw('<b>Sliding window</b>'),50,325,160,26,text+'fontSize=16;fontColor='+C['dark']+';')
# overlapping window tiles
for j,x in enumerate([54,68,82,96,110]):
    add_cell('window_tile_'+str(j),'',x,356,52,42,'rounded=1;whiteSpace=wrap;html=1;arcSize=8;fillColor=#F4F8FD;strokeColor=#9BB7D2;strokeWidth=1.3;')
add_cell('window_dots',raw('⋯'),116,360,40,35,text+'fontSize=24;fontColor='+C['blue']+';')
add_cell('score_label',raw('<b>Window scoring<br>&amp; positional weighting</b>'),244,353,210,49,text+'fontSize=14;fontColor='+C['dark']+';')
add_edge('score_arrow','',navy_arrow,sx=229,sy=379,tx=455,ty=379)
add_cell('wk_label',raw('<i>w(k)</i>'),476,326,100,25,text+'fontSize=17;fontColor='+C['dark']+';')
for j,x in enumerate([472,501,530,559]):
    add_cell('weight_tile_'+str(j),'',x,364,18,35,'rounded=1;whiteSpace=wrap;html=1;arcSize=4;fillColor=#AFCBED;strokeColor=#82A9D2;strokeWidth=1;')
add_cell('weight_dots',raw('⋯'),520,360,30,35,text+'fontSize=20;fontColor='+C['blue']+';')
# TCRG to PMCF arrow and labels
add_cell('governed_label',raw('<i><b>Governed<br>numerical<br>sequences</b></i>'),642,158,130,83,text_left+'fontSize=18;fontColor='+C['navy']+';')
add_edge('tcrg_to_pmcf','',navy_arrow,sx=634,sy=243,tx=733,ty=287,points=[(674,243),(701,260)])
# sample weight and training path
add_cell('sample_weight',raw('<b>Sample weight <i>ω</i><sub>n</sub></b>'),122,606,205,47,box+'fillColor=#FFF2DC;strokeColor=#F2C477;fontSize=15;fontColor='+C['dark']+';')
add_edge('tcrg_to_weight','',orange_dot,sx=222,sy=438,tx=222,ty=606)
add_cell('training_only_label',raw('<i>(training only)</i>'),436,746,180,25,text+'fontSize=15;fontColor='+C['dark']+';')
add_edge('weight_to_objective','',orange_dot,sx=225,sy=654,tx=748,ty=747,points=[(225,748),(720,748)])
add_cell('training_objective',raw('<b>Weighted robust<br>training objective</b>'),748,709,292,72,box+'fillColor='+C['lav_light']+';strokeColor=#D3BFEF;fontSize=18;fontColor=#2C2A66;')
add_edge('objective_to_pmcf','',orange_dot,sx=892,sy=709,tx=892,ty=617)

# Green auxiliary flow (behind main model)
add_cell('aux_label',raw('<i><b>Aligned<br>auxiliary<br>modalities</b></i>'),536,488,155,72,text_left+'fontSize=18;fontColor=#2F6C54;')
add_edge('green_ribbon1','',green_flow2,sx=474,sy=576,tx=768,ty=476,points=[(535,602),(622,613),(704,558)])
add_edge('green_ribbon2','',green_flow,sx=483,sy=558,tx=771,ty=470,points=[(550,595),(646,594),(712,530)])

# Central PMCF circle/glow
add_cell('pmcf_glow_outer','',650,225,420,390,'ellipse;whiteSpace=wrap;html=1;fillColor=#F8FBFF;strokeColor=#D5E7FA;strokeWidth=2;shadow=1;opacity=55;')
add_cell('pmcf_glow_mid','',666,240,388,360,'ellipse;whiteSpace=wrap;html=1;fillColor=#EEF7FF;strokeColor=#C9DDF4;strokeWidth=1.5;opacity=80;')
add_cell('pmcf_core','',688,260,344,320,'ellipse;whiteSpace=wrap;html=1;fillColor=#E5F1FF;strokeColor=#BFD8F0;strokeWidth=2;shadow=1;')
add_cell('pmcf_title',raw('<b>PMCF-Net</b>'),752,309,220,40,text+'fontSize=24;fontColor='+C['navy']+';')
add_cell('pmcf_sub',raw('<b>Prior-guided<br>Multimodal<br>Collaborative<br>Forecasting</b>'),754,363,210,130,text+'fontSize=20;fontColor='+C['dark']+';')
# z node
add_edge('pmcf_to_z','',navy_arrow,sx=1031,sy=395,tx=1110,ty=395)
add_cell('z_node',raw('<i><b>z</b></i>'),1112,367,62,54,box+'fillColor=#F0E6FF;strokeColor=#B28AD9;fontSize=24;fontColor=#2E246A;')

# Industry panel title
add_cell('industry_title',raw('<b>Industry-specific Prediction Heads</b>'),1235,103,470,34,text+'fontSize=22;fontColor='+C['dark']+';')
add_cell('industry_note',raw('<i>(separately trained and evaluated)</i>'),1245,139,450,28,text+'fontSize=16;fontColor='+C['dark']+';')
# labels and cards
add_cell('res_label',raw('<b>Residential</b>'),1257,208,155,36,text_left+'fontSize=19;fontColor='+C['dark']+';')
add_cell('agr_label',raw('<b>Agriculture</b>'),1257,319,155,36,text_left+'fontSize=19;fontColor='+C['dark']+';')
add_cell('ci_label',raw('<b>Proxy<br>Commercial<br>&amp; Industrial</b>'),1257,420,155,72,text_left+'fontSize=19;fontColor='+C['dark']+';')
for i,(y,stroke) in enumerate([(183,C['blue']),(288,C['green']),(397,C['orange'])]):
    add_cell('head_card_'+str(i),'',1421,y,252,86,card+'fillColor=#FFFFFF;strokeColor=#E5E5E5;')
# chart lines in head cards
res_pts=[(1430,227),(1442,229),(1453,222),(1465,231),(1478,222),(1490,235),(1502,218),(1514,224),(1526,221),(1538,228),(1550,214),(1562,205),(1574,223),(1586,217),(1598,218),(1610,209),(1622,221),(1634,216),(1646,225),(1658,231)]
add_edge('res_spark','',plain_line+C['blue']+';strokeWidth=3;',sx=res_pts[0][0],sy=res_pts[0][1],tx=res_pts[-1][0],ty=res_pts[-1][1],points=res_pts[1:-1])
agr_pts=[(1430,330),(1442,326),(1454,333),(1466,323),(1478,329),(1490,318),(1502,326),(1514,335),(1526,322),(1538,315),(1550,319),(1562,309),(1574,321),(1586,315),(1598,334),(1610,322),(1622,314),(1634,321),(1646,330),(1658,326)]
add_edge('agr_spark','',plain_line+C['green']+';strokeWidth=3;',sx=agr_pts[0][0],sy=agr_pts[0][1],tx=agr_pts[-1][0],ty=agr_pts[-1][1],points=agr_pts[1:-1])
ci_pts=[(1430,442),(1442,451),(1454,440),(1466,448),(1478,438),(1490,454),(1502,433),(1514,446),(1526,428),(1538,438),(1550,421),(1562,435),(1574,427),(1586,442),(1598,435),(1610,448),(1622,430),(1634,439),(1646,428),(1658,438)]
add_edge('ci_spark','',plain_line+'#F4792E;strokeWidth=3;',sx=ci_pts[0][0],sy=ci_pts[0][1],tx=ci_pts[-1][0],ty=ci_pts[-1][1],points=ci_pts[1:-1])
# latent fan-out branch
add_edge('z_to_res','',navy_arrow,sx=1174,sy=394,tx=1248,ty=225,points=[(1220,394),(1220,225)])
add_edge('z_to_agr','',navy_arrow,sx=1174,sy=394,tx=1248,ty=332,points=[(1220,394),(1220,332)])
add_edge('z_to_ci','',navy_arrow,sx=1174,sy=394,tx=1248,ty=458,points=[(1220,394),(1220,458)])
# bracket-like convergence to residual
add_edge('head_bracket','',navy_arrow,sx=1675,sy=226,tx=1470,ty=564,points=[(1698,226),(1698,556),(1470,556)])
add_edge('head_bracket_side','',plain_line+C['line']+';strokeWidth=2;',sx=1674,sy=226,tx=1674,ty=556)
# Residual correction
add_cell('residual_box',raw('<b>Residual Correction</b><br>(lags, window statistics, calendar features,<br>base deviation)'),1254,566,430,106,box+'fillColor=#F4EEFF;strokeColor=#D8C8EF;fontSize=18;fontColor=#30266A;')
# small sample markers on the three reference traces
for j,(x,y,stroke) in enumerate([(1452,229,C['blue']),(1488,222,C['blue']),(1523,223,C['blue']),(1560,207,C['blue']),(1608,209,C['blue']),(1449,327,C['green']),(1490,319,C['green']),(1537,316,C['green']),(1585,316,C['green']),(1633,321,C['green']),(1450,444,C['orange']),(1490,452,C['orange']),(1530,432,C['orange']),(1573,429,C['orange']),(1618,439,C['orange'])]):
    add_cell('trace_marker_'+str(j),'',x,y,7,7,'ellipse;fillColor=#FFFFFF;strokeColor='+stroke+';strokeWidth=1.5;')
# output arrows and cards
for i,(x,fill,stroke,label) in enumerate([(1218,'#EAF4FC',C['blue'],'<i>ŷ</i><sub>res</sub>'),(1396,'#EAF7E8',C['green'],'<i>ŷ</i><sub>agr</sub>'),(1578,'#FFF0DD',C['orange_mid'],'<i>ŷ</i><sub>ind</sub>')]):
    add_edge('res_to_out_'+str(i),'',navy_arrow,sx=1469,sy=673,tx=x+72,ty=772,points=[(x+72,727)])
    add_cell('output_'+str(i),raw(label),x,775,143,58,box+'fillColor='+fill+';strokeColor='+stroke+';fontSize=24;fontColor='+C['dark']+';')

# Legend
add_cell('legend_box','',16,793,340,90,box+'fillColor=#FFFFFF;strokeColor=#B8BEC5;shadow=0;')
add_edge('legend_infer','',navy_arrow,sx=52,sy=821,tx=138,ty=821)
add_cell('legend_infer_text',raw('Inference data flow'),146,807,170,28,text_left+'fontSize=15;fontColor='+C['dark']+';')
add_edge('legend_train','',orange_dot,sx=52,sy=855,tx=138,ty=855)
add_cell('legend_train_text',raw('Training-only flow'),146,841,170,28,text_left+'fontSize=15;fontColor='+C['dark']+';')

ET.indent(mxfile, space='  ')
OUT.write_text(ET.tostring(mxfile, encoding='unicode'), encoding='utf-8')
print(OUT)
