"""Two 16:10 viewing sheets, taken exclusively from the finished, uncaptioned ProRes shots."""
from online import readneg,O,P,SHOTS,master_path
from titles import FAMILIES,mon
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import numpy as np,sys
FRAMES=[76,131,46,48,17,59,93,106,77,117,122,75,74,6,70,124,22,89,74,111,49,96,50,53]
@lru_cache(maxsize=32)
def font(name,size,weight):
 f=ImageFont.truetype(str(FAMILIES[name]),size)
 if name in ('song','goth'):f.set_variation_by_axes([weight])
 return f
def shot(ix):
 sh=SHOTS[ix+10];j=FRAMES[ix]-1
 if not 0<=j<sh.num:raise ValueError(sh)
 if not master_path(sh).exists():raise FileNotFoundError(sh.name)
 pic=list(readneg(sh,768,True,j,j+1,threads=3))[0][2]
 return Image.fromarray((np.minimum(255,((pic.astype('u4')+128)//257))).astype('uint8')).resize((576,360),Image.Resampling.LANCZOS)
def page(ix,preview=False):
 w,h=2560,1600
 p=Image.new('RGB',(w,h),('#101e26','#101620')[ix]);d=ImageDraw.Draw(p)
 cream='#fff2da';gold='#ecc583';faint='#a2b6c1';hair='#936f45'
 def text(x,y,t,size,c=cream,f='song',a='lm',wt=600):
  d.text((x,y),t,font=font(f,size,wt),fill=c,anchor=a)
 def rule(y,col=hair):d.line((86,y,w-86,y),fill=col,width=1)
 text(86,74,'东京二十四景',62,wt=675)
 d.line((510,49,510,103),fill=hair,width=2)
 text(555,80,['从海湾日出到电车亮灯','从银座霓虹到万家灯火'][ix],37,gold,wt=495)
 text(2305,82,'T  O  K  Y  O',30,gold,'roman','rm',500)
 text(2474,81,f'0{ix+1}    /    02',32,cream,'narrow','rm')
 rule(136)
 avail=[i for i in range(24) if master_path(SHOTS[i+10]).exists()]
 for i in range(12):
  k=12*ix+i
  if preview:k=avail[i%len(avail)]
  s=SHOTS[10+k];x=86+(i%4)*604;y=172+(i//4)*448
  p.paste(shot(k),(x,y))
  icon=mon(s.name,368).resize((50,50),Image.Resampling.LANCZOS)
  p.paste(icon,(x,y+373),icon)
  text(x+70,y+395,s.place,34,cream,'song','lm',610)
  sec=s.start/25
  text(x+575,y+397,f'{int(sec//60):02d}:{sec%60:05.2f}',27,faint,'narrow','rm')
 rule(1520)
 text(86,1554,'灯火正盛时',27,gold,wt=565)
 text(271,1556,'昭和末年  ×  今日东京',23,cream,'goth','lm',420)
 text(2474,1556,'镜头起点   /   分 : 秒',21,faint,'goth','rm',450)
 folder=P/'tmp' if preview else O/'图册'
 folder.mkdir(exist_ok=True,parents=True)
 path=folder/('gallery-proof.jpg' if preview else ('东京二十四景_01_日出到黄昏.jpg','东京二十四景_02_霓虹与窗灯.jpg')[ix])
 p.save(path,quality=96,subsampling=0,optimize=True)
 print(path)
if __name__=='__main__':
 if 'proof' in sys.argv:page(0,True)
 else:
  for k in range(2):page(k)

