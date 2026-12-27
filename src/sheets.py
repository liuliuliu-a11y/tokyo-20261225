from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,sys
p=Path(sys.argv[1]);f=p/'manifest.json'
j=json.loads(f.read_text(encoding="utf-8"))
w=int(sys.argv[2]); cols=int(sys.argv[3]);rows=int(sys.argv[4]);n=rows*cols
h=round(w*9/16); rec=j['frames']
for i in range(0,len(rec),n):
 im=Image.new('RGB',(w*cols,(h+18)*rows),(10,10,11));d=ImageDraw.Draw(im)
 tag=f'timeline{i//n:02d}.jpg'
 names=[]
 for k,row in enumerate(rec[i:i+n]):
  x=k%cols*w; y=k//cols*(h+18)
  with Image.open(p/row['file']) as frame:im.paste(frame.resize((w,h),Image.Resampling.LANCZOS),(x,y))
  names.append(row['file']); d.text((x+6,y+h),f"{row['timestamp_seconds']:06.2f}",font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15))
 j['sheet_frames'][tag]=names
 im.save(p/tag,quality=93)
f.write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding='utf-8')
