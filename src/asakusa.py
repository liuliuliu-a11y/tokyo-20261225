"""Spring in Asakusa. Timber frames, folded paper, the market and its visitors."""
from kino import *
from temple import enamel,kaminarimon,roof,pagoda,drum_lantern,joinery,printable
from letter import ink,label,panel,printface
from garden import tree,shrubs
from people import cast

NAMES=[
 ('人形焼','木の実堂','9c271e','人形焼'),('江戸扇子','まつ風','243960','扇子'),('揚げまんじゅう','こはる','862e48','まんじゅう'),('浅草せんべい','仲屋','455832','煎餅'),('雷おこし','千鳥屋','b42a22','雷おこし'),('東京みやげ','大黒屋','5a2d54','浅草'),('和菓子','あさひ','18584e','和菓子'),('手ぬぐい','染め吉','27476a','手拭'),('草だんご','みどり屋','728227','だんご'),('江戸小物','ときわや','952825','江戸'),('甘味処','あかね','8f3026','甘味'),('紙風船','風まる','5b2245','風船'),('最中','花月堂','21424c','最中'),('飴細工','鈴乃屋','a92d2b','飴'),('江戸前海苔','松屋','193431','海苔'),('桜もち','花の里','ac3a49','桜もち'),('民芸品','ひので','ab2727','民芸'),('お茶','深緑園','243f2b','銘茶'),('和装小物','こまち','462a6c','小町'),('浅草名物','まるいち','a83319','浅草')]
CANDY=['d69347','84352a','ffc1b6','f3dec1','885436','ec7d29','e4af6f','ca4a38','e6d1a8','e92e2f','e89d45','707534','e3ba8e','a36932','476c51']
TRINKETS=['d82e25','dfb34b','e6bee3','f5ebe3','435789','3a885b','bc405f','d69038','f2686c','ffcfaf','b83226','363045','f3c99b']
def lacquer():
 return [mat('染め紙・'+c,c,.485,.049,var=.112,sc=16)for c in TRINKETS]
def fan(g,loc,r,index=0,roll=0,full=1):
 x,y,z=loc
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 col=lacquer();n=36 if full else 20
 k=col[index%len(col)];k2=col[(index+3)%len(col)]
 def p(t,rho,off=0):
  a=(t/n-.5)*2.051+roll;return V((x+r*rho*sin(a),y+r*((t%2)-.5)*.036*rho+off,z+r*rho*cos(a)))
 for j in range(n):
  if j%2==0:g.rod(loc,p(j,.478,-.002),r*.009,wood,5,r*.005)
  for a,b,c in ([(.444,.53,gold),(.53,.849,k),(.849,.893,k2),(.893,.969,k),(.969,1,gold)] if full else [(.44,.86,k),(.86,1,k2)]):
   g.face([p(j,a),p(j+1,a),p(j+1,b),p(j,b)],c)
 if full:
  for j in [0,n]:g.rod(loc,p(j,1.01),r*.018,wood,6,r*.013)
  for q in range(5):
   m=(q+.55)/5*n;v=.676+.054*sin(q*2.3)
   for i in range(5):
    a=i*tau/5;g.ball(p(m+.729*sin(a),v+.036*cos(a),-.025),r*.032,k2,5,3)
   g.ball(p(m,v,-.035),r*.021,gold,5,3)
 g.ball(loc,r*.033,gold,6,4)
def noren(par,pos,width,height,c,letters,front=True,dip=0):
 x,y,z=pos
 k=mat('暖簾・'+c,c,.852,0,bump=.001,sc=83,var=.155)
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 g=Geo();n=len(letters);u=width/n
 g.rod((x-.027-width/2,y,z+.024),(x+.027+width/2,y,z+.024),.019,wood,8)
 for j,char in enumerate(letters):
  xc=x+(j+.5-n*.5)*u
  def p(a,b):
   return xc+(a-.5)*(u-.019)+b**2*.009,y+.014*sin(a*9+j+1.3*b)*(1+b)-dip*b,z-b*height+.026*sin(j*2.3+a*2.1)*b**2
  for a in np.arange(9)/9:
   for b in np.arange(4)/4:g.face([p(a,b),p(a,b+.25),p(a+1/9,b+.25),p(a+1/9,b)],k)
   for b in (.884,.918):g.face([p(a,b),p(a,b+.014),p(a+1/9,b+.014),p(a+1/9,b)],white)
  for a in (.16,.84):g.cube((p(a,0)[0],y,z+.012),(.07,.056,.079),k)
  if front and char!=' ':label(par,(xc,y-.038-.392*dip,z-height*.408),u*.709,height*.572,char,'fff3da',None,'fude',False,.11)
 g.finish('染め抜き暖簾',par)
def booth(par,pos,az,idx,quality=1,width=4.5):
 title,brand,c,kind=NAMES[idx%len(NAMES)]
 o=empty('仲見世・'+brand,par,pos,az)
 rnd=random.Random(123+idx);g=Geo()
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 blk=mat('格子の奥','201c1f',.831)
 sand=mat('浅草・聚楽色','d9be91',.566,.028,bump=.002,sc=20,var=.221)
 oak=mat('陳列台・杉','a46332',.456,.21,var=.294,sc=8)
 lightk=mat('アーケード電球','fff2d9',.336,.07,1.26,'ffeac6')
 trim=mat('銀縁','a79d87',.269,.72)
 teal=mat('軒先・青銅','397a70',.438,.383,var=.231,sc=11)
 g.cube((0,2.13,1.46),(width,2.76,2.92),blk)
 g.cube((0,1.683,3.32),(width,3.651,.828),white)
 g.cube((0,1.517,3.845),(width,3.715,.251),teal)
 for d in [-1,1]:
  x=(width/2-.112)*d
  g.cube((x,1.293,1.484),(.171,2.981,3.0),wood)
  g.cube((x,-.131,1.522),(.182,.192,3.053),red)
  for z in (.174,.725,2.248,2.45):g.cube((x,-.127,z),(.211,.22,.087),iron)
 for z,w,h,depth,k in [(3.098,width,.119,1.47,tile),(3.478,width,.67,1.529,sand),(3.841,width,.142,1.623,iron),(3.942,width,.09,1.758,white),(4.012,width,.077,1.872,teal),(2.936,width,.084,1.416,redd)]:
  g.cube((0,-.433,z),(w,depth,h),k)
 if quality:
  for a in np.linspace(-width/2+.071,width/2-.071,23):
   g.cube((a,-.611,2.888),(.094,1.316,.103),wood)
  for a in np.linspace(-width/2+.158,width/2-.158,17):g.cube((a,.691,1.341),(.041,.113,2.611),oak)
 # Globe lamps and vermilion brackets repeat above the roof line.
 for a in [-width*.26,width*.26]:
  g.cyl(a,-.84,3.992,4.953,.074,iron,8)
  g.cube((a,-1.083,4.973),(.393,.923,.085),red)
  g.cube((a,-.897,5.041),(.487,.821,.075),teal)
  g.beam((a,-.837,4.548),(a,-1.238,4.954),.072,.092,white)
  g.cube((a,-1.248,4.154),(.424,.534,.092),red)
  g.cyl(a,-1.308,4.149,4.301,.123,iron,10,.169)
  g.ball((a,-1.308,4.449),.244,lightk,14,9)
 for a in [-1.586,1.586]:
  g.cube((a,-1.23,3.481),(.881,.101,.661),red)
  if quality:label(o,(a,-1.292,3.48),.816,.561,brand,'30201d','f6e6c9','fude',False,.143,border='9d372a')
 panel(o,(0,-1.227,3.486),0,2.234,.593,title,'211d22','fff1d8','heavy',border='a23527',emit=.082,depth=.133)
 # The small red lanterns are marked by two white crests, as in the real street.
 for i in range(6):
  a=(i-2.5)*width/6
  g.cyl(a,-1.082,2.75,2.974,.013,iron,6)
  ob=drum_lantern(o,(a,-1.076,2.576),.508,.211,'red',detail=quality==2)
  if quality>0:
   for j in [-1,1]:
    g.ball((a+j*.059,-1.275,2.588),(.049,.014,.06),white,7,4)
   g.cube((a,-1.29,2.558),(.197,.011,.044),white)
  else:g.cube((a,-1.29,2.562),(.158,.011,.059),white)
 g.cube((0,-.542,2.84),(3.412,.122,.068),lightk)
 if quality==2:light('店先の温もり','AREA',(0,-.571,2.612),'ffd299',44,1.6,(0,-.282,.74),o)
 if quality and idx%4!=2:noren(o,(0,-.289,2.713),3.562,.662,c,' '+kind+' ',quality==2)
 g.cube((0,-.115,.447),(width*.878,.951,.894),oak)
 g.cube((0,-.617,.441),(width*.884,.086,.76),wood)
 for x in np.linspace(-1.879,1.879,19 if quality else 5):g.cube((x,-.67,.435),(.044,.041,.737),oak)
 g.cube((0,-.157,.884),(width*.917,1.076,.08),trim)
 g.cube((0,-.157,.925),(width*.932,1.096,.043),wood)
 merch=lacquer() if idx%len(NAMES) in (1,5,7,9,11,13,16,18) else [mat('菓子・'+a,a,.59,.023,var=.19,sc=11)for a in CANDY]
 for lev in range(3 if quality else 2):
  y=.351+lev*.12;z=1.091+lev*.327
  g.cube((0,y,z),(3.796,.623,.083),oak)
  for j in range(14 if quality else 9):
   x=((j+.5)/(14 if quality else 9)-.5)*3.741
   k=merch[(lev*5+j//2)%len(merch)]
   g.cube((x,y-.126,z+.159),(.243 if quality else .36,.302,.208),k)
   if quality:
    g.cube((x,y-.284,z+.161),(.071,.019,.12),white)
    g.cube((x,y-.289,z+.16),(.251,.011,.026),gold)
   if quality==2 and lev==2 and idx in (1,7,9,11,16,18) and j%2==0:
    fan(g,(x,.18,z+.211),.234,j+idx,roll=.022*sin(j))
 for a in [-1.52,-.76,0,.76,1.52]:
  g.cube((a,-.368,.993),(.719,.512,.088),sand)
  g.cube((a,-.366,1.031),(.661,.477,.017),oak)
  m=rnd.choice(merch)
  if quality:
   if idx in (1,7,9,11,16,18):
    fan(g,(a,-.509,.986),.376,rnd.randrange(9),-.16,quality==2)
   else:
    for j in range(15):g.ball((a+(j%5-2)*.124,-.378+(j//5-1)*.141,1.088),(.061,.061,.064),m,7,4)
   g.cube((a,-.671,1.05),(.222,.031,.173),white)
   if quality==2:label(o,(a,-.691,1.054),.217,.123,str((4 if idx==1 else rnd.randint(1,6))*100)+'円','241612','fff3d2','fude')
  else:g.cube((a,-.376,1.125),(.655,.442,.181),m)
 if quality:
  side=1 if idx%2 else -1
  panel(o,(side*2.123,-.546,1.876),side*-.31,.385,1.044,kind,'fff0db',c,'fude',True,.141,border='d9b87d',depth=.087)
 g.finish('店舗・軒・売り台の品',o)
 return o


def booth_test():
 for q in range(-1,2):booth(None,(q*4.5,0,0),0,q+1,2)
 env('f6fdff',.8,'dawn',228);sun(220,29,5.22,'ffdfb6',2)
 backdrop('路地','968580')
 cam(90,lambda t:((lerp(3.06,1.,t),lerp(-9.84,-4.18,t),2.12),(lerp(0,-1.782,t),0,lerp(2.42,1.624,t)),26+10*t))
def make(name):
 typ=name.split('_')[1]
 if typ=='demo':booth_test()
 if typ in ('gate','market'):street(typ=='gate')
 if typ=='pagoda':aerial()
 if typ=='spring':spring()


def flags(par,y0,y1,w=18):
 g=Geo()
 colours=['918a85','807976','b3a79f','b1a8a0','aaa39f','968f8a','938a86','b7afa3','908682','aaa39a','bea995','9e9284']
 stone=[mat('石畳・'+c,c,.418,.09,var=.147,sc=57,bump=.00151,coat=.133)for c in colours]
 crack=mat('目地','685e56',.71)
 g.cube((0,(y0+y1)*.5,-.12),(w*2+3,y1-y0+3,.217),crack)
 for j,y in enumerate(np.arange(y0,y1,.527)):
  for i,x in enumerate(np.arange(-w,w,1.052)):
   c=stone[(j%2)]if abs(abs(x)-2.632)<.28 else choice(stone[2:])
   g.cube((x+.526,y,-.035+uni(-.0016,.001)),(1.046,.522,.07),c)
 for x in [-3.156,3.156]:
  g.cube((x,(y0+y1)/2,.003),(.139,y1-y0,.012),mat('側溝','3b3434',.49,.53))
  for y in np.arange(y0,y1,.11):
   g.cube((x,y,.01),(.142,.071,.019),stone[6])
 g.finish('御影石の参道',par)
def endgate(par,pos,az=0,high=False):
 o=empty('宝蔵門',par,pos,az)
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 wall=mat('門の内側','221b1c',.71)
 g=Geo()
 for x in [-9.5,-5.74,-2.411,2.411,5.74,9.5]:
  for y in [-3.081,0,3.081]:
   g.cyl(x,y,.034,15.17,.417,red,14);g.cyl(x,y,.03,.421,.473,iron,14)
   if high:joinery(g,x,y,7.491,1.117)
  if abs(x)>9:g.cube((x*.803,0,3.891),(3.67,5.617,7.641),wall)
 for y in [-3.17,3.17]:
  for z,h,w,k in [(7.386,.611,20.39,red),(8.368,.872,21.,redd),(9.02,.471,22.44,white),(10.121,.321,22.61,red),(10.798,.512,21.,iron),(11.003,.282,21.634,red),(15.244,.29,21.,red),(15.429,.218,20.812,white)]:
   g.cube((0,y,z),(w,.98,h),k)
  for x in np.linspace(-9.5,9.5,13):
   g.cube((x,y,13.07),(.293,.531,4.197),red)
  for x in np.linspace(-11.11,11.11,48):
   g.cube((x,y*1.39,11.84),(.133,.144,1.346),red)
  for z in [11.711,12.122,12.439]:
   g.cube((0,y*1.39,z),(22.451,.127,.106),red)
 g.cube((0,0,13.25),(19.071,6.128,4.15),wood)
 g.cube((0,0,8.192),(20.225,6.058,1.327),red)
 g.cube((0,0,10.972),(22.442,9.521,.282),iron)
 g.finish('仁王門の楼上',o)
 roof(o,9.523,12.442,6.171,2.32,.861,6.271,int(high))
 roof(o,15.943,12.716,7.342,4.841,1.107,5.373,int(high))
 for x in [-4.184,0,4.184]:
  drum_lantern(o,(x,-3.202,5.602),3.556 if x else 4.107,1.227 if x else 1.729,'gold'if x else 'red','小舟町' if not x else '浅草',False,int(high))
 label(o,(0,-3.754,13.681),1.743,2.678,'浅草寺','ffdc80','242322','fude',True,.213,'daa155')
 return o

def crowd(gate,frames):
 r=random.Random(91005);I=r.randrange;U=r.uniform
 def add(x,y,az,moving=True,hq=False,j=None):
  cast(None,(x,y,.017),az,j if j!=None else I(0,21),moving,U(.924,1.056),int(hq),True,frames)
 # Single-file streams with independent gaps and occasional paired shoppers.
 for sd in [-1,1]:
  for n,d in enumerate([.558,1.383,2.113]):
   fwd=(sd<0) if n!=1 else sd>0
   y=U(9,12) if fwd else U(16.5,20)
   if not gate:y+=15 if n<2 else 8
   while y<86:
    x=sd*(d+U(-.098,.111))
    add(x,y,pi/2 if fwd else -pi/2,True,y<(20 if gate else 36))
    y+=U(1.421,3.417)
  for i in range(49):
   y=7.211+i*1.468+U(-.14,.16)
   if not gate and sd>0 and y<20.25:continue
   add(sd*U(2.572,2.971),y,(pi if sd<0 else 0)+U(-.68,.68),False,y<33)
   if i%5==0:add(sd*2.66,y+.654,(-pi if sd>0 else 0)+U(-.95,-.201),False,y<33)
  if gate:
   for n in [1.438,2.29,3.116,4.025,4.957,5.762,6.817,7.972]:
    y=U(-18,-14)
    direction=pi/2 if (n<2 or n>4.4)else -pi/2
    for j in range(4):
     if n<2.64 and j>1:continue
     if n>2.64 and direction>0 and j>1:continue
     add(sd*(n+U(-.15,.15)),y,direction,True,True)
     y+=U(2.06,4.05)
   for i in range(17):
    x=sd*(3.084+(i%6)*1.182+U(-.241,.236));y=-3.012-(i//6)*1.235+U(-.34,.34)
    if i%4!=3:add(x,y,pi*.46+U(-1.627,1.477),False,True,(i*5+int(sd)+6)%24)
def street(gate=True):
 from downtown import block
 frames=140 if gate else 135
 env('f8f8ff',.886,'dawn',238)
 sun(235 if gate else 292,32,5.583,'ffe2bf',1.149)
 fog(560,'edcdae',19)
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 flags(None,-26,102,13.676)
 backdrop('道','7d7467',(0,0,-.143),260)
 if gate:kaminarimon()
 endgate(None,(0,86,0))
 templehall(None,(.41,117.541,-.121))
 for q in [-1,1]:tree(None,(q*7.668,99.401,-.17),1.16,q*.91,'green',1,1)
 for side in [-1,1]:
  for j in range(16):
   y=9.521+j*4.5+.0
   idx=(j+9 if side<0 else j)%len(NAMES)
   d=2 if (j<(3 if gate else 6))else int(j<8)
   booth(None,(side*4.142,y,0),-side*pi/2,idx,d)
   if j%3==1:
    tree(None,(side*8.491,y+uni(-1.,1.),-.041),uni(.781,1.115),rand()*tau,'sakura',j%3+int(side>0),1)
  if gate:
   for k,x,y,z in [(0,10.989,1.727,1.142),(1,11.899,-1.631,.854),(2,8.379,6.937,1.028),(3,14.586,-3.17,.954)]:
    tree(None,(side*x,y,-.121),z,rand()*tau,'sakura'if k!=1 else'green',int(side>0)+k%2,2 if k==0 else 1)
    for u in [-.61,.64]:
     shrubs(None,(x*side+u,y-.78,.018),(2.432,2.757,.991),k%2,rand()*tau)
   g=Geo()
   for x in np.arange(6.37,18.11,1.941):
    g.cube((x*side,-1.153,.902),(1.942,.337,1.84),white)
    g.cube((x*side,-1.14,1.889),(1.944,.672,.236),tile)
    g.cube((x*side,-1.301,1.087),(.171,.278,1.876),wood)
   for x in np.arange(6.711,16.293,2.183):
    g.cyl(side*x,-4.777,.003,.836,.089,iron,12);g.ball((side*x,-4.777,.811),(.092,.092,.062),gold,9,5)
   g.finish('白塀と植え込み')
  for j in range(6):
   y=4.458+j*13.412
   block(None,(side*(11.2+uni(0,6)),y,-.27),-side*pi*.5,13.32,uni(10.53,19.97)if j>0 else uni(8.261,13),j+int(side>0)*11,False,signs=False,detail=False,banners=False)
  for j in range(4):tree(None,(side*uni(10.6,14.3),78.+j*1.54,-.197),uni(.867,1.111),rand()*tau,'sakura',1,1)
 if gate:
  for j in range(8):
   block(None,((j-3.5)*14.61,33.101,-.114),0,14.55,uni(15.412,23.52),j+21,False,signs=False,detail=False,banners=False) if j in (0,1,6,7) else None
 crowd(gate,frames)
 if gate:
  def path(t):
   u=rub(t,.198)
   camy=lerp(-28.25,2.792,u);h=4.71-2.916*ease((t+.064)/.797)-.183*ease((t-.451)/.435)
   aimy=lerp(.151,11.426,ease((t-.503)/.50))
   shift=lerp(-3.287,.13,ease((t+.091)/.866))
   return (shift,camy,h),(0,aimy,5.102-3.011*ease((t-.416)/.451)+.58*ease((t-.865)/.164)),lerp(32.134,18.486,ease((t-.061)/.735)),-.43*sin(pi*t)
  cam(frames,path)
 else:
  def path(t):
   u=rub(t,.354)
   y=lerp(12.938,20.172,rub(t,.857));x=lerp(2.373,.121,ease((t-.082)/.763))
   px=lerp(3.795,.154,ease((t-.132)/.666))
   hl=lerp(1.403,2.138,ease(t/.652))+.543*ease((t-.639)/.472)
   sh=2.631*ease((t-.253)/.891)
   return (x,y,hl),(px,y+lerp(1.017,15.373,ease((t-.114)/.823)),lerp(1.189,3.026,rub((t-.063)/.92,.579))+sh*.162),43.446-18.156*ease((t-.064)/.399)+13.277*ease((t-.681)/.373),-.711*sin(t*tau),lerp(1.513,11.552,ease((t-.147)/.596))
  cam(frames,path,3.95);s.render.motion_blur_shutter=.346
 s.cycles.samples=24


def templehall(par,pos,az=0,scale=1,quality=0):
 o=empty('本堂・観音堂',par,pos,az,scale)
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 g=Geo()
 marble=mat('石の基壇','9d9587',.714,.04,var=.133,sc=11)
 shadow=mat('堂内','281c1a',.891)
 g.cube((0,0,1.829),(33.412,31.813,3.66),marble)
 for i in range(18):
  g.cube((0,-16.01-i*.368,3.524-i*.204),(19.602,.389,.23),marble)
 g.cube((0,2.34,7.513),(23.26,19.8,8.329),shadow)
 for i in range(4):
  a=i*pi/2
  def p(x,y,z):return x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),z
  for j in np.linspace(-12.274,12.274,9):
   x,y,z=p(j,-12.275,3.51)
   g.cyl(x,y,z,11.729,.514,red,16)
   g.cyl(x,y,3.652,4.472,.566,iron,12)
   if quality:joinery(g,x,y,11.918,1.487,a)
   if i!=0 or abs(j)>8:
    g.cube(p(j,-13.438,4.214),(.259,.26,1.519),red,a)
    g.ball(p(j,-13.438,5.056),.188,gold,8,4)
    for b in (4.035,4.391,4.763):g.cube(p(j,-13.441,b),(3.211,.137,.149),red,a)
  for z,d,w,h,k in [(3.619,15.328,32.856,.152,white),(3.344,15.443,32.836,.141,iron),(10.451,12.34,26.541,.453,red),(11.093,12.406,27.,.529,white),(11.652,12.371,27.342,.39,red),(12.137,12.518,27.124,.35,white),(12.509,12.414,27.427,.32,red),(15.571,10.083,19.649,.432,red)]:
   g.cube(p(0,-d,z),(w,.741,h),k,a)
  for j in range(-17,18):
   g.beam(p(j*.736,-12.304,12.777),p(j*.926,-15.514,13.631+.53*abs(j/17)**3),.43,.396,red)
 g.cube((0,0,14.183),(22.776,20.624,4.41),red)
 g.finish('拝殿の列柱',o)
 roof(o,14.43,19.46,17.847,12.811,1.533,9.72,quality)
 roof(o,10.873,17.833,16.721,6.813,1.676,8.263,quality)
 for i in [-4.267,0,4.267]:drum_lantern(o,(i,-12.632,8.421),3.661,1.392,'red','観音',False,quality)
 return o
def precinct(par):
 red,redd,white,wood,iron,gold,tile,ridge,jade=enamel()
 g=Geo()
 gravel=mat('境内・敷砂利','9c8e76',.726,.08,bump=.04,sc=81,var=.21)
 path=mat('参道石','c7beb3',.511,.145,bump=.016,sc=17,var=.126)
 lawn=mat('小庭','494628',.718,bump=.02,sc=5,var=.43)
 g.cube((.017,0,-.734),(185.732,181,1.461),gravel)
 for x,y,w,d in [(44,-21,17.581,102),(26.61,5,51.871,10.427),(26.61,-16,79.158,6.06),(-14,12,4,84),(8.742,30,44.271,3.916)]:
  g.cube((x,y,.017),(w,d,.057),path)
  if d>45:
   for dy in [-1,1]:
    g.cube((x+.491*w*dy,y,.069),(.192,d,.053),iron)
   for j in np.arange(y-d/2,y+d/2,.94):g.cube((x,j,.047),(w,.024,.026),tile)
 # Stone fence and treed perimeter around the five-storey pagoda
 for x,y,w,d in [(-43.217,-37.212,19,16),(3.411,-33.766,33.8,22.114),(24.71,19.44,18.445,17.36),(62.811,1.615,17.,66.11),(-1.,21.41,18,16),(72.,-44.,12.,38.)]:
  g.cube((x,y,.038),(w,d,.287),lawn)
  for i in range(11):
   px=x+uni(-w*.437,w*.437);py=y+uni(-d*.412,d*.412)
   tree(par,(px,py,.159),uni(.712,1.631),rand()*tau,'sakura' if i%4==0 else 'green',i%3,int(i<3))
  for j in range(15):shrubs(par,(x+uni(-.488,.488)*w,y+uni(-.49,.49)*d,.084),(uni(2.,4.),uni(2.12,4.82),uni(.97,2.26)),j%3,rand()*tau)
 for i in range(4):
  a=i*pi/2
  for j in np.linspace(-12,12,22):
   x=j*cos(a)+12*sin(a);y=j*sin(a)-12*cos(a)
   g.cube((x,y,.917),(.22,.23,1.898),path,a)
   g.cyl(x,y,1.775,1.94,.163,path,7,.032)
  for h in [.581,1.451]:g.cube((sin(a)*12,-cos(a)*12,h),(24,.173,.178),path,a)
 g.finish('庭と石垣',par)
 templehall(par,(44.126,36.122,.046),-.074,1.,1)
 endgate(par,(43.32,-33.51,0),-.054,True)
 templehall(par,(-34.722,51.49,-.017),.02,.681)
 templehall(par,(-31.489,-4.962,-.017),pi*.5,.362)
 templehall(par,(8.73,-55.443,-.017),pi*.5,.542)
 templehall(par,(7.31,48.912,-.017),0,.504)
 for i in range(122):
  x=uni(36.32,51.44);y=uni(-63.884,13.144)
  if abs(y+33.673)<5:continue
  cast(par,(x,y,.073),choice([pi/2,-pi/2])+uni(-.176,.176),i%16,i%3!=1,qa=0,frames=150)
 for j in range(3):
  g=Geo()
  for i in np.arange(-39,48,4.364):
   g.cyl(29.26+j*1.158,i,.17,3.82,.16,red,9)
   g.cube((29.26+j*1.158,i,3.606),(1.031,1.001,1.137),white)
   g.cube((29.26+j*1.158,i,4.255),(1.241,1.188,.169),iron)
  g.finish('境内灯',par)
def aerial():
 from metropolis import skyline,elev,greenery
 z=float(elev(*PG))+1.267
 env('fff3e9',.768,'dawn',248);sun(232,23,5.712,'ffdcaf',1.44);fog(4330,'b3bad0',67)
 skyline(PG,3820,718,night=False,trees=0,holes=[(*PG,117.441),(PG[0]+124,PG[1]+56,62)],photo=False)
 greenery(PG,1864,False,374.526)
 site=empty('金龍山浅草寺',None,(*PG,z),rad(-3.3))
 pagoda(site);precinct(site)
 for j in range(350):
  a=uni(-2.61,2.337);r=uni(73.34,108.965) if j<274 else uni(114.,161.148)
  if j>=274:a=uni(.125,.678)
  tree(site,(cos(a)*r,sin(a)*r,-.94),uni(1.16,2.06),rand()*tau,'green'if j%6 else'sakura',j%4,0)
 def path(t):
  u=rub(t,.37);a=rad(200.511-64.84*u);d=lerp(32.881,85.123,rub(t,.361))
  p=(PG[0]+cos(a)*d,PG[1]+sin(a)*d,z+lerp(11.632,25.631,u)+5.673*sin(pi*t))
  dx=lerp(-6.614,16.184,u)
  q=(PG[0]+dx*sin(a),PG[1]-dx*cos(a),z+lerp(19.631,33.341,u)+3.336*sin(pi*u))
  return p,q,lerp(23.987,19.047,ease(t)),-2.201*sin(pi*t)
 cam(150,path,clip=.436);s.cycles.samples=24


def riverside():
 from metropolis import sea_mat
 from downtown import block
 g=Geo()
 iron=mat('欄干','34403d',.416,.551,var=.324,sc=14,bump=.0017)
 bronze=mat('欄干・金','b29265',.311,.675,coat=.182)
 stone=mat('縁石','a7a29a',.677,.059,var=.216,bump=.006,sc=21)
 soil=mat('植木の土','645143',.89,var=.45,bump=.021,sc=26)
 road=mat('散策道','87786b',.637,.059,var=.314,bump=.004,sc=65)
 g.cube((.0,44,-.461),(11.647,155,.793),soil)
 g.cube((.0,44,-.024),(6.531,155,.09),road)
 g.cube((3.13,44,-.422),(.312,155,1.163),stone)
 for y in np.arange(-11.32,95.,1.746):
  g.cyl(3.106,y,.124,1.206,.058,iron,9)
  g.cyl(3.106,y,1.14,1.243,.071,bronze,10)
  for z,r in [(.316,.028),(.654,.023),(1.136,.049)]:g.rod((3.106,y,z),(3.106,y+1.75,z),r,iron,8)
  for i in range(1,10):
   g.cyl(3.106,y+i*.1746,.316,1.136,.014,iron,6)
  g.cube((-.121,y,.013),(6.5,.028,.031),stone)
 g.face([(-25,-40,-1.742),(314,-40,-1.742),(314,425,-1.742),(-25,425,-1.742)],sea_mat(False,True))
 g.cube((192.7,135,-1.343),(44.44,625,3.427),stone)
 g.cube((42.7,231,-1.343),(277.44,72,3.427),stone)
 paint=mat('桜橋・鉄骨','b44a3c',.415,.426,coat=.216)
 for y in [99.41,110.161]:
  g.cube((84.,y+.022,7.43),(220.,1.14,1.356),paint)
  g.cube((84.,y,7.929),(220.,1.22,.183),stone)
  for i in range(3):
   left=i*64.-4.;g.cube((left,y,2.34),(4.,6.,10.37),stone)
   for j in range(28):
    def q(t):return left+t*64,y,7.527+8.851*sin(pi*t)
    a=q(j/28);b=q((j+1)/28)
    g.beam(a,b,.681,.812,paint)
    g.cyl(a[0],y,7.363,a[2],.092,paint,6)
 for j in range(16):
  y=3.102+j*6.66
  tree(None,(-2.763+uni(-.521,.216),y,-.034),uni(1.032,1.391),rand()*tau,'sakura',j%3,2 if j<4 else 1)
  shrubs(None,(-2.688,y,.026),(1.821,6.715,1.084),j%3,0,'azalea')
  tree(None,(-6.551,y,-.227),1.191,rand()*tau,'green',j%2,1)
  g.cyl(-1.338,y+1.47,0,3.436,.044,iron,8)
  g.rod((-1.338,y+1.47,3.361),(-.57,y+1.47,3.361),.054,iron,8)
  g.rod((-1.338,y+1.47,2.946),(-.671,y+1.47,3.363),.029,iron,8)
  g.rod((-.681,y+1.47,3.313),(-.681,y+1.47,2.948),.008,iron,5)
  drum_lantern(None,(-.681,y+1.47,2.663),.586,.197,'sakura'if j%3 else 'red','桜' if j<4 else None,False,int(j<5))
 for i in range(16):
  tree(None,(173.+uni(-1.71,1.27),8.+i*9.,.22),uni(1.374,2.12),rand()*tau,'sakura' if i%2 else 'green',i%3,0)
  block(None,(192.1,-13.26+i*15,0),-pi*.5,14.861,uni(14.,47.514),2+i,False,signs=False,banners=False,detail=False)
  block(None,(-34.+i*15.,225.324,0),0,14.761,uni(18.,84.45),6+i,False,signs=False,banners=False,detail=False)
 for i in range(26):
  sign=i%4
  x=sign*.876-.824+uni(-.109,.127);y=10.225+i*1.492+uni(-.594,.72)
  cast(None,(x,y,.026),pi/2 if i in (0,2) or sign in (1,2) else -pi/2,(11+5*i)%23,True,qa=int(i<9),frames=100)
 for j in range(23):
  tree(None,(-9.2+uni(-1.6,1.8),1.1+j*4.,-.35),uni(1.58,1.984),rand()*tau,'green'if j%3 else'sakura',j%3,1)
  shrubs(None,(-6.881,j*4.25,-.135),(5.653,6.793,3.027),j%3,rand()*tau)
 g.cube((-19.788,38,-.598),(30.,139.,1.081),soil)
 for j in range(9):block(None,(-14.31,j*14.756,-.333),pi*.5,14.702,uni(7.81,19.44),12+j,False,signs=False,banners=False,detail=False)
 for j in range(1163):
  x=uni(-2.71,3.072);y=uni(-1.,18.1);r=uni(.009,.019)
  g.ball((x,y,.024),(r,.826*r,.003),mat('落ちた花びら','ffcddb',.62),5,2)
 g.finish('桜並木の小径')
def spring():
 import bloom
 env('fff9ff',.912,'dawn',158);sun(21,32,6.125,'ffe7c5',1.12)
 fog(595,'b2c8d4',4)
 light('川面の返り','AREA',(2.45,-1.58,2.469),'ffdfd4',36.,1.46,(1,0,1.83))
 riverside()
 center=(1.21,0,1.835)
 bloom.twig(None,center)
 for i in range(5):
  bloom.twig(None,(1.165+.147*cos(i*1.68),.162+i*.231,1.898+.154*sin(i*1.7)),uni(-.474,.356),uni(.964,1.44),detail=0)
 g=Geo();bark=mat('八重桜・古木','47342f',.706,var=.568,bump=.013,sc=82)
 arm=[(-2.713,3.461,3.146),(-1.112,1.529,2.562),(-.637,.685,2.315),(.021,.634,2.336),(.571,.205,2.121)]
 for j,(a,b) in enumerate(zip(arm,arm[1:])):g.rod(a,b,.105*.61**j,bark,10,.105*.61**(j+1))
 g.finish('水辺に伸びた腕')
 bloom.scatter(None,(1.272,.651,1.824),(.36,.594,.73),16,100,(.338,.117,-.455),1.077)
 bloom.scatter(None,(.21,5.562,2.572),(3.42,5.31,2.321),241,100,(.911,.316,-.754),1.365)
 bloom.scatter(None,(.8,17.47,3.184),(3.37,7.65,2.221),187,100,(.86,.412,-.714),1.421)
 g=Geo();bloom.petal(g,(0,0,0),M.Identity(3),.0213,.363,.215)
 ob=g.finish('一枚の花びら')
 for j in range(-2,107,2):
  t=max(.0,(j-31)/25);u=10.7*t-.41
  setpose(ob,j,(1.201+.416*t+.042*sin(u)+.071*sin(3*t),-.001+.088*t+.0292*cos(u),1.838-.457*t+.024*sin(u)),(t*3.654,-.121+u*.762,.554+2.326*t))
 linear(ob)
 def path(t):
  slide=ease((t-.253)/.77)
  a=(1.165+.139*t+.872*slide,-.351-.186*t-.612*slide,1.846+.045*sin(pi*t)-.558*slide)
  b=(1.198+.043*t+.198*slide,.006,1.843-.004*t-.528*slide)
  focus=.352+.186*t+.651*slide+6.847*ease((t-.627)/.358)
  b=mix(b,(1.616,1.761,1.636),ease((t-.483)/.47))
  return a,b,58.646-21.622*slide,1.112*sin(pi*t),focus
 cam(100,path,4.464,.009)
 s.cycles.samples=56;s.render.motion_blur_shutter=.41

