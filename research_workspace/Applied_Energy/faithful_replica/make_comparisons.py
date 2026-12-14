from pathlib import Path
import sys
from PIL import Image,ImageDraw,ImageFont
base=Path(__file__).resolve().parent
src=Image.open(r'C:\Users\A\AppData\Local\Temp\codex-clipboard-f2759702-d7d2-4624-9975-88c37dcbd959.png').convert('RGB')
tag=sys.argv[1] if len(sys.argv)>1 else 'pass4'
actual=Image.open(base/'audit'/f'{tag}.png').convert('RGB')
# Native export adds a one-pixel boundary to the page rectangle.
actual=actual.crop((1,1,1775,888))
actual.save(base/'audit'/f'{tag}_canvas.png')
if tag=='pass4': actual.save(base/'RMPF-Orion_faithful.png')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',24)
def compare(name,box):
    a,b=src.crop(box),actual.crop(box)
    w,h=a.size
    canvas=Image.new('RGB',(w*2+28,h+45),'#e8e8e8')
    canvas.paste(a,(0,45)); canvas.paste(b,(w+28,45))
    dr=ImageDraw.Draw(canvas)
    dr.text((12,8),'REFERENCE',font=font,fill='black')
    dr.text((w+40,8),'DRAW.IO NATIVE EXPORT',font=font,fill='black')
    canvas.save(base/'audit'/f'comparison_{name}.png')
compare('tcrg',(230,10,1774,182))
compare('encoders',(245,254,706,743))
compare('fusion_prior',(747,259,1256,741))
compare('outputs',(1290,237,1759,745))
full=Image.new('RGB',(1774,887*2+70),'#eeeeee')
full.paste(src,(0,35));full.paste(actual,(0,957))
dr=ImageDraw.Draw(full);dr.text((10,4),'REFERENCE',font=font,fill='black');dr.text((10,925),'DRAW.IO NATIVE EXPORT',font=font,fill='black')
full.save(base/'audit/comparison_full.png')
print(base/'audit/comparison_full.png')
