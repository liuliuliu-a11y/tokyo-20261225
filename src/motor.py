"""Period saloons, taxi roof lanterns, felt seats and traffic choreography."""
from kino import *
from letter import printface,ink,label
from electric import smoked
protos={}
def saloon(parent=None,colour='182328',night=False,style=0,taxi=True,detail=1,writing=True):
 # Car in local coordinates, +X forward, left-hand traffic and a right-hand driver.
 o=empty('流しのタクシー' if taxi else '自家用車',parent)
 paint=mat('車色・'+colour,colour,.211,.55,coat=.74)
 glass=smoked('自動車ガラス'+str(night),'40566c' if night else '324455',.43 if night else .64)
 steel=mat('サイドモール','ccd2d4',.164,.94,coat=.31)
 gray=mat('ボンネット材','6e6a68',.38,.64)
 tire=mat('タイヤ','1a1b20',.68,.203)
 black=mat('自動車の黒','0c1016',.31,.32)
 inside=mat('ベロア','604a36'if taxi else '403938',.8)
 cloth=mat('白いハーフカバー','e4dcc6',.69)
 shell=mat('タクシーのバンパー','3e4343',.33,.58)
 beam=mat('ヘッドランプ・乳白','d3dada',.2,.28,13 if night else .213,'ffedbf',coat=.38)
 amber=mat('橙色灯','f48c1e',.21,.28,3.74 if night else .123,'ff8c12',coat=.42)
 red=mat('乗用車テール','b71512',.213,.14,4.3 if night else .092,'ff1a06',coat=.46)
 stripe=mat('ドアストライプ','dfab54' if colour not in ('dc8d2f','f1eada','efbe52')else '226a57',.273,.5)
 green=mat('空車・緑','036d5c',.29,.244,2.213 if night else .293,'32edb5')
 cherry=mat('空車・赤','f43319',.26,.037,4.4 if night else .18,'ff2311')
 sign=mat('行燈の光','fcf1d7',.25,.06,2.2 if night else .21,'ffde90')
 g=Geo()
 # precise coachwork by lofting radiused sections. The recessed wheel wells are cut below the belt line.
 stations=[(-2.315,.738,.354,.829),(-2.295,.803,.327,.874),(-2.106,.859,.311,.889),(-1.57,.867,.293,.914),(-1.19,.87,.268,.921),(.86,.872,.268,.895),(1.518,.868,.316,.831),(1.964,.848,.319,.818),(2.252,.782,.331,.784),(2.301,.7,.354,.73)]
 def sect(x,w,b,t):
  return [(x,v*w,h)for v,h in [(0,.328),(-.796,b),(-.97,b+.066),(-1,b+.212),(-1.005,t-.104),(-.974,t-.038),(-.91,t),(-.702,t+.018),(0,t+.026),(.702,t+.018),(.91,t),(.974,t-.038),(1.005,t-.104),(1,b+.212),(.97,b+.066),(.796,b)]]
 def loft(rings,col,cap=True):
  n=len(rings[0]);p=len(rings)
  fs=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)for i in range(p-1)for j in range(n)]
  if cap:fs+=[tuple(reversed(range(n))),tuple(range((p-1)*n,p*n))]
  g.put([a for q in rings for a in q],fs,col,True)
 loft([sect(*t)for t in stations],paint)
 g.cube((0,0,.39),(3.66,1.52,.31),black)
 # angular cabin plus broad flat roof
 def roofline(x,w,h):
  return [(x,v*w,h+b)for v,b in [(0,-.077),(-.94,-.076),(-1,-.03),(-.97,-.004),(-.83,.013),(0,.023),(.83,.013),(.97,-.004),(1,-.03),(.94,-.076)]]
 top=1.417+(style%3)*.036
 left=-1.039 if style%2==0 else -1.152;right=.515 if style!=3 else .711
 loft([roofline(left,.64,top-.052),roofline(left+.1,.664,top-.014),roofline(-.66,.686,top+.006),roofline(.15,.683,top),roofline(right-.09,.678,top-.009),roofline(right,.662,top-.038)],paint)
 wind=[(right-.048,-.627,top-.045),(1.062,-.773,.89),(1.062,.773,.89),(right-.048,.627,top-.045)]
 back=[(left+.03,.63,top-.044),(-1.632,.752,.91),(-1.632,-.752,.91),(left+.03,-.63,top-.044)]
 if detail:
  for wd in [wind,back]:
   g.face(wd,glass);g.path(wd,.019,black,6,True)
   for p,q in [(wd[0],wd[1]),(wd[2],wd[3])]:g.rod(p,q,.037,paint,9)
  for sd in [-1,1]:
   p=(1.04,.36*sd,.926);u=(1.003,.36*sd-.34,.964)
   g.rod(p,u,.01,black,6);g.rod((1.011,.36*sd-.52,.957),(1.021,.36*sd-.096,.967),.013,tire,6)
 else:g.face(wind,glass);g.face(back,glass)
 # neon reflections, double chrome side trim, rolling wheel faces
 for side in [-1,1]:
  sy=lambda y:side*y
  windows=[(-1.493,left+.136,-.27,-.27),(-.194,-.194,.443,.943)]
  g.face([(-1.64,sy(.727),.887),(left,sy(.654),top-.038),(left+.215,sy(.674),top-.052),(-1.3,sy(.809),.891)],paint)
  for a,b,c,d in windows:
   pts=[(a,sy(.807),.912),(b,sy(.663),top-.064),(c,sy(.669),top-.064),(d,sy(.811),.897)]
   g.face(pts,glass)
   g.path(pts,.022,steel if detail else gray,7,True)
  g.rod((-.226,sy(.811),.884),(-.226,sy(.671),top-.049),.052,paint,8)
  g.rod((.936,sy(.812),.889),(.467,sy(.668),top-.065),.043,paint,8)
  g.path([(-1.517,sy(.806),.922),(-1.01,sy(.786),.928),(.905,sy(.782),.899),(1.073,sy(.777),.89)],.039,paint,7)
  for x,z,w,l,k0 in [(0,.497,.041,4.436,black),(0,.524,.024,4.422,steel),(0,.348,.044,3.981,steel),(-.226,.861,.027,3.267,steel)]:
   g.cube((x,sy(.87),z),(l,.039,w),k0)
  if taxi:
   g.cube((0,sy(.883),.684),(4.212,.016,.067),stripe)
   g.cube((0,sy(.886),.746),(4.203,.016,.014),stripe)
  for x in [-1.235,-.25,.887]:
   g.cube((x,sy(.88),.586),(.012,.024,.546),black)
  for x in (-.931,-.06):
   g.cube((x,sy(.892),.789),(.191,.028,.056),black)
   g.cube((x,sy(.915),.797),(.162,.034,.028),steel)
  # Chrome mirrors, forward fenders, window gutters
  mx=1.772 if style!=2 else 1.16
  g.rod((mx,sy(.741),.814),(mx-.097,sy(.911),1.045),.026,paint,7,.032)
  g.ball((mx-.125,sy(.939),1.032),(.074,.107,.067),paint,9,6)
  g.rod((mx-.185,sy(.949),1.026),(mx-.198,sy(.949),1.026),.063,steel,8)
  for x in [-1.383,1.456]:
   g.rod((x,sy(.762),.336),(x,sy(.899),.336),.374,black,20)
   g.path([(x+.384*cos(a),sy(.907),.311+.378*sin(a)) for a in np.linspace(.073,pi-.073,16)],.023,paint,6)
   g.rod((x,sy(.725),.322),(x,sy(.945),.322),.322,tire,28,smo=True)
   if detail:
    g.rod((x,sy(.926),.322),(x,sy(.951),.322),.218,shell,23)
    g.rod((x,sy(.947),.322),(x,sy(.956),.322),.202,steel,23)
    g.rod((x,sy(.956),.322),(x,sy(.966),.322),.15,gray,16)
    g.rod((x,sy(.966),.322),(x,sy(.976),.322),.065,steel,15)
    if side==1:
     hub=Geo()
     for j in range(14):
      a=j*tau/14
      for sg in [-1,1]:
       hub.rod((.176*cos(a),sg*.956,.176*sin(a)),(.176*cos(a),sg*.963,.176*sin(a)),.018,black,7)
       if j%2==0:hub.rod((.095*cos(a),sg*.966,.095*sin(a)),(.095*cos(a),sg*.968,.095*sin(a)),.016,steel,6)
     hub.finish('回転する車輪',o).location=(x,0,.322)
   else:g.rod((x,sy(.915),.322),(x,sy(.955),.322),.176,steel,14)
  # Front marker and tail clusters
  g.cube((2.276,sy(.572),.609),(.102,.48,.253),steel)
  for u in [.473,.649]:g.cube((2.34,sy(u),.613),(.048,.174,.159),beam)
  g.cube((2.337,sy(.786),.611),(.055,.097,.146),amber)
  g.cube((2.183,sy(.823),.632),(.224,.032,.105),amber)
  g.cube((-2.272,sy(.564),.653),(.147,.486,.221),black)
  for u in (.365,.496,.623,.744):
   g.cube((-2.366,sy(u),.66),(.035,.116,.162),red if u<.7 else amber)
  g.cube((-2.203,sy(.845),.644),(.121,.039,.142),red)
  for x in [-.026,-.785]:
   g.ball((x,sy(.417),1.059),(.162,.192,.122),inside,8,5)
   g.cube((x-.18,sy(.417),1.046),(.177,.51,.279),inside)
   if taxi:g.cube((x-.172,sy(.429),1.182),(.188,.403,.121),cloth)
 for sd in (-1,1):
  x=(2.301 if sd>0 else -2.324)
  g.cube((x,0,.415),(.173,1.684,.167),shell)
  for h in (.347,.504):g.cube((x+.042*sd,0,h),(.137,1.696,.044),steel)
  for d in (-1,1):g.cube((x-.161*sd,.826*d,.417),(.48,.092,.178),shell)
  g.cube((x+.105*sd,0,.392),(.041,.37,.185),green if taxi else cloth)
 g.cube((2.311,0,.638),(.099,.71,.23),black)
 for j in range(7):g.cube((2.362,0,.545+j*.029),(.017,.691,.01),steel)
 for j in range(-4,5):g.cube((2.379,.077*j,.64),(.023,.013,.197),steel)
 g.rod((2.058,0,.851),(2.058,0,.937),.009,steel,6)
 g.cube((-2.336,0,.655),(.035,.552,.09),steel)
 g.ball((.126,-.392,1.08),(.161,.193,.179),black,9,6)
 g.ball((.158,-.418,1.261),(.099,.095,.126),mat('タクシー運転手','bd8863',.65),9,6)
 g.ball((.128,-.419,1.311),(.111,.103,.092),black,9,6)
 if detail>1:
  skin=mat('タクシー運転手','bd8863')
  g.ball((.152,-.411,1.377),(.147,.115,.043),black,14,6)
  g.ball((.215,-.414,1.337),(.113,.106,.013),black,14,4)
  g.ball((.268,-.411,1.352),(.012,.026,.019),stripe,8,5)
  for sd in [-1,1]:
   g.ball((.241,-.417+sd*.036,1.276),(.007,.012,.0052),black,6,3)
   g.rod((.254,-.417+sd*.016,1.293),(.237,-.417+sd*.065,1.29),.006,black,6)
   g.rod((.174,-.4+sd*.164,1.117),(.364,-.4+sd*.131,1.058),.052,black,7,.042)
   g.ball((.384,-.4+sd*.128,1.066),(.051,.046,.041),cloth,8,5)
  g.rod((.239,-.416,1.283),(.268,-.416,1.249),.009,skin,6,.017)
  g.rod((.238,-.437,1.216),(.238,-.398,1.216),.0043,inside,6)
  g.face([(.246,-.462,1.172),(.291,-.408,1.049),(.243,-.344,1.182)],cloth)
  g.rod((.281,-.4,1.144),(.293,-.408,1.038),.019,mat('運転手のネクタイ','731922'))
  g.cube((.774,.0,.936),(.202,1.465,.082),black)
  g.cube((.581,0,.994),(.084,.311,.111),black)
  g.cube((.622,0,.995),(.004,.269,.081),green)
  g.cube((.527,0,1.322),(.038,.236,.077),black)
  g.cube((.549,.0,1.318),(.016,.207,.058),shell)
  g.cyl(.476,0,1.329,1.407,.012,black,7)
  g.path([(.416+.059*sin(t),-.403+.168*cos(t),1.026+.129*sin(t)) for t in np.arange(27)*tau/27],.013,black,6,True)
  for x in [-1.,.38]:
   g.rod((x,-.642,top+.013),(x,.642,top+.013),.006,steel,6)
  if taxi:
   g.cube((.921,.37,1.004),(.041,.296,.127),black)
   g.cube((.949,.372,1.004),(.01,.302,.142),black)
 if taxi:
  g.cube((.138,0,top+.046),(.328,.569,.062),steel)
  g.cube((.138,0,top+.154),(.286,.522,.184),sign)
  g.rod((.017,0,top+.187),(.253,0,top+.187),.115,sign,20)
  g.cube((.106,0,top+.22),(.197,.186,.037),green if style%2 else amber)
  if detail>1:
   for z0,r0 in [(.009,.018),(.062,.011)]:
    g.path([(-.025,-.278,top+z0),(.306,-.278,top+z0),(.306,.278,top+z0),(-.025,.278,top+z0)],r0,steel,9,True)
   for yy in [-.237,.237]:
    g.rod((.276,yy,top+.157),(.285,yy,top+.157),.011,gray,10)
   for j in range(14):
    a=j*pi/14
    g.rod((.013,.114*cos(a),top+.187+.114*sin(a)),(.255,.114*cos(a),top+.187+.114*sin(a)),.00182,cloth,5)
  g.cube((.839,.371,1.004),(.149,.297,.149),black)
  g.cube((.926,.371,1.005),(.017,.28,.103),cherry)
  g.rod((-1.842,.531,.872),(-1.994,.526,1.653),.005,steel,5)
  if detail:
   for sd in (-1,1):
    g.cyl(.146,sd*.274,top+.072,top+.092,.02,amber,8)
    g.rod((-.56,sd*.893,.683),(-.56,sd*.911,.683),.118,cloth,12)
    g.rod((-.56,sd*.913,.684),(-.56,sd*.92,.684),.09,stripe,12)
    g.rod((-.56,sd*.915,.685),(-.56,sd*.924,.685),.054,cloth,12)
  if writing:
   for sd in [-1,1]:
    label(o,(.138,sd*.266,top+.16),.25,.107,'東京','25212c','fff2d0','pop',emit=.881 if night else .12,az=pi if sd>0 else 0)
    label(o,(.352,sd*.896,.587),.596,.106,'東京無線','ffe6a3' if colour in ('182328','183332','1b2030')else '2b2630',None,'lit',emit=.24 if night else .03,az=pi if sd>0 else 0)
   label(o,(-.009,0,top+.16),.396,.129,'TAXI','151c1b','fff5d5','pop',emit=.675 if night else .16,az=-pi/2)
   label(o,(.284,0,top+.16),.42,.129,'TAXI','131916','fff6da','pop',emit=.695 if night else .16,az=pi/2)
   label(o,(.960,.37,1.004),.273,.118,'空車','ff4a20','341317','pop',emit=3 if night else .71,az=pi/2)
 if writing:
  for sd in [-1,1]:
   x=(2.301 if sd>0 else -2.324)
   num=['18-83','51-36','20-55','74-98','35-13','51-62'][style%6]
   label(o,(x+.131*sd,0,.393),.348,.167,num,'e5eee0'if taxi else'20302a','1e493b'if taxi else'eeeaca','heavy',emit=.34 if night else 0,az=sd*pi/2)
 g.finish('車体・座席・フェンダーミラー',o,.0045 if detail>1 else 0)
 return o
colours=['182328','181b26','ecede1','012a24','e8b353','b63c21','f4f0e1','21484a','222127','e6e3dc','602c31','7a7770','17232d','9c9482','142330','cb5422','f1eada']
def vehicle(par,pos,az,index=0,taxi=True,night=False,scale=1.,detail=1,writing=True,paint=None):
 ix=(index%len(colours) if paint is None else paint)
 c=colours[ix]if type(ix)==int else ix
 k=(c,night,taxi,detail,writing)
 if k not in protos:
  ob=saloon(par,c,night,index%4,taxi,detail,writing)
  protos[k]=list(ob.children)
 else:
  ob=empty('タクシー' if taxi else 'セダン',par)
  for o in protos[k]:
   f=duplicate(o,o.name,ob,o.location)
   f.rotation_euler=o.rotation_euler
 ob.location=pos;ob.scale=(scale,)*3;ob.rotation_euler.z=az
 return ob
def drive(par,p1,p2,frames=150,index=0,taxi=True,night=False,lit=False,writing=False,detail=1,angle=None):
 d=V(p2)-V(p1);az=angle if angle!=None else atan2(d.y,d.x)
 o=vehicle(par,p1,az,index,taxi,night,detail=detail,writing=writing)
 if d.length>.05:
  for hub in o.children:
   if hub.name.startswith('回転する車輪'):
    hub.rotation_euler.y=0;key(hub,'rotation_euler',1)
    hub.rotation_euler.y=d.length/.322;key(hub,'rotation_euler',frames);linear(hub)
  setpose(o,0,V(p1)-d/(frames-1));setpose(o,frames+1,V(p2)+d/(frames-1));linear(o)
 if lit and night:
  ld=light('ヘッドライト','AREA',(2.51,0,.628),'ffe4b3',59,.442,(7.6,0,.03),o)
  ld.data.shape='RECTANGLE';ld.data.size_y=.26;ld.data.spread=rad(46)
  ld=light('尾灯','AREA',(-2.588,0,.656),'ff2508',13,.592,(-3.82,0,.056),o)
 return o
def make(name):
 night=name.endswith('n')
 env('f6f2e1' if not night else '849fd3',.236 if night else .679,'dusk'if night else'dawn',45)
 sun(270,24,5.7 if not night else .31)
 backdrop('路面','393a3c')
 for x in range(-2,3):
  v=vehicle(None,(0,4*x,0),-.21,x,True,night,detail=2 if x==0 else 1,writing=True,paint='142330' if x==0 else None)
 if night:
  light('City','AREA',(4,-5,7),'ffd7ab',560,8,(0,0,0));light('City','AREA',(0,4,4),'9bd7ff',320,6,(0,0,0))
 cam(100,lambda t:((6*cos((.2+t*.65)*pi),-6*sin((.2+t*.65)*pi),1.295+t*.672),(0,0,.765),40))

