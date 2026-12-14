from pathlib import Path
import subprocess,sys,time
from PIL import Image

base=Path(__file__).resolve().parent
draw=Path(r'C:\Users\A\AppData\Local\Microsoft\WinGet\Packages\JGraph.Draw_Microsoft.Winget.Source_8wekyb3d8bbwe\DrawIO.exe')
source=base/'RMPF-Orion_faithful.drawio'
tag=sys.argv[1] if len(sys.argv)>1 else 'pass1'
fmt=sys.argv[2] if len(sys.argv)>2 else 'png'
out=base/'audit'/f'{tag}.{fmt}'
start=time.time()
res=subprocess.run([str(draw),'-x','-f',fmt,'-s','1' if fmt=='png' else '1','-b','0','-o',str(out),str(source)],capture_output=True,text=True,timeout=50)
print(res.returncode,res.stdout,res.stderr[-1000:])
if not out.exists() or out.stat().st_mtime<start-1:
    raise RuntimeError('No fresh export; do not inspect or claim stale output.')
if fmt=='png':
    im=Image.open(out)
    print('native PNG',im.size,im.getextrema())
print(out)
