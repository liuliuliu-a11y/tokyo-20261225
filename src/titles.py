"""Original nameplates and titles for the U​HD negative and the reframed 16:9 edition."""
from sequence import *
from signs import fonts
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageChops
from mon import mon
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2
from functools import lru_cache
ROOT=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
FAMILIES={'song':ROOT/'NotoSerifSC-VF.ttf','goth':ROOT/'NotoSansSC-VF.ttf','kai':ROOT/'STKAITI.TTF','normal':ROOT/'STZHONGS.TTF',**fonts}
PEARL='#fff5d8';GOLD='#ffdc98';MILK='#fff9e9';INK='#231d1d'
R=3
@lru_cache(maxsize=80)
def face(name,sz,weight=560):
 f=ImageFont.truetype(str(FAMILIES[name]),size=round(sz*R))
 if name in ('song','goth'):
  f.set_variation_by_axes([weight])
 return f
def surface(w,h):
 return Image.new('RGBA',(round(w*R),round(h*R)))
def label(im,xy,txt,sz,fill=MILK,name='song',wt=560,gap=0,align='l',stroke=0,stroke_color=None):
 # Vertically centre by the typeface's em-square, not a changing per-frame word box.
 x,y=xy
 font=face(name,sz,wt)
 d=ImageDraw.Draw(im)
 payload=[(g,font.getlength(g))for g in txt]if gap else [(txt,font.getlength(txt))]
 w=(sum(a for g,a in payload)+gap*R*(len(payload)-1))/R
 if align=='c':x-=w*.5
 if align=='r':x-=w
 for g,a in payload:
  d.text((round(x*R),round(y*R)),g,font=font,fill=fill,anchor='lm',stroke_width=round(stroke*R),stroke_fill=stroke_color or fill)
  x+=a/R+gap
 return w
def stroke(im,x,y,x1,y1,c=GOLD,width=1):
 ImageDraw.Draw(im).line((round(x*R),round(y*R),round(x1*R),round(y1*R)),fill=c,width=max(1,round(R*width)))
def shade(im,spread=6,power=.9,dy=2,small=True,c=(5,10,19)):
 out=Image.new('RGBA',im.size)
 a=im.getchannel('A')
 for radius,amp,off in ([(spread,power*.873,dy*1.4),(1.21,power*.635,dy*.71)] if small else [(spread,power,dy)]):
  new=Image.new('RGBA',im.size,c)
  alp=a.filter(ImageFilter.GaussianBlur(radius*R)).point(lambda q:max(0,min(255,q*amp)))
  new.putalpha(alp)
  out.alpha_composite(new,(0,round(off*R)))
 out.alpha_composite(im)
 return out
def emblem(im,x,y,text='東京',size=32):
 d=ImageDraw.Draw(im);h=size*1.92
 d.rounded_rectangle(((x-size*.5)*R,(y-h*.5)*R,(x+size*.5)*R,(y+h*.5)*R),size*.144*R,fill=(158,45,31,246))
 d.rounded_rectangle(((x-size*.43)*R,(y-h*.456)*R,(x+size*.43)*R,(y+h*.456)*R),size*.114*R,outline=(255,232,181,212),width=round(.91*R))
 for i,g in enumerate(text):
  label(im,(x,y+(i-.54)*size*.823),g,size*.777,PEARL,'fude',align='c',stroke=.36)
def crop_tile(im,k=1.0):
 # Cached, premultiplied overlay tiles in display RGB.
 w,h=im.size
 simple=im.resize((max(1,round(w/R*k)),max(1,round(h/R*k))),Image.Resampling.LANCZOS)
 q=np.asarray(simple).astype('f')/255.
 return np.ascontiguousarray(q[:,:,:3]*q[:,:,3:4]),np.ascontiguousarray(q[:,:,3])
def apply(im,tile,x,y,opacity=1,k=None):
 if opacity<.0001:return
 k=im.shape[1]/1920. if k is None else k
 yy,xx=round(y*k),round(x*k)
 color,a=tile;h,w=a.shape
 sy=max(-yy,0);sx=max(-xx,0)
 ey=min(h,im.shape[0]-yy);ex=min(w,im.shape[1]-xx)
 if sy>=ey or sx>=ex:return
 sl=im[yy+sy:yy+ey,xx+sx:xx+ex];u=color[sy:ey,sx:ex];v=a[sy:ey,sx:ex]
 if im.ndim==3 and im.shape[2]==4:
  sl[:,:,:3]*=(1-v*opacity)[:,:,None];sl[:,:,:3]+=u*opacity
  sl[:,:,3]=sl[:,:,3]*(1.-v*opacity)+v*opacity
 else:
  sl*=(1-v*opacity)[:,:,None];sl+=u*opacity
def dissolve(t,a,b,rise=13,fall=11):
 return float(smooth((t-a)/rise))*float(smooth((b-t)/fall))
def ramp(x):return float(smooth(x))
@lru_cache(maxsize=30)
def vign(k,typ):
 # Feathered optical burn in the corner without a rectangular plaque.
 if typ=='place':w,h,op=797,349,.614
 elif typ=='work':w,h,op=943,502,.683
 elif typ=='lens':w,h,op=376,215,.547
 elif typ=='credits':w,h,op=1920,467,.658
 elif typ=='vo':w,h,op=1920,198,.486
 elif typ=='title':w,h,op=1920,1080,.467
 h=round(h*k);w=round(w*k)
 y=np.linspace(0,1,h,dtype='f')[:,None]
 x=np.linspace(0,1,w,dtype='f')[None,:]
 if typ in ('credits','vo'):a=np.broadcast_to(op*smooth(y*.92)**1.12,(h,w)).copy()
 elif typ=='title':
  a=op*np.exp(-3.*((x-.512)/.833)**2-2.6*((y-.5)/.457)**2)
 else:
  if typ=='lens':x=1-x
  a=smooth((1-x)*1.369-.024)*smooth(y*1.218-.059)*op
  a*=.842+.158*smooth(np.minimum(y,1.-y)*3.)
 return np.zeros((h,w,3),'f'),a.astype('f')
@lru_cache(maxsize=45)
def location(k,i):
 sh=SHOTS[i]
 w=round(214+len(sh.tag)*30)
 im=surface(w,148)
 mk=mon(sh.name,round(83*R))
 im.alpha_composite(mk,(20*R,round(32.74*R)))
 stroke(im,123,32,123,116,GOLD,1.492)
 label(im,(145,48.42),sh.place,43.3,MILK,'song',626,6.626,stroke=.203)
 label(im,(145.7,99.9),sh.tag,26.142,PEARL,'song',554,.927,stroke=.182)
 return crop_tile(shade(im,4.16,.89,1.625),k)
def pad(im):return round(im.shape[0]*1920/im.shape[1])-1080
def print_location(im,sh,j,full):
 k=im.shape[1]/1920.
 base=1061+pad(im) if full else 972
 i=sh.ix
 t0=8 if i!=10 else 19
 dur=min(sh.num-6,{10:111,11:115,20:111,29:105,33:65}.get(i,96))
 a=dissolve(j,t0,dur,13,14)
 if a<=0:return
 apply(im,vign(k,'place'),0,(1080+pad(im) if full else 972)-349,a)
 shift=10.438*(1-ramp((j-t0)/19))
 apply(im,location(k,i),68.5-shift,base-198+1.49*shift,a)
@lru_cache(maxsize=6)
def opening(k):
 w=1440;h=531;im=surface(w,h)
 # Warm gold type and a tiny red publisher's seal, letterpress on the night skyline.
 label(im,(w*.5,82),'B L E N D E R    ×    T O K Y O',31,GOLD,'narrow',570,0,'c')
 stroke(im,386,83,496,83,GOLD,1.14);stroke(im,944,83,1054,83,GOLD,1.14)
 mark=surface(w,h)
 label(mark,(w*.5-14.,232.46),'复刻东京',211.164,MILK,'song',863,13.123,'c',.26)
 alpha=mark.getchannel('A')
 palette=np.interp(np.linspace(0,h,h*R),[50,150,230,318,409],[.948,1.,.948,.789,.63])
 rgb=np.stack([np.full_like(palette,255),palette*244,np.clip((palette-.359)*346,0,255)],axis=1)
 body=Image.fromarray(np.repeat(rgb[:,None,:].astype('uint8'),w*R,axis=1));body.putalpha(alpha)
 im.alpha_composite(body)
 emblem(im,1186.5,213.31,'東京',41)
 label(im,(w*.5,414.64),'昭和末年  ×  今日东京',32.17,PEARL,'song',598,5.666,'c')
 return crop_tile(shade(im,9.76,.946,4.16),k)
@lru_cache(maxsize=6)
def movie_title(k):
 im=surface(1120,302)
 label(im,(557.7,54.1),'東  京',38.1,INK,'serif',620,6.6,'c')
 stroke(im,424,56,480,56,INK,1.437);stroke(im,640,56,696,56,INK,1.437)
 label(im,(560,146.13),'灯火正盛时',92.93,INK,'song',687,29.771,'c')
 label(im,(560,242.121),'T  O  K  Y  O',20.42,INK,'roman',580,.52,'c',.402)
 return crop_tile(shade(im,7.28,.63,-.3,False,c=(255,246,223)),k)
def ident(im,sh,j,full):
 k=im.shape[1]/1920.
 if sh.ix==0:
  a=1-ramp((j-11)/16.)
  if not a:return
  apply(im,vign(k,'title'),0,pad(im)*.5,a)
  apply(im,opening(k),240,274+pad(im)*.5-6.93*(1-a),a)
 if sh.ix==10:
  a=dissolve(j,6,119,21,19)
  if not a:return
  apply(im,movie_title(k),400,(115+pad(im)*.31 if full else 155)+12*(1-ramp((j-7)/28)),a)


# A small technical slate for the making of the film. Use the real camera focal settings.
SLATES=[
 ('01','城市建模','隅田川','沿着水岸，勾出东京的轮廓'),
 ('02','浅草寺','五重塔','梁架、飞檐与塔刹'),
 ('03','浅草','雷门','一盏大红灯笼'),
 ('04','银座','钟楼','傍晚六点的约定'),
 ('05','新宿','霓虹街','沿街招牌依次通电'),
 ('06','摄影机','镜头拆解','光圈、镜片与调焦环'),
 ('01','镜头运动','环绕','日落时分，绕过东京塔'),
 ('02','镜头运动','平移','跟着列车驶过隅田川'),
 ('03','镜头运动','穿行','从雷门走进仲见世'),
 ('01','城市建模','东京市街','从街巷到天际线'),
]
@lru_cache(maxsize=24)
def slate(k,i):
 num,nav,head,tag=SLATES[i]
 im=surface(769,241)
 label(im,(29,44),num,25.12,GOLD,'roman',550,.62,'l',.4)
 stroke(im,81,45.1,148,45.1,GOLD,1.533)
 label(im,(166,43),nav,23.3,GOLD,'song',625,3.33)
 label(im,(24.2,105.7),head,53.7,MILK,'song',657,8.946,'l',.167)
 label(im,(28,177.4),tag,27.191,PEARL,'song',563,1.31)
 return crop_tile(shade(im,5.126,.867,1.968),k)
@lru_cache(maxsize=270)
def focal(k,ix,f):
 im=surface(246,109)
 f=f/10.
 label(im,(176,40.62),f'{f:.1f}',32.18,PEARL,'roman',597,.317,'r',.36)
 label(im,(221,44.631),'mm',17.812,PEARL,'roman',546,.342,'r',.27)
 stroke(im,64,70,221,70,GOLD,1.121)
 d=ImageDraw.Draw(im)
 for i in range(22):
  x=64+i*157/21.
  stroke(im,x,70,x,70-(7.531 if (i%3==0) else 3.331),GOLD,1.091)
 v=64+157*(f-17.)/38.
 d.polygon([((v+x)*R,(71+y)*R)for x,y in [(-4,8),(0,2.1),(4,8)]],fill=PEARL)
 return crop_tile(shade(im,3.43,.764,1.26),k)
def viewfinder(im,k,a):
 # No crop bars within the frame, only a pair of engraved brass lines and registration marks.
 h,w=im.shape[:2]
 g=(.974,.823,.547);c=(.982,.86,.598)
 for r0,st,gain in [(32.7,1.3,.722),(38.126,.809,.45)]:
  x=round(r0*k);dx=max(1,round(st*k))
  for region in (im[x:x+dx,x:-x],im[-x-dx:-x,x:-x],im[x:-x,x:x+dx],im[x:-x,-x-dx:-x]):
   t=a*gain;region[:]=region*(1-t)+np.array(g,'f')*t
 for x,i in ((round(32.7*k),1),(w-round(32.7*k),-1)):
  for y,j in ((round(32.7*k),1),(h-round(32.7*k),-1)):
   cv2.line(im,(x,y),(x+round(56*k)*i,y),c,max(1,round(3.4*k)),cv2.LINE_AA)
   cv2.line(im,(x,y),(x,y+round(56*k)*j),c,max(1,round(3.4*k)),cv2.LINE_AA)
def make(im,sh,j):
 k=im.shape[1]/1920.;i=sh.ix
 if i==9:return
 iscam=6<=i<=8
 if iscam:
  end=[71,72,74][i-6]
  if j>end:
   viewfinder(im,k,1.)
   return
 else:end=sh.num
 if i==0:
  t0,t1,ix=(31,88,0)if j<88 else (88,167,9)
 else:
  t0,t1,ix=(15 if i==5 else 1),end,i
 a=dissolve(j,t0,t1,9 if end<120 else 14,7 if end<120 else 10)
 if not a:return
 apply(im,vign(k,'work'),0,578+pad(im),a)
 apply(im,slate(k,ix),69,774+pad(im)+13.4*(1.-ramp((j-t0)/15.77)),a)
 if iscam:
  t=(j-1)/(end-1)
  f=[31-4.75*((31+167*t-1)/224),43+11*((5+101*t-1)/124),32.134-13.648*ramp(((29+83*t-1)/139-.061)/.735)][i-6]
  apply(im,vign(k,'lens'),1544,865+pad(im),a)
  apply(im,focal(k,i,round(f*10)),1611,918+pad(im),a)
@lru_cache(maxsize=12)
def captions(style):
 if style=='record' or style=='city' or style=='none':return []
 return json.loads((P/f'audio/{style}-cues.json').read_text(encoding='utf-8'))
@lru_cache(maxsize=46)
def sub(k,txt):
 # Compact punctuation and a humanist sans leave room for the serif place names.
 txt=txt.removesuffix('。')
 w=math.ceil(97+len(txt)*39)
 im=surface(w,99)
 label(im,(w/2,45.1),txt,34.7,MILK,'goth',527,1.454,'c',1.13,'#1c1a1c')
 return crop_tile(shade(im,3.41,.792,1.91),k),w
def dialogue(im,f,style,full):
 k=im.shape[1]/1920.
 t=f/25.
 for n,aa,bb,txt in captions(style):
  if aa-.04<=t<=bb:
   a=dissolve(t,aa-.074,bb+.01,.127,.139)
   q,width=sub(k,txt)
   if full or f<890:
    apply(im,vign(k,'vo'),0,882+pad(im),a)
    y=pad(im)+(955.81 if f<890 else 959.47)
   else:y=974.67
   apply(im,q,(1920-width)*.5,y,a)
   return
@lru_cache(maxsize=12)
def credits(k,score):
 im=surface(1920,236)
 c=PEARL
 if score=='voice' or score=='city':
  top='声音设计   効果音ラボ  ·  AnyAudio     /     三维动画   Blender'
 elif score=='narrated':
  top='伴奏   松原みき「真夜中のドア〜Stay With Me」     /     音效   効果音ラボ'
 else:
  top='音乐   松原みき「真夜中のドア〜Stay With Me」     /     音效   効果音ラボ'
 label(im,(960,43.25),top,26.2,MILK,'goth',542,.442,'c')
 stroke(im,830,86,1090,86,GOLD,1.331)
 label(im,(960,126.61),'城市模型与航空影像   国土交通省 Project PLATEAU（经加工）   ·   地形   Mapzen  /  USGS  /  NOAA',21.537,c,'goth',467,.12,'c')
 label(im,(960,171.7),'OpenFreeMap  © OpenMapTiles   ·   Data from OpenStreetMap  © OpenStreetMap contributors   ·   openstreetmap.org/copyright',20.11,c,'goth',466,.38,'c')
 return crop_tile(shade(im,4.16,.839,1.61),k)
def finish(im,sh,j,full,style):
 k=im.shape[1]/1920.
 if sh.ix!=33:return
 fade=dissolve(j,55,180,17,14)
 if fade>0:
  a=1079+pad(im) if full else 976
  apply(im,vign(k,'credits'),0,a-467,fade)
  apply(im,credits(k,style),0,a-253,fade)
 if j>162:im*=1.-ramp((j-162)/22)
def draw(im,f,full=False,style='film',talk=True,place=True):
 sh,j=loc(f)
 if sh.ix==9:return im
 if place:
  if sh.ix in (0,10):ident(im,sh,j,full)
  if sh.ix>=10:print_location(im,sh,j,full)
  else:make(im,sh,j)
 if talk:dialogue(im,f,style,full)
 finish(im,sh,j,full,style)
 return im
def sample(f,w=1280,full=True,style='film'):
 from picture import develops
 sh,j=loc(f)
 im=develops(f,w,True)
 if sh.ix>=10:im=framewindow(im,sh,j,full)
 im=np.ascontiguousarray(im,dtype=np.float32)
 return draw(im,f,full,style)
if __name__=='__main__':
 full='--wide' not in sys.argv
 for f in sys.argv[1:]:
  if not f.isdigit():continue
  q=sample(int(f),1280,full)
  cv2.imwrite('tmp/demo'+f+'.jpg',cv2.cvtColor(np.uint8(255*np.clip(q,0,1)),cv2.COLOR_RGB2BGR),[1,96])

