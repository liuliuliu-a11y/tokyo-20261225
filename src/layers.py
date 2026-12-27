"""Collect the same travel stamps, plates and subtitles as editable VSE layers."""
from titles import *
from PIL import ImageColor
T=P/'edit'/'screen-graphics';T.mkdir(exist_ok=True,parents=True)
K=2560./1920.
def png(file,q):
 premult,alpha=q
 out=np.zeros((*alpha.shape,4),'uint8')
 out[:,:,3]=np.uint8(np.clip(alpha*255+.5,0,255))
 for j in range(3):
  p=np.divide(premult[:,:,j],alpha,out=np.zeros_like(alpha),where=alpha>.001)
  out[:,:,j]=np.uint8(np.clip(p*255+.5,0,255))
 Image.fromarray(out).save(T/file,compress_level=4)
def empty(w,h):return np.zeros((round(h*K),round(w*K),4),'f')
def write():
 data=[]
 def put(label,key,layer,tile,x,y,start,stop,rise=0,fall=0,dx=0,dy=0,hold=0,typ='plate',seq=0):
  filename=key+'.png'
  y+=60 if key=='00-Main' else 37.2 if key=='01-Main' else 0 if key in ('Preview','Fade') else 120
  if tile is not None:png(filename,tile)
  w,h=Image.open(T/filename).size
  data.append(dict(label=label,file=filename,channel=layer,start=int(start),stop=int(stop),offset_x=round(x*K+w/2-1280),offset_y=round(800-y*K-h/2),rise=rise,fall=fall,dx=dx*K,dy=dy*K,hold=hold or rise,kind=typ,seq=seq))
 def combined(w,h,items):
  im=empty(w,h)
  for tile,x,y in items:apply(im,tile,x,y,1.,K)
  return im[:,:,:3],im[:,:,3]
 put('开场 · 复刻东京','00-Main',3,combined(1920,1080,[(vign(K,'title'),0,0),(opening(K),240,274)]),0,0,0,26,0,16)
 put('片名 · 灯火正盛时','01-Main',3,movie_title(K),400,115,895,1008,21,19,dy=12,hold=28)
 fr=surface(1920,1200)
 d=ImageDraw.Draw(fr)
 for margin,weight,opacity in [(32.7,1.34,191),(38.126,.89,133)]:
  p=margin*R
  d.rectangle((p,p,1920*R-p,1200*R-p),outline=(249,210,139,opacity),width=round(weight*R))
 for x,i in ((round(32.7*R),1),(round(1887.3*R),-1)):
  for y,j in ((round(32.7*R),1),(round(1167.3*R),-1)):
   d.line((x+round(56*R)*i,y,x,y,x,y+round(56*R)*j),fill=PEARL,width=round(3.4*R))
 png('Preview.png',crop_tile(fr,K));del fr
 for sh in SHOTS[:9]:
  i=sh.ix;j0=sh.start
  end=[71,72,74][i-6] if i>=6 else sh.num
  for t0,t1,ix in ([(31,88,0),(88,167,9)] if i==0 else [(15 if i==5 else 1,end,i)]):
   a=SLATES[ix]
   plane=combined(943,543,[(vign(K,'work'),0,41),(slate(K,ix),69,237)])
   put((a[0]+' · '+a[2]),f'plate_{ix:02d}',2,plane,0,537,j0+t0-1,j0+t1-1,9 if end<120 else 14,7 if end<120 else 10,dy=13.4,hold=16)
  if i<6:continue
  put('取景 · '+sh.place,'Preview',3,None,0,0,j0+end,j0+sh.num)
  prefix=f'optics_{i:02d}_'
  for j in range(1,end+1):
   t=(j-1)/(end-1)
   f=[31-4.75*((31+167*t-1)/224),43+11*((5+101*t-1)/124),32.134-13.648*ramp(((29+83*t-1)/139-.061)/.735)][i-6]
   png(prefix+str(j).zfill(3)+'.png',combined(376,215,[(vign(K,'lens'),0,0),(focal(K,i,round(f*10)),67,53)]))
  put('摄影焦距 · '+sh.place,prefix+'001',3,None,1544,865,j0,j0+end,9,7,seq=end)
  focal.cache_clear()
 for sh in SHOTS[10:]:
  i=sh.ix;j0=sh.start
  t0=8 if i!=10 else 19
  dur=min(sh.num-6,{10:111,11:115,20:111,29:105,33:65}.get(i,96))
  tile=combined(829,391,[(vign(K,'place'),0,41),(location(K,i),68.5,173)])
  put(f'{i-9:02d} · '+sh.place,f'place_{i:02d}',2,tile,0,690,j0+t0-1,j0+dur-1,13,14,-10.438,15.554,19)
 for n,a,b,txt in captions('film'):
  words,width=sub(K,txt);x=(1920-width)*.5;y=959.47
  tile=combined(1920,198,[(vign(K,'vo'),0,0),(words,x,(73.81 if a<35.6 else 77.47))]);x,y=0,882
  put('对白 · '+txt,f'vo_{n:02d}',4,tile,x,y,round((a-.074)*25),round((b+.01)*25),3,4,typ='dialogue')
 put('制作与素材','End',5,combined(1920,467,[(vign(K,'credits'),0,0),(credits(K,'film'),0,214)]),0,612,4269,4394,17,14)
 Image.new('RGB',(2560,1600),(0,0,0)).save(T/'Fade.png')
 put('落幕','Fade',6,None,0,0,4376,4400,22)
 (P/'edit'/'screen-graphics.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
 print('VSE graphics',len(data),'strips,',len(list(T.glob('*.png'))),'layers.')
if __name__=='__main__':write()

