"""Editable tensor prism assembled only from built-in draw.io primitives."""
import xml.etree.ElementTree as E

PALETTES={
 'blue':{'top':['#E3EAF7','#DEE6F5','#D9E3F4'],'front':['#D2DDF4','#CBD7F1','#C5D2ED'],'front_end':'#BDCCEA','side':['#B7C5DF','#ADBEDD','#A3B6D7','#A8BADB'],'side_end':'#99ACCF','edge':'#ADBFDF','inset':'#F7FAFF'},
 'purple':{'top':['#EEE4F7','#E8DDF3','#E3D5EF'],'front':['#E3D4F1','#DCC9EB','#D5C1E6'],'front_end':'#CEB9E1','side':['#CBB9DD','#C1ADD5','#B8A2CD','#BDA8D1'],'side_end':'#AA91C3','edge':'#BCA4D2','inset':'#FCF7FF'},
 'green':{'top':['#EDF4E7','#E6EFDE','#E1EBD7'],'front':['#DEECD3','#D7E6CC','#D1E1C4'],'front_end':'#C5D9BA','side':['#C5D6BA','#BACEAF','#AFC5A2','#B5CAA8'],'side_end':'#A3BB96','edge':'#ADC59F','inset':'#FBFFF7'},
}

def add_tensor(root,prefix,x,y,w=93,h=69,parent='1',color='blue',columns=3,depth_rows=4,geometry=None):
    """Return a group with independently selectable visible faces/highlights.

    Coordinates x/y are relative to parent. Native parallelogram sizing is
    fixedSize=1; the right faces use direction=south and flipH=1.
    The group's93x69 reference-space projection is anisotropically fitted to w/h.
    """
    p=PALETTES[color]
    frontw,height,dep_x,dep_y=geometry or (56.5,30.8,35.5,37.5)
    totalw,totalh=frontw+dep_x,height+dep_y
    sx,sy=w/totalw,h/totalh
    g=E.SubElement(root,'mxCell',id=prefix,value='',style='group;pointerEvents=0;',vertex='1',connectable='0',parent=parent)
    E.SubElement(g,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'})
    seq=[]
    def shape(name,xx,yy,ww,hh,kind,fill,stroke=None,grad=None,extra=''):
        st=f'shape={kind};html=1;strokeColor={stroke or "none"};strokeWidth={.95*min(sx,sy):.3f};fillColor={fill};rounded=0;'+extra
        if grad: st+=f'gradientColor={grad};gradientDirection=south;'
        cid=prefix+'_'+name
        c=E.SubElement(root,'mxCell',id=cid,value='',style=st,vertex='1',parent=prefix)
        E.SubElement(c,'mxGeometry',x=str(xx*sx),y=str(yy*sy),width=str(ww*sx),height=str(hh*sy),**{'as':'geometry'})
        seq.append(cid)
        return c
    cw=frontw/columns;dx=dep_x/depth_rows;dy=dep_y/depth_rows
    # Farther cells first so the front outline stays crisp.
    for j in reversed(range(depth_rows)):
        for i in range(columns):
            px=i*cw+j*dx;fy=dep_y-j*dy
            shape(f'top_r{j+1}_c{i+1}',px,fy-dy,cw+dx,dy,'parallelogram',p['top'][(i+j)%3],p['edge'],
                  extra=f'fixedSize=1;size={dx*sx:.6f};')
            # Inset glass-like top patch, still a selectable native parallelogram.
            u0,u1,v0,v1=.10,.86,.13,.86
            shape(f'highlight_r{j+1}_c{i+1}',px+u0*cw+v0*dx,fy-v1*dy,(u1-u0)*cw+(v1-v0)*dx,(v1-v0)*dy,
                  'parallelogram',p['inset'],grad=p['top'][(i+j+1)%3],
                  extra=f'fixedSize=1;size={(v1-v0)*dx*sx:.6f};opacity=72;')
    # Right wall: vertical parallelograms with rising depth projection.
    for j in reversed(range(depth_rows)):
        px=frontw+j*dx;fy=dep_y-j*dy
        shape(f'right_r{j+1}',px,fy-dy,dx,height+dy,'parallelogram',p['side'][j%len(p['side'])],p['edge'],p['side_end'],
              extra=f'fixedSize=1;size={dy*sy:.6f};direction=south;flipH=1;')
    for i in range(columns):
        shape(f'front_c{i+1}',i*cw,dep_y,cw,height,'rectangle',p['front'][i%3],p['edge'],p['front_end'])
    return {'group':prefix,'face_count':columns*depth_rows+columns+depth_rows,'highlight_count':columns*depth_rows,'native_cells':seq,'color':color}
