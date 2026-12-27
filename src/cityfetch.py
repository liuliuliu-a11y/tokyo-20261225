from fetch import *
import itertools,os
from PIL import Image
import io
def inside(b,box):return b[2]>=box[0] and b[0]<=box[2] and b[3]>=box[1] and b[1]<=box[3]
def bldg():
 for ward in [13107,13106,13102,13103,13101,13108,13105,13118,13109,13104,13113]:
  high=ward in [13101,13102,13103,13106,13107,13108]
  spec='bldg-lod2-latest' if high else 'bldg-lod1-latest'
  for url,f,bounds in tasks(ward,17,spec):
   if not inside(bounds,(139.692,35.6190,139.837,35.737)):continue
   yield url,f,bounds
def ortho(z,box):
 x1,y1=map(int,merc(box[0],box[3],z));x2,y2=map(int,merc(box[2],box[1],z))
 for x,y in itertools.product(range(x1,x2+1),range(y1,y2+1)):
  yield f'https://tile.plateauview.mlit.go.jp/tiles/plateau-ortho-2023/{z}/{x}/{y}.webp',dest/f'ortho/{z}/{x}_{y}.webp',(x,y)
def process(t):
 url,f,b=t
 try:
  d=dl(url,f)
  return len(d)
 except Exception as e:
  print(f.name,str(e)[:210],flush=True)
  return 0
def batch(tjobs,n=5):
 T=time.perf_counter();size=0;bad=0;tjobs=list(tjobs);m=len(tjobs)
 print('fetch',m,'files',flush=True)
 with ThreadPoolExecutor(n) as pool:
  jobs={pool.submit(process,t):t for t in tjobs}
  for i,job in enumerate(as_completed(jobs)):
   b=job.result();bad+=not b;size+=b
   if (i+1)%60==0 or i<3 or i+1==m:print(i+1,'of',m,round(size/1e6,1),'MB','errors',bad,'after',round(time.perf_counter()-T,1),'s',flush=True)
def area():return 15,(139.669,35.606,139.859,35.760)
if __name__=='__main__':
 print('buildings',len(list(bldg())))
 from collections import Counter
 print(Counter(t[1].parent.parent.name for t in bldg()))
 if 'get' in sys.argv:
  batch(ortho(*area()),4)
  batch(bldg(),4)

