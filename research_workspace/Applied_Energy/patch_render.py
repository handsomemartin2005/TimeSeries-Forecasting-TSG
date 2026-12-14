# patch renderer order: containers/background first, edges, then inner vertices
p=r'C:\Users\A\Desktop\Applied_Energy\render_replica_svg.py'
s=open(p,encoding='utf8').read()
s=s.replace("for e in edges:\n", "for cid,(x,y,w,h,v,st) in verts.items():\n if cid in ('bg','inputs','tcrg','pmcf','feedback'):\n  fill=cv(st,'fillColor','#fff'); stroke=cv(st,'strokeColor','#bbb'); dash=' stroke-dasharray=\"8 8\"' if 'dashed=1' in st else ''\n  svg.append(f'<rect x=\"{x}\" y=\"{y}\" width=\"{w}\" height=\"{h}\" rx=\"12\" fill=\"{fill}\" stroke=\"{stroke}\" stroke-width=\"2\"{dash}/>')\nfor e in edges:\n")
s=s.replace("for cid,(x,y,w,h,v,st) in verts.items():\n fill=cv(st,'fillColor','#fff');", "for cid,(x,y,w,h,v,st) in verts.items():\n if cid in ('bg','inputs','tcrg','pmcf','feedback'): continue\n fill=cv(st,'fillColor','#fff');")
open(p,'w',encoding='utf8').write(s)
