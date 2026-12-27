"""The residential street after closing time. Local façades look along -Y."""
from kino import *
from garden import tree,shrubs
from letter import label,panel
from record import beamlight
def palette():
 return [mat('住宅・'+name,c,r,m,e,ec,coat=coat,bump=b,sc=sc,var=v)for name,c,r,m,e,ec,coat,b,sc,v in [
 ('古い木材','523023',.529,.083,0,None,.083,.0034,7,.412),('濃茶の窓枠','291f20',.343,.318,0,None,.27,.0008,22,.132),
 ('配管','8c8680',.384,.452,0,None,.121,.0014,31,.153),('コンクリート','948f87',.739,.04,0,None,0,.009,12,.27),
 ('象牙色','d2c9ae',.638,.061,0,None,.04,.0057,25,.143),('赤いポスト','ab2720',.387,.248,0,None,.342,.0015,15,.122),
 ('青い瓦','273544',.31,.361,0,None,.264,.00131,15,.179),('古い瓦','404040',.363,.397,0,None,.242,.00136,31,.154),
 ('ランプ','fee7c3',.26,.161,3.128,'ffb764',0,0,12,0),('蛍光灯','c3eeff',.247,.129,2.613,'b8ecff',0,0,12,0),
 ('影','100f14',.561,.13,0,None,.089,.001,14,.11),('電線','161419',.364,.526,0,None,.214,.0009,33,.144),
 ('亜鉛メッキ','899494',.393,.633,0,None,.232,.001,15,.21),('鉢','8e402c',.717,.071,0,None,.07,.0038,51,.181),
 ('窓ガラス','182437',.183,.442,.025,'7384aa',.723,.0011,41,.226)
 ]]
def tint(index):
 c=['ffd785','ed9355','bcd4ef','f3cb91','ffd88c','fd9b50','f5e2c2','a1c7cf','896347','ffb851','ffac4f','f6b879','7c8387'][index%13]
 k=mat('窓明かり・'+str(index%13),c,.411,.092,[.47,.327,.29,.28,.582,.611,.192,.221,.142,.399,.701,.639,.157][index%13],c,var=.21,sc=4)
 return k
def walls(idx):
 col=['d7cbb4','9c725b','bfab90','7a837e','d6c7b0','969b90','b89a81','d3c3ac','9d8379','61483c','ae9171','a68a7c','d1ccc0','eedbb8']
 c=col[idx%len(col)]
 return mat('外壁・住宅 '+c,c,.751,.071,bump=.00346,sc=54,var=.23)
def aerial(g,x,y,z,h=1.964):
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g.cyl(x,y,z,z+h,.021,steel,6,.013)
 g.rod((x-.673,y,z+h-.061),(x+.728,y,z+h-.061),.013,steel,6)
 for j,t in enumerate(np.linspace(-.601,.713,11)):
  d=.338-.012*j
  g.rod((x+t,y-d,z+h-.048),(x+t,y+d,z+h-.048),.007,zinc,5)
 g.cube((x-.644,y,z+h-.037),(.106,.131,.076),cable)
 g.path([(x-.651,y,z+h-.04),(x-.701,y,z+h-.241),(x-.523,y,z+h-.741),(x-.119,y,z+h-.913),(x,y,z+h-.721),(x,y,z+.12)],.009,cable,5)
 for a in [0,2.3,4.2]:g.rod((x,y,z+h*.51),(x+cos(a)*.941,y+sin(a)*.941,z-.444),.005,cable,4)
def roof(par,pos,w,d,rise=1.581,kind=0,az=0,detail=1):
 o=empty('切妻瓦屋根',par,pos,az)
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g=Geo();k=tile if kind%3==0 else tile2 if kind%3==1 else mat('赤瓦','753728',.342,.288,coat=.211,var=.189,sc=11)
 shade2=mat('軒裏の梁','382621',.611,.076,var=.19,sc=9)
 for sg in [-1,1]:
  def q(u,t,h=0):return V((u,sg*d*t/2,rise*(1-t)+h))
  v=[q(-w*.5,0),q(w*.5,0),q(w*.5,1),q(-w*.5,1)]
  g.face(v,k)
  g.face([p-V((0,0,.184))for p in v],wood)
  g.cube((0,sg*d*.5,-.097),(w+.101,.118,.217),frame)
  g.cube((0,sg*(d*.5+.027),-.129),(w+.131,.108,.036),iv if kind%3==0 else wood)
  g.rod(q(-w/2,1,-.154),q(w/2,1,-.154),.056,zinc,8)
  for i in [-1,1]:
   x=i*w*.5
   g.face([q(x,0),q(x,1),q(x,0,-rise)],walls(kind))
   g.beam(q(x,0,-.114),q(x,1,-.114),.117,.313,frame)
   g.beam(q(x+i*.069,0,-.132),q(x+i*.069,1,-.132),.067,.134,iv)
   g.cube((x,0,-.084),(.172,d,.162),frame)
   for b in np.arange(-.37,.38,.127):
    if abs(b)<.011:continue
    g.cube((x+i*.042,b,rise*.421),(.084,.059,.266),frame)
  for i,x in enumerate(np.linspace(-w*.494,w*.494,max(12,int(w/.207)))):
   g.rod(q(x,0,.028),q(x,1,.028),.046,k,7)
   if detail:
    g.rod(q(x,1,.009),q(x,1+.153/d,.009),.076,k,10)
    g.rod(q(x,1+.153/d,.009),q(x,1+.176/d,.009),.048,tile2,8)
    if i%2==0:g.beam(q(x,.713,-.209),q(x,.985,-.209),.077,.093,shade2)
  for a in np.linspace(0,1,max(6,int(d/.595))):g.rod(q(-w*.496,a),q(w*.496,a),.018,k,5)
 g.cube((0,0,rise+.086),(w+.26,.253,.173),k)
 g.rod((-w*.5-.143,0,rise+.194),(w*.5+.143,0,rise+.194),.125,k,10)
 for sg in [-1,1]:
  g.cyl(sg*w*.501,0,rise+.029,rise+.336,.124,k,9,.133)
  g.ball((sg*w*.5,0,rise+.342),.123,k,7,5)
 g.finish('瓦と雨樋',o)
 return o
def cooler(g,x,y,z,width=.74,h=.51,high=True):
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g.cube((x,y,z),(width,.315,h),iv)
 for j in [-1,1]:
  g.cube((x+width*j*.328,y,z-h*.5-.063),(.078,.392,.108),zinc)
  g.cube((x+width*j*.328,y+.173,z-.088),(.081,.061,h+.114),steel)
 dx=x-width*.145
 g.rod((dx,y-.16,z),(dx,y-.179,z),h*.42,shade,17)
 if high:
  for i in range(5):
   a=i*tau/5.
   g.rod((dx,y-.18,z),(dx+h*.294*cos(a),y-.18,z+h*.294*sin(a)),.027,stone,6,.055)
  for j in range(6):
   r=(.17+.051*j)*h
   g.path([(dx+cos(a)*r,y-.199,z+sin(a)*r)for a in np.arange(20)*tau/20],.0053,zinc,4,True)
  for a in np.arange(8)*pi/4:g.rod((dx,y-.206,z),(dx+.416*h*cos(a),y-.206,z+.416*h*sin(a)),.0064,zinc,4)
 g.rod((dx,y-.199,z),(dx,y-.213,z),.061,zinc,12)
 for i in range(8):
  g.cube((x+width*.31,y-.163,z+.077-i*.027),(.16,.013,.014),stone)
 g.cube((x+width*.317,y-.166,z+.17),(.133,.013,.043),tile)
 g.path([(x+width*.468,y,z+.072),(x+width*.577,y,z+.141),(x+width*.62,y+.004,z+.047),(x+width*.604,y+.101,z-.233),(x+width*.53,y+.191,z-.291)],.021,iv,7)
def balcony(g,x,y,z,w=3.042,d=.751,high=1):
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g.cube((x,y-d*.5,z),(w,d,.134),stone)
 for side in [-1,1]:
  for u in [0,-d]:g.cyl(x+side*w*.49,y+u,z,z+.972,.032,frame,7)
  g.rod((x+side*w*.489,y-d,z+.958),(x+side*w*.489,y,z+.958),.031,steel,7)
  g.beam((x+side*w*.373,y,z-.561),(x+side*w*.373,y-d*.873,z-.031),.061,.065,zinc)
  for u in range(1,5):g.cyl(x+side*w*.489,y-d*u/5,z,z+.948,.013,frame,5)
 for a in [.232,.879,.959]:g.cube((x,y-d,z+a),(w,.046,.047),frame if a<.938 else steel)
 for i,dx in enumerate(np.linspace(-w*.491,w*.491,max(8,int(w/.141)))):
  g.cube((x+dx,y-d,z+.499),(.042 if i%6==0 else .022,.031,.921),frame)
 if high:
  g.cube((x,y-d*.49,z+.078),(w-.081,d-.044,.045),tile)
def panes(par,p,w=1.84,h=1.341,idx=0,lit=True,rail=False,openbars=False,awning=True,quality=1):
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g=Geo();o=empty('窓明かり',par,p)
 k=tint(idx) if lit else dark
 r=random.Random(idx*43+115);trim=frame if idx%2 else wood
 g.cube((0,-.042,0),(w+.176,.176,h+.119),shade)
 g.cube((0,-.134,0),(w,.021,h),k)
 for sd in [-1,1]:
  g.cube((sd*(w*.5+.013),-.172,0),(.072,.082,h+.124),trim)
  g.cube((0,-.164,sd*h*.5),(w+.211,.083,.061),trim)
  if idx%5==1:
   for j in range(8):g.cube((sd*(w*.5+.118+j*.062),-.107,0),(.058,.082,h+.177),trim)
  g.cube((sd*.025,-.151,0),(.042,.076,h),trim)
  if quality and lit and idx%3!=1:
   # alternating sheer curtains cover parts of the window
   q=mat('窓の布 '+str(idx%5),['aa6331','704531','ad7f63','8c837c','eee2c9'][idx%5],.612,.012,.217,['f4924b','b87447','ffd796','c4e1ff','f8b975'][idx%5])
   for i in range(9):
    def v(a,b):
     dx=w*(.493-.134*a+.036*sin(b*pi)) if idx%2 else w*(.493-.116*a-.082*b)
     return (sd*dx,-.171-.012*sin(tau*4*a+.7*b),(b-.5)*h)
    for t in range(3):g.face([v(i/9,t/3),v(i/9,(t+1)/3),v((i+1)/9,(t+1)/3),v((i+1)/9,t/3)],q)
 if idx%3==1 or openbars:
  for i in np.linspace(-w/2,w/2,max(5,int(w/.273))):g.cube((i,-.161,0),(.024,.023,h),trim)
  for t in np.linspace(-.37,.37,4):g.cube((0,-.176,t*h),(w,.023,.018),trim)
 elif idx%4==1 or idx%4==2:
  for t in range(10 if idx%4==1 else 5):g.cube((0,-.154,h*.446-.046*t),(w,.012,.032),stone)
 else:g.cube((0,-.151,h*.211),(w,.029,.019),trim)
 if awning:
  g.cube((0,-.22,h*.5+.194),(w+.456,.553,.076),tile2,rot=M.Rotation(.146,3,'X'))
  g.cube((0,-.488,h*.5+.139),(w+.456,.053,.093),trim)
 if rail:balcony(g,0,-.183,-.5*h-.226,w+.239,.519,quality)
 g.finish('建具・格子・雨戸',o)
 return o


def planters(par,pos,count=3,az=0,scale=1,j=0):
 o=empty('路地の植木鉢',par,pos,az,scale)
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g=Geo();r=random.Random(714+j)
 colours=[mat('庭木 '+c,c,.554,.029) for c in ['4c5817','37602c','6a762c','204d32','3f722e','7a893a','517f2d','698b49']]
 pink=mat('小さな花','e0959d',.587)
 for i in range(count):
  x=(i-(count-1)*.5)*.422
  h=r.uniform(.17,.287);d=r.uniform(.111,.188)
  k=r.choice([terra,stone,iv,frame])
  g.lathe((x,0,0),[(0,.718*d),(h*.862,.916*d),(.88*h,d),(.99*h,d),(h,.912*d)],k,12)
  g.cyl(x,0,h*.927,h*.938,d*.93,wood,11)
  v0=V((x,0,h*.928));a0=r.uniform(.134,.431)
  for b in range(8):
   t=b*tau/8.
   v1=v0+V((cos(t)*r.uniform(.02,.142),sin(t)*r.uniform(.02,.132),r.uniform(.116,a0+.167)))
   g.rod(v0,v1,.00557,colours[1],5,.00217)
   for j1 in range(8):
    q=v0.lerp(v1,.223+j1*.111)
    a=t+j1*2.351;u=V((cos(a),sin(a),r.uniform(-.24,.68)))*r.uniform(.067,.179)
    v=V((-sin(a),cos(a),0))*r.uniform(.016,.061)
    c=q+u*.49+V((0,0,.014))
    km=colours[(b+j1*3)%8]
    g.face([q,c+v,q+u,c],km);g.face([q,c,q+u,c-v],km)
   if b%3==1 and i%2==0:
    g.ball(v1,.027,pink,7,4)
 g.finish('鉢とツツジ',o);return o
def bicycle(par,p,az=0,scale=1.,idx=1):
 o=empty('実用自転車',par,p,az,scale);g=Geo()
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 paint=mat('自転車 '+str(idx%5),['9e2a11','263b4b','939493','2a5138','c8ad87'][idx%5],.284,.56,coat=.382)
 def circle(x,y,z,r,th,c):
  g.path([(x+r*cos(a),y,z+r*sin(a))for a in np.arange(31)*tau/31],th,c,6,True)
 for x in [-.542,.546]:
  circle(x,0,.343,.318,.022,cable)
  circle(x,0,.343,.294,.011,steel)
  for j in range(28):
   a=j*tau/28
   g.rod((x,(-1 if j%2 else 1)*.04,.343),(x+.293*cos(a),0,.343+.293*sin(a)),.0028,zinc,4)
  g.rod((x,-.062,.343),(x,.062,.343),.0314,steel,9)
  g.path([(x+.347*cos(a),0,.343+.347*sin(a))for a in np.linspace(.18,pi-.177,15)],.021,paint,6)
 for side in [-1,1]:
  y=.048*side
  for a,b,rad0,k in [((-.542,y,.343),(-.146,y,.319),.013,paint),((-.542,y,.343),(-.249,.022*side,.768),.011,paint),((.546,y,.343),(.404,y*.555,.729),.015,paint),((.546,y,.343),(.599,side*.11,.801),.009,steel)]:
   g.rod(a,b,rad0,k,7)
 g.rod((-.146,0,.312),(-.27,0,.891),.024,paint,10)
 g.rod((-.267,0,.771),(-.296,0,.947),.017,zinc,9)
 g.ball((-.28,0,.933),(.133,.088,.038),frame,11,5)
 g.rod((-.146,0,.319),(.416,0,.77),.029,paint,9)
 if idx%2==0:g.rod((-.218,0,.758),(.389,0,.792),.023,paint,8)
 else:g.path([(-.217,0,.646),(-.172,0,.571),(-.073,0,.561),(.371,0,.834)],.017,paint,9)
 g.rod((.435,0,.636),(.348,0,1.054),.022,paint,9)
 g.rod((.348,0,1.054),(.323,0,1.123),.013,steel,8)
 g.cube((-.338,-.061,.343),(.441,.044,.131),paint)
 circle(-.131,-.081,.324,.092,.014,zinc)
 for side in [-1,1]:
  p=(.184,.269*side,1.117)
  g.path([(.323,0,1.123),(.31,.169*side,1.086),(.289,.209*side,1.117),p],.013,steel)
  g.rod(p,(.292,.221*side,1.117),.0199,cable)
  q=(-.129+side*.097,side*.102,.326+side*.092)
  g.rod((-.136,side*.093,.323),q,.0128,zinc)
  g.cube(q,(.066,.103,.033),cable)
  g.rod((-.542,side*.032,.343),(-.699,side*.101,.029),.008,zinc,6)
  g.rod((-.546,side*.056,.356),(-.489,side*.079,.71),.008,zinc,6)
 for y in np.arange(-.082,.094,.039):g.rod((-.731,y,.711),(-.366,y,.711),.009,steel,5)
 g.cube((-.729,0,.593),(.037,.063,.076),red)
 g.rod((.546,0,.768),(.738,0,.762),.042,zinc,9)
 g.rod((.738,0,.762),(.75,0,.762),.043,iv,9)
 for t in np.arange(5)/4:
  rv=.116+.036*t
  g.path([(.59+rv*i,1.2*rv*j,.792+.229*t)for i,j in [(-1,-1),(-1,1),(1,1),(1,-1)]],.005 if t<1 else .011,steel,5,True)
 for s1 in [-1,1]:
  for a in np.linspace(-1,1,8):
   for i,j in [(s1,a),(a,s1)]:g.rod((.59+.116*i,.14*j,.792),(.59+.152*i,.182*j,1.02),.0033,steel,4)
 g.finish('前かごと荷台',o)
 return o
def numberplate(par,p,j):
 names=['浅野','木下','大山','小野寺','佐藤','宮田','木村','山田','渡辺','矢野','青木','清水','佐々木','田中','藤井','森']
 label(par,p,.149,.262,names[j%len(names)],'1c1817','e3d6b6','fude',True,.17,'5a4636',sw=.012)
def entry(par,p,w,j,close=True,lit=True):
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 o=empty('格子戸と玄関',par,p);g=Geo()
 g.cube((0,-.091,.165),(w+.18,.954,.332),stone)
 g.cube((0,-.568,.083),(w+.084,.463,.161),stone)
 k=tint(j+3) if lit else dark
 g.cube((0,-.061,1.329),(w+.094,.131,2.347),frame)
 for sd in [-1,1]:
  x=sd*(w/4)
  g.cube((x,-.132,1.436),(w*.431,.044,1.714),k)
  for a in np.linspace(-.201,.201,6):g.cube((x+a*w,-.164,1.404),(.027,.038,1.846),wood)
  for a in [.459,.607,1.709,2.195]:g.cube((x,-.17,a),(w*.467,.044,.064),wood)
  g.rod((sd*.062,-.216,.927),(sd*.062,-.216,1.267),.019,zinc,7)
  g.cube((sd*(w/2+.063),-.182,1.29),(.11,.159,2.466),frame)
 g.cube((0,-.262,2.563),(w+.386,.992,.122),tile2)
 g.cube((0,-.361,2.432),(.451,.236,.092),fluo if j%4==1 else amber)
 g.cube((w/2+.318,-.122,1.369),(.368,.273,.287),red if j%3!=0 else steel)
 g.cube((w/2+.318,-.27,1.403),(.318,.03,.034),shade)
 g.cube((w/2+.318,-.285,1.434),(.332,.047,.029),zinc)
 g.cube((w/2+.318,-.269,1.281),(.123,.016,.037),iv)
 g.cube((w/2+.214,-.158,1.779),(.173,.066,.293),wood)
 if close:
  numberplate(o,(w/2+.214,-.193,1.779),j)
  light('玄関灯','POINT',(0,-.568,2.249),'ffd197' if j%4!=1 else 'accdfe',27.47 if lit else 12.61,.211,par=o)
 g.finish('表札とポスト',o,.006 if close else 0);return o
def fence(par,p,az,width=3.42,h=1.14,j=0):
 o=empty('ブロック塀',par,p,az)
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g=Geo();g.cube((0,0,h*.476),(width,.117,h*.948),tile2)
 n=int(width/.428);m=round(h/.21)
 for i in range(m):
  for v in range(n):
   x=(v+.5-n*.5)*width/n;z=h*(i+.5)/m
   g.cube((x,0,z),(width/n-.008,.154,h/m-.006),stone)
   if i==m-2 and v%3==1:
    for sgn in [-1,1]:g.cube((x+.071*sgn,-.081,z),(.086,.012,.107),shade,rot=M.Rotation(pi*.25,3,'Y'))
 g.cube((0,.0,h),(width+.076,.24,.062),zinc)
 g.finish('塀の目地',o)
 return o
def house(par,p,az,w=6.392,d=7.212,idx=0,detail=1):
 o=empty('家並み・'+str(idx),par,p,az)
 g=Geo();wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 r=random.Random(293+idx*7);u=r.uniform;W=w*.5
 high=r.choice([2,2,2,2,3])if idx%5 else 2
 color=walls(idx);upper=walls(idx+3)if idx%3 else color
 for j in range(high):
  h=2.843*j
  g.cube((0,d*.5,h+1.429),(w,d,2.857),color if j<1 else upper)
  g.cube((0,d*.5,h+.104),(w+.077,d+.121,.234),stone if j==0 else frame)
  if idx%3==2 or j==0 and idx%3==0:
   for v in range(14):
    g.cube((0,-.042,h+.258+v*.178),(w,.086,.163),wood if idx%3==2 else color)
  if j==0:
   entry(o,(-W*.552,-.073,.0),min(1.456,w*.227),idx,detail,idx%4!=0)
   panes(o,(W*.421,-.089,1.566),w*.351,1.21,idx*4+1,r.random()<.788,False,False,True,detail)
  else:
   for side in [-1,1]:
    panes(o,(W*.468*side,-.063,h+1.416),w*r.uniform(.293,.361),1.511 if idx%2 else 1.677,idx*5+j+side,r.random()<.789,side==1 and idx%2==1,False,idx%2==0,detail)
   if idx%2==0:
    balcony(g,W*.129,-.068,h+.264,w*.708,.741)
    if detail:
     for i in range(3):
      planters(o,(.94-i*.631,-.485,h+.392),1,0,.78,i)
  if detail:
   for sd in [-1,1]:
    for n in range(2):
     a=empty('側面',o,(sd*W,d*(.274+n*.471),h+1.431),sd*pi/2)
     panes(a,(0,.0,.0),1.378,1.16,idx*2+j+n,r.random()<.672,False,False,False,0)
 for sg in [-1,1]:
  x=sg*(W-.138)
  g.cyl(x,-.163,.049,2.849*high+.131,.049,zinc if idx%2 else frame,7)
  for z in np.arange(.342,high*2.834,1.597):g.cyl(x,-.163,z,z+.057,.069,frame,7)
  g.path([(x,-.163,2.846*high-.418),(x,-.49,2.846*high-.063),(x,-.643,2.846*high+.044)],.057,frame,7)
 z=2.843*high
 if idx%7==3:
  g.cube((0,d*.504,z),(w+.479,d+.546,.213),stone)
  for x in np.linspace(-W,W,16):g.cyl(x,-.11,z,z+.883,.024,steel,6)
  g.cube((0,-.11,z+.883),(w,.064,.075),frame)
  g.cube((.744,2.717,z+1.119),(2.177,2.726,2.228),color)
 else:
  rot=idx%2
  roof(o,(0,d*.5,z+.114),d+1.27 if rot else w+.927,w+.927 if rot else d+1.27,u(1.21,1.857),idx,rot*pi/2,detail)
 if detail:
  aerial(g,W*.372,d*.3,z+1.211,u(1.12,2.571))
  cooler(g,W*.647,-.32,.484,.872,.61)
  if idx%2:cooler(g,-W*.579,-.29,2.967,.722,.457)
  if idx%3!=1:
   planters(o,(W*.231,-.699,0),3,0,1.281,idx)
  if idx%3==1:bicycle(o,(W*.418,-.898,.017),r.uniform(-.291,.192),.963,idx)
  if idx%5==1 or idx%5==3:
   fence(o,(W*.42,-1.776,0),.0,w*.547,1.032,idx)
   shrubs(o,(W*.462,-1.313,0),(2.981,.885,1.547),idx%3,0,'azalea')
  if idx%3==2:tree(o,(W*.69,-1.14,.0),.723,idx*1.43,'green',idx%3,1)
 g.finish('外壁・庇・室外機',o)
 return o


def pole(par,p,j,az=0,h=10.27,illuminate=True):
 o=empty('電信柱と街灯',par,p,az);g=Geo()
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 g.cyl(0,0,-.081,h,.167,stone,16,.0961)
 striped=mat('安全帯の反射材','dfac30',.541,.28,.037,'ffbd25')
 for n in range(8):
  g.cyl(0,0,.632+n*.104,.632+(n+1)*.104,.17,cable if n%2 else striped,14)
 for n in range(17):
  a=(-1)**n
  g.rod((.0,.0,1.964+n*.407),(.288*a,.0,1.964+n*.407),.0182,steel,6)
 for t,w in [(h-.424,2.15),(h-1.711,1.393),(h-3.614,1.),(h-4.399,1.106)]:
  g.cube((0,.111,t), (w,.169,.113),steel)
  g.cyl(0,0,t-.134,t+.137,.15,frame,12)
  for x in [-w*.438,0,w*.438]:
   g.cyl(x,.117,t,t+.241,.033,cable,7)
   for q in range(3):g.cyl(x,.117,t+.071*q+.063,t+.071*q+.13,.095,iv,9,.066)
   if x:g.beam((0,0,t-.866),(x,.11,t-.041),.049,.049,steel)
 # Pole-mounted transformers, ceramic ends and service drops
 if j%3!=2:
  for dx in [-.327,.339]:
   g.cyl(dx,.224,h-3.255,h-2.382,.246,zinc,14)
   for h0 in [h-3.252,h-3.137,h-2.536,h-2.422]:g.cyl(dx,.224,h0,h0+.042,.279,steel,14)
   for q in range(2):
    v=dx+.22*(q-.5)
    g.cyl(v,.211,h-2.353,h-2.141,.072,iv,7)
    g.path([(v,.21,h-2.132),(v,.154,h-1.944),(2*dx,.12,h-1.499),(2*dx,.113,h-.365)],.018,cable,6)
 g.cube((-.061,.222,4.352),(.272,.172,.516),zinc)
 g.path([(0,.211,4.683),(.321,.14,5.184),(.176,.12,5.447),(.02,.12,h-4.451)],.023,cable,7)
 for i in range(4):g.cyl(0,0,2.113+i*.65,2.152+i*.65,.167,steel,10)
 if illuminate:
  g.rod((0,0,4.086),(-1.039,0,4.783),.048,zinc,8)
  g.rod((0,0,4.644),(-.809,0,4.629),.024,zinc,7)
  for z1,sz,k in [(4.815,(1.025,.252,.127),steel),(4.743,(.972,.243,.061),shade),(4.689,(.89,.183,.077),amber if j%4 else fluo)]:g.cube((-1.342,0,z1),sz,k)
  l=light('路地の常夜灯','AREA',(-1.289,.0,4.577),'ffd391' if j%4 else 'abcfff',81.452,.783,(-1.556,1.037,.0),o)
  l.data.shape='RECTANGLE';l.data.size_y=.198
 g.finish('街灯とトランス',o)
 if j<10:label(o,(0,-.155,2.161),.298,.936,['芝公園','桜坂','芝二丁目','麻布台','東麻布'][j%5],'f6efe0','25544f','lit',True,.084,'f0e8cc')
 return o
def wires(par,pts,sd,seed=0,home=False):
 g=Geo();wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 r=random.Random(341+seed)
 for i in range(len(pts)-1):
  x,y,z=pts[i];xx,yy,zz=pts[i+1]
  wlist=[(-.872,.21,.87,.012),(.0,.21,.793,.012),(.917,.21,.717,.012),(-.572,1.512,.937,.014),(.596,1.512,1.019,.014),(.0,3.421,1.039,.032),(.391,3.43,.873,.016),(-.372,3.391,1.231,.015),(-.46,4.21,.628,.022),(.439,4.174,.832,.018),(.123,4.21,.685,.017)]
  for dx,dz,sag,th in wlist:
   if home and dz>3.8:continue
   g.path([(lerp(x,xx,t)+dx+.052*sin(pi*t),lerp(y,yy,t)+.136,lerp(z,zz,t)-dz-sag*t*(1-t)*4) for t in np.linspace(0,1,22)],th,cable,5)
  if not home:
   for k in range(3):
    end=V((x+sd*r.uniform(2.83,6.83),y+r.uniform(2.411,14.461),r.uniform(3.78,5.563)))
    g.path([V((x,.131+y,z-4.324)).lerp(end,t)-V((0,0,.533*sin(pi*t)))for t in np.linspace(0,1,14)],.009,cable,4)
 g.finish('弛みのある架空線',par)
def vending(par,p,az=0):
 o=empty('飲料自動販売機',par,p,az);g=Geo()
 wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 enamel=mat('自販機・赤','a7100a',.362,.373,.187,'ea0903',coat=.23)
 g.cube((0,.199,.966),(1.17,.705,1.843),enamel)
 g.cube((0,-.162,1.401),(1.106,.046,.913),fluo)
 g.cube((0,-.221,.358),(.872,.096,.254),frame)
 g.cube((0,-.274,.332),(.733,.028,.123),shade)
 g.cube((.361,-.2,.759),(.278,.063,.314),steel)
 g.cube((.357,-.245,.809),(.221,.027,.093),shade)
 g.cube((.357,-.261,.805),(.141,.021,.032),amber)
 g.rod((.391,-.226,.678),(.391,-.267,.678),.042,shade,9)
 g.cube((-.147,-.214,.783),(.638,.019,.117),iv)
 colors=['c31a16','172d69','fdf5e2','3a7a31','d27a15','6d2a23','0e6571','252021']
 for i in range(3):
  z=1.025+.269*i
  g.cube((0,-.245,z),(1.036,.11,.05),zinc)
  for j in range(10):
   x=(j-4.5)*.1016
   k=colors[(j//2+i*3)%len(colors)]
   m=mat('缶・'+k,k,.244,.183,.362,k)
   g.cyl(x,-.244,z+.024,z+.19,.035,m,12)
   for h in [.029,.185]:g.cyl(x,-.244,z+h,z+h+.009,.036,steel,10)
   g.cube((x,-.28,z+.128),(.033,.006,.059),iv if j%4 else enamel)
   g.cube((x,-.303,z),(.057,.018,.022),amber if i==0 else fluo)
 g.finish('缶飲料とボタン',o,.0042)
 label(o,(-.145,-.226,.783),.613,.103,'つめた〜い','114469','f2eac6','round',False,1.026)
 label(o,(0,-.168,1.836),.93,.082,'東京サイダー','f5f0e3','a21c13','heavy',emit=1.133)
 light('自販機の白い光','AREA',(0,-.437,1.416),'b5eaff',11.63,.894,(0,-2.11,.713),o)
 return o
def citylights(par,seed=6,dist=89,n=40,gap=True,scale=1,spread=1):
 # Far dwellings, independent bay windows and irregularly lit high-rises.
 r=random.Random(3198+seed)
 g=Geo();wood,frame,zinc,stone,iv,red,tile,tile2,amber,fluo,shade,cable,steel,terra,dark=palette()
 k=[mat('遠い影 '+c,c,.692,.138) for c in ['26323e','222431','343442','434548','2d323c','545058']]
 colours=[tint(i)for i in range(13)]+[dark]*11
 beacon=mat('屋上の赤灯','cd1713',.368,.07,5.23,'ff1708')
 for j in range(n):
  w=r.uniform(8.321,26.425)*scale
  x=r.uniform(-1.07,1.07)*dist*spread;y=dist*r.uniform(.977,1.893)
  d=r.uniform(9.932,19.35)*scale
  floors=r.randrange(4,19)if r.random()>.161 else r.randrange(18,32)
  if gap and abs(x-.0)<y*.224:floors=min(floors,int(y*.0376/scale)+1)
  h=floors*3.23*scale
  g.cube((x,y,h*.5),(w,d,h),r.choice(k))
  g.cube((x,y,h-.208),(w+.362,d+.351,.439),tile)
  g.cube((x,y,h+1.287),(w*.456,d*.41,3.043),r.choice(k))
  if h>34:
   for sg in [-1,1]:
    g.ball((x+sg*w*.417,y-d*.464,h+.431),.153*scale,beacon,7,4)
   g.cyl(x,y,h+2,h+6,.077,steel,6)
  step=w/int(w/(scale*r.uniform(2.014,3.881)));wt=r.uniform(.47,.841)*step
  for level in range(floors):
   z0=(level+.491)*3.23*scale
   for dx in np.arange(-w/2+step*.5,w/2,step):
    cc=r.choice(colours)
    g.cube((x+dx,y-d*.5-.065,z0),(wt,.138,1.75*scale),cc)
   if j%3==0:g.cube((x,y-d*.5-.26,z0-1.06),(w+.182,.664,.321),r.choice(k))
 g.finish('遠景のマンションと街の窓',par)

