"""Late Shōwa commuter EMU with individually articulated cars, passengers and shoe gear."""
from kino import *
from letter import label
def smoked(k='Window',c='3a5865',opacity=.33):
 if k in mats:return k
 mat(k,c,.11,.42,coat=.35)
 nt=mats[k].node_tree
 output=nt.nodes.get('Material Output');output.location=(820,40)
 t=node(nt,'ShaderNodeBsdfTransparent',215,653);t.inputs[0].default_value=rgba('dce7e9')
 f=node(nt,'ShaderNodeMixShader',565,490);f.inputs[0].default_value=opacity
 conn(nt,t,0,f,1);conn(nt,pbr(k),0,f,2);conn(nt,f,0,output,0)
 return k
def commuter(night,par=None,index=0,motorman=False,occupied=True,tint='blue',detail=True):
 o=empty('通勤電車 · '+str(index+1)+'号車',par)
 white=mat('ジャスミンホワイト','eeede1',.31,.35,coat=.48)
 blue=mat('ロイヤルブルー','14448c' if tint=='blue' else '4f9a2a',.28,.41,coat=.37)
 sky=mat('リフレッシュブルー','429fd5' if tint=='blue' else '9dbc38',.33,.24,coat=.4)
 metal=mat('輕金屬','989c9e',.34,.77);silver=mat('鋼帯','c1c3c4',.22,.89)
 rubber=mat('黒いゴム','10151c',.46,.09)
 gray=mat('足回り','3d3f3e',.49,.5)
 roof=mat('屋上・鈍色','827e71',.56,.2)
 floorcol=mat('リノリウム','a89785',.58,.05,.09 if night else 0,'ffc58c')
 gl=smoked('引き違い窓','446270',.231 if night else .288)
 inside=mat('車内・象牙','f1e3c6',.46,.05,1.12 if night else .43,'ffe0a5')
 sign=mat('白い蛍光灯','e4e2cd',.22,.03,6.4 if night else 1.5,'fff1d5')
 seat=mat('モケット','794338',.83)
 lamp=mat('Headlamp','d5d6ce',.15,.12,18 if night else 7.5,'ffdfa3')
 red=mat('Tail lamp','bb0b0c',.21,.17,.01 if night else .008,'ff1305')
 g=Geo()
 # Steel underframe, wheelsets, alternators, compressor, line equipment
 g.cube((0,0,1.11),(19.50,2.73,.28),gray)
 g.cube((0,0,1.255),(19.48,2.73,.12),floorcol)
 for sx in [-1,1]:
  g.cube((sx*6.94,0,.68),(3.2,2.49,.56),gray)
  for i in [-1,1]:
   x=sx*6.94+1.04*i;g.rod((x,-1.17,.435),(x,1.17,.435),.096,gray)
   for side in (-1,1):
    g.rod((x,side*.43,.433),(x,side*.58,.433),.425,rubber,16)
    g.rod((x,side*.58,.433),(x,side*.62,.433),.435,silver,16)
    g.rod((x,side*.63,.433),(x,side*1.1,.433),.17,gray,12)
    g.cyl(x-.4*i,side*1.06,.39,.84,.17,rubber,8)
  for side in [-1,1]:
   g.cube((sx*6.94,side*1.12,.61),(2.76,.27,.165),gray)
   g.cube((sx*6.94,side*1.18,.91),(2.96,.27,.225),gray)
 for q in range(6):
  x=-4.2+1.65*q
  g.cube((x,0,.675),(1.47,2.13,.62),gray)
  for side in [-1,1]:
   g.cube((x,side*1.075,.67),(1.35,.07,.52),metal if q%3==0 else roof)
   if detail:
    for j in range(5):g.cube((x,side*1.128,.51+j*.08),(1.19,.05,.034),gray)
 for side in [-1,1]:
  y=side*1.39
  for z,h,k in [(1.104,.134,metal),(1.313,.29,white),(1.558,.222,blue),(1.694,.056,white),(1.776,.112,sky),(1.93,.204,white),(3.32,.38,white)]:g.cube((0,y,z),(19.51,.084,h),k)
  for z in (1.05,3.52,3.565):g.cube((0,side*1.424,z),(19.5,.065,.038),silver)
  g.cube((0,side*1.287,1.866),(19.43,.05,.41),inside)
  g.cube((0,side*1.28,3.29),(19.43,.05,.41),inside)
  for xx in [-7.13,-2.375,2.375,7.13]:
   # each pair of sliding doors has centre gaskets and top / bottom trim
   for dx in (-.348,.348):
    x=xx+dx
    g.cube((x,side*1.44,1.53),(.685,.043,1.03),metal)
    for z,h,k in [(1.32,.295,white),(1.556,.21,blue),(1.78,.107,sky),(1.92,.164,white),(3.146,.404,white)]:g.cube((x,side*1.469,z),(.651,.052,h),k)
    g.cube((x,side*1.422,2.475),(.57,.032,1.02),gl)
    for m in (-1,1):
     g.cube((x+m*.312,side*1.453,2.47),(.066,.073,1.01),white)
     g.cube((x+m*.279,side*1.454,2.47),(.027,.033,.98),rubber)
     g.cube((x,side*1.458,2.47+m*.487),(.559,.042,.032),rubber)
   for dx in (-.764,0,.764):
    g.cube((xx+dx,side*1.44,2.251),(.09 if dx else .035,.069,2.184),rubber if not dx else silver)
   g.cube((xx,side*1.438,3.365),(1.52,.19,.065),silver)
   g.cube((xx,side*1.439,1.171),(1.57,.15,.044),silver)
  for i,x in enumerate([-8.785,-4.75,0,4.75,8.785]):
   wide=i not in (0,4);w=3.19 if wide else 1.84
   n=2 if wide else 1
   for j in [-1,1]:
    g.cube((x+j*(w*.5-.12),y,2.582),(.276,.11,1.132),white)
   for j in range(n):
    xc=x+(j-.5*(n-1))*(w-.46)/n;wd=(w-.46)/n
    g.cube((xc,y,2.582),(wd,.035,1.075),gl)
    for sg in (-1,1):
     g.cube((xc+sg*(wd*.5-.011),side*1.423,2.586),(.058,.068,1.05),rubber)
     g.cube((xc,side*1.428,2.583+sg*.517),(wd,.075,.068),rubber)
     g.cube((xc,side*1.463,2.583+sg*.487),(wd,.033,.035),silver)
     g.cube((xc+sg*(wd*.5-.045),side*1.455,2.582),(.035,.026,1.01),silver)
    g.cube((xc,side*1.439,2.74),(wd,.058,.04),silver)
   g.cube((x,side*1.028,1.72),(w-.35,.54,.24),seat)
   g.cube((x,side*1.265,1.93),(w-.35,.12,.57),seat)
   for j in [-1,1]:
    g.cyl(x+j*(w-.34)/2,side*.791,1.48,3.46,.021,silver,6)
   g.cube((x,side*.968,3.21),(w-.35,.396,.035),metal)
   if detail:
    for xx in np.arange(x-w*.5+.37,x+w*.5-.2,.389):
     g.cyl(xx,side*.64,2.98,3.39,.011,inside,5)
     g.rod((xx-.058,side*.64,2.969),(xx+.058,side*.64,2.969),.019,inside)
  for xx in (-9.672,9.672):g.cube((xx,side*1.404,2.3),(.19,.14,2.367),white)
  for x in (-5,0,5):g.cube((x,side*.75,3.411),(4.38,.17,.072),sign)
 # A screened driving cab behind the two front windows.
 if motorman:
  g.cube((-8.272,0,2.37),(.049,2.66,2.16),gray)
  g.cube((-8.309,-.17,2.54),(.016,.61,.66),metal)
  for side in [-1,1]:
   g.cube((-9.06,1.33*side,3.211),(.915,.03,.197),gray)
  g.cube((-9.482,-.873,2.859),(.085,.87,.611),gray)
  g.cube((-9.491,.84,3.135),(.093,.79,.229),gray)
 # Slightly cambered steel roof
 g.cube((0,0,3.483),(19.48,2.73,.103),inside)
 for j in range(14):
  a=-1.432+j*2.864/14;b=a+2.864/14
  def rz(y):return 3.798-.282*(y/1.43)**2
  g.face([(-9.742,a,rz(a)),(9.742,a,rz(a)),(9.742,b,rz(b)),(-9.742,b,rz(b))],roof)
  for sg in [-1,1]:
   g.face([(9.744*sg,a,3.492),(9.744*sg,b,3.492),(9.744*sg,b,rz(b)),(9.744*sg,a,rz(a))],white)
 for x in (-6.74,-3.38,0,3.38,6.74):
  if index%2 and x==6.74:continue
  g.cube((x,0,3.873),(2.64,1.69,.291),metal)
  g.cube((x,0,4.034),(2.49,1.68,.07),silver)
  for i in range(9):
   g.cube((x-.85+i*.225,0,4.075),(.119,1.38,.018),roof)
   for sd in (-1,1):g.cube((x-.77+i*.188,sd*.851,3.908),(.079,.04,.199),gray)
 if index%2:
  x=6.7
  g.cube((x,0,3.872),(2.5,1.85,.26),gray)
  for sd in (-1,1):
   for k in (-1,1):
    g.path([(x+k*.71,sd*.58,4),(x+k*1.56,sd*.5,4.62),(x+k*.23,sd*.49,5.31)],.034,gray)
   g.rod((x+sd*.192,-1.02,5.31),(x+sd*.192,1.02,5.31),.041,gray)
 if motorman:
  x=-9.78
  for z,h,k in [(1.13,.21,gray),(1.32,.28,white),(1.555,.23,blue),(1.735,.14,sky),(1.863,.145,white),(3.42,.29,white)]:g.cube((x,0,z),(.176,2.783,h),k)
  for ie,y in enumerate([-.918,0,.918]):
   w=.799 if ie==1 else .931
   g.cube((x+.021,y,2.618),(.074,w,1.381),gl)
   for side in [-1,1]:
    g.cube((x-.022,y+side*w*.492,2.611),(.19,.095,1.387),white)
    g.cube((x-.092,y+side*w*.427,2.61),(.05,.037,1.273),rubber)
    g.cube((x-.081,y,2.611+side*.642),(.068,w-.1,.061),rubber)
   if ie!=1:
    g.rod((x-.14,y-.247,1.98),(x-.17,y+.106,2.58),.016,rubber,6)
    g.rod((x-.17,y+.12,2.23),(x-.17,y+.12,2.93),.018,rubber,6)
    for z,k in [(1.714,red),(3.499,lamp)]:
     g.rod((x,y,z),(x-.122,y,z),.164,silver,16)
     g.rod((x-.116,y,z),(x-.143,y,z),.12,k,16)
  g.cube((-9.227,0,1.896),(.57,2.522,.285),gray)
  g.cube((x-.102,0,3.459),(.19,1.17,.329),rubber)
  label(o,(x-.201,0,3.455),1.047,.304,'浅草','f8ecbf','1c2728','heavy',emit=2 if night else .68,az=-pi/2)
  g.cube((-9.86,0,.776),(.65,.426,.456),gray)
  g.cube((-9.864,.95,2.277),(.078,.74,.34),white)
  label(o,(-9.914,.95,2.276),.693,.319,'8112','13295a','eee6d4','narrow',az=-pi/2)
 else:g.cube((-9.75,0,2.341),(.112,2.75,2.48),white)
 g.cube((9.75,0,2.343),(.112,2.764,2.48),white)
 for i in range(6):g.cube((9.813+i*.076,0,2.19),(.076,1.34-(i%2)*.21,2.312),rubber)
 if detail:
  for side in [-1,1]:
   label(o,(4.77,side*1.447,1.316),.794,.213,str(8112+index*100),'1e3050',None,'narrow',az=0 if side<0 else pi)
   label(o,(.03,side*1.468,3.324),1.035,.279,'普通　浅草','edeedc','12222b','lit',emit=1.6 if night else .43,az=0 if side<0 else pi)
 g.finish('車体・台車・集電装置',o)
 if occupied:riders(o,night,index,motorman,detail)
 if occupied and detail:
  for i in (-6.7,0,6.7):
   l=light('客室灯','AREA',(i,0,3.323),'ffeabd' if night else 'fff4e5',36 if night else 65,5.8,(i,0,1.6),o)
   l.data.shape='RECTANGLE';l.data.size_y=.92
 if motorman and night:light('前照灯','AREA',(-10.13,0,2.333),'fff1bc',260,1.0,(-31,0,0),o)
 return o

def riders(par,night,index,lead=False,detail=True):
 g=Geo()
 suits=[mat('客の服 '+c,c,.68) for c in ('222832','3d3631','323945','926041','717d76','eee7d1','8d2c40','2c4047','dbb47d','ede4cc','383440')]
 hair=[mat('髪色 '+c,c,.56)for c in ('231a17','312323','422f24','171516')]
 skin=[mat('肌色 '+c,c,.54,0,.15 if night else 0)for c in ('c89177','dbab89','d5ab92')]
 r=random.Random(2981+index)
 for x in np.arange(-9.,9.4,.563):
  for j in [-1,0,1]:
   if (lead and x<-8.3) or r.random()>(.45 if not night else .62):continue
   y=j*.77+r.uniform(-.117,.117);x1=x+r.uniform(-.046,.046)
   seated=j!=0 and abs((x+2.375)%4.75-2.375)<1.497
   if not seated and j!=0:y*=.86
   h=(2.447 if seated else 2.87)+r.uniform(-.113,.092)
   k=r.choice(suits);sh=r.choice(hair);face=r.choice(skin)
   g.ball((x1,y,h-.485),(.202,.139,.291),k,9,6)
   g.ball((x1,y,h-.28),(.21,.121,.127),k,8,5)
   g.ball((x1,y+.008,h-.572),(.179,.129,.184),k,8,5)
   for m in [-1,1]:
    a=(x1+m*.176,y,h-.263);b=(x1+m*.199,y-j*.05,h-.536);cc=(x1+m*.141,y-j*.192,h-.641)
    g.rod(a,b,.061,k,7,.048,True,True);g.rod(b,cc,.049,k,7,.043,True,True);g.ball(cc,.051,face,7,4)
   if k in suits[:4]:
    g.ball((x1,y-.12*j,h-.307),(.096,.028,.111),suits[5],6,4)
    g.rod((x1,y-.141*j,h-.237),(x1,y-.151*j,h-.426),.021,suits[6],6)
   g.cyl(x1,y,h-.223,h-.088,.064,face,6)
   g.ball((x1,y,h-.032),(.092,.103,.125),face,7,5)
   g.ball((x1,y+.029*j,h+.026),(.108,.114,.106),sh,8,5)
   g.ball((x1,y+.073*j,h-.039),(.09,.077,.116),sh,7,5)
   if j!=0:
    g.ball((x1,y-.1*j,h-.044),(.019,.024,.029),face,6,4)
    for m in (-1,1):g.ball((x1+m*.093,y,h-.047),(.018,.021,.035),face,6,4)
   if r.random()<.26:g.ball((x1,y+.083*j,h-.067),(.114,.087,.168),sh,7,4)
   if detail:
    if not seated and r.random()<.2:
     g.path([(x1+.147,y,h-.26),(x1+.27,y+.097,h-.077),(x1+.284,y,2.95)],.046,k,6)
    for dx in (-.117,.117):
     g.rod((x1+dx,y,h-.66),(x1+dx,y-.34*j*(1 if seated else 0),1.415),.078,r.choice(suits[:3]),6)
 if lead:
  g.ball((-8.84,.763,2.202),(.184,.25,.34),suits[0])
  g.ball((-8.882,.765,2.62),(.114,.094,.141),skin[1])
  g.cyl(-8.85,.765,2.711,2.792,.15,hair[0],14)
  g.cube((-8.98,.765,2.718),(.18,.21,.017),suits[0])
  for sx in [-1,1]:g.path([(-8.87,.762+sx*.19,2.361),(-8.984,.762+sx*.237,2.049),(-9.208,.767+sx*.156,2.122)],.052,suits[2])
 g.finish('乗客・通勤帰り',par)

def make(name):
 night='night' in name
 for j in range(2):
  o=commuter(night,None,j,j==0)
  o.location.x=20*j
 env('ffdcca' if not night else '769ee5',.63 if not night else .11,'dawn' if not night else 'dusk',87)
 sun(226,16,4.7 if not night else .49,'ffdfb6')
 backdrop('砂利','524a40',(0,0,-.106))
 cam(100,lambda t:((-18+20*t,-16+t*6,3+2*t),(-3+t*7,-.21,1.99),36+14*t))

