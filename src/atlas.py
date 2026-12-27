from pathlib import Path
from PIL import Image
import sys,math,json
f=Path(sys.argv[1]);pix=int(sys.argv[2]);photos=json.loads(f.read_text());m=math.ceil(math.sqrt(len(photos)))
t=Image.new('RGB',(pix*m,pix*m))
for i,nm in enumerate(photos):
 with Image.open(f.parent.parent/'tiles'/nm) as a:
  t.paste(a.resize((pix,pix),Image.Resampling.LANCZOS) if a.size!=(pix,pix) else a,(i%m*pix,i//m*pix))
t.save(f.with_suffix('.jpg'),quality=95,subsampling=0)
