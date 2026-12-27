"""Hand-modelled double-curved petals, veining, stamens and falling blossoms."""
from kino import *
def paper():
 from garden import petals
 ks=petals(['c93a5b','e96e86','f2a3ac','fabecd','ffdae1','ffe0e9','fff0f2','fff3f4'],True)
 return ks
def petal(g,o,rot,length,shade=0,flop=.1,detail=1):
 ks=paper()
 w=length*.457;ns=10 if detail else 6;ms=12 if detail else 6
 def p(t,v):
  l=length*(t-.141*t**6*exp(-(v**2)*124)-.188*t**5*abs(v)**3)
  x=w*v*(.127*(1-t)+sin(pi*(t*.831+.007))**.748)
  y=-length*(.407*t-.281*t**3+flop*t**2+.131*v**2*(.35+.65*t)+.026*t*sin(v*9.033+t*5.2)+.032*t*cos(5.824*v))
  return V(o)+rot@V((x,y,l))
 for j in range(ns):
  a=j/ns;b=(j+1)/ns
  for h in range(ms):
   c=2*h/ms-1;d=2*(h+1)/ms-1
   q=min(7,max(0,int(2.047*shade+5.241*a**.542+1.156*abs(c)**2+.292*sin(2*h))))
   g.put([p(a,c),p(a,d),p(b,d),p(b,c)],[(0,1,2,3)],ks[q],True)
 if detail:
  for v in (-.58,0,.58):
   for j in range(5):
    a=j/8+.051;b=(j+1)/8+.051
    va=.86*a*v;vb=.86*b*v
    g.rod(p(a,va),p(b,vb),length*.0049*(1-a),ks[max(1,int((a+.06)*5))],4,length*.0045*(1-b))
def bloom(g,pos,rot,r,open=1,detail=1):
 stem=mat('桜・がく','843339',.672)
 calyx=mat('桜・花床','b02742',.642)
 pollen=mat('桜・花粉','f8cc6c',.48,.035,.103)
 strand=mat('桜・花糸','fff2e2',.533)
 style=mat('桜・花柱','e4be74',.576)
 ks=paper()
 def q(x,y,z):return V(pos)+rot@V((x*r,y*r,z*r))
 g.rod(q(0,.41,0),q(0,.069,0),r*.084,stem,8,r*.214)
 g.ball(q(0,.047,0),(.228*r,.154*r,.235*r),calyx,10,6)
 if not open:
  g.rod(q(0,.087,0),q(0,-.446,0),.186*r,ks[1],9,r*.33)
  g.ball(q(0,-.396,0),.329*r,ks[2],9,6)
  return
 off=uni(0,1.46)
 for t in range(5):
  a=t*tau/5+off
  s=rot@M.Rotation(a,3,'Y')@M.Rotation(uni(-.144,.216),3,'X')@M.Rotation(uni(-.131,.214),3,'Z')
  ctr=V(pos)+s@V((0,-.021*r,.062*r))
  petal(g,ctr,s,r*uni(.938,1.063),uni(0,.561),uni(.014,.325),detail)
  g.rod(q(.13*sin(a),.247,.13*cos(a)),q(.54*sin(a),.096,.54*cos(a)),r*.072,stem,5,r*.016)
 for i in range(24 if detail else 11):
  a=i*2.398;d=uni(.12,.372);h=uni(.342,.547)
  x=sin(a);z=cos(a);base=q(x*.123,0,z*.123);p=q(d*x,-h,d*z);m=q(d*x*.893,-h*.614,d*z*.846)
  g.rod(base,m,r*.0091,strand,5,r*.0064);g.rod(m,p,r*.0066,strand,5,r*.0053)
  g.ball(p,(r*.017,r*.021,r*.025),pollen,6,4)
 g.rod(q(0,0,0),q(0,-.55,0),r*.02,style,6,r*.013)
 g.ball(q(0,-.55,0),r*.031,style,6,4)
def twig(par,xyz,az=0,scale=1,frames=100,detail=1):
 g=Geo();o=empty('桜・一枝',par,xyz,az,scale)
 bark=mat('桜・枝の皮','473032',.64,var=.65,bump=.003,sc=933)
 stem=mat('桜・細い花柄','804233',.531,.052,bump=.0004,sc=283)
 bud=mat('桜・序','6c2033',.477,.084)
 sprout=mat('桜・若葉','949043',.546,.044)
 nodes=[(-.639,.205,.286),(-.392,.118,.178),(-.241,.132,.092),(-.178,.094,.108),(-.083,.058,.064),(-.019,.031,.053),(.041,.016,.047),(.098,.02,.054)]
 for i,(p,q) in enumerate(zip(nodes,nodes[1:])):
  b=.012*(.754**i)
  g.rod(p,q,b,bark,10,b*.751)
  g.ball(p,b*1.124,bark,8,4)
 groups=[(2,(-.232,.07,.014)),(3,(-.119,.052,.037)),(4,(-.076,.074,.091)),(5,(-.039,.017,.007)),(6,(.006,.018,.032)),(7,(.081,.017,.027)),(5,(.031,.081,.066)),(4,(-.053,.041,.047))]
 for index,(i,p) in enumerate(groups):
  p=V(p);g.rod(nodes[i],p,.00131,stem,7,.00091)
  g.ball(p,.002914,bud,8,5)
  for t in range(4 if detail else 3):
   a=t*tau/4+.724*index;d=uni(.013,.029)
   q=p+V((sin(a)*d,uni(-.034,.004),cos(a)*d-.012))
   if index==4 and t==0:q=V((0,0,0))
   rot=M.Rotation(uni(-.762,.786),3,'Z')@M.Rotation(uni(-.68,.642),3,'X')
   if index==4 and t==0:rot=M.Rotation(.142,3,'X')
   end=q+rot@V((0,.0064,0));mid=p.lerp(end,.436)+V((0,0,.005))
   g.rod(p,mid,.00063,stem,5,.00051);g.rod(mid,end,.00051,stem,5,.00036)
   bloom(g,q,rot,uni(.0149,.0224),t!=3 or index%3==2,detail)
  if i%3==0:
   for q in [-1,1]:
    g.face([p,p+V((.00774*q,.009,.004)),p+V((.02015*q,.021,.023)),p+V((.0027*q,.006,.0134))],sprout)
 g.finish('花弁と蘂',o)
 for j in range(-5,frames+11,5):
  t=j/25;w=cos(t*4.3+az)
  setpose(o,j,(xyz[0]+.0034*w*scale,xyz[1]+.0032*sin(t*3.161+az)*scale,xyz[2]+scale*(.0024*w+.0047*sin(t*2.222+az))),(rad(1.786)*sin(t*3.611),.0312*w,az+.0224*sin(t*2.362)))
 return o

def scatter(par,center,box,n,frames=100,velocity=(.714,.214,-.732),scale=1):
 shapes=[]
 seed=random.Random(5701)
 for i in range(n):
  if i<5:
   g=Geo();petal(g,(0,0,0),M.Identity(3),.023,uni(.13,.32),uni(.09,.24),i<2)
   p=g.finish('ひらり',par);shapes.append(p)
  else:p=duplicate(shapes[i%5],'はらり',par)
  p.scale=(seed.uniform(.804,1.224)*scale,)*3
  a,b,c=[seed.uniform(-pi,pi)for _ in range(3)]
  v=V(velocity)*seed.uniform(.665,1.21);v.x+=seed.uniform(-.227,.219)
  ori=V(center)+V([seed.uniform(-1,1)*u for u in box])
  for j in range(-4,frames+10,5):
   t=j/25.;theta=3.2*t+a;phi=4.167*t+b
   loc=ori+v*(t-frames/50)+V((.126*sin(theta),.067*cos(phi),.084*sin(phi-.421)))
   setpose(p,j,loc,(t*3.14+a,theta*.656+b,phi+c))
  linear(p)

