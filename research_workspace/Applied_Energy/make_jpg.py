from PIL import Image
p=r'C:\Users\A\AppData\Local\Temp\codex-clipboard-4442af4b-5a5d-4b25-9753-988bc640d1d9.png'; im=Image.open(p); print(im.size,im.mode,im.format)
im.convert('RGB').save(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_reference_q95.jpg',quality=95,optimize=True,subsampling=0)
from pathlib import Path
print(Path(r'C:\Users\A\Desktop\Applied_Energy\RMPF-Orion_reference_q95.jpg').stat().st_size)
