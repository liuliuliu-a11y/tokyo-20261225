"""Ginza at the end of the day. Clock, shop windows, Chuo-dori and Harumi-dori."""
from kino import *
from letter import ink,label,panel,printface
from electric import smoked
R=13.21
C=V((-16.8-R,16.8+R,0))
CT=C+V((1,-1,0)).normalized()*9.32
def clock_point(x=0,y=0,z=0):
 return CT+M.Rotation(pi*.25,3,'Z')@V((x,y,z))
def finishstone(night):
 stone=mat('和光 · 石肌','c5b69e',.581,.05,bump=.0029,sc=17,var=.137)
 lime=mat('和光 · 縁石','ddd1ba',.526,.06,bump=.002,sc=24,var=.094)
 wall=mat('万成石','a99988',.487,.12,bump=.003,sc=18,var=.108)
 soft=mat('御影石・影','8d8277',.648,.029,bump=.002,sc=18,var=.122)
 bronze=mat('唐草の意匠','4e4234',.26,.712,coat=.18)
 gold=mat('金の飾り','c79654',.22,.764,.073 if night else 0,'ffbf74',coat=.31)
 return stone,lime,wall,soft,bronze,gold
def arch(g,x,y,z,r,w,depth,k,bottom=0):
 if bottom:
  for sd in [-1,1]:g.cube((x+sd*r,y,z-bottom*.5),(w,depth,bottom),k)
 for i in range(24):
  a=i*pi/24;b=(i+1)*pi/24
  vs=[(x+(r+j*w/2)*cos(t),y+l*depth/2,z+(r+j*w/2)*sin(t))for l in [-1,1]for j in [-1,1]for t in [a,b]]
  g.put(vs,[(0,2,3,1),(5,7,6,4),(0,4,6,2),(1,3,7,5),(2,6,7,3),(0,1,5,4)],k)
def rosette(g,x,y,z,scale,k,n=6):
 g.ball((x,y,z),(.084*scale,.052*scale,.084*scale),k,10,5)
 for i in range(n):
  a=tau*i/n;dx=.156*cos(a)*scale;dz=.156*sin(a)*scale
  g.rod((x+dx*.345,y,z+dz*.345),(x+dx,y-.033*scale,z+dz),.032*scale,k,7,.061*scale)
  g.ball((x+dx,y-.027*scale,z+dz),(.069*scale,.058*scale,.069*scale),k,7,4)
def lattice(g,x,y,z,w,h,k,n,extra=True):
 g.cube((x,y,z),(w,.072,.071),k);g.cube((x,y,z+h),(w,.065,.065),k)
 for j in range(n+1):g.cube((x-w/2+j*w/n,y,z+h/2),(.034,.05,h),k)
 for j in range(n):
  u=x-w/2+(j+.5)*w/n
  for sd in [-1,1]:
   g.path([(u+sd*sin(t)*w/n*.42,y,z+h*(.5+t/(2*pi))) for t in np.linspace(-pi,pi,13)],.016,k,5)
   if extra:
    for opt in [-1,1]:
     g.path([(u+sd*w/n*(.22+.187*cos(t)),y,z+h*(.5+opt*(.31+.096*sin(t))))for t in np.linspace(0,tau,11)],.014,k,5)
  if extra:rosette(g,u,y-.022,z+h*.49,.281,k,4)
def timepiece(par,night=False,hero=True):
 root=empty('銀座四丁目のシンボル・時計塔',par,CT,pi*.25)
 stone,lime,wall,soft,bronze,gold=finishstone(night)
 black=mat('時計・針','16191a',.26,.39)
 minute=mat('分目盛','272624',.33,.42)
 face=mat('乳白ガラス','dfebe4',.24,.094,1.67 if night else .24,'faf5cf' if night else 'dcfcff',coat=.35)
 grille=mat('鐘楼内部','181b1a',.58,.36)
 trim=mat('縁の照明','ffedd2',.3,.14,3.44 if night else .12,'ffc384')
 g=Geo()
 g.cube((0,0,34.23),(4.32,4.32,8.31),stone)
 g.cube((0,0,30.625),(4.886,4.886,.738),wall)
 for z,w,h,k in [(30.424,5.124,.24,lime),(30.841,4.996,.243,lime),(31.047,4.864,.114,wall),(31.521,4.741,.781,stone),(31.971,4.824,.113,lime),(32.21,4.916,.145,lime),(32.334,4.747,.142,stone),(32.489,4.63,.109,lime),(35.247,4.678,.132,lime),(35.37,4.905,.122,lime),(35.58,4.767,.243,wall),(35.75,4.513,.111,lime),(37.886,4.428,.173,soft),(38.044,4.71,.173,lime),(38.191,4.89,.162,wall),(38.31,5.033,.122,lime),(38.492,5.263,.213,lime),(38.68,5.13,.174,soft),(39.012,4.88,.561,stone),(39.345,4.942,.09,lime)]:g.cube((0,0,z),(w,w,h),k)
 for h,r,a,k in [(39.39,.746,.093,lime),(39.483,.627,.242,wall),(39.725,.56,.26,stone),(39.985,.62,.133,lime),(40.12,.543,.364,wall),(40.49,.314,.163,gold)]:
  g.cyl(0,0,h,h+a,r,k,16)
 g.ball((0,0,40.477),(.54,.54,.415),wall,16,6)
 g.cyl(0,0,40.7,41.569,.181,bronze,12,.091)
 g.cyl(0,0,41.447,47.39,.094,bronze,12,.024)
 g.ball((0,0,47.23),.081,gold)
 g.finish('時計塔・石造基壇',root,.014)
 for i in range(4):
  f=empty('時計台・'+['正面','東側','背面','西側'][i],root,(0,0,0),i*pi*.5)
  g=Geo()
  g.cube((0,-2.468,33.236),(2.616,.056,5.612),grille)
  for j in [-1,1]:
   for dx in (1.587,2.036):
    x=dx*j
    g.cube((x,-2.261,33.796),(.431,.25,2.703),soft)
    g.cyl(x,-2.446,32.767,35.126,.137,lime,16)
    for z in [32.61,35.021]:
     g.cube((x,-2.411,z),(.392,.404,.174),stone)
     g.cyl(x,-2.447,z-.114,z+.145,.192,lime,12)
     for d in [-1,1]:g.cyl(x,-2.447,z+d*.111-.028,z+d*.111+.028,.21,lime,16)
   g.cube((j*1.8,-2.427,32.396),(.923,.256,.194),lime)
   for t in range(11):g.cube((j*1.805,-2.216,35.803+t*.18),(.647,.15,.159),stone)
   for z in [31.143,31.788,32.054,35.28,35.426,35.667]:
    g.cube((j*1.839,-2.448,z),(.985,.317,.071),lime)
   vine=V((1.91*j,-2.481,37.072))
   g.cube(vine,(.414,.323,.391),stone)
   rosette(g,1.91*j,-2.68,37.072,.932,lime)
  for k in range(8):
   g.cube(((k-3.5)*.59,-2.192,38.945),(.565,.24,.442),stone)
  for dx in (-1.149,-.617,0,.617,1.149):
   g.cube((dx,-2.533,33.129),(.055,.099,4.46),bronze)
  for z in (30.91,32.033,33.156):
   lattice(g,0,-2.56,z,2.288,1.105,bronze,4,hero and i in (0,1,3))
  for sd in (-1,1):
   g.cube((sd*1.346,-2.508,33.193),(.138,.206,4.718),stone)
   g.cube((sd*1.44,-2.436,33.187),(.081,.229,4.552),lime)
  # Centre dial, 2.40 m. A separate hand pair sweeps the final minute.
  cz=35.782
  g.rod((0,-2.19,cz),(0,-2.617,cz),1.372,bronze,88)
  g.rod((0,-2.613,cz),(0,-2.68,cz),1.269,black,96)
  g.rod((0,-2.681,cz),(0,-2.699,cz),1.2,face,112)
  for r,y,th,k in [(1.251,-2.689,.04,gold),(1.217,-2.703,.03,bronze),(1.299,-2.713,.036,bronze),(1.12,-2.708,.009,minute)]:
   g.path([(r*sin(j*tau/93),y,cz+r*cos(j*tau/93)) for j in range(93)],th,k,7,True)
  arch(g,0,-2.425,cz,1.437,.172,.318,lime)
  arch(g,0,-2.4,cz,1.602,.104,.201,stone)
  for j in range(15):
   t=pi*(j+.5)/15;x=1.663*cos(t);z=cz+1.663*sin(t)
   g.cube((x,-2.384,z),(.14,.207,.156),lime,rot=M.Rotation(-t,3,'Y'))
  for j in range(60):
   t=j*tau/60
   g.cube((1.144*sin(t),-2.716,cz+1.144*cos(t)),(.034 if j%5==0 else .012,.023,.095 if j%5==0 else .055),black,rot=M.Rotation(t,3,'Y'))
  for j in range(1,13):
   t=tau*j/12
   label(f,(.91*sin(t),-2.725,cz+.913*cos(t)),.349 if j<10 else .438,.36,str(j),'0c191d',None,'heavy',emit=0.,sw=.025)
  label(f,(0,-2.695,33.972),2.243,.518,'SEIKO','fff2d9',None,'roman',emit=1.65 if night else .38,sw=.029)
  g.rod((0,-2.685,cz),(0,-2.906,cz),.089,black,24)
  g.rod((0,-2.896,cz),(0,-2.922,cz),.042,gold,24)
  if night:
   for x in (-1.875,1.875):
    g.cube((x,-2.706,30.795),(.782,.122,.073),trim)
    light('文字盤・ライトアップ','AREA',(x,-3.039,30.807),'ffc579',53,.768,(x,-2.398,34.378),f)
   light('時計塔の照明','AREA',(0,-3.167,38.435),'ffe1ac',121,3.823,(0,-2.491,36.788),f)
  g.finish('彫刻・石柱と時計盤',f)
  for hand,ln,dep in [('分',1.17,-2.817),('時',.75,-2.771)]:
   n=Geo();th=.064 if hand=='分' else .087
   n.cube((0,0,ln*.45),(th,.033,ln*1.063),black);n.face([(-th*.6,-.018,ln*.561),(-th,-.018,ln*.81),(0,-.018,ln),(th,-.018,ln*.81),(th*.643,-.018,ln*.57)],black)
   n.ball((0,0,-.16),(th*.557,.027,.121),black,8,5)
   obj=n.finish(hand+'針',f);obj.location=(0,dep,cz)
   for frame,t in [(1,0),(30,.408),(52,.736),(69,.91),(83,1),(125,1)]:
    obj.rotation_euler.y=rad((-34.165 if hand=='分' else -34.165/12)*(1-t)+(180 if hand=='時' else 0))
    key(obj,'rotation_euler',frame)
 return root

def glassoffice(night=False):
 # A varied mix of office light, drawn blinds and glass.
 gl=[]
 for i,c in enumerate(['354755','27333d','344652','263542','485356','293037','584939','453836','524d43','55534e','949175']):
  lit=i>=6
  k=mat('ブロンズ枠の窓・'+str(i),c,.157,.51,(.55+.21*(i-5)) if night and lit else (.035+.014*i if lit else 0),['ffd590','ffbc66','ffe6c2','d9f0ff','ffe5bb'][i-6] if lit else None,coat=.38)
  gl.append(k)
 return gl
def wako(par=None,night=False,hero=False,decor=True):
 root=empty('銀座・和光本館',par)
 timepiece(root,night,hero)
 stone,lime,wall,soft,bronze,gold=finishstone(night)
 black=mat('黒檀','352e2b',.3,.47);dark=mat('暗い壁','242022',.39,.07)
 granite=mat('黒御影石','484039',.281,.23,var=.29,sc=26,bump=.001)
 led=mat('電球色','ffdeb2',.26,.11,3.9 if night else .34,'ffc26d')
 frosted=mat('蛍光色','fcf5da',.4,.12,1.5 if night else .55,'ffe6c7')
 gl=glassoffice(night)
 r=random.Random(1952)
 g=Geo()
 # The radial corner flows into two long wings. Facing normals in street space.
 arc=17
 def arcpt(a,rr,zz):return (C.x+rr*cos(a),C.y+rr*sin(a),zz)
 def strip(z,h,depth,k,radius=R):
  for i in range(arc*2):
   a=-pi/2+pi*.5/(arc*2)*i;b=-pi/2+pi*.5/(arc*2)*(i+1)
   x,y,zz=arcpt(.5*(a+b),radius,0)
   g.cube((x,y,z),((radius+depth/2)*(b-a)+.02,depth,h),k,(a+b)*.5+pi/2)
  g.cube((C.x-12.1,C.y-radius,z),(24.2,depth,h),k)
  g.cube((C.x+radius,C.y+12.1,z),(depth,24.2,h),k)
 # Buildings and rooftop stonework
 g.cube((C.x-12.12,C.y+6.274,14.87),(23.928,36.190,29.634),wall)
 g.cube((C.x+6.14,C.y+12.094,14.89),(12.29,24.189,29.66),stone)
 g.cube((C.x-12.09,C.y+12.39,30.1),(18.14,11.275,2.517),wall)
 g.cube((C.x+1.23,C.y+1.57,29.731),(19.38,21.325,.352),stone)
 for i in range(arc):
  a=(i/arc-1)*pi/2;b=((1+i)/arc-1)*pi/2
  g.face([arcpt(a,12.908,30.081),arcpt(b,12.908,30.081),(*C[:2],30.081)],stone)
 for z,h,dep,k,d in [(2.82,5.6,.42,dark,-1.19),(.21,.371,.845,granite,-.12),(.53,.226,.514,soft,-.14),(4.843,.267,.638,bronze,-.223),(5.1,.33,.625,wall,-.096),(5.398,.297,.428,granite,-.047),(5.897,.773,.48,wall,-.106),(6.32,.168,.508,lime,.06),(7.86,2.81,.412,dark,-.764),(9.174,.237,.561,soft,-.046),(9.453,.412,.937,lime,-.11),(9.744,.178,.536,lime,-.05),(16.92,14.35,.31,soft,-.659),(24.161,.312,.743,lime,.012),(24.417,.179,.53,stone,.028),(26.27,3.41,.42,soft,-.706),(28.076,.225,.388,wall,-.087),(28.549,.75,.619,stone,-.08),(28.927,.13,.732,lime,-.15),(29.115,.257,.831,lime,-.087),(29.344,.18,1.113,lime,.021),(29.58,.28,.91,soft,-.035),(29.919,.573,.43,lime,-.218),(30.241,.102,.584,stone,-.104)]:strip(z,h,dep,k,R+d)
 for z in [5.262,6.301,9.589,24.285,28.971,29.599]:
  strip(z,.041,.037,led if z in (9.589,24.285,28.971) and night else gold,R+(.633 if z==29.599 else .388))
 for i in range(7):
  a=pi*.5*((i-3)/arc-.5)
  x,y,z=arcpt(a,R,0)
  g.cube((x,y,30.179),(1.284,.672,.826),stone,a+pi/2)
  g.cube((x,y,30.613),(1.295,.803,.134),lime,a+pi/2)
  g.cube((x,y,30.699),(1.314,1.142,.092),lime,a+pi/2)
 # mechanical plant
 for i in range(7):
  x=C.x-19.32+4.108*i
  g.cube((x,C.y+17.616,30.544),(3.5,3.7,1.683),soft)
  g.cyl(x,C.y+17.636,31.341,31.779,1.303,bronze,24)
  for j in range(7):g.cube((x,C.y+15.784,30.157+.14*j),(3.51,.227,.069),bronze)
 g.finish('和光・回り縁と躯体',root)
 def bay(loc,az,w,idx,crown,outer=False):
  f=empty('石造の窓・'+str(idx),root,loc,az)
  g=Geo();ww=w-.46
  g.cube((0,-.143,16.917),(w+.021,.64,14.394),stone)
  for jj,z in enumerate([11.358,14.929,18.488,22.113]):
   h=2.033 if (not crown or jj!=0) else 2.146
   c=gl[r.randrange(5,len(gl))if r.random()<(.47 if night else .36)else r.randrange(0,6)]
   g.cube((0,-.504,z),(ww,.089,h+.127),black)
   g.cube((0,-.562,z),(ww-.104,.041,h-.036),c)
   for x in [-ww*.5,ww*.5]:g.cube((x,-.522,z),(.098,.174,h+.121),soft)
   g.cube((0,-.612,z-.034),(ww,.056,.049),bronze)
   g.cube((0,-.624,z-h/2-.09),(ww+.118,.144,.062),soft)
   if r.random()<.56:
    for k in range(r.randint(1,6)):g.cube((0,-.617,z+h/2-.082-.083*k),(ww-.115,.025,.044),bronze)
   if jj<3:
    for z1 in (z+1.209,z+1.697,z+2.184):g.cube((0,-.474,z1),(ww+.18,.058,.017),soft)
   if night and c in gl[6:]:
    g.cube((0,-.611,z+h*.36),(ww*.78,.043,.031),frosted)
  for sg in (-1,1):
   x=sg*(w/2-.094)
   g.cube((x,-.582,16.965),(.212,.433,14.39),lime)
   for j in range(19):g.cube((x,-.808,10.077+j*.741),(.216,.035,.012),wall)
  if idx%4==0 or idx%5==0:
   g.cube((w/2-.098,-.82,23.539),(.41,.223,.756),stone)
   for dx in [-.13,-.043,.043,.13]:g.cube((w/2-.098+dx,-.931,23.18),(.051,.052,.737),lime)
   rosette(g,w*.5-.092,-.933,23.65,.834,lime)
  # Window frieze
  g.cube((0,-.187,26.257),(w+.018,.604,3.691),stone)
  width=ww*.882
  g.cube((0,-.542,26.228),(width,.112,2.54),bronze)
  g.cube((0,-.611,26.237),(width-.115,.044,2.413),gl[r.randrange(11)if r.random()<.56 else 2])
  for j in [-1,1]:
   g.cube((width*j*.5,-.614,26.2),(.08,.119,2.672),soft)
   g.cube((j*(w*.5-.079),-.5,26.21),(.191,.566,3.472),stone)
  g.cube((0,-.681,26.129),(width,.053,.059),bronze)
  if crown:
   arch(g,0,-.694,27.143,.48*width,.124,.137,lime,1.984)
   lattice(g,0,-.737,24.898,width,.905,bronze,3,True)
   if night:light('飾り窓','AREA',(0,-.884,24.879),'ffd593',12,width,(0,-.422,26.31),f)
  else:
   g.cube((0,-.59,27.622),(width+.167,.259,.26),lime)
   g.cube((0,-.656,24.878),(width+.199,.441,.141),lime)
   if idx%5==0:g.cube((0,-.695,26.171),(width+.18,.216,2.43),wall)
  for d in [-.28,0,.28]:
   g.cube((w*d,-.54,28.805),(.137,.354,.292),lime)
  # Second floor and shopping windows
  g.cube((0,-.353,7.714),(w+.037,.761,2.705),granite)
  if idx%3!=0:
   g.cube((0,-.785,7.741),(ww,.196,2.344),bronze)
   g.cube((0,-.913,7.741),(ww-.095,.077,2.202),gl[r.choice([0,3,7,10])])
   for j in (-1,1):g.cube((0,-.993,7.741+j*.57),(ww,.04,.045),gold)
  else:
   g.cube((0,-.808,7.714),(w*.848,.31,2.614),wall)
   rosette(g,0,-1.023,7.901,1.62,bronze)
  if idx%3==0:
   g.cube((0,-.292,2.663),(.629,1.25,4.967),wall)
   for j in range(9):
    g.cube((0,-.379,.621+j*.463),(.671,1.134,.046),soft)
   g.cube((0,-.418,4.66),(.942,1.303,.241),lime)
   g.cube((0,-.397,.533),(.788,1.22,.417),granite)
  else:
   g.cube((0,.114,2.593),(w+.135,.105,4.052),frosted if night else gl[10])
   g.cube((0,-.313,4.557),(w+.15,1.314,.16),black)
   g.cube((0,-.881,4.463),(w+.15,.088,.078),led)
   g.cube((0,-.731,.601),(w+.178,.818,.399),granite)
   for x in [-w/2,w/2]:g.cube((x,-.812,2.472),(.058,.071,3.788),bronze)
   if decor:
    g.cube((0,-.656,2.633),(w+.033,.023,3.881),smoked('飾り窓の反射','6f7375',.248))
    for j in range(r.randint(1,3)):
     x=r.uniform(-w*.33,w*.33);z=r.uniform(.89,1.61)
     g.cyl(x,-.277,.698,z,.213,black if j%2 else granite,18)
     g.cyl(x,-.277,z,z+.091,.25,gold,16)
     g.ball((x,-.277,z+.302),(.186,.144,.29),r.choice([bronze,gold,granite,lime]),14,9)
     g.torus((x,-.277,z+.342),.186,.017,gold)
  if night and idx%3==1:
   l=light('壁を洗う光','AREA',(0,-1.982,10.011),'ffc696',276,1.452,(0,-.512,14.514),f);l.data.shape='RECTANGLE';l.data.size_y=.218
   light('ショウウインドウ','AREA',(0,-1.077,4.329),'ffe7c4',92,1.3,(0,-1.822,.34),f)
  g.finish('縦長窓と彫り込み',f)
 for i in range(arc):
  a=((i+.5)/arc-1)*pi*.5
  bay(arcpt(a,R-.885,0),a+pi*.5,(R-.142)*pi*.5/arc,i,abs(i-8)<=3)
 for i in range(16):
  for sx in [-1,1]:
   pos=(-.756-1.509*i+C.x,C.y-R+.934,0) if sx<0 else (C.x+R-.934,.756+1.509*i+C.y,0)
   bay(pos,0 if sx<0 else pi/2,1.51,17+2*i+(1 if sx==1 else 0),False,True)
 # Front entrance
 front=empty('中央玄関',root,C,pi*.25)
 g=Geo()
 for x in (-2.46,2.46):
  g.cyl(x,-13.926,.281,4.659,.33,wall,16)
  g.cyl(x,-13.926,.118,.819,.425,granite,16)
  for j in range(12):g.cyl(x,-13.926,.788+j*.335,.813+j*.335,.336,soft,16)
 for x in [-1.313,0,1.313]:
  g.cube((x,-13.582,2.099),(1.28,.176,3.962),bronze)
  g.cube((x,-13.767,2.099),(1.158,.181,3.699),gl[8] if night else gl[3])
  for j in [-1,1]:
   g.cube((x+j*.533,-13.893,2.172),(.059,.126,3.716),gold)
   g.cyl(x+j*.366,-13.952,1.156,1.829,.03,gold)
 g.cube((0,-13.418,4.634),(6.49,2.512,.285),bronze)
 g.cube((0,-13.612,4.471),(6.29,1.836,.031),frosted)
 g.cube((0,-14.649,4.654),(6.411,.138,.085),gold)
 g.finish('玄関庇',front,.014)
 label(front,(0,-13.919,5.686),3.748,.858,'W A K O','f3d5a0','3c352e','roman',emit=.71 if night else .17,sw=.018)
 return root

def make(name):
 k=name.split('_')[1]
 night=k in ('night','modeln')
 if night:
  env('90a4ec',.086,'dusk',122)
  sun(273,13,.439,'ffddb9',1.6);fog(1627,'455579',19)
 elif k=='clock':
  env('ffd9ba',.782,'dawn',107);sun(296,10,6.8,'ffc088',1.5);fog(830,'c1a78c',29)
 else:
  env('ffefdf',.65,'dawn',325);sun(294,25,5.98,'ffd5a3',1.1);fog(1140,'c1a291',35)
 if k.startswith('model'):backdrop('Pavement','4a4c51')
 wako(None,night,k=='clock')
 if k=='clock':
  clockcity()
  def pos(t):
   x=lerp(-5.51,5.67,t);d=lerp(20.05,15.05,t)
   return clock_point(x,-d,28.778+2.989*t),clock_point(-.875+.671*t,-1.2,35.641+.337*t),45+9*t,-1.32*sin(pi*t),math.hypot(d-2.649,x,7.034-2.988*t)
  cam(125,pos,aperture=.94)
 elif k.startswith('model'):
  cam(150,lambda t:(clock_point(-36+72*t,-84+54*t,11-8*t),clock_point(0,0,18),31-12*t))
 else:
  intersection(night,k)
 s.cycles.samples=24

def clockcity():
 from metropolis import buildings,earth
 x,y=xy(139.76499,35.67217)
 # Place the inner city behind the high detail clock section. A small hold-out
 # lets the hand-built intersection occupy its own block.
 done=set(s.objects)
 buildings((x,y),1700,538,False,holes=[(x,y,110)])
 context=empty('銀座・遠景')
 for ob in list(s.objects):
  if ob not in done and ob!=context and not ob.parent:ob.parent=context
 context.rotation_euler.z=rad(-34)
 context.location=V((CT.x,CT.y,-3.65))-M.Rotation(rad(-34),3,'Z')@V((x,y,0))
 from downtown import block
 for l in range(5):
  block(None,(-76.1+15.23*l,83,0),.15,15.17,[32,42,38,28,47][l],l+22,False,signs=l in (0,2),detail=False)

def cityring(night,close=False):
 from downtown import block,panel,lights
 from garden import tree,shrubs
 from motor import vehicle
 r=random.Random(465)
 for sg in [-1,1]:
  x0=54.16 if sg<0 else 18.04
  for i in range(13):
   wd=r.uniform(8.55,19.796)
   block(None,(sg*(x0+wd*.5),16.88,0),0,wd-.112,r.uniform(18.5,44.76),i*3+(1 if sg==-1 else 5),night,depth=15,detail=i<2,style=r.randrange(0,6),top=0 if i==0 and sg<0 else -1)
   x0+=wd+.29
  # NE department store with side return
  y0=58.3 if sg<0 else 16.88
  if sg>0:
   block(None,(16.8,36.251,0),-pi*.5,38.66,32.51,5,night,depth=24.446,detail=True,style=4,large=True,banners=False,signs=False)
   panel(None,(16.301,32.91,34.927),-pi*.5,24.382,4.122,'銀座百貨店','fff7e6','7d1d28','heavy',emit=1.35 if night else .24,under='GINZA  DEPARTMENT  STORE',depth=1.02)
   panel(None,(16.122,22.38,18.34),-pi*.5,2.32,15.272,'春のギフト特集','fff4e9','18316f','heavy',True,.65 if night else .223,depth=.132)
   y0=56.22
  for i in range(17):
   wd=r.uniform(8.46,17.1)
   if i==0:wd=14.5
   block(None,(sg*16.8,y0+wd*.5,0),-sg*pi*.5,wd-.18,r.uniform(23.34,47.865) if i else (33.152 if sg>0 else 38.2),(11*i+17 if sg<0 else 17*i+10),night,depth=19.56 if i else 26,detail=i<3,top=2 if i==0 and sg<0 else -1)
   y0+=wd+.35
  # Short return behind camera to pick up reflections
  for i in range(6):
   wid=12.3
   if sg>0 and not night and i<2:continue
   block(None,(sg*16.81,-23.172-wid*i,0),-sg*pi*.5,wid-.2,29.6 if sg<0 else 22.31,i+14,night,depth=12,detail=i<2)
  for i in range(6):
   if not night and sg>0 and i<2:continue
   block(None,(sg*(35.52+i*13.13),-17.94,0),pi,12.914,24.14+i,i+19,night,detail=False)
 for i in [-1,1]:
  for s0 in [-1,1]:
   for l in range(7):
    c=23.973+l*17.68
    lights(None,(i*10.767,s0*c,.178),0,night,True,source=l<3)
    lights(None,(i*c,s0*10.721,.183),pi/2,night,False,source=l<2)
    if l<5:
     tree(None,(i*11.07,s0*(c+8.223),.116),r.uniform(.552,.681),r.uniform(0,tau),'green',r.randint(0,1),int(l==0))
     tree(None,(i*(c+9.13),s0*11.045,.138),r.uniform(.517,.659),r.uniform(0,tau),'green',r.randint(0,1),int(l==0))
     shrubs(None,(i*(c+8.982),s0*11.07,.162),(4.42,1.436,1.091),2,kind='azalea')
     shrubs(None,(i*11.064,s0*(c+8.274),.162),(1.242,4.536,1.015),2,kind='azalea')
 g=Geo()
 steel=mat('ビル遠景','605a53',.52,.23)
 window=mat('奥のビル','d2b371',.42,.34,.382 if night else 0)
 for i in range(93):
  x=r.uniform(-267,197);y=r.uniform(66,270)
  if -35<x<39:continue
  h=r.uniform(17,72) if abs(x)>49 else r.uniform(27,56);w=r.uniform(11,23)
  g.cube((x,y,h*.5),(w,w,h),steel)
  for j in np.arange(3,h-1,3.103):
   if r.random()<.235:continue
   g.cube((x,y-.5*w,j),(w*.91,.096,1.124),window)
 g.finish('有楽町方面・遠景')
def boulevard(night):
 from downtown import streetmats,brickside,signal,subway
 road,white,kerb,iron,brass,yellow,milk=streetmats(night)
 g=Geo()
 g.cube((0,0,-.24),(802,771,.472),road)
 for sd in (-1,1):
  for ss in (-1,1):
   # Pedestrian islands cut around the crossing.
   brickside(g,(sd*14.1,ss*14.1),(7.87,7.87),block=.714)
   brickside(g,(sd*13.785,ss*54.021),(7.21,72.03),block=.798)
   brickside(g,(sd*54.021,ss*13.785),(72.03,7.21),block=.798)
   g.cube((sd*15.371,ss*175,.058),(10.653,170,.205),kerb)
   g.cube((sd*175,ss*15.371,.058),(170,10.653,.205),kerb)
   for i in range(10,111):
    g.cube((sd*10.112,ss*(i+.5),.091),(.256,.974,.187),kerb)
    g.cube((sd*(i+.5),ss*10.112,.091),(.974,.256,.184),kerb)
   for l in [3.35,6.69]:
    for u in np.arange(18.77,174,6.9):
     g.cube((sd*l,u*ss,.0021),(.107,3.98,.011),white)
     g.cube((u*ss,sd*l,.0021),(3.98,.113,.011),white)
   # continuous side strips
   for x,k in [(9.76,white),(9.912,yellow)]:
    g.cube((sd*x,ss*115,.002),( .083,210,.009),k)
    g.cube((ss*115,sd*x,.003),(210,.085,.008),k)
   for j in range(3):
    a=1.66+3.34*j;b=24
    if sd!=ss:
     g.cube((sd*a,ss*b,.003),(.201,2.877,.013),white)
     for d in (-1,1):g.beam((sd*a,ss*(b-1.43),.003),(sd*a+d*.56,ss*(b-.324),.003),.144,.013,white)
    if sd==ss:
     g.cube((ss*b,sd*a,.003),(2.877,.201,.013),white)
     for d in (-1,1):g.beam((ss*(b-1.43),sd*a,.003),(ss*(b-.324),sd*a+d*.56,.003),.144,.013,white)
  for v in np.arange(-9.49,10.,.97):
   g.cube((v,sd*12.73,.004),(.512,5.627,.014),white)
   g.cube((sd*12.73,v,.004),(5.627,.513,.014),white)
  g.cube((sd*5.04,sd*16.747,.003),(9.431,.413,.011),white)
  g.cube((sd*16.747,-sd*5.04,.003),(.418,9.431,.014),white)
  for side in (-1,1):
   g.cube((side*.143,sd*104.211,.009),(.104,176.365,.009),yellow)
   g.cube((sd*104.211,side*.143,.009),(176.365,.105,.009),yellow)
  for j in range(16,88,4):
   # drain gratings
   g.cube((sd*9.437,sd*j,.014),(.372,.93,.031),iron)
   for u in np.arange(-.36,.37,.097):g.cube((sd*9.452,sd*j+u,.037),(.34,.033,.008),kerb)
 for x,y in [(-6,4),(5,1),(-6,-16),(6,22),(-3,-34),(4,-26)]:
  g.cyl(x,y,.0,.014,.384,iron,24)
  g.torus((x,y,.015),.302,.012,brass)
 g.finish('晴海通りと中央通りの交差点')
 for j in range(4):
  a=j*pi*.5;ux,uy=-10.492,16.715
  loc=(ux*cos(a)-uy*sin(a),ux*sin(a)+uy*cos(a),.162)
  sig=signal(None,loc,a,bool(night and j%2==1),not night,night)
  sig.scale.x=-1
 # near side and far side station entrances
 subway(None,(12.908,-18.226,.167),pi*.69,night)
 subway(None,(-13.183,27.864,.161),0,night)
def traffic(night):
 from motor import drive
 from people import cast
 rd=random.Random(157)
 # Left-hand traffic. During the daytime walk phase all queues hold behind the stop bars.
 for lane in (-1,1):
  for j in range(3):
   y=lane*(1.704+j*3.22)
   if night:
    for i in range(-9,7):
     car=rd.randint(0,16);dx=lane*(i*9.342+rd.uniform(-1.18,1.18)+j*2.847)
     speed=lane*[53.21,46.97,41.084][j];y1=y+rd.uniform(-.223,.223)
     drive(None,(dx,y1,.004),(dx+speed,y1,.005),150,car,rd.random()<.721,night,lit=abs(dx)<42,detail=int(abs(dx)<57),writing=abs(dx)<53)
   else:
    for i in range(10):
     q=-lane*(19.78+i*6.688+rd.uniform(-.332,.54))
     drive(None,(q,y,.003),(q,y,.003),150,rd.randint(0,14),rd.random()<.724,night,detail=int(i<4),writing=i<4,angle=0 if lane>0 else pi)
   for i in range(12):
    # North/south queues on the near left and far right.
    y1=lane*(20.05+i*6.178+rd.uniform(-.447,.637))
    x=lane*(1.696+j*3.23)+rd.uniform(-.15,.154)
    drive(None,(x,y1,.006),(x,y1,.006),150,rd.randint(0,16),rd.random()<.668,night,lit=i<4,writing=i<4,angle=-lane*pi/2,detail=int(i<5))
 # Two flows in each zebra crossing. Spacing is fixed in distance, and phases vary with wardrobe.
 if not night:
  for axis in [0,1]:
   for s0 in (-1,1):
    for col in range(5):
     y=s0*(10.457+col*1.136)
     moving_right=(col<2)^(s0==1)
     sign=1 if moving_right else -1
     for i in range(15):
      a=-13.28+1.19*i+rd.uniform(-.135,.152)
      ch=(i+7*col+axis*3+13*s0)%24
      x=sign*a
      if axis==0:
       p=(x,y+rd.uniform(-.139,.139),.014);az=0 if sign>0 else pi
      else:
       p=(y+rd.uniform(-.13,.13),x,.014);az=sign*pi/2
      # Maintain walking speed near 1.31 m/s. Skip an overlap at the outer corners.
      if abs(p[axis])+8>12.74 and (i<2 or i>12):continue
      factor=1.316/(2*__import__('people').gait(ch)*25/(23+ch%5))
      cast(None,p,az,ch,True,scale=rd.uniform(.922,1.043),qa=1,frames=150,speed=factor)
 # Sidewalks, station commuters and queues at the kerb
 for side in (-1,1):
  for sg in [-1,1]:
   if not night and sg<0 and side>0:continue
   for i in range(4):
    for j in range(18 if sg>0 else 9):
     x=side*(11.924+i*.943+rd.uniform(-.113,.173));y=sg*(18.8+1.904*j+rd.uniform(-.414,.416))
     if i>0 and abs(y)<23.9:continue
     if side<0 and sg>0 and i in [1,2] and 23.77<y<34.99:continue
     k=rd.randrange(24)
     cast(None,(x,y,.179),pi/2*(1 if i%2 else -1),k,True,rd.uniform(.914,1.042),qa=0,frames=150)
   if night:
    for i in range(6):
     for j in range(4):
      if rd.random()<.19:continue
      x=side*(10.611+.878*i+rd.uniform(-.109,.113));y=sg*(10.68+.85*j+rd.uniform(-.126,.132))
      if side==1 and sg<0 and j>2:continue
      cast(None,(x,y,.183),(-sg*pi/2 if i>2 else pi if side>0 else 0)+rd.uniform(-.27,.262),rd.randrange(24),False,scale=rd.uniform(.913,1.043),qa=int(i>2))
 for sg in [-1,1]:
  for i in range(5):
   for j in range(18):
    if i>2 and j>12:continue
    x=sg*(18.881+1.909*j+rd.uniform(-.169,.308));y=11.986+.874*i+rd.uniform(-.084,.123)
    cast(None,(x,y,.178),0 if i%2 else pi,rd.randrange(24),True,rd.uniform(.914,1.034),qa=0,frames=150)
def intersection(night,k):
 boulevard(night)
 cityring(night)
 traffic(night)
 horizon(night)
 if night:
  light('月明かり','AREA',(2,-5,39),'eadcff',9314,29,(0,0,1))
  light('向かいの店から','AREA',(14,-12,13),'adcaff',3309,12,(-10,13,8))
  def path(t):
   u=rub(t,.32)
   return (.081-.134*u,-36.41+14.74*u,2.183+1.931*u),(-15.13-2.246*u,23,15.54+1.467*u),21.38-4.224*u,.478*sin(pi*t)
 else:
  def path(t):
   u=rub(t,.38)
   return (22.409-14.01*u,-12.7+4.893*u,12.48-8.674*u),(-18.46+2.168*u,18.824-2.792*u,16.994-11.319*u),18.483+6.941*u,-2.178*sin(t*pi)
 cam(150,path,clip=.153)

def horizon(night):
 from downtown import panel,streetmats,lights
 # Continue both avenues with small shopfronts and hand-placed distant traffic.
 r=random.Random(382);g=Geo()
 shades=[mat('遠景の壁'+c,c,.53,.13) for c in ('645a58','928874','756860','646064','857f75','494d55')]
 panes=[mat('遠景の窓'+str(i),c,.26,.381,([0,.042,.89,1.18,.81,.72,.26][i] if night else .025),c) for i,c in enumerate(['29323b','353a3d','ffd09b','d9e3e7','fff1ce','feebdf','ffb774'])]
 boxes=[mat('遠景・広告'+str(i),c,.42,.12,(3.4 if night else .39),c)for i,c in enumerate(['d32c16','3684af','ffb42a','c63246','fffefa','159490'])]
 steel=mat('フェンス','464445',.372,.55)
 car=mat('オフホワイト','e4ddc5',.319,.341)
 head=mat('ヘッドライト遠景','e6e4df',.26,.05,17 if night else .35,'ffedbd')
 red=mat('遠景の赤い車列','df3024',.32,.07,9 if night else .186,'ff1f06')
 for axis in range(2):
  group=empty('大通りの奥',az=pi*.5*axis)
  for i in range(-11,12):
   for j in range(2):
    x=i*17.3+r.uniform(-2.36,2.42);y=257+j*37+r.uniform(-6,11)
    h=r.uniform(25,53)+j*r.uniform(1,22);w=r.uniform(14.5,20.1)
    g.cube((x,y,h*.5),(w,19,h),r.choice(shades))
    g.cube((x-1.5,y-3,h+1.28),(w*.61,8.121,3.28),r.choice(shades))
    for z in np.arange(2.51,h-1,3.249):
     tint=r.choice(panes[2:])
     lit=r.random()<.67
     for dx in np.arange(-w*.42,w*.46,1.77):g.cube((x+dx,y-9.623,z),(1.284,.24,1.826),tint if lit and r.random()<.74 else panes[1 if r.random()<.5 else 0])
    if j==0:
     g.cube((x,y-10,3.48),(w*.96,.802,4.123),r.choice(boxes))
     for u in np.arange(-w*.45,w*.45,2.956):
      g.cube((x+u,y-10.487,2.489),(.479,.298,4.978),steel)
      g.cube((x+u,y-10.604,6.041),(2.423,.424,1.342),r.choice(boxes))
     if r.random()<.67:g.cube((x+w*.385,y-10.041,13.323),(2.843,1.13,12.9),r.choice(boxes))
  for s1 in [-1,1]:
   for j in range(4):
    a=188+17.83*j;x=s1*(21.63 if j!=0 else 22.456);h=r.uniform(18,49)
    if axis==0 and j<3:continue
    g.cube((x,a,h/2),(12.547,17.476,h),r.choice(shades))
    for z in np.arange(2.31,h,3.174):
     for u in range(7):g.cube((x-s1*6.451,a-6.9+u*2.23,z),(.364,1.85,1.89),r.choice(panes))
   for k in range(8):
    x=s1*10.472;y=120.16+15.3*k
    g.cyl(x,y,.002,6.1,.116,steel,7)
    g.cube((x,y,5.715),(2.42,.094,.098),steel)
    for u in [-1,1]:g.ball((x+u*1.18,y,6.014),(.216,.211,.339),head,6,3)
   for lane in range(3):
    x=s1*(1.69+lane*3.34)
    for y in np.arange(67. if (s1<0 and axis==0) or (s1>0 and axis==1) else 94.,228,8.9):
     y1=y+r.uniform(-1.077,1.53);tint=r.choice([car,car,*shades])
     g.cube((x,y1,.59),(1.88,4.477,.81),tint)
     g.cube((x,y1,1.154),(1.72,2.49,.575),panes[0])
     g.cube((x,y1,1.47),(1.659,2.373,.09),tint)
     for sd in [-1,1]:g.cube((x+sd*.612,y1-2.295,.706),(.49,.102,.228),head if (s1>0)^(axis==1) else red)
     if r.random()<.489:g.cube((x,y1,1.667),(.644,.224,.231),head)
  g.finish('通りの光・百貨店・窓',group);g=Geo()
 # Cross street outdoor graphics at apparent vanishing points
 panel(None,(-.094,245.263,24.9),0,14.21,7.52,'新星電機','eee9dc','b7221e','pop',emit=2.56 if night else .17,under='SHINSEI ELECTRONICS',depth=.74)
 panel(None,(10.24,243.152,17.482),0,3.9,22.265,'中央百貨店','233717','f4e2d2','heavy',True,2.131 if night else .286)
 panel(None,(-14.525,244.51,17.944),0,5.491,19.216,'カラー映画','f4f1d1','155480','round',True,1.996 if night else .317)
 if night:
  for i in range(8):
   for sd in [-1,1]:
    k=light('遠景の照明','POINT',(sd*8.643,30.12+13*i,4.521),'ffcd85',496,.43)
 for i in range(-5,5):
  for side in [-1,1]:
   x=side*6.206
   if i==0 and side==1:continue
   # small marker lines on the asphalt
   for z0 in (-1.42,1.42):
    g.cube((x+z0,34+i*2.608,.013),(.109,.24,.059),car)
 g.finish('車道鋲')

