from PIL import Image,ImageDraw,ImageFont,ImageFilter
from pathlib import Path
import json
out=Path(r'C:\Users\A\Desktop\Applied_Energy\faithful_replica\assets')
src=Path(r'C:\Users\A\AppData\Local\Temp\codex-clipboard-f2759702-d7d2-4624-9975-88c37dcbd959.png')
im=Image.open(src).convert('RGBA')
items=json.loads((out/'manifest.json').read_text(encoding='utf8'))
polys={
'h_time_tensor':[(627,338),(655,308),(701,307),(701,338),(674,365),(626,365)],
'h_text_tensor':[(627,503),(653,474),(701,473),(701,503),(674,531),(626,531)],
'h_img_tensor':[(627,671),(654,642),(701,642),(701,672),(675,700),(626,700)],
'h_fuse_tensor':[(1152,401),(1178,371),(1226,372),(1226,400),(1198,430),(1152,430)],
'z_tensor':[(1173,656),(1199,629),(1246,629),(1246,656),(1221,685),(1173,685)],
'prototype_top_tensor':[(781,636),(805,617),(884,616),(884,644),(864,661),(780,661)],
'prototype_bottom_tensor':[(780,685),(802,675),(854,675),(865,668),(885,668),(885,691),(862,709),(780,709)],
}
# amended bounds exclude external arrow stems and ellipsis, while masks retain the silhouettes.
updates={'z_tensor':[1173,628,1248,688],'input_weather_icon':[20,302,81,360],
'output_residents_plot':[1615,300,1746,358],'output_agriculture_plot':[1615,375,1746,434],'output_ci_plot':[1615,451,1746,511]}
for item in items:
 name=item['id']
 b=updates.get(name,[item['x'],item['y'],item['x']+item['w'],item['y']+item['h']])
 crop=im.crop(b)
 item.update(x=b[0],y=b[1],w=b[2]-b[0],h=b[3]-b[1])
 if name in polys:
  scale=4; mask=Image.new('L',(crop.width*scale,crop.height*scale),0); md=ImageDraw.Draw(mask)
  md.polygon([((x-b[0])*scale,(y-b[1])*scale) for x,y in polys[name]],fill=255)
  mask=mask.resize(crop.size,Image.Resampling.LANCZOS)
  crop.putalpha(mask); item['transparent_exterior']=True; item['processing']='Polygon alpha mask outside tensor silhouette; interior pixels retained from supplied image.'
 else:
  item['transparent_exterior']=False; item['processing']='Lossless local crop; interior and natural border retained.'
 item['source']=str(src)
 item['path']=str(out/(name+'.png'))
 crop.save(item['path'])
# Full asset source ledger plus stable original placement manifest.
(out/'manifest.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf8')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',17)
sheet=Image.new('RGB',(1200,((len(items)+3)//4)*210),'#eeeeee'); d=ImageDraw.Draw(sheet)
for j,item in enumerate(items):
 x=(j%4)*300;y=(j//4)*210
 d.text((x+8,y+8),item['id'],fill='black',font=font)
 crop=Image.open(item['path']).convert('RGBA'); crop=crop.resize((crop.width*2,crop.height*2));crop.thumbnail((282,172))
 sheet.paste(crop,(x+8,y+35),crop)
sheet.save(out/'assets_contact.png')
readme='''# Reference assets

All assets in manifest.json are lossless local crops from the user-supplied reference image, used with the user\'s request to preserve detailed local imagery. No whole-diagram image is embedded as the finished diagram. Text, module boxes and connectors should be recreated separately.

## Image embedding
Native draw.io images must use style `image=data:image/png,<BASE64>;`, with NO `;base64` token inside the style. Confirmed by native DrawIO.exe export in test/comma.png. The normal data URI `data:image/png;base64,...` is misparsed by mxGraph\'s semicolon-delimited style and produces a broken-image placeholder (test/semicolon.png).

## Fidelity
The 7 tensor crops have transparent outside silhouettes to avoid visible rectangular backgrounds. All tensor interior source pixels are retained. Other local photo/plot/document cards preserve their complete original framing. The output plot x coordinates start at 1615 to exclude incoming arrowheads. Parent diagram should draw the connecting arrows separately.

All reference icons were available locally in the supplied figure; replacing them with unrelated Flaticon alternatives would reduce replication fidelity. No third-party assets were needed.
'''
(out/'README.md').write_text(readme,encoding='utf8')
print('Assets:',len(items))
