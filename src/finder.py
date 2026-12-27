"""Source footage on the tiny LCD follows the camera being demonstrated."""
from color import *
from concurrent.futures import ThreadPoolExecutor
def draw(raw):
 w=384;h=216
 hh,ww=raw.shape[:2]
 tw=min(ww,round(hh*16/9));th=min(hh,round(ww*9/16))
 x=(ww-tw)//2;y=(hh-th)//2
 q=cv2.resize(raw[y:y+th,x:x+tw],(w,h),interpolation=cv2.INTER_AREA)
 q=np.ascontiguousarray(q)
 for x in [15,w-15]:
  for y in [11,h-11]:
   cv2.line(q,(x,y),(x+(27 if x<192 else -27),y),(230,233,241),1,cv2.LINE_AA)
   cv2.line(q,(x,y),(x,y+(18 if y<108 else -18)),(230,233,241),1,cv2.LINE_AA)
 cv2.circle(q,(331,25),5,(12,33,244),-1)
 cv2.putText(q,'REC',(340,28),cv2.FONT_HERSHEY_SIMPLEX,.31,(240,240,246),1,cv2.LINE_AA)
 cv2.putText(q,'T2.8   180    25.000 FPS   800',(24,196),cv2.FONT_HERSHEY_SIMPLEX,.24,(240,240,246),1,cv2.LINE_AA)
 return q
def take(args):
 kind,n,j=args
 f=1+(j-1)/(n-1)
 name={'track':'asakusa_gate','dolly':'rail_train','orbit':'metropolis_tokyo'}[kind]
 out=A/'monitor'/f'{kind}_{j:04}.jpg'
 if kind=='orbit':
  frame=int(round((f-1)*167+31))
  pic=bgr8(twilight(frame,480))
 else:
  num=int(round(29+(f-1)*83)) if kind=='track' else int(round(5+(f-1)*101))
  if (P/'renders'/name/f'{num:04}.exr').exists():
   pic=bgr8(grade(readexr(name,num,480)))
  else:
   opts=list((P/'qa/stills').glob(name+'_*.jpg'))
   pic=cv2.imread(str(min(opts,key=lambda x:abs(num-int(x.stem[-4:])))))
 cv2.imwrite(str(out),draw(pic),[1,93])
def render(keys):
 tasks=[(key,n,j)for key,n in [('orbit',71),('dolly',72),('track',74)]if key in keys for j in range(1,n+1)]
 with ThreadPoolExecutor(3)as p:list(p.map(take,tasks))
 print('Monitor frames',len(tasks))
if __name__=='__main__':render(sys.argv[1:]or['orbit','dolly','track'])

