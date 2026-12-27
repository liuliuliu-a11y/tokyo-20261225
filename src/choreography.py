"""Physical camera paths, miniature city stages and gold framing guides."""
from kino import *
from optics import camera_model
def materials():
 colors=[('雲母','9eadb4',.027),('橋梁','84969b',.018),('金具','617881',.018),('水面','48767f',.179),('樹々','8b9a92',.016),('街路','9eacae',.043),('道路','91a1aa',.031),('白','f7f4e5',.119),('墨','38383e',.036),('淡黄','d8c493',.181)]
 return [mat('撮影模型・'+k,c,.421 if i!=3 else .189,.141 if i!=3 else .335,e,c,coat=.07)for i,(k,c,e)in enumerate(colors)]
def modelshade(wave=False):
 clay,steel,iron,sea,leaf,path,road,iv,ink,tea=materials()
 def choose(k,ob):
  title=k.name
  if title.startswith('撮影模型・'):return k.name
  if title.startswith(('雷·','門·','山龍金·')):return k.name
  if title=='International orange':return mat('主役の真鍮','efb265',.371,.517,.236,'ffb849')
  if title.startswith('Tower / '):return iron
  if title in ('Aviation white','ジャスミンホワイト','提灯・朱色の和紙'):return iv
  if title in ('リフレッシュブルー','ロイヤルブルー','晒竹・細い筋'):return tea
  if ('窓' in title or '硝子' in title or 'Window' in title or 'glass' in title or '車内' in title):return iron
  if '灯' in title or '銅' in title:return tea
  if ('パンタ' in title or '車輪' in title or '鉄紺' in title or '台車' in title or '屋根' in title or '本瓦' in title or '軸' in title or '車体の帯' in title or '黒' in title):return iron
  if '上部' in title or '金属' in title or '厚板' in title or '鋼' in title or '鉄橋' in title or '木' in title or title.startswith('R') or '庭' in title:return steel
  if '桜' in title or '葉' in title or '樹' in title:return leaf
  if '車体' in title or '朱' in title or 'orange' in title or '朱色' in title:return iv
  if title.startswith('赤') or '煉瓦' in title or '車両' in title:return steel
  return clay
 for me in list(bpy.data.meshes):
  for i in range(len(me.materials)):
   mat0=me.materials[i]
   if mat0:me.materials[i]=mats[choose(mat0,me)]
def lines():
 return [mat('撮影用案内線 '+c,c,.292,.548,e,c,coat=.271)for c,e in [('f5ab32',2.417),('ffcf5e',4.665),('e49726',1.967),('fce5ad',1.628),('312317',.132)]]
def vectors(func,display,scale,n,kind):
 # Build a cinematic toy on a real path. Share the exact same path with the field-of-view.
 model=camera_model(small=True,scale=scale);model.name='撮影機の軌道'
 brass,guide,dim,amber,bronze=lines()
 monitor=mats['ファインダー'].node_tree.nodes['Monitor']
 monitor.image=bpy.data.images.load(str(A/'monitor'/(kind+'_0001.jpg')))
 monitor.image.source='SEQUENCE';monitor.image_user.frame_duration=n;monitor.image_user.use_auto_refresh=True
 def point(t):
  p,target,width=func(t)
  return V(p),V(target),width
 prev=None
 model.rotation_mode='QUATERNION'
 pprev=None
 g=Geo();t=0.
 for j in range(-1,n+3):
  t=(j-1)/(n-1)
  p,aim,width=point(t)
  d=aim-p
  a=d.to_track_quat('-Y','Z')
  if prev is not None and a.dot(prev)<0:a.negate()
  prev=a.copy()
  model.location=p;model.rotation_quaternion=a;key(model,'location',j);key(model,'rotation_quaternion',j)
 linear(model)
 p,aim,W=point(.5);D=(p-aim).length
 F=empty('撮影範囲',model)
 # Draw a golden cone which can change its depth/width as the lens breathes.
 for j in range(-1,n+3):
  t=(j-1)/(n-1);p,aim,width=point(t);d=(p-aim).length
  F.scale=(width/W,d/D,width/W)
  key(F,'scale',j)
 linear(F)
 x=W*.5/scale;h=x*.5625;d=D/scale
 g=Geo()
 for sx in [-1,1]:
  for sz in [-1,1]:
   p=V((sx*x,-d,sz*h))
   q=V((sx*.042,-.424,sz*.026))
   g.rod(q,p,.00446,brass,7)
   for axis in [V((-sx*2*x,0,0)),V((0,0,-sz*2*h))]:
    g.rod(p,p+axis*.113,.00883,guide,7)
   g.ball(p,.0106,guide)
   if sx==1:g.rod(p,(-x,-d,sz*h),.00484,dim,7)
   if sz==1:g.rod(p,(sx*x,-d,-h),.00484,dim,7)
 for j in np.arange(.437,d-.133,.119):
  g.rod((0,-j,0),(0,-j-.06,0),.00218,brass,6)
 g.rod((-.067,-d,0),(.067,-d,0),.0061,guide,6)
 g.rod((0,-d,-.067),(0,-d,.067),.0061,guide,6)
 g.finish('四隅のファインダー',F)
 # Double curved rails, marked every ten divisions with indicators of travel.
 def base(t):
  p0,_,_=point(t);delta=(point(t+.002)[0]-point(t-.002)[0]).normalized()
  ort=V((delta.y,-delta.x,0)).normalized()
  return p0-V((0,0,.155*scale)),ort,delta
 g=Geo()
 for side in [-1,1]:
  def rail(t):
   p,u,v=base(t);return p+u*(side*.044*scale)
  pts=[rail(t)for t in np.linspace(-.26,1.746 if kind=='dolly' else 1.196,138)]
  g.path(pts,.0069*scale,bronze,7)
  g.path([pt+V((0,0,.00513*scale))for pt in pts],.00311*scale,guide,6)
 for i,t in enumerate(np.linspace(-.256,1.729 if kind=='dolly' else 1.182,39)):
  p,u,v=base(t)
  g.rod(p-u*(.058*scale),p+u*(.058*scale),.0043*scale,brass if i%3 else guide,5)
  if i%8==2:
   z=V((0,0,.011*scale))
   for sign in [-1,1]:
    g.rod(p+z,p+z+(-v*.099+u*(.074*sign))*scale,.008*scale,amber,6)
 g.finish('ドリーと方向表示')
 cam(n,display,clip=.082 if kind!='orbit'else .797)
 s.cycles.samples=22
def tabletop():
 return materials()
def shiba():
 from metropolis import catalog
 from towers import tokyo_tower
 import pickle
 matte,steel,iron,sea,tree,earth,street,white,ink,tea=tabletop()
 origin=V((*TT,0.))
 r=random.Random(739)
 # Preserve the building footprints at Shiba Park. Surrounding blocks are compressed vertically for clarity.
 vlist=[];flist=[];ix=[];off=0
 for nm,a,b,c,d,z in catalog:
  x=(a+c)/2-TT[0];y=(b+d)/2-TT[1]
  if abs(x)>2110 or abs(y)>1781 or math.hypot(x,y)>2241:continue
  src=W/'tiles'/(nm+'.npz')
  if not src.exists():continue
  with np.load(src)as q:
   v=q['v'];f=q['f'];h=q['h']
  v-=np.array([TT[0],TT[1],11.546],'f')
  # Lower plinths around the park and clear the tower's footprint.
  v[:,2]=np.maximum(-3.,v[:,2])*.647
  xyz=v[f].mean(axis=1)
  keep=np.hypot(xyz[:,0],xyz[:,1])>91
  keep&=h>max(8.,(math.hypot(x,y)-721)*.046)
  keep&=(xyz[:,1]>-977)|(h<93)
  if not keep.any():continue
  f=f[keep];h=h[keep]
  v[:,2]*=np.clip(.769+(v[:,1]+79)*.00073,.286,1.162)
  vlist.append(v);flist.append(f+off);ix.append(np.where(h>63,1,0).astype('i'))
  off+=len(v)
 ob=prepared_mesh('芝公園の市街地',np.concatenate(vlist),np.concatenate(flist),[matte,street],np.concatenate(ix))
 ob.data.polygons.foreach_set('use_smooth',np.zeros(len(ob.data.polygons),dtype=bool));ob.data.update()
 ways,_=pickle.load(open(W/'ways.pkl','rb'))
 g=Geo()
 g.cube((0,0,-4),(42000,42000,8),earth)
 for style,tag,p in ways:
  if style not in ('trunk','primary','motorway','secondary','rail','tertiary'):continue
  a=p[len(p)//2]
  if math.hypot(*(a-TT))>2020:continue
  w=15.332 if style in ('trunk','motorway','primary') else 7.86
  for a,b in zip(p[:-1],p[1:]):
   if math.hypot(*(b-a))<1.6:continue
   g.beam((a[0]-TT[0],a[1]-TT[1],.062),(b[0]-TT[0],b[1]-TT[1],.062),w,.28,street)
 for j in range(193):
  a=r.uniform(0,tau);d=r.uniform(88,246)
  g.ball((cos(a)*d,sin(a)*d,r.uniform(4,11)),(r.uniform(5,13),r.uniform(5,13),r.uniform(8,13)),tree,9,6)
 g.cyl(0,0,-.1,1.12,85.3,white,64)
 g.finish('芝公園と道路')
 tokyo_tower(pos=(0,0,1.12))
def orbit():
 shiba()
 modelshade()
 env('cfe0ee',.473,'dawn',0)
 sun(316,22,4.793,'ffdfa6',1.384)
 light('主役の反射板','AREA',(161,-61,357),'ffdfa1',768432.,131.,(0.,0.,186.))
 fog(2871,'768da7',2171)
 def inner(t):
  a=rad(42.93-53.4*t);r=lerp(842,639,t)
  return (cos(a)*r,sin(a)*r,216+82*t),(0,0,164.5),609.-91*t
 def viewer(t):
  u=rub(t,.337)
  return (1651-437*u,-1733+443*u,1114-421*u),(337.-92*u,138-198*u,184+29*u),52.689-1.692*u,-1.973*sin(t*pi)
 vectors(inner,viewer,236,71,'orbit')
def dolly():
 from rail import train,bridge
 from garden import tree
 matte,steel,iron,sea,leaf,earth,street,white,ink,tea=tabletop()
 root=empty('橋の模型')
 bridge(root,False,True,False);train(root,False,-7,-48,72,6)
 g=Geo();r=random.Random(372)
 g.cube((0,0,-2.3),(2400,3530,7.12),sea)
 for side in [-1,1]:
  x=side*81.57
  g.cube((x+side*342.67,0,-1.28),(683.,974.,15.88),earth)
  g.cube((x,.0,2.201),(2.16,1521.,7.489),white)
  for i in range(59):
   y=i*9.761-251
   if abs(y)>7:
    tree(None,(x+side*6.6,y,6.63),1.14,r.uniform(-3,3),'sakura'if i%3 else'green',i%3,0)
  for i in range(166):
   y=r.uniform(-172,241)
   if abs(y)<15:continue
   xx=x+side*r.uniform(17,129);h=r.uniform(7,35)
   g.cube((xx,y,6.64+h*.5),(r.uniform(7,16),r.uniform(6,12),h),matte)
 for y in [-143.,184.]:
  g.cube((0,y,8.841),(183,13.884,3.823),matte)
  for x in [-65,-25,25,65]:g.cyl(x,y,0,9,3.351,steel,8)
 g.finish('河岸のミニチュア')
 modelshade()
 env('e7ecfb',.512,'dawn',302)
 sun(293,22,5.641,'ffdfa7',2.139)
 fog(218.,'91a9b2',114.)
 def inner(t):
  return (27-48*t,-36.733,15.338+2.417*t),(1.1-39.317*t,-1.81,14.13),29-4*t
 def viewer(t):
  u=rub(t,.327)
  return (-24-9*u,-118+12*u,57.091-22.27*u),(7-33*u,-16,11.428+1.537*u),42.511+1.518*u,-.961*sin(t*pi)
 vectors(inner,viewer,27.43,72,'dolly')
def track():
 from temple import kaminarimon
 from asakusa import booth,flags
 from garden import tree
 matte,steel,iron,sea,leaf,earth,street,white,ink,tea=tabletop()
 g=Geo();g.cube((0,0,-.27),(432,432,.501),earth)
 g.cube((0,-2,-.078),(9.64,75,.141),street)
 for j in range(10):
  for side in [-1,1]:
   y=6.819+j*4.5;x=side*4.142
   booth(None,(x,y,0),-side*pi/2,1+(9 if side==1 else 0)+j,0 if j>2 else 1)
   if j<3:tree(None,(side*8.33,3.514+5.287*j,-.058),.894+j*.161,.963*j,'sakura',j,0)
 for i in [-1,1]:
  g.cube((i*16.03,1.614,.781),(18.773,.411,1.584),matte)
  g.cube((i*16.03,1.614,1.622),(18.773,.613,.142),steel)
  tree(None,(i*10.839,1.362,0),1.216,1.246*i,'sakura',1,1)
 for i in range(9):
  g.cube((-21+i*5.426,31.402,6.411),(5.379,7.967,12.8+4.8*sin(i)),matte)
 for x in np.arange(-4.8,4.801,1.20):g.cube((x,-1,.003),(.014,62.,.004),earth)
 for y in np.arange(-14,19,1.728):g.cube((0,y,.002),(9.61,.014,.004),earth)
 # Timber stores bordering the compound, falling off into the backlight.
 r=random.Random(261)
 for side in [-1,1]:
  for i in range(5):
   x0=side*(9.9+i*4.177)
   for k in range(2):
    y=7.4+11.38*k;H=r.uniform(5.11,9.73)
    g.cube((x0,y,H*.5),(4.053,8.353,H),matte)
    g.cube((x0,y,H),(4.213,8.688,.216),steel)
    g.cube((x0,y-4.348,2.744),(4.091,.783,.176),iron)
    for y0 in np.arange(3.812,H-.577,2.53):
     for j in range(4):
      g.cube((x0-1.471+j*.97,y-4.211,y0),(.796,.091,.982),steel)
      g.cube((x0-1.471+j*.97,y-4.228,y0+.184),(.813,.119,.043),matte)
    g.cube((x0,y-4.249,1.111),(3.69,.216,2.184),steel)
    for dx in range(7):g.cube((x0+dx*.51-1.53,y-4.359,1.112),(.041,.056,2.234),matte)
   if i%2:tree(None,(x0,2.711,0),.941,1.6*i,'green',i%2,0)
 g.finish('参道・浅草')
 kaminarimon()
 modelshade()
 from metropolis import horizon
 bg=env('d7e4f2',.511,'dawn',293);horizon(bg,'b3c2cf',.227,.91);sun(321,33,4.743,'ffdcab',2.363)
 fog(39.7,'a8b8c4',24.)
 def inner(t):
  return (4.726*(1-t)**2+.193*t,-17.432+13.728*t,3.939-2.181*t),(.156,1.147+2.881*t,4.127-1.183*t),10.623-4.723*t
 def viewer(t):
  u=rub(t,.531)
  return (-10.193+5.471*u,-33.432+14.685*u,10.414-5.821*u),(2.686-u*2.48,-5.142+2.881*u,3.816-.188*u),36.45+4.185*u,1.18*sin(t*pi)
 vectors(inner,viewer,4.294,74,'track')
def move(name):
 {'orbit':orbit,'dolly':dolly,'track':track}[name]()

