"""Double-decker Rainbow Bridge and approaches at Shibaura. Scene units are metres."""
from kino import *
ORIGIN=(-619.2183,-4833.8314)
HEADING=rad(-21.29)
SEA=1.475
def rb(x,y,z):
 return world(ORIGIN,HEADING,x,y,z+SEA)
def colours(night):
 n=float(night)
 return [mat('首都高 '+k,c,r,m,e*n,ec,coat=.12)for k,c,r,m,e,ec in [
 ('主塔・白','eee8dd',.423,.261,.71,'f7e8d0'),('ハンガー','b4bdbe',.396,.341,.139,'82acc8'),('鋼桁','7c8688',.487,.418,.083,'668ead'),
 ('コンクリート','b8b8af',.71,.073,.019,'c9bbae'),('床版','353946',.412,.254,0,'000000'),('車線','f4ede3',.548,.193,.223,'ffdfaa'),('アーチ・内側','eee7db',.451,.228,.509,'d8e8fe'),
 ('灯り','fff9ed',.182,.12,19.8,'ffbf7c'),('発光鋲','f2fbff',.283,.147,11.771,'b7e5ff'),('黄色線','ffae38',.36,.11,.669,'f99d14'),('航空標識灯','ed2a0b',.245,.174,17.4,'ff1906'),
 ('主塔・側部','cec8bf',.448,.438,.206,'ced7da'),('舗道','7c9797',.431,.17,0.,'ffffff'),('夜間照明・鋼床','aac9d1',.43,.347,.313,'8bcfff')]]
def deck(x):return 61.23-.0000258*x*x
def portal(o,x,night):
 g=Geo()
 pearl,wire,truss,cement,black,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 flood=mat('白・主塔下部','eee8db',.396,.243,1.993 if night else 0,'fff2d3')
 # Tapering paired steel towers and a shallow arch rather than a horizontal midspan.
 def wid(z):return 17.956-2.693*z/126.
 def foot(z):return 6.771-2.709*z/126.
 def span(z):return 8.717-3.892*z/126.
 def quad(s0,s1,z1,z2,xa,xb,k):
  g.face([(x+xa,s0,z1),(x+xb,s1,z1),(x+xb,s1,z2),(x+xa,s0,z2)],k)
 def shoulder(z,depth,thick,arch,high=False):
  def part(t):
   y=wid(z)*t;u=abs(t)
   top=z+thick-.88*u**4 if not high else z+thick+.085*u**3
   bot=z-arch*(1-sqrt(max(.0,1-(u/.866)**2))) if u<=.866 else z-arch
   return y,bot,top
  d=depth*.5
  for a,b in zip(np.linspace(-.879,.879,49)[:-1],np.linspace(-.879,.879,49)[1:]):
   q,v,w=part(a);r,y,z2=part(b)
   for sg in [-1,1]:
    g.face([(x+d*sg,q,v),(x+d*sg,r,y),(x+d*sg,r,z2),(x+d*sg,q,w)],pearl if high else alum)
    g.beam((x+sg*d,q,v),(x+sg*d,r,y),.093,.162,grey)
   g.face([(x-d,q,v),(x+d,q,v),(x+d,r,y),(x-d,r,y)],alum)
   g.face([(x-d,q,w),(x+d,q,w),(x+d,r,z2),(x-d,r,z2)],pearl)
 shoulder(117.743,5.348,7.08,4.211,True)
 shoulder(24.113,6.899,4.179,1.317)
 shoulder(46.512,7.082,4.113,.681)
 for sd in (-1,1):
  y0=sd*wid(0)
  g.cube((x,y0,.818),(23.176,17.127,3.72),cement)
  g.cube((x,y0,2.899),(19.816,14.171,.739),grey)
  g.cube((x,y0,3.317),(14.194,11.068,.445),cement)
  def point(u,v,z):return (x+u*span(z)/2,sd*(wid(z)+v*foot(z)/2),z)
  sections=[3.52,4.711,7.384,15,24.114,38.67,48.741,58.204,64.23,69.8,79.53,94.74,107.78,119.24,124.61,126]
  for j,(h0,h1)in enumerate(zip(sections,sections[1:])):
   for sx in [-1,1]:
    a0=point(sx,-1,h0);a1=point(sx,-1,h1);b0=point(sx,1,h0);b1=point(sx,1,h1)
    g.face([a0,b0,b1,a1],flood if j in (0,1,8) else pearl)
    g.face([point(-1,sx,h0),point(1,sx,h0),point(1,sx,h1),point(-1,sx,h1)],alum if sx<0 else grey)
    for a in [-.997,.997]:
     g.beam(point(sx,a,h0),point(sx,a,h1),.086,.126,alum)
    g.beam(a0,b0,.083,.047,grey)
    g.beam(point(sx,-.713,h0),point(sx,-.713,h1),.064,.046,grey)
   for j0 in range(4):
    a0=tau*j0/4;g.rod((x+5.611*cos(a0),y0+4.971*sin(a0),3.596),(x+5.611*cos(a0),y0+4.971*sin(a0),3.881),.195,blue,10)
  g.cube((x,sd*wid(126),125.61),(5.03,4.24,.747),alum)
  g.cube((x,sd*wid(126),126.24),(5.087,4.455,.349),grey)
  g.cyl(x,sd*wid(126),126.38,127.14,.184,red,12)
  for x0 in [x-1.923,x+1.923]:
   g.cyl(x0,sd*wid(126),126.37,128.836,.063,wire,6)
  g.rod((x,sd*wid(126),121.81),(x,sd*wid(126),126.67),.931,wire,16)
  if night:
   for ix in [-1,1]:
    for a,b,pw in [(3.996,16.173,3489),(62.079,81.122,4467),(116.8,125.,1181)]:
     t=light('主塔ライトアップ','AREA',(x+ix*6.394,sd*wid(a),a),'ffeccf',pw,2.117,(x,sd*wid(b),b),o)
     t.data.spread=rad(55)
    # Navigation signals just above water
    g.ball((x+ix*8.817,y0,3.731),.244,red if x>0 else blue,11,7)
    light('航路標識','POINT',(x+ix*8.81,y0,4.192),'ff422e' if x>0 else'50e1c9',117.832,1.058,par=o)
 g.finish('虹橋・鋼製主塔 '+str(int(x)),o)
def anchorage(o,i,night):
 g=Geo();x=429.731*i
 white,wire,truss,concrete,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 g.cube((x,0,.663),(66,44.574,3.61),concrete)
 g.cube((x,0,6.722),(61,42.443,9.653),concrete)
 g.cube((x,0,16.114),(57,39,11.476),concrete)
 for a in [-1,1]:
  a0=(x-27*i,a*19.09,20.945);b0=(x+27*i,a*19.09,20.945);c0=(x-27*i,a*19.09,51.543);d0=(x+27*i,a*19.09,31.232)
  g.face([a0,b0,d0,c0],grey)
  g.beam(c0,d0,.877,1.1,alum)
  g.beam(c0,a0,.513,.421,line)
  for j in range(8):
   g.cube((x,a*19.562,10.127+j*1.376),(57.9,.417,.206),rim)
  for j in range(8):
   f=(j+1)/9.;g.beam(mix(c0,d0,f),mix(a0,b0,f),.46,.327,wire)
  g.cube((x-16.134*i,a*18.239,34.391),(9.31,4.166,39.398),alum)
  g.cube((x-16.134*i,a*20.48,34.139),(3.791,.861,37.821),truss)
  for z in np.linspace(16,53.,17):g.cube((x-16.104*i,a*20.961,z),(3.817,.143,.161),grey)
  for xx in [-26.12,26.12]:
   g.cube((x+xx,a*14.549,35.02),(3.341,3.127,28.265),concrete)
  if night:
   ld=light('アンカレイジ照明','AREA',(x,a*22.151,2.635),'a1d8ff',10149.,8.456,(x,a*18.2,10.411),o);ld.data.shape='RECTANGLE';ld.data.size=47.32;ld.data.size_y=1.672
  g.cube((x,a*21.971,2.446),(56,.069,.177),blue)
 for sx in [-1,1]:
  g.cube((x+sx*26.573,0,34.137),(1.116,37.921,24.712 if sx==-i else 12.54),grey)
  g.cube((x+sx*22.622,0,43.016),(1.721,31.711,14.292),concrete)
 g.finish('アンカレイジと昇降塔',o)
def suspension(o,night):
 white,wire,truss,cement,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 g=Geo();cc=[mat('ケーブル灯 '+col,'c6e2ef',.212,.274,17.78 if night else 0,col,coat=.21) for col in ['b3e9ff','ffdec2','6ad3ba']]
 def z(x):return 67.821+56.513*(x/285)**2 if abs(x)<=285 else 124.334-.498*(abs(x)-285)+.000327*(abs(x)-285)**2
 for sg in [-1,1]:
  def q(x):return V((x,sg*(15.221 if abs(x)<285 else 15.221+(abs(x)-285)*.0146),z(x)))
  v=list(np.linspace(-395,-285,30))[:-1]+list(np.linspace(-285,285,171))+list(np.linspace(285,395,30))[1:]
  g.path([q(x)for x in v],.417,alum,12)
  for x in np.linspace(-390,390,79):
   p=q(x)
   if abs(x)<282 or abs(x)>291:
    for off in [-.263,.263]:
     g.rod(p+V((off,0,-.276)),(x+off,sg*15.111,deck(x)-.462),.081,wire,7)
    g.cube((x,sg*15.111,deck(x)-.08),(1.1,.671,1.44),alum)
    g.rod(p-V((.416,0,0)),p+V((.416,0,0)),.552,grey,11)
   g.path([p+V((.0,sg*.308,.153)),p+V((0,sg*.591,.686))],.072,wire)
   g.ball(p+V((0,sg*.621,.731)),.269,cc[(int(x/10)+1)%3 if abs(x)%50==0 else 0],10,6)
  for j in (-1,1):
   g.rod(q(j*395),(408*j,sg*16.95,41.336),.631,wire,14,1.202)
  for x in np.arange(-393,394,3.794):
   p=q(x)
   for h in [1.035,1.375]:
    g.rod(p+V((0,0,h)),q(x+3.794)+V((0,0,h)),.043,wire,4)
   g.cyl(p.x,p.y,p.z+.3,p.z+1.48,.054,wire,6)
 g.finish('ケーブル・ハンガー・点検歩廊',o)
def roadway(o,night):
 white,wire,truss,cement,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 g=Geo()
 for j,(x,x1)in enumerate(zip(range(-460,460,10),range(-450,470,10))):
  h=deck(x);h1=deck(x1)
  def beam(y,z,w,d,k,y1=None,z1=None):
   g.beam((x,y,z+h),(x1,y if y1 is None else y1,h1+(z if z1 is None else z1)),w,d,k)
  beam(0,-.817,30.152,1.103,truss)
  beam(0,-.193,20.673,.391,road)
  beam(0,-8.162,28.874,1.201,rim)
  beam(0,-7.573,27.616,.273,road)
  beam(0,.302,.513,.629,cement)
  for sd in [-1,1]:
   for v in [12.0,5.524,.971]:beam(v*sd,-8.741,.56,.83,rim)
   beam(11.65*sd,-.251,3.792,.318,pave)
   beam(9.869*sd,.417,.426,.87,cement)
   beam(14.722*sd,-.513,.532,1.453,alum)
   for zz in [.516,1.162]:beam(9.915*sd,zz,.101,.151,wire)
   for z0 in [-7.44,-.03]:
    for y in [.62,9.] if z0>-.1 else [3.713,11.77]:beam(sd*y,z0+.061,.151,.021,line)
   g.cube((x+2.373,sd*4.718,h+.018),(4.772,.161,.023),line)
   g.cube((x+2.373,sd*7.613,h-7.412),(4.772,.146,.036),line)
   for y in (1.81,2.711):beam(y*sd,-7.318,.119,.312,truss)
   beam(12.927*sd,-7.231,2.23,.423,pave)
   for z in [-6.172,-6.549,-6.936]:beam(13.943*sd,z,.095,.082,alum)
   for y in (14.24,6.43):
    g.beam((x,y*sd,h-7.811),(x,y*sd,h-.98),.516,.467,wire)
    beam(sd*y,-7.713 if j%2 else -.843,.683,.532,grey,z1=-.843 if j%2 else -7.713)
   beam(sd*14.654,-7.698,.41,.546,alum)
   beam(sd*14.79,-7.116,.111,.081,white)
   if j%2==0:
    g.cube((x,sd*14.168,h-1.544),(1.192,.581,.173),amber)
    g.cube((x,sd*13.552,h-8.876),(1.579,.69,.146),blue)
   if j%3==0:
    g.cyl(x,sd*9.934,h-.175,h+9.289,.163,wire,9,.097)
    g.path([(x,sd*9.934,h+9.26),(x,sd*9.769,h+9.87),(x,sd*9.323,h+10.381),(x,sd*8.814,h+10.503),(x,sd*7.173,h+10.662)],.107,wire,8)
    g.cube((x,sd*7.19,h+10.64),(.573,1.544,.326),grey)
    g.cube((x,sd*7.169,h+10.429),(.499,1.318,.123),amber)
    if night:
     ld=light('道路照明','AREA',(x,sd*7.177,h+10.241),'ffb874',536,1.451,(x,sd*4.37,h),o)
     ld.data.shape='RECTANGLE';ld.data.size_y=3.339
   if j%5==0:
    g.cube((x,sd*15.036,h-.231),(.722,.492,.337),red)
  g.cube((x,0,h-8.862),(.413,27.879,.396),truss)
 g.finish('二層式補剛トラス・首都高速11号と臨港道路',o)


def viaduct(o,points,night,high=True):
 white,wire,truss,cement,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 g=Geo()
 pts=[V(a)for a in points];v=[]
 for j,a in enumerate(pts):
  d=pts[min(len(pts)-1,j+1)]-pts[max(j-1,0)]
  v.append(V((-d.y,d.x,0)).normalized())
 half=10.7 if high else 13.962
 def p(i,y,z):return pts[i]+v[i]*y+V((0,0,z))
 for j,(q,r)in enumerate(zip(pts,pts[1:])):
  g.face([p(j,-half,0),p(j+1,-half,0),p(j+1,half,0),p(j,half,0)],road)
  g.face([p(j,-half,-2.115),p(j,half,-2.115),p(j+1,half,-2.115),p(j+1,-half,-2.115)],truss)
  if high:g.beam(p(j,0,.459),p(j+1,0,.459),.499,.953,cement)
  for sg in [-1,1]:
   y=sg*half
   g.face([p(j,y,0),p(j+1,y,0),p(j+1,y,-2.143),p(j,y,-2.143)],grey)
   g.beam(p(j,y,.494),p(j+1,y,.494),.349,1.028,cement)
   g.beam(p(j,y,-1.965),p(j+1,y,-1.965),.37,.472,alum)
   g.beam(p(j,y-sg*.618,.017),p(j+1,y-sg*.618,.017),.179,.061,line)
   if not high:
    g.beam(p(j,sg*3.234,.124),p(j+1,sg*3.234,.124),.297,.317,truss)
    g.beam(p(j,sg*2.327,.143),p(j+1,sg*2.327,.143),.111,.291,wire)
   L=(r-q).length;m=max(1,int(round(L/28)))
   for i in range(m):
    f=i/m
    a=mix(p(j,y,0.),p(j+1,y,.0),f)
    if high:
     b=a+V((0,0,9.093));c=b-v[j]*sg*2.401+V((0,0,.741))
     g.rod(a,b,.123,wire,6);g.rod(b,c,.123,wire,6)
     g.cube(c,(.782,.853,.244),amber)
    else:g.cube(a+V((0,0,.831)),(.93,.93,.185),blue)
    if sg>0 and (i>0 or j%2==1 or L>50):
     b=mix(p(j,0,-2.19),p(j+1,0,-2.19),f)
     a=mix(p(j,half*.812,-2.188),p(j+1,half*.812,-2.188),f)
     c=mix(p(j,-half*.812,-2.188),p(j+1,-half*.812,-2.188),f)
     g.beam(a,c,3.193,2.286,cement)
     for t in [.156,.844]:
      h=mix(a,c,t)
      base=V((h.x,h.y,-.413))
      g.rod(base,h,1.418,cement,10,1.214)
      g.cyl(base.x,base.y,-1,1.776,2.496,cement,10)
 g.finish('湾岸の高架橋',o)
def approaches(o,night):
 # Ramps approximate the alignments of the motorway and the helical Yurikamome approach.
 def coords(xx,yy,h):
  u=xx-ORIGIN[0];v=yy-ORIGIN[1]
  return (cos(HEADING)*u+sin(HEADING)*v,cos(HEADING)*v-sin(HEADING)*u,h)
 a=[(-460,0,deck(460)),(-462,.673,55.63)]
 a+=[coords(*q)for q in [(-1063,-4643,54.17),(-1088,-4604,52.73),(-1101,-4567,51.),(-1103,-4531,49.2),(-1102,-4462,43.531),(-1105,-4077,27.003),(-1149,-3871,15.23)]]
 viaduct(o,a,night)
 b=[(460,0,deck(460))]+[coords(*q)for q in [(-74,-5026,54.775),(-36,-5026,54.23),(10,-5018,53.32),(54,-5001,52.047),(337,-4886,41.463),(457,-4853,36.923),(566,-4843,33.12),(658,-4853,29.821),(747,-4881,26.87),(839,-4932,23.512),(898,-4996,22.325),(1019,-5161,15.331)]]
 viaduct(o,b,night)
 a=[(-460,0,deck(460)-7.436),(-487,0,44.753)]+[coords(*q)for q in [(-1125,-4639,43.063),(-1182,-4623,41.424),(-1235,-4615,39.618)]]
 for t in np.linspace(.023,1.,39):
  angle=t*1.5*pi+pi*.5
  a.append(coords(-1240+138*cos(angle),-4752+137*sin(angle),39.433-17.931*t))
 a.extend([coords(-1102,-4312,13.3),coords(-1102,-3948,10.29)])
 viaduct(o,a,night,False)
 b=[(460,0,deck(460)-7.436)]+[coords(*q)for q in [(-72,-5028,47.3),(-32,-5029,46.714),(5,-5023,45.328),(55,-5009,43.802),(333,-4893,32.298),(385,-4881,30.871),(435,-4874,28.693),(507,-4884,26.722),(565,-4906,24.063),(626,-4958,20.433),(677,-5027,17.421),(752,-5169,12.7)]]
 viaduct(o,b,night,False)
def rapidtransit(o,frames,night):
 # Small 6-car automated guideway train seen in profile behind the double-deck truss.
 clear,wire,truss,concrete,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 rail=mat('臨海新交通','d2d8d9',.277,.571,.148 if night else 0,'b2d6fe')
 azure=mat('湾岸の帯','1889a8',.273,.46,.431 if night else 0,'149eb6')
 smoked=mat('車内灯・ゆりかもめ','273342',.214,.327,2.93 if night else 0,'ffe3ab')
 line1=mat('車内のシルエット','202332',.577,.0,.093 if night else 0)
 for j in range(6):
  g=Geo()
  g.cube((0,0,1.71),(8.738,2.46,2.592),rail);g.cube((0,0,.319),(8.081,2.04,.441),line1)
  g.cube((.0,.0,3.096),(6.112,1.792,.187),truss)
  for sd in (-1,1):
   g.cube((0,sd*1.236,1.159),(8.679,.044,.288),azure)
   for i in range(6):
    g.cube(((i-2.5)*1.368,sd*1.217,2.146),(1.181,.11,1.14),smoked)
    g.cube(((i-2.5)*1.368,sd*1.272,2.527),(1.192,.047,.039),line1)
    if (i+j)%4!=0:g.ball(((i-2.5)*1.368,sd*1.282,1.739),(.212,.035,.227),line1,9,6)
  g.cube((4.393,0,2.069),(.114,2.347,1.521),road)
  for sd in [-1,1]:g.cube((4.497,sd*.847,1.231),(.182,.332,.211),blue)
  car=g.finish('臨海新交通・海の道',o)
  for v in range(12):
   t=v/11
   x=-41.+151*t-j*9.078
   setpose(car,1+(frames-1)*t,(x,1.914,deck(x)-7.187),(0,.0000516*x,0))
  linear(car)
def traffic(o,n,night,hero=False):
 from motor import vehicle
 white,wire,truss,cement,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 head=mat('高速・前照灯','faf2e6',.27,.137,29.842 if night else 0,'ffdfa7')
 tail=mat('高速・尾灯','dd210b',.329,.117,19.031 if night else 0,'ff2208')
 r=random.Random(751)
 # Draw one long stream per lane, then place and turn each chassis on the road.
 for low in [False,True]:
  for i in [1,-1]:
   for lane in range(2):
    sp=r.uniform(13.978,16.247)+(3.65*lane)-(4.084 if low else 0)
    d=sp*n/25
    y=i*((2.663 if not low else 5.811)+lane*3.973)
    x=-420+r.random()*18+max(0,-i*d)
    while x<431-max(0,i*d):
     ix=r.randint(0,29);taxi=ix%5==0
     near=not low and hero and -65<x<352
     car=vehicle(o,(0,0,0),0,ix,taxi,night,1.,1 if near else 0,False)
     g=Geo()
     if night:
      for sg in (-1,1):
       g.cube((2.442,sg*.643,.654),(.146,.427,.215),head)
       g.cube((-2.426,sg*.637,.754),(.14,.458,.172),tail)
      g.finish('行き交う車のライト',car)
      if near:
       l=light('車灯','AREA',(2.556,0,.516),'ffdeac',53,1.121,(9.,0,.158),car);l.data.spread=rad(37)
       light('制動灯','POINT',(-2.695,0,.583),'ff280c',5.47,.413,par=car)
     for j in range(8):
      t=j/7;u=x+d*t*i
      setpose(car,t*(n-1)+1,(u,y,deck(u)+.047-(7.436 if low else 0)),(0,i*.0000516*u,0 if i==1 else pi))
     linear(car)
     x+=r.uniform(16.7,38.3) if low else r.uniform(12.62,27.87)
 rapidtransit(o,n,night)
def rainbow(night=True,frames=175,hero=False):
 o=empty('東京港連絡橋',None,(*ORIGIN,SEA),HEADING)
 for j in [-1,1]:
  portal(o,285*j,night)
  anchorage(o,j,night)
 roadway(o,night);suspension(o,night)
 approaches(o,night)
 traffic(o,frames,night,hero)
 return o

