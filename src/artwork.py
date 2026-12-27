"""Print artwork drawn on the film's own footage; no external illustration."""
from picture import *
from titles import *
from PIL import Image,ImageDraw,ImageOps,ImageFilter,ImageChops
from deliver import O
from collections import namedtuple
def backdrop(i,w=1920,variant=0,panel=False):
 iw=round(w*(25/18 if panel else 5/4))
 pic=twilight(i,min(iw,3840))
 # Keep the spire clear of the title at both aspect ratios.
 a=round(w*.019) if panel else 0
 body=np.ascontiguousarray(pic[:,a:a+min(w,3072)])
 if panel and body.shape[0]!=w*5//8:
  d=w*5//8;body=body[:d] if len(body)>d else cv2.copyMakeBorder(body,0,d-len(body),0,0,cv2.BORDER_REPLICATE)
 if w>3072:body=cv2.resize(body,(w,w*9//16),interpolation=cv2.INTER_LANCZOS4)
 x=np.linspace(0,1,w,dtype='f')[None,:]
 y=np.linspace(0,1,body.shape[0],dtype='f')[:,None]
 # A graduated neutral-density filter in front of the brighter half of the view.
 boost=1.-.35*(1-ramp_arr((x-.204)/.487))
 length=.486 if variant==1 else .602
 light=np.exp(-((x-.268)/.312)**2-((y-.532)/.358)**2)
 body*=np.clip(boost[:,:,None]*(1.-length*light)[:,:,None],.12,1.)
 body+=np.array([.028,.036,.078],'f')*light[:,:,None]
 halo=np.exp(-((x-.642)/.223)**2-((y-.048)/.393)**2)
 tint=np.array([.0255,.0114,.002],'f')
 body+=halo[:,:,None]*tint
 body=dither(body,5177,.0064)
 return body
def ramp_arr(x):return smooth(x)
def typeface(layer,x,y,txt,size,gap=1,name='song',weight=826,sw=.012):
 w,h=layer.size
 a=Image.new('RGBA',(w,h))
 length=label(a,(x,y),txt,size,MILK,name,weight,gap,'c',sw)
 aa=a.getchannel('A')
 box0=aa.getbbox()
 if not box0:return
 left,top,right,bot=box0
 z=np.linspace(0,1.,bot-top)
 mat=[(0.,(255,249,206)),(.29,(255,244,211)),(.52,(255,233,190)),(.9,(255,185,117)),(1.,(242,151,100))]
 pos,c=zip(*mat)
 color=np.stack([np.interp(z,pos,c0)for c0 in zip(*c)],axis=1)
 grad=np.repeat(color.astype('f')[:,None,:],right-left,axis=1)
 grad+=np.random.default_rng(8612).standard_normal((bot-top,right-left,1),dtype=np.float32)*2.023
 body=Image.fromarray(np.uint8(np.clip(grad,0,255)));body.putalpha(aa.crop(box0))
 # Modest raised printing. Only present on the cover, never on the three-dimensional scenery.
 shadow=Image.new('RGBA',body.size,(96,29,24,255));shadow.putalpha(body.getchannel('A'))
 for yoff in range(4*R,0,-R):layer.alpha_composite(shadow,(left+int(yoff*.572),top+yoff))
 layer.alpha_composite(body,(left,top))
 return length
def landscape(variant=0,w=1920,panel=False):
 base=backdrop([118,123,114][variant],w,variant,panel)
 a=surface(1152,896)
 if variant==0:
  for x0,x1 in ((112,353),(675,912)):stroke(a,x0,236,x1,236,'#e0b174',1.4)
  label(a,(511.34,232.14),'T O K Y O',45.2,GOLD,'roman',590,5.7,'c',.88)
  typeface(a,502.16,391.46,'复刻东京',198.2,4.7)
  emblem(a,967.76,369,'東京',46.5)
  label(a,(511.,580.171),'灯火正盛时',67.947,MILK,'song',638,24.76,'c',.31)
  label(a,(504.34,705.31),'昭和末年   ×   今日东京',28.16,GOLD,'song',557,3.281,'c',.31)
 elif variant==1:
  label(a,(490.34,178.38),'T   O   K   Y   O',40.6,GOLD,'roman',614,2.2,'c',.635)
  stroke(a,212,179,283,179,'#e0b174',1.486);stroke(a,688,179,761,179,'#e0b174',1.486)
  typeface(a,483.23,370.46,'東京',344.643,24,'fude',650,1.631)
  emblem(a,878.16,424.37,'昭和',52.)
  label(a,(483.34,640.8),'灯火正盛时',69.7,MILK,'song',692,28.863,'c',.474)
 elif variant==2:
  label(a,(517.26,172.17),'复刻东京',52.7,PEARL,'song',715,23.99,'c')
  stroke(a,197,176,309,176,'#e0b174',1.931);stroke(a,719,176,823,176,'#e0b174',1.931)
  typeface(a,521.4,358.713,'灯火正盛时',180.6,10.129)
  label(a,(525,556.23),'T O K Y O',60.95,GOLD,'roman',608,16.346,'c',.728)
  emblem(a,912.271,559.946,'東京',42.27)
  label(a,(521,721.76),'昭和末年   ×   今日东京',31.633,MILK,'song',561,5.236,'c')
 q=crop_tile(shade(a,9.376,.723,5.643),w/1920.)
 apply(base,q,33.5 if variant!=1 else 72.,158. if panel else 98.)
 return Image.fromarray(eight(base))
if __name__=='__main__' and 'proof'in sys.argv:
 for j in range(3):
  a=landscape(j,1280)
  a.save(P/'tmp'/f'key_{j}.jpg',quality=97,subsampling=0)


if __name__=='__main__' and 'cover'in sys.argv:
 O.mkdir(exist_ok=True,parents=True)
 a=landscape(0,3840)
 cover=O/'复刻东京_横版封面.jpg'
 a.save(cover,quality=97,subsampling=0,optimize=True)
 alt=landscape(1,3072)
 alt.save(P/'qa'/'東京_小印章版.jpg',quality=97,subsampling=0,optimize=True)
 print(cover,cover.stat().st_size)

if __name__=='__main__' and 'panel'in sys.argv:
 O.mkdir(exist_ok=True,parents=True)
 a=landscape(0,2560,True)
 assert a.size==(2560,1600)
 a.save(O/'复刻东京_封面_2560x1600.jpg',quality=97,subsampling=0,optimize=True)
