"""An evening at home. Tokyo interiors and the neighbourhood under the tower."""
from kino import *
from neighbour import palette,panes,entry,tint,house,citylights,roof,aerial,cooler,balcony,planters,pole,wires,fence,bicycle,vending
from garden import shrubs,tree
from people import cast
from letter import label,panel,printface,ink
from record import window,pendant,lamp,curtain,bookcase,receiver,speaker,woodgrain,metals,faceup,beamlight
from izakaya import steam,porcelain
from towers import tokyo_tower

def night(lane):
 env('8696d8',.129 if lane else .098,'dusk',221)
 sun(316,38,.399 if lane else .474,'b4c4ff',2.712)
 fog(2860 if lane else 1047,'263658',27.61)
def street():
 from downtown import streetmats
 from motor import drive
 night(True)
 g=Geo();wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 road,line,kerb,iron,brass,paint,milk=streetmats(True)
 g.cube((0,43.63,-.118),(88.82,164.34,.227),road)
 for side in [-1,1]:
  g.cube((2.134*side,27.83,.001),(.093,89.342,.009),line)
  g.cube((3.87*side,27.833,.018),(2.447,89.244,.076),stone)
  for i in range(68):
   g.cube((side*2.467,-13.773+i*1.361,.0),(.332,1.341,.039),kerb)
   if i%3==1:
    g.cube((side*2.467,-13.773+i*1.361,.026),(.271,.798,.019),iron)
    for j in range(11):g.cube((side*2.467,-14.134+i*1.361+j*.069,.041),(.242,.039,.021),steel)
  y0=-12.421
  rr=random.Random(1436+side)
  for j in range(12):
   k=17*j+(5 if side>0 else 31)
   w=rr.uniform(5.911,8.443);hy=y0+w/2
   lx=side*rr.uniform(4.213,5.335)
   house(None,(lx,hy,.069),-side*pi/2,w,rr.uniform(5.845,7.546),k,j<8)
   if j==1 and side==1:vending(None,(lx-.243,y0+w+.754,.08),-pi/2+.231)
   if side==-1 and j==2:bicycle(None,(lx+.726,hy-1.712,.072),pi*.663,1.03,1)
   if j in [0,2,3,5,6,8] and (j!=2 or side<0):
    tree(None,(lx*.99,y0+w+.419,.026),rr.uniform(.675,1.071),j*1.127,'sakura'if j in (3,5)else'green',j%3,1)
   y0+=w+rr.uniform(.71,1.47)+(1.16 if j==1 else 0)
  for j in range(8):
   house(None,(side*14.339,j*12.07-5.,0),-side*pi/2,9.4,9.27,j*3+(27 if side>0 else 6),0)
  pts=[]
  for j in range(7):
   y=j*16.424-9.62+(6.16 if side<0 else 0)
   x=side*2.911;h=rr.uniform(9.823,10.776)
   pts.append((x,y,h))
   pole(None,(x,y,.0),j+(5 if side<0 else 2),0 if side>0 else pi,h,side>0 or j%2==0)
  wires(None,pts,side,44+side)
 for j in range(6):
  y=7.132+j*15.46
  for k in range(3):
   g.path([(x,y+.43*sin(x*.58),6.862+.12*k+.116*x*x)for x in np.linspace(-3.18,3.08,11)],.016 if k==0 else .009,cable,6)
 for x,y in [(.451,-3.027),(-.857,11.74),(.798,25.173)]:
  g.cyl(x,y,-.01,.011,.346,iron,31)
  g.torus((x,y,.012),.329,.0091,steel,31,6)
  for j in np.arange(-.25,.257,.037):
   r0=sqrt(.308**2-j*j);g.cube((x+j,y,.014),(.011,r0*2,.006),zinc)
 g.finish('暮れた住宅街・道')
 citylights(None,32,122,71,True,1.,1.15)
 citylights(None,11,336,113,True,1.382,1.086)
 tokyo_tower(pos=(-25.3,932.2,15.37),night=True)
 for j in range(9):
  tree(None,(uni(-19.822,19.873),uni(88.,113.),-.123),uni(.84,1.732),j,'green',j%3,0)
 for i in range(6):
  drive(None,(-42+i*14.46,96.314,0),(-8+i*14.46,96.314,0),150,i,i%2==0,True,lit=True,detail=0)
 cast(None,(-1.312,7.181,.023),pi/2+.01,7,True,1.016,1,True,150)
 for i in range(3):cast(None,((1 if i%2 else -1)*1.176,37.426+i*4.12,.024),-pi/2 if i%2 else pi/2,i*3+4,True,1.014,1,True,150)
 def path(t):
  a=rub(t,.281);h=1.293+6.948*ease((t-.107)/.976)
  return (.937-1.49*a,-5.043+15.126*a,h),(-.121-1.618*a,16.+12.226*a,3.077+.452*a+h+.876*sin(pi*t)),22.518+3.27*a,.593*sin(t*pi)
 cam(150,path,clip=.064)
 s.cycles.samples=32
def make(name):
 if name.endswith('lane'):street()
 else:family()


def television(par,p,az=0,scale=1):
 # Self-contained analogue receiver. The picture is our own moving tower shot.
 o=empty('居間のブラウン管',par,p,az,scale);g=Geo()
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 wd=woodgrain('テレビの箱','40231d','9d5e31',.068)
 g.cube((0,.172,.298),(.871,.471,.55),wd)
 g.cube((0,-.076,.302),(.853,.051,.518),cable)
 g.cube((-.067,-.099,.302),(.691,.042,.49),steel)
 g.cube((-.067,-.121,.302),(.67,.024,.483),cable)
 for i in (1,-1):
  g.cube((.314*i,.146,.029),(.097,.405,.053),cable)
  for a in (1,-1):
   g.path([(-.067+a*(.273+.032*cos(t)),-.141,.302+i*(.193+.032*sin(t)))for t in np.linspace(0,pi/2,15)],.0185,cable,10)
  g.cube((-.067,-.145,.302+i*.229),(.571,.031,.021),cable)
  g.cube((-.067+.313*i,-.145,.302),(.023,.031,.398),cable)
 g.cube((.342,-.114,.303),(.137,.041,.491),zinc)
 g.cube((.342,-.133,.295),(.129,.024,.462),cable)
 for j in range(32):
  g.cube((.342,-.147,.113+.00461*j),(.102,.004,.00159),steel)
 for z in [.346,.456]:
  for r,y,k in [(.046,-.144,frame),(.037,-.149,steel),(.034,-.155,cable),(.025,-.164,zinc)]:
   g.rod((.342,y,z),(.342,y-.012,z),r,k,30)
  for j in range(12):
   a=tau*j/12;g.rod((.342+.038*sin(a),-.158,z+.038*cos(a)),(.342+.044*sin(a),-.158,z+.044*cos(a)),.00093,iv,5)
  g.beam((.326,-.177,z-.014),(.358,-.177,z+.014),.008,.007,steel)
 g.cube((.311,-.149,.085),(.049,.013,.02),frame)
 g.cube((.381,-.149,.085),(.009,.013,.006),mat('電源ランプ','d01609',.3,.2,6.,'ff2e07'))
 g.finish('テレビの外箱・二連ダイヤル',o,.0021)
 label(o,(.341,-.15,.271),.081,.019,'HIKARI','ebe3c4',None,'narrow')
 k=mat('東京の夜景・生放送','0c1321',.183,.18,2.378,coat=.263)
 nt=mats[k].node_tree
 tex=imgtex(nt,A/'telecast'/'show_0001.jpg');tex.image.source='SEQUENCE'
 tex.image_user.frame_duration=165;tex.image_user.frame_start=1;tex.image_user.use_auto_refresh=True
 conn(nt,tex,0,pbr(k),'Emission Color')
 printface((-.067,-.136,.302),.611,.452,k,o)
 beamlight(o,(0,-.195,.301),(-.328,-1.573,.183),2.632,'a1caff',.52,.34)
 # Folded aerial on top
 g=Geo()
 g.ball((.041,.231,.572),(.063,.052,.041),cable,19,9)
 for sg in [-1,1]:
  a=V((.041,.231,.589));b=V((.041+.315*sg,.253,.899))
  g.rod(a,b,.0037,steel,7,.0021);g.ball(b,.0052,cable)
 g.finish('アンテナ',o)
 return o
def wallclock(par,p,ang=0,scale=1):
 o=empty('十一時四十八分',par,p,ang,scale);g=Geo()
 w,fr,z,st,iv,r,t,t2,am,fl,sh,c,met,te,d=palette()
 for j,k,a,s0 in [(0,w,.235,.04),(1,met,.21,.048),(2,fr,.205,.056),(3,iv,.194,.057)]:
  g.rod((0,-s0,0),(0,.007,0),a,k,48)
 for i in range(60):
  a=i*tau/60.;d0=.014 if i%5==0 else .006
  g.rod((.183*sin(a),-.059,.183*cos(a)),((.183-d0)*sin(a),-.059,(.183-d0)*cos(a)),.0026 if i%5==0 else .0014,fr,5)
  if i%5==0:label(o,(.138*sin(a),-.06,.138*cos(a)),.038,.033,str(i//5 or 12),'241810',None,'roman')
 for f0,u,dx,k,h in [(11.8/12,.093,.009,c,.065),(.8,.151,.005,c,.072)]:
  g.rod((-.017*sin(tau*f0),-h,-.017*cos(tau*f0)),(u*sin(tau*f0),-h,u*cos(tau*f0)),dx,k,7,.003)
 g.rod((0,-.079,0),(0,-.059,0),.012,met,11)
 g.finish('居間の時計',o)
 g=Geo();g.beam((0,-.081,-.036),(0,-.081,.159),.0034,.0032,r);ob=g.finish('秒針',o)
 for j in range(7):
  for f,a in [(1+j*25,j),(23+j*25,j),(25+j*25,j+1)]:
   ob.rotation_euler.y=(a+26)*tau/60;key(ob,'rotation_euler',f)
 return o
def chabudai(par,p,az=0):
 o=empty('二人の卓袱台',par,p,az)
 g=Geo();w,f,z,s0,iv,r,t,t2,am,fl,sh,c,met,te,dark=palette()
 wood=woodgrain('卓袱台・漆','542313','9e522a',.128,.238)
 g.lathe((0,0,0),[(.287,.503),(.292,.555),(.299,.569),(.329,.574),(.338,.571),(.343,.563),(.343,0)],wood,83,True)
 g.torus((0,0,.338),.571,.0018,met,82,6)
 for a in np.arange(4)*pi/2+.761:
  x,y=.418*cos(a),.418*sin(a)
  g.rod((x*1.029,y*1.029,0),(x,y,.308),.023,wood,11,.038)
  g.cube((x*1.881,y*1.837,.059),(.52,.538,.088),mat('座布団','425866',.719,bump=.001,sc=147,var=.161),a+.77)
 g.finish('座布団と丸テーブル',o,.0092)
 g=Geo()
 tea=mat('急須・常滑','a34020',.364,.193,coat=.38,sc=337,bump=.00014)
 handle=mat('古竹','b7864e',.415,.127,sc=159,bump=.00012)
 glaze=mat('湯飲み・藍','0c4454',.177,.083,coat=.429)
 leaf=mat('茶','79400e',.108,.055,coat=.29)
 orange=mat('みかん','ea7613',.447,.0,bump=.00044,sc=466,var=.189,coat=.172)
 gold=metals()[5]
 for n,(x,y) in enumerate([(-.226,-.173),(.23,.017)]):
  g.lathe((x,y,.344),[(0,0),(0,.058),(.002,.064),(.009,.071),(.012,.069),(.005,.045),(.005,0)],wood,39,True)
  g.lathe((x,y,.349),[(0,0),(0,.027),(.004,.029),(.011,.028),(.014,.035),(.058,.043),(.086,.044),(.094,.044),(.096,.042),(.091,.041),(.075,.041),(.071,.038),(.066,0)],iv,36,True)
  for a in range(12):
   b=a*tau/12
   g.rod((x+.033*sin(b),y+.033*cos(b),.364),(x+.0434*sin(b),y+.0434*cos(b),.426),.00204,glaze if not n else r,6,.00117)
  for h,rr,c0 in [(.436,.044,glaze if not n else r),(.441,.044,gold),(.371,.0365,gold),(.429,.044,glaze if not n else r)]:
   g.torus((x,y,h),rr,.00136,c0,41,5)
  g.cyl(x,y,.422,.426,.0411,leaf,36)
  steam(o,(x,y,.427),.133,.242 if n==0 else .174)
 x,y=-.19,.13
 g.lathe((x,y,.344),[(0,0),(0,.046),(.009,.049),(.023,.078),(.047,.09),(.072,.086),(.088,.071),(.097,.062),(.101,.051),(.102,0)],tea,52,True)
 g.lathe((x,y,.444),[(0,.052),(.004,.059),(.01,.049),(.018,.021),(.018,0)],tea,45,True)
 g.torus((x,y,.447),.057,.00116,gold,41,6);g.ball((x,y,.469),(.014,.014,.011),tea,21,8)
 g.rod((x+.046,y-.029,.413),(x+.135,y-.051,.472),.028,tea,18,.013,True,True)
 g.rod((x+.135,y-.051,.472),(x+.136,y-.051,.473),.009,c,15)
 g.rod((x-.08,y,.414),(x-.165,y-.013,.439),.024,tea,18,.019,True,True)
 for a in np.linspace(.092,.153,13):g.torus((x-a,y-.008,.419+(a-.092)*.227),.014,.0021,tea,11,6)
 # Note left on table.
 g.cube((.047,-.273,.345),(.244,.135,.0011),iv,.179)
 faceup(o,(.045,-.274,.346),.209,.059,'おかえり。','39221c','fude',a=.179)
 g.rod((.159,-.36,.351),(.278,-.238,.351),.0058,c,10)
 g.rod((.161,-.358,.351),(.181,-.337,.351),.006,gold,10)
 g.rod((.278,-.238,.351),(.284,-.232,.351),.0057,gold,10,.001)
 g.lathe((.139,.232,.344),[(0,0),(0,.062),(.014,.084),(.048,.119),(.055,.124),(.055,.12),(.024,.073),(.012,.048),(.012,0)],handle,30,True)
 for i in range(8):g.torus((.139,.232,.365+.0042*i),.093+.0041*i,.00339,handle,37,6)
 for j in range(6):
  x=.139+.063*cos(j*tau/5) if j<5 else .139;y=.232+.063*sin(j*tau/5) if j<5 else .232;z=.403 if j<5 else .436
  g.ball((x,y,z),(.0361,.0361,.0318),orange,24,15)
  g.ball((x,y,z+.031),(.006,.006,.002),mat('へた','495826'),9,4)
 g.finish('お茶・お帰りの一筆・みかん',o)


def calico(par,p,az=0,scale=1):
 o=empty('窓辺の三毛',par,p,az,scale)
 ivory,orange,black,pink,brown=[mat('三毛猫・'+c,c,.826,.004,bump=.00028,sc=374,var=.162)for c in ['eee1ce','bc5624','282327','c37765','7d4136']]
 for k in [ivory,orange,black]:
  bs=pbr(k);bs.inputs['Sheen Weight'].default_value=.511;bs.inputs['Sheen Tint'].default_value=rgba('e7ba8d')
 def spotted(g,loc,rads,patch,n=50,m=32):
  # Ellipsoids with smooth fields of coloured fur.
  points=[];ids=[];vs=[];fs=[]
  for j in range(m+1):
   a=pi*(j/m-.5)
   for i in range(n):
    b=tau*i/n
    points.append((cos(b)*cos(a),sin(b)*cos(a),sin(a)))
    if j>0:
     ids.append(patch(*points[-1]))
     h=(j-1)*n+i;q=(j-1)*n+(i+1)%n
     fs.append((h,q,q+n,h+n))
  g.put([(loc[0]+x*rads[0],loc[1]+y*rads[1],loc[2]+z*rads[2])for x,y,z in points],fs,ivory,True)
  g.m[-len(fs):]=[g.lut.setdefault(k,len(g.lut)) for k in ids]
 g=Geo()
 spotted(g,(.048,.02,.089),(.216,.123,.102),lambda u,v,w: black if .21<u+.31*v<.57 and w>-.067 or u<-.46 and v>.27 else orange if u+.21*w>.671 or u<.043 and w>.29 or v>.57 else ivory,76,42)
 g.ball((.142,-.05,.066),(.096,.071,.067),ivory,34,21)
 g.ball((.183,-.048,.078),(.078,.068,.071),orange,33,22)
 body=g.finish('丸くなって寝息を立てる',o)
 for i in range(26):
  setpose(body,1+7*i,scale=(1,1+.012*sin(i*.651),1+.028*sin(i*.651)))
 # Tucked paws and the little hook at the end of a striped tail.
 g=Geo()
 for j in range(2):
  x=-.128+j*.107;y=-.084-.018*j
  g.ball((x,y,.037),(.073,.037,.032),ivory,29,18)
  for v in [-1,0,1]:g.ball((x-.048,y+.013*v,.028),(.024,.0125,.0189),ivory,14,9)
 g.finish('白い足',o)
 g=Geo();back=V((.193,.01,.062))
 for i in range(43):
  t=i/42;a=.54-3.579*t
  v=V((.127+.132*cos(a)-.097*t*t,.012+.143*sin(a)-.087*t**5,.053+.014*cos(1+a)))
  k=ivory if i>38 else black if i%11>6 else orange
  r=.024-.01*t**3
  if i:g.rod(back,v,r+.00025,k,14,r,True,True)
  g.ball(v,r,k,12,7);back=v
 tail=g.finish('しっぽ',o)
 for f,v in [(1,.0),(42,-.006),(51,-.05),(55,.026),(82,.0),(113,-.008),(121,.031),(131,.0),(165,.0)]:
  setpose(tail,f,rot=(v,.0,1.07*v))
 o2=empty('うたた寝',o,(-.124,-.042,.108),-.197)
 o2.rotation_euler.x=.139;o2.rotation_euler.y=-.152
 g=Geo()
 spotted(g,(0,0,0),(.086,.074,.074),lambda u,v,z: black if u<-.129 and (u<-.532 or z>.364+.269*u) else orange if u>.112 and z>.347-.39*u or z>.546 and u>-.124 else ivory,64,36)
 for i in [-1,1]:
  a,b,c,d=(i*.022,-.023,.052),(i*.083,-.006,.021),(i*.075,.029,.018),(i*.078,.004,.111)
  k=orange if i>0 else black
  g.put([a,b,c,d],[(0,1,3),(1,2,3),(2,0,3),(0,1,2)],k)
  g.face([(i*.04,-.021,.053),(i*.076,-.012,.039),(i*.074,-.006,.093)],pink)
  g.ball((i*.021,-.062,-.022),(.032,.019,.023),ivory,27,13)
  g.path([(i*(.016+.036*t),-.072*sqrt(1-((.016+.036*t)/.088)**2)-.004,.0027-.006*sin(t*pi)+.004*t)for t in np.linspace(0,1,9)],.00146,black,6)
  for j in range(4):
   g.path([(i*(.034+.086*t),-.074-.023*t+.026*t*t,-.021+.0023*j+(.014*j-.023)*t-.018*t*t)for t in np.linspace(0,1,9)],.00038,ivory,4)
 g.ball((0,-.081,-.013),(.0092,.0051,.0056),pink,14,8)
 g.rod((0,-.08,-.016),(0,-.079,-.026),.00089,brown,7)
 g.finish('耳・白いひげ',o2)
def sittingroom(par):
 o=par;g=Geo()
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 oak=woodgrain('古い柱','462a1d','906437',.28,.389)
 paper=mat('漆喰・書斎','e9d6ad',.679,.016,bump=.0009,sc=27,var=.089)
 tatami=mat('畳表','bcaa79',.688,.01,bump=.0009,sc=355,var=.197)
 cloth=mat('畳縁','294444',.663,.012,bump=.0004,sc=361,var=.102)
 g.cube((0,2.244,-.078),(5.946,4.719,.147),oak)
 g.cube((0,2.26,2.811),(5.94,4.672,.157),paper)
 g.cube((0,4.561,1.347),(5.946,.152,2.831),paper)
 # 4.5 x 5.7 m tatami room. Broad sliding shoji on the left.
 for j in range(3):
  for i in range(5):
   x=(j-1)*1.866;y=i*.889+.476
   g.cube((x,y,-.0061),(1.856,.887,.014),tatami)
   for sg in [-1,1]:g.cube((x,y+.42*sg,.0021),(1.862,.046,.004),cloth)
 for sg in [-1,1]:
  x=sg*2.871
  g.cube((x,2.279,1.371),(.162,4.641,2.819),paper)
  g.cube((2.096*sg,0,1.38),(1.578,.14,2.821),paper)
  for y in [.13,2.31,4.447]:
   g.cube((x*.966,y,1.362),(.129,.134,2.79),oak)
  for z in [.063,2.111,2.694]:g.cube((x*.96,2.257,z),(.081,4.379,.092),oak)
  for a in [.0,1.148,2.236]:
   g.cube((a*sg,4.467,1.362),(.082,.088,2.697),oak)
  for z in [.052,1.967,2.667]:g.cube((sg*1.377,4.469,z),(2.782,.088,.081),oak)
  for j in range(20):
   g.cube((.108*sg+j*.139*sg,4.393,2.307),(.032,.041,.621),oak)
  for j in range(5):g.cube((sg*1.388,4.409,2.037+j*.12),(2.792,.038,.022),oak)
 for i in range(4):
  y=.74+i*1.058
  g.cube((-2.736,y,1.075),(.038,1.035,1.92),tint(3))
  for z in range(9):
   g.cube((-2.698,y,.093+.241*z),(.032,1.054,.021),oak)
  for u in range(7):g.cube((-2.674,y-.493+.164*u,1.06),(.032,.019,1.911),oak)
 g.cube((0,0,.31),(2.689,.141,.662),paper)
 g.cube((0,0,2.569),(2.716,.148,.41),paper)
 g.finish('和室・畳と木格子',o)
 window(o,(0,-.04,.65),2.684,1.724,pieces=1,clear=True)
 for sg in (-1,1):curtain(o,(sg*1.134,.152,2.501),.802,1.793,0,'d59151',126,17,True,165,1.417*sg)
 g=Geo()
 g.cube((0,-.16,.611),(2.868,.556,.078),oak)
 g.rod((-1.516,.132,2.547),(1.516,.132,2.547),.012,steel,12)
 g.finish('窓際',o,.007)
 calico(o,(.638,-.163,.651),-.207,1.164)
 planters(o,(-.881,-.24,.65),2,.12,.941,1);planters(o,(1.157,-.235,.65),1,-.12,.823,10)
 chabudai(o,(.004,1.652,.004),-.107)
 # Programme playing in the corner. A clock shares the same time as the TV.
 bookcase(o,(-.562,3.862,.024),.034,1.657,1,False,1.037)
 television(o,(-.552,3.923,.444),.052,1.131)
 wallclock(o,(.481,4.372,1.479),0,1.07)
 bookcase(o,(1.519,3.745,.018),-.164,1.855,3,False,1.06)
 bookcase(o,(2.382,2.483,.018),-pi/2,1.787,4,False,1.)
 bookcase(o,(-2.02,3.672,.017),.227,1.129,2,False,.963)
 lamp(o,(1.064,3.981,1.246),.086,1.53,'ffe3b3',True,1.626)
 planters(o,(-2.011,3.776,.774),2,.57,1.23,4)
 planters(o,(1.862,3.895,1.256),2,-.17,1.098,12)
 planters(o,(1.977,1.292,.004),1,0,2.006,5)
 pendant(o,(.112,1.887,2.012),.364,'ad5124',.763,2.741)
 beamlight(o,(.324,1.871,1.921),(.026,1.656,.163),21.15,'ffce89',1.182)
 beamlight(o,(1.203,2.491,1.71),(-.422,4.361,1.122),18.271,'ffb35e',1.391)
 beamlight(o,(-1.137,2.375,1.049),(.128,.29,.661),21.336,'ffbb78',1.53)
 beamlight(o,(-1.592,-1.224,1.005),(.542,.234,.66),8.214,'b8d3ff',1.126)
 beamlight(o,(1.643,.739,1.694),(.736,-.291,.694),5.084,'ffcd82',.765)


def family():
 from neighbour import walls
 from downtown import streetmats
 night(False)
 g=Geo();wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 road,line,kerb,iron,brass,paint,milk=streetmats(True)
 g.cube((0,9.336,-.134),(142,92,.251),road)
 for sg in [-1,1]:
  g.cube((0,-5.393+sg*4.572,.044),(82.099,2.861,.096),stone)
  g.cube((0,-5.393+sg*2.781,.004),(82,.116,.011),line)
  for i in range(32):
   g.cube((1.177*(i-16),-5.393+sg*3.029,.019),(1.162,.293,.038),kerb)
  for r0 in [0,1]:
   for i in range(4):
    k=i*4+(6 if sg>0 else 3)+r0
    house(None,(sg*(7.073+i*7.12),-.121+9.633*r0,.091),0,6.427,6.381,k,1 if i<2 and not r0 else 0)
  for i in range(4):
   house(None,(sg*(7.683+i*9.421),-9.671,.085),pi,7.123,5.017,i*3+(2 if sg==1 else 5),0)
  t=sg*3.454
  g.cyl(t,-.166,0,5.991,.047,zinc,10)
  g.rod((t,-.159,5.891),(sg*3.108,-.524,5.821),.056,zinc,9)
  g.cube((sg*2.928,2.266,4.411),(.111,4.652,2.801),walls(5))
  for j in range(21):g.cube((sg*2.16,-.084,3.087+j*.131),(1.537,.041,.12),walls(4))
  for x in [1.406,2.913]:g.cube((sg*x,-.125,4.412),(.097,.151,2.791),wood)
  for ix,y in enumerate([3.925,8.943,11.12,14.71]):
   tree(None,(sg*(3.571+4.704*ix),y,.069),[.482,.939,1.316,1.662][ix],1.4*ix,'sakura'if ix==2 else'green',ix%3,1 if ix<2 else 0)
 tree(None,(-5.042,-1.17,.069),.567,1.341,'sakura',1,1)
 g.cube((0,2.297,1.557),(5.892,4.713,3.086),walls(1))
 for j in range(6):g.cube((0,-.081,.191+j*.161),(5.962,.098,.147),wood)
 g.cube((0,-.084,2.829),(5.983,.119,.242),wood)
 g.cube((0,-.089,5.61),(6.052,.13,.353),wood)
 g.cube((0,-.071,3.388),(2.782,.077,.627),walls(4))
 g.cube((0,-.116,3.061),(5.992,.166,.11),wood)
 g.cube((0,-.108,3.505),(3.222,.087,.089),wood)
 for x in [-2.884,-.68,.992,2.858]:g.cube((x,-.083,1.518),(.084,.121,2.791),wood)
 entry(None,(-1.761,-.125,.109),1.451,21,True,True)
 panes(None,(.932,-.129,1.674),2.543,1.238,7,True,False,False,True,1)
 cooler(g,2.293,-.193,3.345)
 roof(None,(0,2.326,5.844),6.843,5.768,1.112,0,0,1)
 roof(None,(.016,-.328,2.818),6.131,1.341,.239,1,0,1)
 aerial(g,-1.829,2.24,6.879)
 balcony(g,0,-.155,2.86,3.388,.742,1)
 g.finish('庭と一軒家')
 planters(None,(.391,-.651,2.935),5,0,.79,21)
 planters(None,(.794,-.585,.099),6,0,1.133,24)
 bicycle(None,(-.026,-1.102,.1),.01,1.,12)
 fence(None,(1.757,-1.538,.097),0,3.541,.857,4)
 for j in [-1,1]:
  pole(None,(j*5.856,-1.764,.087),j+3,pi/2,11.486,True)
 # Service line above roof, deliberately clear of the camera.
 g=Geo()
 for j in range(6):
  g.path([(x,-1.728+.3*(j%3),9.432-.963*(1-(x/6.)**2)+j*.368)for x in np.linspace(-6,6,19)],.013 if not j else .008,cable,5)
 for j in range(3):
  g.path([(lerp(-5.786,-2.574,t),lerp(-1.71,-.361,t),lerp(7.372+j*.127,5.69,t)-.774*sin(pi*t))for t in np.linspace(0,1,10)],.012,cable,5)
 g.finish('空の電線')
 for j in range(5):
  x=7.66*(j-2)
  house(None,(x,17.001,0),0,6.7,6.261,14+j,0)
 citylights(None,252,93,56,False,.929,1.21)
 citylights(None,53,193,81,False,1.437,1.)
 sittingroom(empty('灯下',None,(0,0,3.068)))
 beamlight(None,(.135,-.307,4.391),(-.19,-2.47,3.34),24.16,'ffbb64',1.86,1.27)
 beamlight(None,(.743,-5.221,6.048),(-.231,-.064,4.071),72.15,'aec6ff',5.46,4.)
 def pose(t):
  u=ease((t-.063)/.936)
  d=.332*t+4.783*t*t+9.664*t**4+.491*ease((t-.331)/.281);dip=ease((t-.196)/.397);h=3.068
  x=.17-.263*rub(t,.38)-1.598*t**3
  y=.834-d
  z=h+.886+.327*rub(t,.471)+.173*dip+3.223*t**3
  target=(.049-.111*sin(t*6.287)+.127*sin(pi*dip),1.423-.513*dip,h+.343+.83*ease((t-.138)/.302)-.407*ease((t-.445)/.177)+1.572*t**4)
  return (x,y,z),target,39.82-13.513*u-2.87*sin(t*pi),-.484*sin(t*pi),max(.363,(V(target)-V((x,y,z))).length-.452*dip+2.174*ease((t-.238)/.181)*(1-ease((t-.464)/.149)))
 cam(165,pose,3.669,.0197)
 s.cycles.samples=40

