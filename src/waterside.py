from kino import *
from letter import label
def flight(par,pts,frames,j=0,size=1.):
 """A gull glides between short bursts of wingbeats; primary feathers lag the humerus."""
 o=empty('ユリカモメ',par,scale=size)
 white=mat('白い羽','e4e1da',.46)
 ash=mat('風切羽','8b959e',.57)
 blk=mat('鷗の羽先','252934',.52)
 orange=mat('嘴','ed782c',.4)
 g=Geo()
 g.ball((0,0,0),(.221,.064,.079),white,10,7)
 g.ball((.168,0,.058),(.078,.056,.063),white,10,7)
 g.rod((.218,0,.055),(.307,0,.038),.023,orange,8,.003)
 for sy in (-1,1):
  g.ball((.19,sy*.052,.068),.0091,blk,8,5)
  g.ball((.137,sy*.047,.075),(.014,.009,.016),ash)
  g.face([(-.092,sy*.046,.021),(-.322,sy*.092,.044),(-.332,-sy*.034,.045),(-.177,-sy*.058,.027)],white)
 g.finish('体・嘴',o)
 freq=3.73+j*.127
 for sy in [-1,1]:
  wing=empty('翼・肩',o,(.047,.051*sy,.032))
  lower=empty('翼・手首',wing,(.039,.321*sy,.079))
  def span(par,sec,out):
   g=Geo()
   for i,(a,b) in enumerate(zip(sec,sec[1:])):
    def v(p,t):return V((p[0]-t*p[2],p[1]*sy,p[3]+sin(t*pi)*.023))
    for jn in range(4):
     g.face([v(a,jn/4),v(b,jn/4),v(b,(jn+1)/4),v(a,(jn+1)/4)],(blk if i>=len(sec)-4 and jn>0 else ash if jn<3 else white) if out else (white if jn==3 else ash))
    if out and i>1:
     p,q=v(a,.78),v(b,.78);low=v(a,.98)
     g.face([p,q,low+V((-.034,.052*sy,-.007)),low],blk if i>2 else ash)
   g.finish('羽ばたき',par)
  span(wing,[(.076,0,.209,.006),(.078,.106,.208,.025),(.082,.217,.196,.064),(.06,.265,.192,.077),(.039,.321,.18,.079)],False)
  span(lower,[(0,0,.18,0),(-.007,.068,.165,-.009),(-.039,.127,.131,-.012),(-.107,.185,.097,-.036),(-.156,.223,.077,-.058),(-.218,.279,.038,-.079),(-.267,.305,.002,-.097)],True)
  for f in range(-1,frames+3,2):
   t=f/25;ph=t*tau*freq+j*1.42
   depth=ease(.54+1.65*math.sin(2.1*t+j*3.88))
   wing.rotation_euler.x=sy*(.079+.085*sin(.67*t)+depth*.573*sin(ph))
   lower.rotation_euler.x=sy*(-.16+depth*(.572*sin(ph-1.3)))
   key(wing,'rotation_euler',f);key(lower,'rotation_euler',f)
 a,b,c=[V(q)for q in pts]
 for f in range(-1,frames+4,2):
  t=(f-1)/(frames-1);pos=a*(1-t)**2+2*(1-t)*t*b+t**2*c
  forward=((b-a)*(1-t)+(c-b)*t).normalized()
  pos.z+=.037*cos(f/25*tau*freq+j)
  setpose(o,f,pos,(rad(10)*sin(5*t+.3*j),-forward.z,atan2(forward.y,forward.x)))
 return o

def yukata(par,p0,p1,frames,night=True,scale=1):
 """Low Edo-style dining boat with lanterns. The bow points along +X."""
 a,b=V(p0),V(p1);azi=atan2(b.y-a.y,b.x-a.x)
 move=empty('隅田川を下る',par,a,azi,scale);o=empty('屋形船・夕凪',move)
 for j in [-1,frames+2]:setpose(move,j,mix(a,b,(j-1)/(frames-1)))
 linear(move)
 for j in range(-1,frames+5,3):
  t=j/25
  setpose(o,j,(0,0,.037*sin(t*2.22)),(.014*cos(t*1.94),.007*sin(t*2.01),.0043*cos(t*1.1)))
 metal=mat('舷縁','bbbec4',.3,.8)
 k=mat('船体・白','deddda',.277,.26,coat=.35)
 navy=mat('船体・藍','142841',.24,.32,coat=.51)
 w=mat('屋根','3c483d',.42,.26)
 timber=mat('船内・柱','542915',.514,.08,var=.24,sc=16)
 straw=mat('畳','c6a560',.53)
 glass=mat('障子','f3d895',.4,0,1.29 if night else .17,'ffc972')
 old=mat('提灯の軸','271915',.43,.42)
 red=mat('赤い提灯','e02918',.49,.09,4.87 if night else .32,'ff3012')
 yellow=mat('白提灯','ffdfbe',.49,.09,3.15 if night else .24,'ffbb61')
 blue=mat('舷灯','b0d8d4',.32,.09,5 if night else .41,'84f7fd')
 g=Geo();xs=[-10.9,-10.52,-8.02,5.99,8.27,10.3,11.68];widths=[1.54,2.009,2.158,2.053,1.857,1.17,.144]
 for i,(x,q) in enumerate(zip(xs,xs[1:])):
  def v(i,sd,h):
   return (xs[i]+(.105*h if i==6 else 0),sd*widths[i]*(.814+.132*(h+.37)),h+(0 if i<4 else .096*(i-4)**2))
  for side in [-1,1]:
   last=-1.32
   for z,col in [(.14,navy),(.338,k),(.45,navy),(.957,k),(1,metal)]:
    g.face([v(i,side,last),v(i+1,side,last),v(i+1,side,z),v(i,side,z)],col)
    last=z
   for z in (1,1.38,1.853):g.rod(v(i,side,z),v(i+1,side,z),.037,metal,8)
   g.rod(v(i,side,1),v(i,side,1.853),.035,metal,7)
  g.face([v(i,-1,1),v(i,1,1),v(i+1,1,1),v(i+1,-1,1)],straw)
 g.cube((-10.84,0,.53),(.14,3.23,1.02),navy)
 g.cube((-.825,0,1.31),(16.45,3.715,.62),k)
 g.cube((-.855,0,2.188),(16.31,3.55,1.954),timber)
 for side in (-1,1):
  y=side*1.812
  for l in range(20):
   x=-8.511+l*.805
   g.cube((x,y,2.217),(.739,.041,1.307),glass)
   if l%3:
    for i in [-.173,.173]:g.cube((x+i,y+side*.029,2.214),(.022,.028,1.293),timber)
    for z in (1.82,2.1,2.38,2.661):g.cube((x,y+side*.029,z),(.76,.029,.03),timber)
   g.cube((x+.393,y,2.163),(.081,.096,1.572),k)
  g.cube((-.837,y,1.574),(16.389,.107,.097),timber)
  g.cube((-.837,y,2.862),(16.35,.114,.127),timber)
  g.cube((-.837,side*2.12,2.963),(17.37,.236,.184),navy)
  g.cube((-.837,side*2.132,3.067),(17.47,.2,.049),yellow)
  for j in range(17):
   x=-8.492+j*.956;y2=side*2.185
   g.cyl(x,y2,2.807,2.983,.016,old,6)
   g.ball((x,y2,2.593),(.195,.192,.273),red if j%3 else yellow,12,9)
   for z in [2.349,2.83]:g.cyl(x,y2,z-.038,z+.04,.111,old,10)
   if night and j%3==0:
    light('灯籠','POINT',(x,y2+side*.16,2.421),'ff783c',54,.21,par=o)
  for x in (-8.44,-4.11,.32,4.77,7.3):
   y2=side*2.27
   for z in [.93,.86]:g.rod((x,side*1.74,1.6),(x,y2,z),.014,old,6)
   g.rod((x,y2,.466),(x,y2,1.25),.145,k,10)
  g.rod((-8,side*1.5,4.148),(5.632,side*1.5,4.148),.027,metal)
  for j in range(13):g.cyl(-8+j*1.135,side*1.5,3.36,4.148,.035,metal,8)
 for x in (-9.041,7.286):
  g.cube((x,0,2.458),(.074,3.33,.837),glass)
  for j in [-1,-.5,0,.5,1]:g.cube((x+.042,1.61*j,2.437),(.133,.058,.958),timber)
 g.cube((-.834,0,3.088),(17.661,4.169,.272),w)
 g.cube((-.834,0,3.27),(16.827,3.68,.131),k)
 g.cyl(5.52,0,3.31,5.13,.068,metal)
 g.cyl(5.52,0,5.12,5.334,.098,blue)
 g.finish('船体と提灯',o)
 for side in [-1,1]:
  for x in (6.4,-7.41):label(o,(x,side*1.97,1.334),2.237,.533,'夕 凪 丸','162434','eeeede','fude',emit=.2 if night else .052,az=0 if side<0 else pi)
 foam=mat('水しぶき','aec6c6',.35,.1,.21 if night else .115,'9fcef3')
 g=Geo();rd=random.Random(56)
 for side in [-1,1]:
  for i in range(2700):
   t=rd.random();x=9.1-34*t
   y=(1.734+(1.3+rd.uniform(-1,1))*t+.117*max(0,3-x)+rd.gauss(0,.18+t*.5))*side
   if x<-10 and rd.random()<.5:y*=rd.uniform(.017,.81)
   size=.155*rd.random()*(1.27-t)
   z=.037+rd.uniform(-.029,.055)*(1-t)
   g.face([(x-.165,y,z),(x,y-size*side,z+.037),(x+size*2,y,z),(x+.042,y+size*side,z-.038)],foam)
 g.finish('航跡・白波',move)
 return o

