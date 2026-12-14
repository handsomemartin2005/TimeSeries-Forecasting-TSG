from pathlib import Path
import copy
import xml.etree.ElementTree as ET

SOURCE = Path(r'C:\Users\A\Desktop\RMPF-Orion_overall_framework.drawio')
OUTPUT = SOURCE.with_name('RMPF-Orion_overall_framework_sliding-window.drawio')
WORK = Path(__file__).parent
tree = ET.parse(SOURCE)
root = tree.find('.//mxGraphModel/root')
original = root.find("mxCell[@id='window_illustration']")
assert original is not None
index = list(root).index(original)
root.remove(original)

group = ET.Element('mxCell', id='window_illustration', value='', style='group;', vertex='1', connectable='0', parent='1')
ET.SubElement(group, 'mxGeometry', x='48', y='349', width='163', height='70', **{'as':'geometry'})
cells = [group]

def box(id, x, y, width, height, style, value=''):
    c = ET.Element('mxCell', id=id, value=value, style=style, vertex='1', parent='window_illustration')
    ET.SubElement(c, 'mxGeometry', x=str(x), y=str(y), width=str(width), height=str(height), **{'as':'geometry'})
    cells.append(c)
    return c

def line(id, points, color, width=1, arrow='none', extra=''):
    style=f'html=1;noEdgeStyle=1;rounded=0;curved=0;strokeColor={color};strokeWidth={width};startArrow=none;endArrow={arrow};endFill=1;endSize=5;{extra}'
    c=ET.Element('mxCell', id=id, value='', style=style, edge='1', parent='window_illustration')
    g=ET.SubElement(c,'mxGeometry',relative='1',**{'as':'geometry'})
    for p,role in [(points[0],'sourcePoint'),(points[-1],'targetPoint')]:
        ET.SubElement(g,'mxPoint',x=str(p[0]),y=str(p[1]),**{'as':role})
    if len(points)>2:
        a=ET.SubElement(g,'Array',**{'as':'points'})
        for x,y in points[1:-1]: ET.SubElement(a,'mxPoint',x=str(x),y=str(y))
    cells.append(c)
    return c

# Equal-width windows, shifted along the same time axis.
for n,x in [(1,8),(3,72)]:
    box(f'sliding_window_{n}',x,8,72,36,
        'rounded=0;html=1;fillColor=#B4D2EE;fillOpacity=19;strokeColor=#8CAED2;strokeWidth=1;dashed=1;dashPattern=4 3;')
box('sliding_window_2',40,8,72,36,
    'rounded=0;html=1;fillColor=#A9C8EB;fillOpacity=28;strokeColor=#4F7DA6;strokeWidth=1.6;')

# One continuous schematic series through all three windows.
samples=[29,33,25,28,19,22,13,21,18,27,24,34,30,22,26,19,23,31,25,27,17,20,12,18,25,23,32,28,31,24,27,29]
line('sliding_time_series',[(3+i*4.9,y) for i,y in enumerate(samples)],'#527FA9',1.35)
line('sliding_time_axis',[(7,56),(149,56)],'#7697B7',0.95,'classic')
box('sliding_time_label',150,47,13,18,
    'text;html=1;strokeColor=none;fillColor=none;whiteSpace=nowrap;overflow=visible;align=center;verticalAlign=middle;fontFamily=Times New Roman;fontSize=13;fontStyle=2;fontColor=#587C9E;spacing=0;',
    't')

for offset,c in enumerate(cells): root.insert(index+offset,c)
ET.indent(tree,space='  ')
tree.write(OUTPUT,encoding='utf-8',xml_declaration=False)

# Verify that all pre-existing cells except the replaced raster are identical.
before={c.get('id'):c for c in ET.parse(SOURCE).iter('mxCell')}
after={c.get('id'):c for c in tree.iter('mxCell')}
def normalized(c):
    c=copy.deepcopy(c)
    for e in c.iter():
        if e.text is not None and not e.text.strip(): e.text=None
        e.tail=None
    return ET.tostring(c,encoding='unicode')
changed=[i for i,c in before.items() if i!='window_illustration' and normalized(c)!=normalized(after[i])]
assert not changed, changed
assert len(after)==len(set(after))
print(OUTPUT)
print(f'Preserved {len(before)-1} original cells; replaced one raster with a group and {len(cells)-1} editable children.')
