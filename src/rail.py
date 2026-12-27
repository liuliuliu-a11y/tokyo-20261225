"""Crossing the Sumida. Bridge in local axes, registered against the river mesh."""
from kino import *
from electric import commuter,smoked
from letter import label
from metropolis import skyline,lighting,elev
CX,CY=2799.,3578.
TH=rad(-36.8)
Z=12.12
def Wp(x,y,z):return world((CX,CY),TH,x,y,z)
def bridge(o,night=False,through=False,rig=True):
 paint=mat('鉄橋 · 薄緑','95a495',.4,.39,.097 if night else 0,'95caff',coat=.31)
 trim=mat('鉄橋 · 水色','6e9188',.36,.27,.096 if night else 0,'61acff')
 deep=mat('鉄橋 · 鉄紺','384443',.44,.47)
 metal=mat('鉄橋 · 線路','655445',.36,.83)
 zinc=mat('鉄橋 · 溶融亜鉛','979899',.3,.61)
 limestone=mat('橋台 · 石','897d6c',.78,0,var=.48,bump=.027,sc=2.4)
 highline=mat('水位線','554233',.58,bump=.026,sc=11)
 lamp=mat('ライトアップ・浅葱','b1cff6',.28,.32,4.1 if night else .095,'70ccff')
 iv=mat('電飾','f6e9d4',.18,.11,4.2 if night else .1,'ffdda9')
 wood=mat('River walk','856947',.67,.08,var=.22,sc=7)
 g=Geo()
 for a in (-83,-36.5,36.5,83):
  if abs(a)>80:
   g.cube((a,0,Z-8.31),(5.6,13,8),limestone)
   g.cube((a,0,Z-4.25),(6,13.35,.42),zinc)
  else:
   for z,h,w,dep,k in [(2.32,3,3,6,highline),(5.534,3.96,2.88,6,limestone),(7.63,.48,3.07,6,zinc),(8,.354,3.03,6,deep)]:
    g.cube((a,0,z),(w*2,dep,h),k)
    for j in [-1,1]:g.cyl(a,dep/2*j,z-h*.5,z+h*.5,w,k,36)
   for j in np.arange(3.846,7.5,.52):
    g.cube((a,0,j),(5.775,6.03,.018),highline)
    for side in (-1,1):g.cyl(a,3*side,j,j+.022,2.886,highline,24)
  for j in (-1,1):
   g.cube((a,j*4.24,Z-3.96),(2.35,1.14,.34),deep)
   g.cube((a,j*4.24,Z-3.73),(1.36,.997,.349),trim)
 g.cube((0,0,Z-.86),(169,8.71,.776),deep)
 for x in np.arange(-84,84.1,2.14):
  g.cube((x,0,Z-1.164),(.225,9.38,.66),trim)
  g.cube((x,0,Z-.796),(.341,9.44,.11),trim)
  g.cube((x,0,Z-1.46),(.347,9.44,.11),trim)
 for y in (-4.48,4.48):
  side=-1 if y<0 else 1
  for a,b,n in [(-84,-36.5,6),(-36.5,36.5,9),(36.5,84,6)]:
   def pt(x,top):
    depth=max(0,1-abs(abs(x)-36.5)/18.0)
    zz=(.955+depth*.657)if top else (-2.418-depth*1.04)
    return V((x,y,Z+zz))
   def ibeam(start,end,w,dep,k=paint):
    u=(V(end)-V(start)).normalized();up=V((-u.z,0,u.x));mid=(V(start)+V(end))*.5
    rot=M((u,V((0,1,0)),up)).transposed()
    g.cube(mid,((V(start)-V(end)).length,.15,dep),k,rot=rot)
    for si in (-1,1):g.cube(mid+up*(dep*.45*si),((V(start)-V(end)).length,w,.061),k,rot=rot)
   for j in range(n):
    x=lerp(a,b,j/n);u=lerp(a,b,(j+1)/n);m=(x+u)*.5
    p,q=pt(x,1),pt(u,1);r,s=pt(x,0),pt(u,0)
    down=pt(m,0)
    ibeam(p,q,.63,.562);ibeam(r,s,.64,.608)
    ibeam(p,down,.497,.39);ibeam(down,q,.497,.39)
    ibeam(p,r,.374,.185,trim)
    if j in (0,n-1):
     g.beam(pt(x if j==0 else u,0),pt(x if j==0 else u,1),.463,.467,paint)
    for cp in (p,down):
     g.cube(cp,(.914,.34,.627),paint)
     for ds in [-1,0,1]:
      for hp in [-.127,.127]:g.rod((cp.x+ds*.209,y,cp.z+hp),(cp.x+ds*.209,y+.2*side,cp.z+hp),.048,trim,6)
    if night:
     g.rod(p+V((0,side*.341,.259)),q+V((0,side*.341,.259)),.056,lamp,7)
     g.rod(r+V((0,side*.361,.232)),s+V((0,side*.361,.232)),.037,iv,5)
     if j%2==1:
      light('投光器','AREA',(m,y+1.18*side,down.z+.19),'83bfff',218,2.22,(m,y,p.z),o)
  # Along the downstream face a narrow pedestrian deck hangs below the rails
  if y<0 and not through:
   g.cube((0,-5.984,Z-2.106),(167.54,2.398,.342),wood)
   for yy in [-7.12,-4.86]:
    for h in (-1.45,-1.992,-.715,-1.21,-1.052,-1.76):
     g.cube((0,yy,Z+h),(167.44,.073,.092 if h==-.715 else .05),iv if night and h==-.715 else paint)
    for x in np.arange(-83,83.5,1.68):g.cube((x,yy,Z-1.341),(.068,.093,1.325),trim)
   for x in np.arange(-82,83.5,4.06):g.beam((x,-4.22,Z-2.625),(x,-7.07,Z-2.233),.134,.185,trim)
   for j in range(11):
    x=-63+j*12.13
    if night:light('ラバーウォーク','POINT',(x,-5.824,11.28),'ffdfa8',31,.39,par=o)
 g.finish('隅田川橋梁・Warren trusses / piers / river walk',o)
 # Catenary, hanger posts and transverse ties
 g=Geo()
 dist=245 if not through else 147
 for x in range(-dist,dist+1,1):
  for j in [-1,1]:g.cube((x,1.929*j,Z-.253),(.218,2.442,.234),metal)
 for i in (-1.93,1.93):
  for j in [-.53,.53]:
   g.cube((0,i+j,Z-.084),(dist*2,.139,.161),metal)
   g.cube((0,i+j,Z-.02),(dist*2,.163,.052),zinc)
   g.cube((0,i+j*2.36,Z-.281),(dist*2,.142,.155),trim)
  for y in (i,i-.108):
   g.rod((-dist,y,Z+5.352),(dist,y,Z+5.352),.025,deep,6)
 for x in (-163,-131,-100,-67,-34,0,34,67,100,131,163):
  g.cube((x,0,Z+6.928),(.296,8.3,.544),paint)
  for side in [-1,1]:
   y=4.187*side
   g.cube((x,y,Z+3.86),(.336,.314,7.08),paint)
   g.cyl(x,y,Z+7.21,Z+7.55,.174,trim,12,.056)
   g.cube((x,y,Z+1.303),(.57,.59,1.345),paint)
   g.beam((x,y,Z+5.01),(x,y*.62,Z+6.855),.259,.243,paint)
   g.beam((x,y,Z+5.472),(x,y*.73,Z+6.826),.326,.22,paint)
   if night:
    for k in [-1,1]:
     g.cube((x+k*.156,y,Z+4.135),(.02,.184,6.32),lamp)
     g.cube((x+k*.159,side*2.063,Z+6.918),(.018,4.145,.133),lamp)
   g.cyl(x,1.93*side,Z+5.36,Z+6.693,.038,zinc)
   for h in range(5):g.cyl(x,1.93*side,Z+6.315+h*.072,Z+6.35+h*.072,.128,deep,8)
   if x<162:
    points=[(x+j*33,1.93*side,Z+6.321-2.156*j*(1-j))for j in np.linspace(0,1,13)]
    g.path(points,.029,deep,5)
    for j in range(2,12,2):g.cyl(points[j][0],1.93*side,Z+5.36,points[j][2],.015,deep,5)
 for side in (-1,1):
  g.cube((side*(84+dist)*.5,0,Z-.903),(dist-84,9.62,1.058),limestone)
  for j in np.arange(91,dist,20):
   g.cube((j*side,0,5.139),(2.55,5.842,10.121),limestone)
   g.cube((j*side,0,10.173),(4.55,9.52,1.49),limestone)
  for j in (-1,1):g.cube((side*(84+dist)*.5,4.62*j,Z-.11),(dist-84,.284,1.61),limestone)
 g.finish('架線柱と線路 · catenary & rails',o)

def train(o,night,first,last,frames=125,number=6,lane=-1.93):
 master=empty('東武線 · 浅草行',o,(0,lane,Z))
 for i in range(number):
  coach=commuter(night,master,i,i==0,True,detail=i<4)
  for j in [0,frames+1]:
   t=(j-1)/(frames-1)
   x=lerp(first,last,t)+20*i
   setpose(coach,j,(x,0,.006))
  linear(coach)
 return master

def make(name):
 key=name.split('_')[1]
 night=key in ('boat','return','riverlit')
 if night:
  env('829bd9',.093,'dusk',127);sun(138,7,.19,'b5bedb');fog(7800,'293761',115)
 else:
  env('fffaff',1.24,'day',272);sun(236,28,5.4,'ffe3b9',1.12);fog(6150,'b1bdcd',75)
 root=empty('墨田区・浅草をつなぐ鉄橋',None,(CX,CY,0),TH)
 bridge(root,night)
 if night:
  l=light('車体の照り返し','AREA',(-41,-22,27),'d4e3ff',12400,41,(5,-2,12),root)
  l.data.shape='RECTANGLE';l.data.size_y=12
  light('街の反射光','AREA',(28,-17,38),'ffe1ac',5800,32,(0,-3,13),root)
 promenade(root,night)
 expressway(root,night)
 if key in ('train','return','push'):
  start=3 if key!='return' else 42
  end=-72 if key!='return' else -32
  train(root,night,start,end,125,6)
  def pos(t):
   if key=='train':
    x=lerp(-61,-42,t);y=lerp(-84,-54,t);z=lerp(11.6,18.2,t)
    return Wp(x,y,z),Wp(6-64*t,-1.3,13.19-.56*t),43+11*t,-1.65*sin(pi*t)
   if key=='push':
    return Wp(-26-44*t,-36,15.15),Wp(1-67*t,-1.3,14.31),51,0
   return Wp(-2-51*t,-14-5*t,16.9-2.21*t),Wp(36-75*t,-2.4,14.44),49+13*t,-1.155*sin(pi*t)
  cam(125,pos,clip=.32)
 else:
  train(root,night,12,-62,150)
  river_scene(root,key,night)
 skyline((CX,CY),3350,860,night=night,trees=1750,detail=True,rail=True)
 s.cycles.samples=22

def promenade(root,night):
 from garden import tree,shrubs
 import pickle
 ways,shores=pickle.load(open(W/'ways.pkl','rb'))
 r=random.Random(229)
 g=Geo()
 stone=mat('遊歩道・石垣','858173',.67,bump=.072,sc=1.22)
 post=mat('遊歩道・手摺','343942',.37,.63)
 glow=mat('遊歩道・灯り','ffb866',.38,0,5 if night else .15)
 for side in (-1,1):
  if side==-1:a=[(-276,-133),(-194,-92),(-103,-73.4),(-40,-68.5),(44.6,-65.3),(107.4,-54.1),(169.3,-36.2),(300,-18),(430,-29),(552,-8)]
  else:a=[(-254,19),(-174,32),(-106,55.8),(-51,65.1),(-16.6,74.9),(34,91),(111.3,101.7),(224,113),(368,149),(532,163)]
  a=np.array(a)
  def bank(y):return np.interp(y,a[:,0],a[:,1])
  for y in np.arange(-195,455,8.7):
   x=bank(y)
   if abs(y)<8:continue
   for j in range(2 if -128<y<315 else 1):
    u=x+side*(r.uniform(5.59,8.65)+8*j);v=y+r.uniform(-2.2,2.2)
    if abs(v)<11:continue
    z=elev(*Wp(u,v,0)[:2])-.62
    tree(root,(u,v,max(z,2.08)),r.uniform(.78,1.42),r.uniform(0,pi*2),'sakura' if abs(y)<213 and r.random()<.68 else 'green',r.randrange(3),int(abs(y)<240))
   if -100<y<214:shrubs(root,(x+side*4.7,y,3.59),(3.1,6.46,1.57),1,0)
  for i in range(-180,326,4):
   x1=bank(i);x2=bank(i+4);p1=(x1,i,4);p2=(x2,i+4,4)
   if abs(i)<6:continue
   l=math.hypot(x2-x1,4.0);az=atan2(4,x2-x1)
   g.cube(((x1+x2)*.5+side*2.96,i+2,2.344),(l+.45,6.45,3.4),stone,az)
   for z in [2.11,3.82]:g.cube(((x1+x2)*.5+side*1.66,i+2,z),(l+.59,4.63,.21),stone,az)
   g.cyl(x1,i,3.76,5.035,.061,post,6)
   for z in [4.27,4.72,5.04]:g.rod((x1,i,z),(x2,i+4,z),.038,post,5)
   if i%20==0:
    g.cyl(x1+side*2.5,i,3.95,7.25,.092,post,8,.071)
    g.ball((x1+side*2.5,i,7.375),.235,glow)
    if night and abs(i)<155:light('川の灯り','POINT',(x1+side*2.5,i,7.5),'ffbf80',167,.34,par=root)
 g.finish('両岸の散歩道・桜並木',root)

def river_scene(root,key,night):
 from waterside import flight,yukata
 if key=='river':
  def path(t):
   # A pull towards the bank. Birds pass the camera and fly over the riverwalk.
   return Wp(-42+24*t,-154+62*t,6.75-3.9*t),Wp(16-7*t,-62+15*t,11.28-5.1*t),30+2*t,-1.8*sin(pi*t)
  cam(125,path,clip=.11)
  yukata(root,(17,-47,1.479),(14,-72,1.479),125,False)
  for i in range(11):
   r=random.Random(28+i)
   x=-43-r.uniform(1,17);y=-92+r.uniform(-20,23);z=r.uniform(3,12.5)
   flight(root,[(x,y,z),(x+r.uniform(29,43),y-16.39,z+r.uniform(0,6.)),(x+r.uniform(65,93),y+8,z+r.uniform(1.9,8.3))],125,i,1.34)
  for i in range(9):
   r=random.Random(89+i);x=-15+r.uniform(-15,26)
   y=-58+r.uniform(-21,18);z=3+i*.61
   flight(root,[(x,y,z),(x+8,y+19,z+4),(x+24,y+64,z+15)],125,i,1.12)
 else:
  def path(t):
   return Wp(-45+6*t,-128-11*t,3.49+5.41*t),Wp(-5+9*t,-82-11*t,6.737+.42*t),47-14*t,0,59
  cam(150,path,aperture=1.26,clip=.093)
  yukata(root,(4,-72,1.481),(-1,-98,1.487),150,True)

def expressway(root,night):
 g=Geo()
 edge=mat('向島線の縁','a0a5a2',.41,.39,bump=.015,sc=4)
 asphalt=mat('首都高速向島線','45464b',.67,.15)
 truss=mat('枕梁','576263',.5,.31)
 lit=mat('街灯','ddb391',.28,.1,8.19 if night else .3,'ffd29a')
 steel=mat('照明柱','4a4b50',.41,.53)
 green=mat('防音材','516c66',.38,.23)
 sparkle=mat('反射材','d1a88a',.24,.43,1.0 if night else .13,'ffb16d')
 def pt(y,t=0,dh=0):
  a=[-412,-122,-79,-42,95,148,194,417,520]
  x=np.interp(y,a,[58,63,68,79,129,140,143,166,173]);z=np.interp(y,[-409,-170,-91,-13,46,161,444],[14,15.11,18.84,21.77,21.61,17.7,14.65]);return V((x+t,y,z+dh))
 for i in np.arange(-348,481,9):
  a,b=pt(i),pt(i+9)
  h=(b-a).normalized();w=V((h.y,-h.x,0)).normalized();r=M([h,-w,w.cross(h)]).transposed()
  mid=(a+b)*.5;l=(b-a).length+.42
  g.cube(mid,(l,16.86,.88),asphalt,rot=r)
  for sign in [-1,1]:
   g.cube(mid+w*sign*8.34+V((0,0,.74)),(l,.43,1.68),edge,rot=r)
   for level in (.04,.75,1.37):
    g.cube(mid+w*sign*8.587+V((0,0,level)),(l,.12,.094),truss,rot=r)
   for j in (-2.5,2.5):
    g.cube(mid+w*sign*8.62+V((0,0,.75))+h*j,(.16,.17,.227),sparkle,rot=r)
   for j in [2.7,6.5]:
    p=mid+w*j*sign+V((0,0,-.85));g.cube(p,(l,.66,1.26),green,rot=r)
    g.cube(p-V((0,0,.64)),(l,1.32,.21),green,rot=r)
   g.cube(mid+w*sign*8.091+V((0,0,1.72)),(l,.129,.177),truss,rot=r)
   for j in range(3):
    g.cube(mid+w*sign*8.09+V((0,0,1.584))+h*(j*2.97-3),(.159,.169,.414),truss,rot=r)
  if ((i+348)//9)%4==0:
   x,y,z=mid;g.cyl(x,y,1.54,z-1.55,1.452,edge,12)
   g.cube((x,y,z-2.202),(2.038,15.303,1.435),truss,rot=r)
   g.cube((x,y,z-2.837),(2.25,11.08,.41),truss,rot=r)
   for sign in [-1,1]:
    g.beam((x,y,z-7.64),mid+sign*w*6.86-V((0,0,2.5)),.901,1.436,edge)
    p=mid+sign*w*8.243
    g.path([p,p+V((0,0,6.674)),p-sign*w*.34+V((0,0,7.628)),p-sign*w*1.69+V((0,0,8.043))],.089,steel)
    p=p-sign*w*1.79+V((0,0,8.043));g.cube(p,(.433,1.27,.285),lit,rot=r)
    if night and abs(i)<224 and sign==-1:
     light('高速道路照明','POINT',p-V((0,0,.463)),'ffbc73',793,.69,par=root)
     light('高架下','AREA',mid-V((0,0,3.5)),'ffb073',1282,9,mid-V((6,0,16)),root)
 g.finish('首都高速・高架・防音柵',root)
 r=random.Random(178)
 head=mat('ヘッドライト','fff1d6',.21,.3,10 if night else .21,'ffedc9')
 tail=mat('テール','d00a04',.29,.2,6.8 if night else .03,'ff1703')
 for d in [-1,1]:
  for j in range(-13,9):
   col=mat('高速車 '+str(j%5),['d8d4c9','354854','af3934','7c8b92','cbc6b9'][j%5],.29,.46)
   truck=r.random()<.39;g=Geo()
   g.cube((0,0,1.01),(2.137,5.16,1.07),col);g.cube((0,0,1.804),(1.924,2.613,.648),green)
   g.cube((0,.14,2.15),(1.946,2.57,.091),col)
   if truck:g.cube((0,-2.91,2.126),(2.412,6.21,2.505),col)
   for sd in (-1,1):
    for n in (-1,1):g.cube((n*.72,sd*2.54,1.458),(.57,.23,.355),head if sd>0 else tail)
   ob=g.finish('高速を往く車',root)
   z0=j*24+r.uniform(-7.5,7.5);v=17 if truck else 19.1
   for f in range(-1,164,8):
    val=z0+v*d*f/25;p=pt(val,-4.98*d);ahead=pt(val+1)-p
    setpose(ob,f,p,(math.atan(ahead.z),0,-math.atan(pt(val+1).x-pt(val).x)+(pi if d<0 else 0)))
   linear(ob)

