"""Lattice towers, built member by member. Local components in metres."""
from kino import *
def stree(par=None,pos=(0,0,0),night=False,scale=1):
 root=empty('押上 | TOKYO SKYTREE · 634 m',par,pos,rad(13),scale)
 metal=mat('Skytree / Pearl','dee1df',.32,.31,.34 if night else 0,'879fea')
 white=mat('Skytree / pearl cap','e6e7e2',.3,.34,.7 if night else 0,'c1e2ff')
 gl=mat('Skytree / silver reflective glass','37506b',.154,.67,.52 if night else 0,'ffbc76',.52)
 indigo=mat('Skytree / dark seam','24313f',.38,.35)
 blue=mat('Skytree / 淡青','5786ab',.19,.4,3.4 if night else 0,'52ceff')
 lt=mat('Skytree / warm lip','a08c7a',.39,.5,3.3 if night else 0,'ffc479')
 red=mat('Beacon red','bb261b',.25,.16,8 if night else 1.2,'ff260a')
 g=Geo()
 # Core, lift tracks and the bowed, triangular skirt transitioning to a circle.
 g.cyl(0,0,0,376,4.17,metal,40)
 for i in range(6):
  t=tau*i/6+pi/6
  g.cube((5.6*cos(t),5.6*sin(t),162),(2.95,3.25,324),gl if i%2==0 else metal,t)
  g.cyl(7.26*cos(t),7.26*sin(t),0,319,.36,indigo,8)
 g.finish('心柱 · core and lift tracks',root)
 g=Geo()
 def sec(z,i):
  a=i%12;j=a//4;f=a/4-j;b=tau*j/3+pi/2
  ca=V((cos(b),sin(b),0));cb=V((cos(b+tau/3),sin(b+tau/3),0))
  u=ca.lerp(cb,f);o=V((cos(b+tau/3*f),sin(b+tau/3*f),0))
  u=u*39.26;u=u.lerp(o*17.2,min(1,(z/315)**.83));u.z=z
  return u
 tiers=[0,9,18,27,36,45,54,63,72,81,90,99,108,117,126,135,144,153,162,171,180,189,198,207,216,225,234,243,252,261,270,279,288,297,306,315,324]
 for j,(a,b) in enumerate(zip(tiers,tiers[1:])):
  for i in range(12):
   p,q,r,t=sec(a,i),sec(a,i+1),sec(b,i+1),sec(b,i)
   radius=lerp(1.1 if i%4==0 else .63,.47,a/326)
   g.rod(p,t,radius,white if i%4==0 else metal,10,cap=False)
   g.rod(p,q,.295,metal,7,cap=False)
   g.rod(p,r,.335 if a<170 else .268,metal,7,cap=False)
   g.rod(q,t,.335 if a<170 else .268,metal,7,cap=False)
   if i%4==0:
    for d in [-1,1]:
     p2=sec(a,i+d);t2=sec(b,i+d)
     g.rod(mix(p,p2,.20),mix(t,t2,.20),.42,metal,6,cap=False)
     g.rod(mix(p,p2,.20),mix(p,t,.55),.23,metal,6)
     g.rod(mix(t,t2,.20),mix(p,t,.55),.23,metal,6)
    if night:g.rod(p*1.027,t*1.027,.24,blue,6)
   if j%5==0:
    g.rod(p, V((0,0,a))+(p-V((0,0,a)))*.24,.21,metal,6,cap=False)
   if j%8==4 and i%4==0:g.ball(p+V((0,0,.8)),.67,red,7,4)
   if j%13==8 and i%2==0:g.rod(p*.997,p*1.003,.8,metal,9)
 g.finish('三角形から円へ · tubular trusses',root)
 g=Geo()
 for i in range(3):
  a=sec(0,i*4)
  g.cyl(a.x,a.y,0,7.4,3.1,metal,9,2.5)
 for j in (75,100,125,150,175,200,250,305):
  g.cyl(0,0,j-2.1,j,12 if j!=305 else 17.6,indigo,36)
  g.cyl(0,0,j,j+.9,12.35 if j!=305 else 17.95,metal,36)
 g.cyl(0,0,310,450,9.2,metal,60,7.5)
 for i in range(24):
  a=tau*i/24
  p=lambda r,h:(r*cos(a),r*sin(a),h)
  q=lambda r,h:(r*cos(a+tau/24),r*sin(a+tau/24),h)
  g.rod(p(13.7,350),p(10.6,445),.36,metal,8)
  for j in range(12):
   r=13.7-3.1*j/12;z=350+8*j
   g.rod(p(r,z),q(r-.25,z+8),.19,white,6)
   g.rod(q(r,z),p(r-.25,z+8),.19,white,6)
 for z in [357,361,369,381,393,405,417,426]:
  r=13.88-(z-350)/30
  g.cyl(0,0,z-.54,z+.54,r,blue if z==361 else white,48)
 # Lower and upper observation decks with individual facets, trim, glazing and guards.
 for z,r,h,sm in [(350,31.9,1,False),(450,20.85,.73,True)]:
  low=z-28*h
  if sm:low=429
  g.lathe((0,0,low),[(0,r*.55),(h*2,r*.69),(h*8,r*.76),(h*12,r*.81),(h*14,r*.84),(h*27,r*.974),(h*28,r),(h*29,r),(h*31,r*.992),(h*32,r*.87),(h*33,r*.46)],white,96)
  g.lathe((0,0,low),[(h*12.1,r*.832),(h*25.5,r*.976),(h*26.9,r*.993)],gl,96)
  for i in range(96):
   a=tau*i/96
   f=lambda rr,hh:(cos(a)*rr*r,sin(a)*rr*r,low+hh*h)
   g.rod(f(.833,12.1),f(.994,26.9),.135,metal,5)
   if night and i%3==0:g.rod(f(.928,20.3),f(.959,23.45),.255,lt,6)
   if i%24==0:g.ball(f(.999,30.2),.68,red,7,5)
  for d,rr in [(10,.807),(12.4,.844),(16.2,.888),(20.3,.931),(21.4,.944),(26.4,.994),(27.5,1.001),(30,1.01)]:
   g.cyl(0,0,low+h*d,low+h*(d+(.88 if d==20.3 else .48)),r*rr,lt if d in (10,27.5) else blue if d==30 else indigo if d==26.4 else white,96)
  g.cyl(0,0,low+h*32,low+h*32.7,r*.89,indigo,80)
  g.torus((0,0,low+h*32.76),r*.87,.20,metal,80,6)
  for i in range(28):
   a=i*tau/28
   g.cube((r*.66*cos(a),r*.66*sin(a),low+h*33),(2*h,2.8*h,1.8*h),metal,a)
 # Ascending Tembo Galleria wrap
 helix=[((21.6-.7*j/170)*cos(j*tau/128),(21.6-.7*j/170)*sin(j*tau/128),438+11*j/170) for j in range(171)]
 g.path(helix,1.6,gl,10);g.path([(x,y,z+1.25) for x,y,z in helix],.45,white,8)
 g.finish('天望デッキ 350 m · 天望回廊 450 m',root)
 g=Geo()
 for z,h,r0,r1 in [(452,12,12.7,12.2),(464,15,10.8,10.5),(479,19,9.4,8.76),(498,6,8.85,7.82),(504,9,6.05,5.04),(513,7,5.0,3.48),(520,12,3.28,3.15),(532,5,3.13,2.87),(537,82,2.62,2.13),(619,13,1.48,1.14),(632,2,.92,.1)]:
  g.cyl(0,0,z,z+h,r0*.82,indigo if z<520 else white,36,r1*.82)
  g.cyl(0,0,z-.6,z+.5,r0*1.08,lt if z in (479,504,532,619) else metal,36)
  for i in range(16 if z<520 else 8):
   a=tau*i/(16 if z<520 else 8)
   g.rod((cos(a)*r0,sin(a)*r0,z),(cos(a)*r1,sin(a)*r1,z+h),.23,white,5)
  for j in range(1,int(h/2)+1):
   r=lerp(r0,r1,j*2/h)
   g.cyl(0,0,z+j*2,z+j*2+.36,r,indigo if z>=520 and j%4==0 else metal,24)
 for z in (465,497,520,562,600,634):
  g.ball((0,0,z),1.4 if z==634 else 1.0,red)
 g.finish('Gain tower · antenna array',root)
 return root
def tokyo_tower(par=None,pos=(0,0,0),night=False,scale=1):
 root=empty('芝公園 | 東京タワー · 333 m',par,pos,rad(14.5),scale)
 red=mat('International orange','eb451c',.4,.22,2.0 if night else 0,'ff6c22')
 white=mat('Aviation white','f4eee5',.39,.22,1.5 if night else 0,'ffac4a')
 dark=mat('Tower / grey fascia','26323b',.32,.35)
 amber=mat('Tower / horizon lights','ffc77c',.33,.2,5 if night else .2)
 black=mat('Tower / vents','142633',.24,.6)
 gl=mat('Tower / deck glazing','3a5268',.16,.63,.36 if night else 0,'ffc182',.6)
 beacon=mat('TT strobe','fd4523',.3,.2,10 if night else .6,'ff1808')
 zinc=mat('Fascia','adc2cc',.32,.69)
 g=Geo()
 heights=[0,12,24,36,48,58,68,79,88,99,111,122,134,146,158,168,178,188,198,208,218,228,238,248,255]
 widths=[47.2,40.4,34.8,30.0,26.2,23.7,21.8,19.95,18.2,16.7,15.32,14.04,12.7,11.5,10.3,9.3,8.52,7.76,7.0,6.25,5.7,5.1,4.4,4.25,3.68]
 def ring(j,i,u=0):
  r=widths[j];z=heights[j];t=i*pi/2
  return V((r*cos(t)-u*r*sin(t),r*sin(t)+u*r*cos(t),z))
 def stripe(z):return white if (162<=z<194 or 225<=z<251 or 268<=z<284 or 304<=z<326) else red
 for j,z in enumerate(heights[:-1]):
  col=stripe(z+4);r=widths[j]
  for i in range(4):
   L=lambda f:ring(j,i,f);U=lambda f:ring(j+1,i,f)
   # Main corner box trusses
   c=1-min(.35,6.1/r);d=1-min(.35,6.10/widths[j+1])
   x,y=L(1),U(1)
   g.beam(x,y,.68+r*.028,.68+r*.024,col)
   g.beam(L(c),U(d),.37+r*.011,.43+r*.011,col)
   g.beam(L(-c),U(-d),.37+r*.011,.43+r*.011,col)
   g.beam(L(c),L(1),.32,.32,col);g.beam(L(-c),L(-1),.32,.32,col)
   for h in range(4):
    for sign in (-1,1):
     a=mix(L(sign),U(sign),h/4);b=mix(L(sign*c),U(sign*d),h/4);f=mix(L(sign),U(sign),(h+1)/4);v=mix(L(sign*c),U(sign*d),(h+1)/4)
     g.beam(a,v,.21,.21,col);g.beam(b,f,.21,.21,col);g.beam(a,b,.15,.17,col)
   if z>=48:
    g.beam(L(-1),L(1),.39,.62,col)
    g.beam(L(-c),U(d),.46,.5,col);g.beam(L(c),U(-d),.46,.50,col)
    g.beam(mix(L(-1),U(-1),.5),mix(L(1),U(1),.5),.27,.3,col)
    for fac in (-.5,.5):g.beam(L(fac),U(fac),.21,.24,col)
    for h in [-1,1]:
     g.beam(L(0),mix(L(h*c),U(0),.5),.17,.18,col)
     g.beam(U(0),mix(L(0),U(h*d),.5),.17,.18,col)
    if z<137:
     g.beam(L(0),U(0),.23,.23,col)
     for h in [-1,1]:
      g.beam(mix(L(h*c),U(h*d),.5),L(h*c/2),.17,.17,col)
      g.beam(mix(L(h*c),U(h*d),.5),U(h*d/2),.17,.17,col)
   if z in (68,122,168,218,238) and i%2==0:g.ball(x,.72,beacon)
   if z==0:
    g.cube((x.x,x.y,2.75),(8,8,5.5),zinc)
  if z>=48:g.cube((0,0,z),(r*2,r*2,.36),col) if z in (134,168,208,238) else None
 # Parabolic catenary arches below the deck
 for i in range(4):
  a=i*pi/2
  def arch(t,dh=0):
   z=54-29*abs(t)**2.33+dh;r=np.interp(z,heights,widths)
   return V((r*cos(a)-sin(a)*t*29,r*sin(a)+cos(a)*t*29,z))
  g.path([arch(t) for t in np.linspace(-1,1,47)],.73,red,8)
  g.path([arch(t,2.1) for t in np.linspace(-1,1,47)],.5,red,8)
  g.beam(ring(5,i,-1),ring(5,i,1),.75,1.2,red)
  for m in range(-11,12):
   t=m/12.;q=ring(5,i,m/11)
   g.beam(arch(t,2),q,.24,.28,red)
   if m<11:g.beam(arch(t,2),ring(5,i,(m+1)/11),.19,.18,red)
  g.cube((2.18*cos(a),2.18*sin(a),76),(2.15,4.0,152),red,a)
  g.cube((3.3*cos(a),3.3*sin(a),76),(.3,2.28,152),dark,a)
  for m in range(4,149,3):g.cube((3.5*cos(a),3.5*sin(a),m),(.3,2.25,.22),white,a)
 g.finish('鋼材 · tower legs and crisscross members',root)
 g=Geo()
 g.cube((0,0,9),(59,57,18),zinc)
 for i in range(4):
  a=i*pi/2
  for j in range(4):
   g.cube((30*cos(a),30*sin(a),3+4*j),(3.1,58,2.7),gl,a)
   g.cube((30*cos(a),30*sin(a),4.5+4*j),(3.8,61,.65),white,a)
  for m in range(-12,13):g.cube((31.35*cos(a)-m*2.4*sin(a),31.35*sin(a)+m*2.4*cos(a),9),(1.0,.3,17),zinc,a)
 for i in range(4):
  a=i*pi/2
  for l in (132.5,157):
   for j in range(-3,4):
    g.rod((14*cos(a)-j*2.5*sin(a),14*sin(a)+j*2.5*cos(a),l-4),(14*cos(a)-j*2.5*sin(a),14*sin(a)+j*2.5*cos(a),l),.46,white,6)
 for z,width,h,col in [(130,28,1,red),(134,31,2.7,red),(136,34,1,dark),(137.5,35,1.2,white),(139.5,35.8,3,black),(142.5,37.8,3,gl),(145,39,2.1,white),(146.34,39,.52,red),(149.25,39.6,5.2,gl),(152,40.3,.63,white),(153,41,1.52,red),(154.28,39,1,dark),(155,35.2,.66,zinc)]:
  g.cube((0,0,z),(width,width,h),col)
 for i in range(4):
  a=i*pi/2
  for z,r in [(139,18.01),(143,19.03),(148.8,19.99),(151.15,20.15),(153.27,20.67)]:
   g.cube((r*cos(a),r*sin(a),z),(.23,2*r,.21),amber if z in (151.15,143) else red,a)
  for m in range(-13,14):
   g.cube((19.95*cos(a)-m*1.46*sin(a),19.95*sin(a)+m*1.46*cos(a),149),(.17,.17,5.28),zinc,a)
   g.cube((19.2*cos(a)-m*1.45*sin(a),19.2*sin(a)+m*1.45*cos(a),142.4),(.16,.16,3.38),red,a)
  for m in range(-9,10):
   g.cube((19.65*cos(a)-m*2.09*sin(a),19.65*sin(a)+m*2.09*cos(a),155.52),(.12,.12,2.7),white,a)
  for z in [155,155.6,156.4]:g.cube((19.65*cos(a),19.65*sin(a),z),(.13,39.7,.12),zinc,a)
 g.finish('フットタウン & メインデッキ · 150 m',root)
 g=Geo()
 for z,r,k in [(180,10.0,white),(203,8.4,red),(216,7.1,white),(235,7.12,red),(239,7.8,red),(241,8.4,white)]:
  g.cyl(0,0,z-.5,z+.5,r,k,16)
  g.torus((0,0,z+.98),r,.13,k,24)
 for i in range(12):
  a=tau*i/12
  for z,r,c in [(167,11,white),(197,7.8,red),(231,6.42,red)]:
   g.cyl(cos(a)*r,sin(a)*r,z,z+9,.43,c,7)
 g.lathe((0,0,0),[(241,4.6),(244,7.8),(245,8.8),(245.8,8.8),(249,9.75),(251,9.7),(251.4,9.5),(254,6),(255,4)],white,24)
 g.cyl(0,0,246,250.7,9.1,gl,24,10.05)
 g.cyl(0,0,250.4,251.12,10.2,amber,24)
 for i in range(24):
  a=i*pi/12;g.rod((cos(a)*9.17,sin(a)*9.17,246),(cos(a)*10.12,sin(a)*10.12,250.7),.11,zinc,6)
 for a,b,ra,rb in [(254,267,3.8,3.35),(267,279,3.1,2.65),(279,290,2.63,2.30),(290,303,2.1,1.75),(303,315,1.64,1.42),(315,324,1.25,1.1),(324,332,.96,.58)]:
  c=stripe((a+b)*.5);g.cyl(0,0,a,b,ra*.65,c,12,rb*.65)
  for l in range(8):
   w=l*tau/8;g.rod((cos(w)*ra,sin(w)*ra,a),(cos(w)*rb,sin(w)*rb,b),.16,c,6)
  for l in range(a,b,2):
   r=lerp(ra,rb,(l-a)/(b-a));g.cyl(0,0,l,l+.43,r+.39,c,12)
 g.cyl(0,0,332,333,.42,red,8);g.ball((0,0,333),.89,beacon)
 g.finish('トップデッキ · 250 m + antenna',root)
 return root
def make(name):
 t=name.split('_')[-1]
 if 'pair' in t:
  tokyo_tower(pos=(-172,0,0));stree(pos=(131,0,0))
 else:
  (tokyo_tower if t=='red' else stree)()
 env('dbeaff',.72,'dawn',139);sun(-18,29,4.0,'ffe3bd')
 backdrop('White gallery','e2d9cb')
 cam(100,lambda t:((math.sin(-.48+t)*1520,-math.cos(-.48+t)*1520,510),(0,0,320),33 if 'pair' in name else 34,0))
 s.cycles.samples=12
