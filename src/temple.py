"""Japanese temple carpentry. All roof tiles and the curved lettering are geometry."""
from kino import *
from letter import ink,label,printface,panel
def enamel():
 RED=mat('柱・朱','c43521',.362,.13,coat=.216,bump=.0015,sc=25,var=.132)
 REDD=mat('漆・蘇芳色','87271c',.317,.17,coat=.276,var=.084,sc=13)
 WHITE=mat('漆喰壁','eee4d6',.601,0,bump=.002,sc=50,var=.126)
 WOOD=mat('梁・檜','672a17',.533,.041,bump=.002,sc=7,var=.189)
 INK=mat('金具・漆黒','282223',.328,.623)
 GOLD=mat('鍍金','e2ab48',.25,.748,coat=.281)
 TILE=mat('和瓦','4e535d',.343,.283,coat=.221,bump=.0017,sc=19,var=.112)
 RIDGE=mat('丸瓦','656772',.313,.252,coat=.26,bump=.001,sc=18,var=.088)
 JADE=mat('緑青','479780',.463,.263,var=.15,sc=15)
 return RED,REDD,WHITE,WOOD,INK,GOLD,TILE,RIDGE,JADE

def copper(g,x,y,z,h,r,k,detail=1):
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 g.cyl(x,y,z,z+h,r,k,22)
 for pos,rr,hh,c in [(z,r*1.113,.166,iron),(z+.15,r*1.048,.19,iron),(z+.319,r*1.102,.091,iron),(z+h-.25,r*1.05,.12,redd),(z+h-.107,r*1.13,.103,white)]:g.cyl(x,y,pos,pos+hh,rr,c,20)
 if detail:
  for a in np.arange(0,tau,pi/8):
   for height in (z+.056,z+.264,z+.367):g.ball((x+r*1.088*cos(a),y+r*1.088*sin(a),height),.021,gold,6,3)
def joinery(g,x,y,z,size,az=0,arms=True):
 # Bracket sets. Rails and blocks step into the cantilevered eave.
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 def p(i,j,k):return x+size*(i*cos(az)-j*sin(az)),y+size*(i*sin(az)+j*cos(az)),z+k*size
 for i,l in enumerate([.51,.85,1.35,1.87]):
  z0=i*.201
  g.cube(p(0,-.16*i,z0),(l*size,.362*size,.16*size),red,az)
  g.cube(p(0,-.16*i,z0-.089),((l-.08)*size,.302*size,.08*size),redd,az)
  for sg in [-1,1]:
   pt=sg*(.5*l-.096)
   g.cube(p(pt,-.16*i,z0+.097),(.186*size,.298*size,.104*size),red,az)
   g.cube(p(pt,-.16*i-.147,z0+.071),(.101*size,.013*size,.088*size),white,az)
  if arms:
   g.cube(p(0,-.153*i,z0+.062),(.199*size,(l+.15)*size,.121*size),redd,az)
   g.cube(p(0,-.153*i-l*.5-.088,z0+.068),(.153*size,.04*size,.089*size),white,az)
 for sd in [-1,1]:
  g.beam(p(0,0,-.053),p(sd*.643,-.272,.516),size*.13,size*.142,red)

def roof(par,z,half,other,rise,up=1.01,hip=.0,quality=1,style='本瓦葺'):
 # Curved hipped roof with raised hips and original cylindrical eave caps.
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 g=Geo()
 root=empty(style,par,(0,0,z));S=half/7.
 ribs=Geo()
 for i in range(4):
  a=i*pi/2;w=half if i%2==0 else other
  d=other if i%2==0 else half
  c=cos(a);sn=sin(a)
  def rotate(x,y,zz):return V((x*c-y*sn,x*sn+y*c,zz))
  def point(t,v,dz=0,lift=0):
   t=float(t);v=float(v)
   x=t*lerp(w,hip if i%2==0 else .003,v)
   y=-d+v*(d-(hip if i%2 else 0))
   extra=up*(abs(t)**3.88*.717+abs(t)**1.84*.266+abs(t)**9*.017)
   h=rise*(v*.514+.486*v**2.261)+extra*(1-v)**1.42+up*.177*v*abs(t)**3
   return rotate(x,y-lift,h+dz)
  cnt=max(12,round(2*w/(.223 if quality else .291)))
  # The parallel tile ridges terminate at the curved running hip.
  nt=17 if quality else 10
  vv=[]
  for ia in range(nt+1):
   for ja in range(cnt+1):vv.append(point(ja/cnt*2-1,ia/nt))
  fs=[];ind=[]
  for l in range(nt):
   for k in range(cnt):
    j=l*(cnt+1)+k;fs.append((j,j+1,j+cnt+2,j+cnt+1));ind.append(int((j+k*13)%23==3))
  prepared_mesh('瓦下地',vv,fs,[tile,ridge],ind,par=root,smooth=True)
  low=[p-V((0,0,.172))for p in vv]
  prepared_mesh('軒裏・檜',low,[(t[3],t[2],t[1],t[0])for t in fs],[wood],par=root)
  for j in range(cnt):
   t=j*2/cnt-1;b=(j+1)*2/cnt-1
   for h1,h2,col,L in [(-.149,.028,iron,0),(-.229,-.154,white,-.009),(-.367,-.223,redd,-.055),(-.418,-.359,red,-.086)]:
    g.face([point(t,0,h1,L),point(b,0,h1,L),point(b,0,h2,L),point(t,0,h2,L)],col)
   m=(t+b)*.5
   if j%2==0:
    p=point(m,0,-.401,-.201)
    q=point(m,.42,-.376)
    ribs.beam(p,q,.149,.161,red)
    ribs.beam(p,p.lerp(q,.034),.157,.159,white)
    p=point(m,0,-.618,-.386)
    q=point(m,.38,-.541)
    ribs.beam(p,q,.151,.157,redd)
    ribs.beam(p,p.lerp(q,.043),.157,.165,white)
   center=point(m,0,.039,.054)
   g.rod(center,point(m,0,.039,-.089),.087,ridge,11)
   g.rod(center,point(m,0,.039,.068),.067,tile,10)
   g.rod(center,point(m,0,.039,.08),.022,ridge,7)
   if quality:
    for p1 in (-1,1):
     g.rod(point(m,0,.038+.025*p1,.068),point(m,0,.038+.025*p1,.075),.011,ridge,6)
  for j in range(cnt):
   # Clay half-round rolls, separate from the valley pans.
   x=((j+.5)*2/cnt-1)*w
   tmax=1. if i%2==0 and abs(x)<=hip else (1-abs(x)/w)*w/(w-(hip if i%2==0 else 0.0))
   tmax=max(.015,min(1.,tmax))
   ps=[]
   segs=max(2,round((13 if quality else 7)*tmax))
   for v in np.linspace(0,tmax,segs+1):
    rad0=lerp(w,hip if i%2==0 else 0.,v)
    t=x/max(abs(x),rad0,.0002)
    ps.append(point(t,v,.041))
   for p,q in zip(ps[:-1],ps[1:]):g.rod(p,q,.069 if quality else .067,ridge,7,cap=False,smo=True)
  # Perimeter beams carry the load below the projected eave.
  for level,yy in [(-.597,-.547),(-.817,-.869)]:
   for r0 in range(24):
    p=point(r0/12-1,0,level,yy);q=point((r0+1)/12-1,0,level,yy)
    ribs.beam(p,q,.206,.216,red)
  for kk in range(1,12 if quality else 7):
   v=kk/(12 if quality else 7)
   points=[point(p,v,.008)for p in np.linspace(-1,1,20)];g.path(points,.015,tile,4)
  for dh in (.083,.208,.29):g.path([point(-1,v,dh)for v in np.linspace(0,1,23)],.122 if dh<.26 else .108,ridge,8)
  corner=point(-1,0,.238);g.ball(corner,.187,tile,12,8)
  g.cyl(corner.x,corner.y,corner.z-.126,corner.z+.289,.117,ridge,9,.047)
  g.ball((corner.x,corner.y,corner.z+.292),.069,gold,9,5)
  if hip<.13:
   # Small corner bells
   bell=point(-.943,0,-.441,-.33)
   g.cyl(bell.x,bell.y,bell.z-.334,bell.z,.017,iron,6)
   g.lathe((bell.x,bell.y,bell.z-.51),[(-.124,.181),(-.087,.131),(.074,.117),(.187,.039)],gold,9)
   g.cyl(bell.x,bell.y,bell.z-.8,bell.z-.493,.019,iron,5)
   g.cube((bell.x,bell.y,bell.z-.871),(.1,.039,.174),jade,a)
 if hip>.12:
  for kk in range(4):g.cube((0,0,rise+.118*kk+.151),(2*hip+.511,.466,.128),ridge if kk%2 else tile)
  g.rod((-hip-.354,0,rise+.733),(hip+.354,0,rise+.733),.169,ridge,11)
  for side in (-1,1):
   x=side*(hip+.148)
   g.cube((x,0,rise+.535),(.31,.54,.61),tile)
   g.rod((x,-.171,rise+.734),(x,.252,rise+.734),.193,ridge,13)
   g.cyl(x,0,rise+.546,rise+1.013,.114,ridge,9,.034)
 g.finish('瓦・丸瓦・鬼瓦',root);ribs.finish('軒先の垂木',root)
 return root

def drum_lantern(par,loc,height=.64,r=.206,colour='red',text=None,night=False,detail=0):
 o=empty('提灯・'+str(text or colour),par,loc)
 paper=mat('和紙・'+colour+str(int(night)),{'red':'d91a10','pale':'fae8c1','sakura':'fb9da0','gold':'ec7a1d'}[colour],.543,.04,(1.919 if colour=='red'else 1.64) if night else (.22 if colour=='red' else .119),{'red':'ff2a10','pale':'ffc478','sakura':'ff967e','gold':'ff8319'}[colour],bump=.0016,sc=89)
 black=mat('提灯・墨','262024',.38,.35)
 gold=mat('提灯口金','dfac50',.28,.684)
 g=Geo();n=24 if detail else 12;segs=24 if detail else 10
 profile=[]
 for h in np.linspace(-.442,.442,segs+1):profile.append((h*height,r*(1-abs(h/.445)**3.476*.353)))
 g.lathe((0,0,0),profile,paper,n,True)
 for sd in (-1,1):
  z=height*sd*.448;g.cyl(0,0,z-height*.052,z+height*.052,r*.648,black,n)
  g.cyl(0,0,z-height*.006,z+height*.006,r*.673,gold,n)
 if detail:
  thin=mat('紙の筋 '+colour,'8e2921'if colour=='red'else'926441',.72,.11)
  for z,r0 in profile[2:-1:2]:g.torus((0,0,z),r0*.994,.0034,thin,18,4)
 g.finish('紙と口輪',o)
 if text:
  k=ink(text,1,max(1,len(text)*.924),'21161a',None,'fude',vertical=True,sw=.009)
  printable(o,lambda h:r*(1-abs(h/height/.445)**3.476*.353)+.003,height*.623,k,1.042,0)
 return o
def printable(par,profile,h,k,angle,offset=0,az=0,m=36,n=28,extra=.0):
 vs=[];uv=[];fs=[]
 for j in range(n+1):
  v=j/n;d=(v-.5)*h+offset;r=profile(d)+extra
  for i in range(m+1):
   u=i/m;a=(2*u-1)*angle+az
   vs.append((r*sin(a),-r*cos(a),d));uv.append((u,v))
 for j in range(n):
  for i in range(m):
   q=j*(m+1)+i;fs.append((q,q+1,q+2+m,q+1+m))
 prepared_mesh('提灯の文字',vs,fs,[k],uv=np.array(uv)[fs],par=par,smooth=True)
def lantern(par):
 root=empty('雷門大提灯',par,(0,0,4.271))
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 paper=mat('提灯・朱色の和紙','d7100f',.587,.021,.271,'fa1108',var=.192,bump=.003,sc=17)
 stripe=mat('晒竹・細い筋','9e100e',.523,.067,.156,'bd2e1c')
 trim=mat('黄銅・口輪','e2b150',.256,.686,coat=.21,bump=.002,sc=29,var=.235)
 top=mat('提灯の漆','281f19',.298,.514)
 g=Geo()
 def radius(z):return 1.654*(1-.421*(abs(z)/1.646)**3.267)-.012*z
 zlist=np.linspace(-1.649,1.649,92);profile=[(z,radius(z))for z in zlist]
 g.lathe((0,0,0),profile,paper,115,True)
 for z,r in profile:
  g.torus((0,0,z),r+.001,.007, stripe,92,4)
 for sd in (-1,1):
  z=sd*1.704
  g.cyl(0,0,z-.114,z+.114,.951,top,64)
  for j in [-1,0,1]:g.torus((0,0,z+.097*j),.951,.021,trim,52,6)
 g.cyl(0,0,-1.929,-1.668,.877,trim,64,.922)
 for z,rr in [(-1.967,.884),(-1.901,.912),(-1.722,.918),(-1.652,.94)]:g.cyl(0,0,z-.027,z+.023,rr,trim,64)
 for i in range(62):
  a=i*tau/62
  g.cyl(.911*cos(a),.911*sin(a),-1.884,-1.741,.021,gold,6)
 g.torus((0,0,-1.947),.823,.098,gold,56)
 # carved dragon medallion under the lantern
 g.cyl(0,0,-1.955,-1.906,.75,wood,40)
 for j in range(5):
  pts=[]
  for a in np.linspace(j*tau/5,j*tau/5+1.04,17):
   r=.24+.39*(a-j*tau/5);pts.append((r*cos(a),r*sin(a),-1.97+.037*cos(6.3*a)))
  g.path(pts,.063,trim if j%2 else wood)
 g.cyl(0,0,1.826,2.19,.443,top,28)
 g.cube((0,-.926,-1.813),(1.04,.089,.205),gold)
 g.finish('雷門・大提灯の骨と金具',root)
 label(root,(0,-.982,-1.82),.821,.189,'浅 草 寺','e8b55a','241916','fude',emit=.313)
 for sd in (-1,1):
  for i,text in enumerate(['雷','門'] if sd==-1 else ['風雷','神門']):
   d=.782 if i==0 else -.753
   az=0 if sd<0 else pi
   h=1.75 if i==0 else 1.738
   if sd<0:
    k=ink(text,1.49,1.04,'12101a',None,'lantern',emit=.19,rough=.802,metal=.0)
    pbr(k).inputs['Specular IOR Level'].default_value=.09
    printable(root,radius,1.588,k,.913,.734 if i==0 else -.742,az,60,40,.016)
   else:
    k=ink(text,1.42,1.049,'100e11',None,'fude',emit=.12,sw=.009)
    printable(root,radius,h,k,1.022,d,az,48,32,.011)
 for side in [-1,1]:
  g=Geo();g.path([(side*(1.19+1.693*t),-1.079*t,-1.03-.429*sin(pi*t)-.103*t)for t in np.linspace(0,1,22)],.016,top,6)
  g.finish('提灯の支線',root)
 return root
def guardian(g,x,y,z,side):
 # Classical wind and thunder guardians, seen in recessed bays behind the protective grilles.
 metal=mat('風神と雷神・古銅','3a3930',.491,.428,var=.31,bump=.0084,sc=9)
 silk=mat('雲紋・緑青','436057',.53,.35,var=.31)
 gold=mat('雷鼓・金箔','b89454',.37,.523)
 dark=mat('童子・髪','25242b',.576,.318)
 def p(a,b,c):return V((x+a*side,y+b,z+c))
 g.ball(p(0,0,1.838),(.428,.267,.713),metal,12,9)
 for s0 in [-1,1]:
  g.ball(p(s0*.235,-.152,2.131),(.273,.153,.224),metal,11,6)
  g.ball(p(s0*.452,0,2.114),(.213,.195,.196),metal,12,6)
  a=p(s0*.407,.0,2.124);b=p(s0*.841,-.167,2.237+.371*s0);q=p(s0*.823,-.451,2.371+.321*s0)
  g.rod(a,b,.162,metal,9,.125);g.rod(b,q,.133,metal,9,.096)
  g.ball(q,.138,metal,9,6)
  a=p(s0*.213,.0,1.442);b=p(s0*.463,-.199,1.131+.314*s0);q=p(s0*.679,-.174,.491+.174*s0)
  g.rod(a,b,.242,metal,10,.18);g.rod(b,q,.167,metal,10,.109);g.ball(p(s0*.68,-.298,.445+.174*s0),(.14,.218,.117),metal)
  for j in [0,1,2]:g.torus(p(s0*.674,-.16,.6+.174*s0+j*.051),.139,.029,gold,12,5)
 g.lathe(p(0,0,1.178),[(0,.586),(.178,.522),(.377,.426),(.459,.434)],silk,16)
 for j in range(5):g.torus(p(0,0,1.44+.049*j),.43,.035,gold,21,5)
 g.ball(p(0,-.093,2.589),(.285,.247,.355),metal,13,9)
 g.ball(p(0,-.023,2.77),(.302,.227,.247),dark)
 g.ball(p(-.052,0,2.99),.147,dark)
 for j in (-1,1):
  g.rod(p(j*.079,-.319,2.632),p(j*.212,-.294,2.708),.041,dark,7)
  g.ball(p(j*.127,-.307,2.606),(.055,.034,.029),gold)
  g.ball(p(j*.293,-.085,2.549),(.062,.089,.089),metal)
 for i in range(9):
  t=i/8*pi
  t0=.303+.858*sin(t)
  if side==1:
   px=1.017*cos(t)
   g.rod(p(px,.33,2.163+t0),p(px,.074,2.163+t0),.169,silk,14)
   g.rod(p(px,.085,2.163+t0),p(px,.061,2.163+t0),.141,gold,14)
  else:g.ball(p(1.049*cos(t),.21,2.153+t0),(.243,.152,.194),silk)
 for j in range(13):g.ball(p(.902*sin(j*2.4),.322*cos(j),.313+.173*sin(j)),(.261,.284,.214),silk)

def kaminarimon(par=None,loc=(0,0,0),az=0):
 root=empty('浅草寺・雷門',par,loc,az)
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 g=Geo();dark=mat('欄間の暗がり','211c18',.447)
 # Red columns on deep stone plinths
 for y in [-1.56,1.56]:
  for x in [-5.741,-2.714,2.714,5.741]:
   copper(g,x,y,.016,6.482,.372 if abs(x)<3 else .336,red)
   g.cube((x,y,6.418),(.91,.973,.324),red)
   g.cube((x,y,6.592),(.961,1.112,.068),white)
   joinery(g,x,y,6.697,1.021,0 if y<0 else pi)
   for z in [1.387,5.123]:
    g.cube((x,y+(-.367 if y<0 else .367),z),(.136,.112,.265),white)
  for z,h,w,k in [(6.026,.316,12.133,red),(6.483,.46,12.277,red),(6.981,.226,12.863,redd),(7.264,.259,12.751,red)]:
   g.cube((0,y,z),(w,.461,h),k)
  g.cube((0,y,6.971),(11.951,.196,.662),white)
  for x in np.arange(-5.532,5.757,1.394):g.cube((x,y,6.919),(.127,.327,.823),red)
 for x in [-5.741,-2.714,0,2.714,5.741]:
  g.cube((x,0,6.212),(.351,4.681,.389),redd)
  g.cube((x,0,6.951),(.428,4.841,.384),red)
  for sy in [-1,1]:
   g.cube((x,sy*2.282,6.231),(.372,.14,.474),iron)
   g.cube((x,sy*2.338,6.231),(.348,.107,.365),jade)
 for side in [-1,1]:
  x=side*4.219
  g.cube((x,1.175,2.984),(2.547,.257,5.601),dark)
  for dx in (-1.257,1.257):
   g.cube((x+dx,0,2.94),(.169,2.733,5.654),redd)
   for z in [1.485,5.976,6.955]:g.cube((x+dx,0,z),(.435,3.62,.369),red)
  g.cube((x,0,.812),(2.982,3.191,1.54),wood)
  g.cube((x,0,1.582),(2.944,3.465,.159),red)
  for y in [-1.563,1.574]:
   for z,h,k in [(.128,.225,red),(1.533,.27,red),(1.824,.083,redd),(5.22,.265,red),(5.952,.174,red)]:
    g.cube((x,y,z),(2.855,.328,h),k)
   for j in range(15):
    x1=x+(j-7)*.166
    g.cyl(x1,y-.114,.144,1.544,.055,jade,9)
    g.cyl(x1,y-.114,1.63,1.988,.049,jade,8)
    g.cyl(x1,y-.114,1.967,2.113,.056,jade,8,.013)
    g.cyl(x1,y-.111,5.275,5.888,.052,jade,7)
   if y<0:
    for j in range(42):
     h=2.251+j*.068
     g.cube((x,y+.069,h),(2.388,.006,.006),iron)
     if j<35:g.cyl(x+(j-17)*.07,y+.069,2.069,5.216,.0048,iron,4)
  guardian(g,x,-.254,1.608,side)
  light('守護像を照らす','AREA',(x,-1.28,4.796),'ffd194',21,.92,(x,-.37,2.7),root)
  if side==1:label(root,(x,-1.868,1.203),.473,1.082,'風神像','322613','e8cea1','fude',True)
 g.cube((0,0,7.454),(12.445,4.62,.287),wood)
 for y in [-2.321,2.321]:
  for x in np.arange(-6,6.126,.372):g.cube((x,y,7.548),(.203,1.465,.215),red)
 g.finish('仁王・組物・緑青の柵',root)
 roof(root,7.877,8.682,4.112,2.164,.784,5.772)
 lantern(root)
 g=Geo()
 g.cube((0,-2.853,6.598),(2.48,.262,1.059),iron)
 g.cube((0,-3.004,6.598),(2.337,.067,.908),mat('扁額・緑青','113e37',.296,.37))
 for sd in [-1,1]:
  g.cube((0,-3.066,6.598+sd*.421),(2.327,.037,.035),gold)
  g.cube((sd*1.143,-3.066,6.598),(.031,.04,.895),gold)
  for j in [-1,1]:
   x=sd*1.158;z=6.598+.445*j
   g.cube((x,-3.058,z),(.143,.079,.143),gold)
   g.ball((x,-3.119,z),.042,iron)
 g.finish('金龍山・扁額',root)
 label(root,(0,-3.118,6.587),2.071,.652,'山龍金','f6cf6b',None,'fude',emit=.53,sw=.014)
 light('提灯の反射光','AREA',(0,-4.71,6.369),'ffd3ae',142,3.58,(0,0,4.22),root)
 return root

def make(name):
 env('fff2e1',.849,'day',326);sun(309,33,6.25,'ffd8ae',1.12)
 backdrop('参道','a49480')
 kaminarimon()
 cam(100,lambda t:((3.12-4.24*t,-26+18*t,4.13-1.42*t),(0,0,5.3-t*.781),34-10.6*t))

def pagoda_piece(o,z,half,h,level=0,quality=1):
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 g=Geo()
 # Body 7.5 metres wide on first storey, successive setbacks, triple brackets.
 w=half;d=h-.876
 g.cube((0,0,z+d*.5),(w*2-.326,w*2-.326,d),white)
 for a,b,k in [(0,.233,redd),(.214,.164,red),(.4,.136,wood),(d-.643,.137,redd),(d-.51,.246,red),(d-.168,.153,white),(d,.183,redd)]:
  g.cube((0,0,z+a),(2*w+.312,2*w+.312,b),k)
 for k in range(4):
  a=k*pi/2;c=cos(a);s=sin(a)
  def p(x,y,zz):return V((x*c-y*s,x*s+y*c,z+zz))
  for i in range(4):
   x=w*(-1+2*i/3);v=p(x,-w,0)
   if i<3:
    copper(g,v.x,v.y,z+.021,d-.159,.211 if not level else .183,red,quality)
    g.cube(p(x,-w,d-.142),(.581,.612,.397),red,a)
    g.cube(p(x,-w,d-.318),(.612,.612,.089),white,a)
   joinery(g,v.x,v.y,z+d-.114,1.057,a)
   if quality:
    q=p(x,-w-.626,d+.39)
    g.cube(q,(.451,.663,.191),redd,a)
    g.cube(q+V((.32*s,-.32*c,0)),(.273,.102,.121),white,a)
  # Painted door leaves and black iron hinge straps
  for t in range(3):
   x=2*w/3*(t-1);ww=w*.58;hd=d-.873
   for sd in [-1,1]:
    g.cube(p(x+sd*ww*.247,-w+.048,.335+hd*.5),(ww*.494,.233,hd),redd,a)
    g.cube(p(x+sd*ww*.242,-w-.099,.37+hd*.498),(ww*.446,.054,hd*.955),red,a)
    for m in np.arange(-.455,.459,.11):
     g.cube(p(x+m*ww,-w-.131,.406+hd*.5),(.016,.012,hd*.934),redd,a)
    for scale in (.233,.781):
     v=p(x+sd*.32*ww,-w-.147,.342+hd*scale)
     g.cube(v,(ww*.321,.057,.09),iron,a)
    v=p(x+sd*.054*ww,-w-.168,.312+hd*.42)
    g.ball(v,.073,gold,8,4)
   g.cube(p(x,-w,d-.326),(ww,.299,.26),red,a)
   for j in range(11):
    g.cube(p(x+ww*(j/10-.5),-w-.167,d-.328),(.063,.111,.206),white,a)
  for x in np.linspace(-w,w,14):
   g.beam(p(x*.988,-w,d-.569),p(x*1.249,-w-1.122,d+.289),.099,.131,red)
  if level>0:
   w2=w+1.069;g.cube(p(0,-w-.451,.131),(2*w2,.996,.181),redd,a)
   for h0,th,k2 in [(.271,.121,red),(.534,.105,red),(.995,.125,red),(1.039,.053,iron)]:
    g.cube(p(0,-w2,h0),(2*w2+.334,.126,th),k2,a)
   for j,x in enumerate(np.linspace(-w2,w2,25)):
    u=p(x,-w2,.235);q=j%6==0
    g.cyl(u.x,u.y,u.z,u.z+(.937 if q else .494),.084 if q else .048,red,7)
    if q:g.ball(p(x,-w2,1.201),.087,gold,7,4)
  g.cube(p(0,-w-.422,d+.679),(w*2+1.019,.231,.141),red,a)
  g.cube(p(0,-w-.501,d+.744),(w*2+1.313,.357,.049),white,a)
  # dark undercroft: an inclined soffit reaching out to the tile edges
  inner=w+.17;outer=w+2.643
  for t in range(12):
   x1=t/6-1;x2=(t+1)/6-1
   g.face([p(inner*x1,-inner,d+.213),p(outer*x1,-outer,d+.433+abs(x1)**3*.653),p(outer*x2,-outer,d+.433+abs(x2)**3*.653),p(inner*x2,-inner,d+.213)],wood)
  for t in np.linspace(-.976,.976,26):
   g.beam(p(inner*t,-inner,d+.149),p(outer*t,-outer,d+.375+abs(t)**3*.645),.11,.139,red)
 g.finish('木組み・漆塗り・欄干',o)

def pagoda(par=None,pos=(0,0,0),az=0,explode=False,quality=1):
 root=empty('浅草・五重塔',par,pos,az)
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 marble=mat('五重塔・基壇','ada394',.742,.05,bump=.021,sc=5,var=.21)
 g=Geo();sections=[]
 def layer(name,level,z):
  o=empty(name,root,(0,0,z));sections.append((o,level,z));return o
 plinth=layer('基壇',0,0)
 g.cube((0,0,2.433),(12.621,12.621,5.143),marble)
 for z,h,w,k in [(.258,.541,13.433,marble),(1.141,.221,13.096,marble),(3.812,.276,12.759,marble),(4.346,.232,13.254,iron),(4.457,.188,13.655,marble),(4.87,.264,13.932,ridge)]:
  g.cube((0,0,z),(w,w,h),k)
 for x in range(4):
  a=x*pi/2
  for j in np.linspace(-6.67,6.67,17):
   cx=6.487*sin(a)+j*cos(a);cy=-6.487*cos(a)+j*sin(a)
   g.cube((cx,cy,5.497),(.121,.121,1.017),red,a)
   g.ball((cx,cy,6.031),.088,gold,6,4)
  for z in [5.308,5.993]:g.cube((6.487*sin(a),-6.487*cos(a),z),(13.129,.128,.108),red,a)
  g.cube((6.521*sin(a),-6.521*cos(a),4.654),(13.31,.128,.19),gold,a)
  for i in range(-4,5):
   g.cube((6.341*sin(a)+i*1.29*cos(a),-6.341*cos(a)+i*1.29*sin(a),2.254),(.967,.189,1.433),iron,a)
 g.finish('石壇と回縁',plinth)
 for level,(z,h,half) in enumerate([(5.04,6.336,3.75),(11.82,5.363,3.431),(17.59,5.369,3.145),(23.29,5.437,2.853),(29.148,5.335,2.638)]):
  unit=layer(['初層','二層','三層','四層','五層'][level]+'・軸組',level*2+1,z)
  pagoda_piece(unit,0,half,h,level,quality)
  u=layer('第'+str(level+1)+'層・屋根',level*2+2,z+h)
  eave=half+2.96
  roof(u,0,eave,eave,(2.75 if level<4 else 3.811),.864-level*.037,.0,quality,'入母屋の軒先')
 top=layer('相輪・九輪と宝珠',11,38.241)
 g=Geo()
 # The sōrin rises just over fifteen metres above the last roof.
 g.lathe((0,0,0),[(0,.912),(.443,.843),(.546,.916),(.966,.682),(1.112,.706),(1.671,.352)],gold,34)
 g.cyl(0,0,.221,14.877,.214,gold,16,.104)
 for i in range(9):
  z=1.842+i*.713
  g.cyl(0,0,z-.095,z+.094,.893-.033*i,gold,32,.753-.034*i)
  g.torus((0,0,z),.844-.032*i,.108,gold,36,9)
  if i!=8:g.cyl(0,0,z+.132,z+.624,.35-.016*i,gold,14)
 for i in range(8):
  a=tau*i/8
  for j in range(6):
   v=8.138+j*.704;r=.61*math.sin((j+.771)*pi/7.06)
   g.ball((r*cos(a),r*sin(a),v),(.139,.139,.562),gold,8,5)
  g.rod((.57*cos(a),.57*sin(a),8),(.085*cos(a),.085*sin(a),13.271),.034,gold,6)
  g.rod((2.277*cos(a),2.277*sin(a),-1.633),(.708*cos(a),.708*sin(a),1.994),.017,iron,5)
 g.lathe((0,0,0),[(12.66,.159),(13.08,.489),(13.51,.226),(13.746,.289),(14.18,.211),(14.389,.348),(14.71,.197),(15.079,.018)],gold,24,True)
 g.finish('相輪・宝輪・水煙',top)
 if explode:
  for o,level,z in sections:
   extra=level*1.667
   for t,frac in [(1,.32),(21,1.),(51+level*2.61,1),(93+level*2.41,0),(128,0)]:
    off=0 if level in (0,11) else (15.643 if level%2==0 else -15.643)
    setpose(o,t,(frac*off,frac*(level-5)*.48,z+frac*extra),(0,0,frac*rad(9.4)*(level%3-1)))
 return root,sections

