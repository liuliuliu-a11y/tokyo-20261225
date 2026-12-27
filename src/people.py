"""Small-figure animation for wide and medium city shots.
Two-bone leg solve with a planted interval, counter-rotation of the shoulders, cloth envelopes.
All dimensions in metres. +X is the direction of travel.
"""
from kino import *
styles=[
 ('252935','f0ede9','59212d','212330'),('514840','e1e9e8','272c3c','372f2e'),('181f2b','ded9d1','705432','181e25'),
 ('4a5556','d8ded3','542533','343130'),('ebe5d8','e1e6e7','172840','303039'),('b59069','f6eddf','462832','554534'),
 ('413c42','dddbd8','2f4356','27262e'),('203245','eae4d2','4e3025','18222a'),('d5b194','e4dfd7','405b5d','8d5247'),
 ('b7252c','f3e8d4','c4814e','922332'),('ede0c5','f5ebcc','32494f','212432'),('27504f','f3e9d6','a5673c','22504f'),
 ('31334e','f4ead8','b88955','232337'),('9286a0','f6e4e5','602b44','635875'),('b9544c','f9f5df','755344','d99d87'),
 ('e1cfaa','f6e6c5','7d1c1f','bb9773'),('4c3342','f3e9e4','262131','342634'),('f0deb1','f6ead9','863725','bb4c45'),
 ('ab7751','ffe8d0','2d313c','805941'),('395261','e4ebe9','553544','354144'),('232733','e2e9ee','42353b','292c30'),
 ('c28c83','e5dcca','212436','ab6c69'),('832631','ede6ce','d2b43a','6c2631'),('514538','e8e6dc','633c2b','362e2b')]
def band(g,stations,mat,n=10,smooth=True):
 # rings: x,y,z, half-depth, half-width, twist
 verts=[]
 for x,y,z,d,w,a in stations:
  u=cos(a);v=sin(a)
  for j in range(n):
   t=j*tau/n;i=d*cos(t);q=w*sin(t)
   verts.append((x+u*i-v*q,y+v*i+u*q,z))
 b=len(stations)
 fs=[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j)for k in range(b-1) for j in range(n)]
 fs+= [tuple(reversed(range(n))),tuple(range((b-1)*n,b*n))]
 g.put(verts,fs,mat,smooth)
def limb(g,a,b,widths,k,n=8):
 a=V(a);b=V(b)
 db=(b-a).normalized();perp=V((0,1,0)).cross(db).normalized();out=db.cross(perp)
 pts=[]
 for u,r1,r2 in widths:
  c=a.lerp(b,u)
  for j in range(n):
   q=tau*j/n;pts.append(c+perp*cos(q)*r1+out*sin(q)*r2)
 m=len(widths);fs=[(h*n+l,h*n+(l+1)%n,(h+1)*n+(l+1)%n,(h+1)*n+l)for h in range(m-1)for l in range(n)]
 fs+=[tuple(reversed(range(n))),tuple(range((m-1)*n,m*n))]
 g.put(pts,fs,k,True)
def person(j,phase,walk=True,quality=1,bags=True):
 g=Geo();r=random.Random(730+j*13);s1=j%len(styles);female=s1 in (8,9,10,11,12,13,14,15,16,17,21,22)
 coat,shirt,tie,skirt=[mat('服・'+col,col,.66)for col in styles[s1]]
 hair=mat('髪・'+str(j%4),['271b1a','221b17','3a261d','171419'][j%4],.55,.09)
 skin=mat('頬'+str(j%5),['b87a56','da9b71','e3b08b','deb493','cc9472'][j%5],.55)
 shoe=mat('靴・革'+str(j%3),['2f1e17','18161b','392f28'][j%3],.33,.15,coat=.29)
 hand=skin;leather=mat('鞄・革'+str(j%4),['502c1f','23201e','8d4930','caa773'][j%4],.423,.14,coat=.19)
 brown=mat('眉・目','1f1817',.54)
 lip=mat('口紅','ac4330' if female else '834632',.6)
 buckle=mat('帯留め','cb9551',.29,.61)
 phase=(phase+(.61803399*j+.17)%1)%1 if walk else 0.
 scale=1.0;ph=tau*phase;ww=1 if walk else 0
 drop=.019*cos(2*ph-.43)*ww
 z=.928-drop
 lean=.017*ww;roll=.033*sin(ph+.73)*ww;y0=.031*sin(ph+.24)*ww
 shoulders=.139*cos(ph)*ww+r.uniform(-.015,.015)
 pelvis=-.097*cos(ph)*ww
 stride=.66+r.uniform(-.081,.063)
 height=1.0
 def pt(x,y,h,az=0):return V((x*cos(az)-y*sin(az)+lean*(h-.94),y0+y*cos(az)+x*sin(az),z+h-.937+roll*y))
 ## trouser legs, coat or skirt
 knees=[]
 for side in (-1,1):
  sv=(phase+(0 if side>0 else .5))%1
  hip=pt(0,side*.094,.933,pelvis)
  c=0.;up=0.
  if walk:
   if sv<.59:
    x=stride*(.56-2*sv)
    c=.091*max(0,1-sv/.12)-.463*ease((sv-.418)/.176)
    up=max(0,-.119*sin(c))
   else:
    t=(sv-.59)/.41;x=stride*lerp(-.62,.56,ease(t))
    c=-.452*(1-ease(t))+.109*ease(t);up=.053*(1-t)+.069*sin(pi*t)
   sidey=side*.096+.014*math.cos(ph)*ww
  else:
   x=(.074 if j%2 else -.045)*side;sidey=(.122 if j%3 else .155)*side
  ankle=V((x,sidey,.094+up))
  between=(ankle-hip);length=between.length
  perp=V((-between.z,0,between.x)).normalized()
  mid=(hip+ankle)*.5+perp*sqrt(max(.00058,.453**2-(length*.5)**2));knees.append(mid)
  if not female:
   limb(g,hip,mid,[(-.12,.085,.079),(.21,.103,.088),(.76,.082,.073),(1.042,.071,.066)],skirt)
   limb(g,mid,ankle,[(-.1,.069,.067),(.065,.079,.074),(.187,.07,.069),(.595,.064,.066),(.932,.072,.071),(1.013,.073,.075)],skirt)
  else:
   limb(g,hip,mid,[(-.03,.075,.064),(.52,.079,.071),(1.037,.052,.047)],skin)
   limb(g,mid,ankle,[(-.03,.05,.046),(.325,.054,.053),(.704,.031,.03),(.995,.027,.027)],skin)
  rot=M.Rotation(-c,3,'Y')
  if not walk:rot=M.Rotation(.124*side,3,'Z')@rot
  lead=ankle+rot@V((.055,0,-.047))
  tip=ankle+rot@V((.169,0,-.052))
  base=ankle+rot@V((-.052,0,-.046))
  limb(g,base,tip,[(0,.042,.043),(.236,.065,.052),(.58,.043,.056),(.94,.027,.048),(1.08,.009,.014)],shoe,8)
  g.cube(ankle+rot@V((.057,0,-.083)),(.218,.095,.021),shoe,rot=rot)
  g.cube(ankle+rot@V((-.027,0,-.074)),(.067,.091,.04),shoe,rot=rot)
 if female:
  knee=(knees[0]+knees[1])*.5
  flare=(.053 if j%2 else .024)+ww*.028
  lower=.522 if j%3 else .38
  band(g,[(knee.x*.84,y0*.48,lower,.15+flare,.165+flare,pelvis*3),(knee.x*.69,y0*.791,lower+.108,.146+flare,.16+flare,pelvis*2.2),(.015,y0,z-.085,.137,.176,pelvis),(.0,y0,z+.154,.099,.136,pelvis)],skirt,12)
 else:
  band(g,[(0,y0,z-.055,.115,.163,pelvis),(0,y0,z+.118,.104,.142,pelvis)],skirt)
 # Tailored suit. Back, waist, shoulder pad, collar.
 wid=.183 if female else .211
 end=.897 if female else .886
 ring=[]
 for h,depth,w,ax in [(end,.173 if not female else .147,wid+.003,pelvis),(.975,.146,wid-.011,pelvis),(1.095,.103,wid-.058,roll),(1.215,.125,wid-.025,shoulders*.75),(1.344,.118,wid,shoulders),(1.4,.099,wid+.011,shoulders),(1.432,.093,wid*.71,shoulders),(1.459,.082,.079,shoulders)]:
  q=pt(0,0,h,ax);ring.append((*q,depth,w,ax))
 band(g,ring,coat,14 if quality else 9)
 def sternum(x,y,h):return pt(x,y,h,shoulders*clamp((h-1.03)/.32))
 g.face([sternum(.132,-.112,1.421),sternum(.14,0,1.16),sternum(.132,.112,1.421),sternum(.106,0,1.469)],shirt)
 for sd in (-1,1):
  p1=sternum(.123,sd*.078,1.451);p2=sternum(.134,sd*.139,1.364);p3=sternum(.142,sd*.062,1.337);p4=sternum(.157,0,1.137)
  g.face([p1,p2,p3,p4],coat)
  g.rod(p1,p4,.006,coat,4)
 if not female:
  g.face([sternum(.141,-.023,1.427),sternum(.157,-.028,1.227),sternum(.159,0,1.16),sternum(.157,.026,1.227),sternum(.142,.014,1.427)],tie)
  g.ball(sternum(.138,0,1.424),(.018,.028,.026),tie,7,4)
 else:
  g.path([sternum(.119,sd*.112,1.404+.063*(sd**2)) for sd in np.linspace(-.88,.88,7)],.008,tie,5)
 if quality:
  for h in (.981,1.078,1.164):g.ball(sternum(.134,.019,h),.0092,buckle,5,4)
 # Neck, haircuts and face proportions
 g.cyl(.016,y0,z+.454,z+.613,.055,skin,8)
 head=pt(.033,-.005,1.589,shoulders*.49)
 turn=.185*math.sin(j*6.78)+ww*.073*sin(ph+.56)
 if not walk:turn+=.29*math.sin(j*3.1)
 rt=M.Rotation(turn,3,'Z')@M.Rotation(rad(-1.5+2.11*sin(ph)*ww),3,'Y')
 def h(x=0,y=0,u=0):return head+rt@V((x,y,u))
 if quality:
  band(g,[(*h(.052,0,-.11),.047,.039,turn),(*h(.015,0,-.073),.086,.076,turn),(*h(.005,0,-.012),.098,.087,turn),(*h(.001,0,.065),.095,.085,turn),(*h(-.012,0,.113),.071,.069,turn),(*h(-.018,0,.128),.044,.046,turn)],skin,13)
  g.rod(h(.093,0,.014),h(.116,0,-.028),.008,skin,6,.014)
  g.rod(h(.099,-.017,-.065),h(.099,.017,-.065),.0044,lip,5)
  for sd in [-1,1]:
   g.ball(h(.092,sd*.037,.001),(.007,.012,.0046),brown,6,3)
   g.rod(h(.094,sd*.018,.024),h(.083,sd*.052,.031),.005,hair,6)
   g.ball(h(-.012,sd*.082,-.023),(.022,.014,.033),skin,6,5)
   if j%4==3:
    g.rod(h(.097,sd*.01,.023),h(.086,sd*.073,.024),.006,brown,5)
    g.rod(h(.087,sd*.071,.026),h(-.009,sd*.092,.012),.003,brown,5)
   if female:g.ball(h(.0,sd*.087,-.057),.012,buckle,6,3)
 else:g.ball(head,(.117,.095,.133),skin,7,5)
 g.ball(h(-.014,0,.074),(.117,.1,.084),hair,11,6)
 g.ball(h(-.069,0,.007),(.06,.087,.104),hair,9,5)
 if j%5 in (1,3):
  g.ball(h(.055,-.031,.08),(.056,.076,.042),hair,9,5)
 elif j%5!=2:g.ball(h(.056,.021,.082),(.056,.083,.055),hair,9,5)
 if female:
  if s1%3==0:g.ball(h(-.121,.0,.024),(.067,.074,.089),hair,8,5)
  else:
   for sd in (-1,1):g.ball(h(-.041,sd*.064,-.021),(.086,.056,.148),hair,9,6)
   g.ball(h(-.093,0,-.059),(.073,.1,.156 if s1%2 else .19),hair,9,5)
  if s1 in [10,15,21]:
   g.cyl(head.x,head.y,head.z+.129,head.z+.141,.189,shirt,18,.198)
   g.cyl(head.x,head.y,head.z+.128,head.z+.22,.128,shirt,15,.1)
   g.cyl(head.x,head.y,head.z+.141,head.z+.165,.131,tie,16,.124)
 # Arms swing opposite to the legs, shopping bags damp the swing.
 for sd in [-1,1]:
  hold=bags and ((j%3!=1 and sd==-1)or(j%5==2 and sd==1))
  shoulder=pt(-.008,sd*wid,1.373,shoulders)
  swing=(-.521 if not hold else -.231)*sd*cos(ph-.41)*ww
  elbow=shoulder+V((.287*sin(swing-.141),sd*.043,-.287*cos(swing-.141)))
  flex=.366 if walk else (1.39 if j%3==1 else .34)
  wrist=elbow+V((.243*sin(swing+flex),.033*sd,-.243*cos(swing+flex)))
  limb(g,shoulder,elbow,[(-.194,.061,.057),(0,.09,.079),(.251,.075,.076),(.74,.067,.062),(1.08,.061,.052)],coat)
  limb(g,elbow,wrist,[(-.1,.065,.061),(.139,.068,.058),(.58,.058,.056),(.969,.047,.046)],coat)
  g.rod(wrist+V((0,0,.022)),wrist+V((0,0,-.01)),.043,shirt,7)
  palm=wrist+V((.02,0,-.076))
  g.ball((palm+wrist)*.5,(.046,.024,.078),hand,7,4)
  g.ball(palm+V((.024,sd*.013,.024)),(.031,.017,.056),skin,6,4)
  if hold:
   wid2=.183 if female else .205
   c=palm+V((0,.024*sd,-.219))
   high=.269 if j%4 else .343
   g.cube(c,(wid2*2,.13,high),leather if j%4 else shirt)
   g.path([c+V((dx,.0,.117+(.103 if abs(dx)<.1 else 0)))for dx in [-.143,-.082,.073,.145]],.012,leather,6)
   g.cube(c+V((0,.064*sd,.053)),(.11,.022,.03),buckle)
   if quality:
    for dx in [-.125,.125]:g.cube(c+V((dx,.067*sd,0)),(.019,.011,high),shoe)
 return g

templates={}
def gait(j):
 r=random.Random(730+j*13);_=r.uniform(-.015,.015)
 return r.uniform(-.081,.063)+.66
def cast(par,start,az,j,walk=True,scale=None,qa=1,bag=True,frames=180,speed=1.,delay=0):
 # A full cycle is translated in world space by twice the step length, fixing contact feet.
 key0=j,walk,qa,bag,round(speed,3)
 if scale is None:scale=.946 if j%24 in list(range(8,18))+[21,22] else 1.013
 if key0 not in templates:
  total=(14 if qa else 9)if walk else 0
  base=person(j,0,walk,qa,bag)
  o=base.finish('通行人・'+str(j),par)
  dur=round((25+(j%5)-2)/speed);velocity=2*gait(j)/dur
  if walk:
   o.shape_key_add(name='Basis')
   for q in range(1,total):
    geo=person(j,q/total,True,qa,bag)
    if len(geo.v)!=len(base.v):raise ValueError('gait topology change')
    sk=o.shape_key_add(name='Stride '+str(q))
    sk.data.foreach_set('co',np.ascontiguousarray(geo.v,dtype='f').ravel())
    for diff in [-1,0,1]:
     sk.value=1.0 if not diff else .0
     sk.keyframe_insert('value',frame=(q+diff)*dur/total)
    for t in (0,dur):
     sk.value=.0;sk.keyframe_insert('value',frame=t)
   for fc in o.data.shape_keys.animation_data.action.fcurves:
    fc.modifiers.new(type='CYCLES')
    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
  templates[key0]=(o,velocity)
 else:
  ref,velocity=templates[key0]
  o=duplicate(ref,'通行人・'+str(j),par)
 o.rotation_euler.z=az;o.location=start;o.scale=(scale,)*3
 if qa==0:o.cycles.use_deform_motion=False
 if walk:
  direction=V((cos(az),sin(az),0))
  setpose(o,-1,V(start)-direction*(velocity*scale*2))
  setpose(o,frames+2,V(start)+direction*(velocity*scale*(frames+1)))
  linear(o)
 else:
  for frame in range(-5,frames+54,37):
   setpose(o,frame,rot=(sin((frame+j*19)*.047)*.02,.018+.019*sin((frame+j*27)*.056),az+.044*sin(frame*.052+j*152)))
 return o
def make(name):
 night=name.endswith('n')
 env('ffeee1',.64,'dawn',124);sun(301,21,4.5,'ffdfb6')
 backdrop('空地','685c52',(0,0,-.006))
 for j in range(12):
  j0=[0,10,5,12,2,9,4,8,1,11,3,13][j]
  cast(None,(1.34-(j%6)*1.34,-(j//6)*1.56,.0),-.4,j0)
 cam(85,lambda t:((3+t*2.3,-9.4+t*.44,1.51),(-1.97+4.04*t,-.79,1.03),58))

