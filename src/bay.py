"""Water, bridge and skyline. Moving opening and closing shots of Tokyo Bay."""
from kino import *
from rainbow import rb,rainbow,ORIGIN,HEADING,SEA
from metropolis import skyline
from waterside import flight,yukata
def morning(t):
 a=rub(t,.317)
 return rb(894-294*a,-1194+313*a,224-89*a),rb(37-65*a,0,334-258*ease((t-.184)/.801)),31+4.571*a,-1.091*sin(pi*t)
def lights(t):
 a=rub(t,.179)
 return rb(423-360*a,-169+134*a,82+50*a),rb(129-459*a,12+86*a,73+9*a),27.1-2.912*a,2.549*sin(pi*t)
def ending(t):
 a=rub(t,.457);dip=ease((t-.446)/.592)
 return rb(626-13*a,-598-47*a,29.675-25.476*a),rb(-32-21*a,11,62.441-14.971*a-36.*dip),42.1+.731*a,.247*sin(pi*t)
def birds(takes,frames):
 for i,(x0,d,h,k)in enumerate(takes):
  def pos(t):return rb(x0+63*t,d+24*t,h+4*math.sin(pi*t)+2*t)
  flight(None,[pos(j)for j in [0,.5,1]],frames,i,1.105+i*.016)
def harbour(night,frames,kind):
 voyage=[(-174,317,-151,376,.94),(-243,-172,-189,-152,1.015),(117,-312,62,-286,.969),(38,150,59,189,1.12),(-526,-128,-558,-91,.94),(-82,725,-38,668,1.06)]
 if kind=='end':voyage.extend([(266,-409,201,-417,1.211),(456,-449,434,-490,.986)])
 for x,y,u,v,sz in voyage:
  yukata(None,rb(x,y,.016),rb(u,v,.016),frames,night,sz)
def make(name):
 k=name.split('_')[1];night=k!='morning';frames=185 if k=='end' else 175
 if k=='morning':
  env('f2f6ff',.756,'dawn',91)
  sun(91,16.842,7.54,'ffd4a1',.713)
  fog(15500,'b3bfd0',360)
 elif k=='lights':
  env('6d98ec',.093,'dusk',157)
  sun(126,17,.467,'b3bbff',1.337);fog(10200,'35405c',350)
 else:
  env('698df6',.0506,'dusk',192)
  sun(119,21,.331,'bbceff',1.312);fog(11300,'182442',493)
 if 'studio' not in name:skyline(ORIGIN,4720,1473,night=night,cull=lambda x,y,d,z:y<-6650-d,trees=2270 if not night else 1635,detail=True,bridge=True)
 harbourworks(night)
 if night:rooftopmarkers()
 if k=='end':crescent()
 if k=='lights':shibaura()
 rainbow(night,frames,k=='lights')
 harbour(night,frames,k)
 if k=='morning':
  s.render.motion_blur_shutter=.236
  birds([(574,-910,149,1),(578,-914,150,1),(569,-909,150.7,1),(562,-904,152.8,1),(554,-900,151.7,1),(558,-909,151.3,1),(543,-879,148.3,1),(545,-884,148.9,1),(549,-886,148,1)],frames)
 cam(frames,{'morning':morning,'lights':lights,'end':ending}[k],clip=.139 if k!='morning' else .821)
 s.cycles.samples=30 if not night else 35


def harbourworks(night):
 import pickle
 from garden import tree
 from rainbow import colours
 white,wire,truss,cement,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(night)
 # The breakwater polygons around the two eastern bridge caissons sit above water.
 _,shores=pickle.load(open(W/'ways.pkl','rb'))
 g=Geo();r=random.Random(14276)
 rock=mat('台場・積石','504940',.872,.059,bump=.29,sc=.822,var=.631)
 shrub=[mat('台場・林 '+x,x,.858,.06,bump=.253,sc=1.75,var=.421)for x in ['43502c','536137','313e21','282e1b','4f5e33','324334']]
 for k,H in [(30,2.97),(32,3.112),(33,4.173),(34,3.323)]:
  q=shores[k][:-1]
  top=[(x,y,H) for x,y in q];base=[(x,y,.124) for x,y in q]
  g.face(top,rock if k==33 else cement)
  for i in range(len(top)):g.face([base[i-1],base[i],top[i],top[i-1]],rock if k==33 else grey)
  if k==33:
   for p,q1 in zip(top,top[1:]+[top[0]]):
    n=round((V(p)-V(q1)).length/.763)
    for t in np.linspace(0,1,max(2,n)):
     a=mix(p,q1,t)
     g.ball(a+V((r.uniform(-1.,1.),r.uniform(-1.,1.),r.uniform(-2.72,-.71))),r.uniform(.869,2.832),rock,6,4)
   # Hundreds of overlapping crowns with multiple levels of detail and silhouetted fringes.
   for j in range(437):
    a,b=r.sample(top,k=2)
    u=r.uniform(.12,.881);v=r.uniform(.063,.962)
    a=mix(a,b,u);x=-309+(a.x+309)*v**.55;y=-5151+(a.y+5151)*v**.55
    size=r.uniform(1.993,6.719);z=r.uniform(4.281,7.958)+.306*size
    for ix in range(3):
     t=ix*2.111+j;s0=size*r.uniform(.489,.846)
     g.ball((x+cos(t)*size*.68,y+sin(t)*size*.68,z+.61*ix),(s0,s0,s0*1.17),r.choice(shrub),7,5)
    if j%17==0:tree(None,(x,y,4.054),r.uniform(.891,1.365),j,'green',j%3,0)
  elif k==30:
   u,v=q.mean(0)
   for i in range(2):
    g.cyl(u,v+i*12,H,51.91,1.629,cement,9)
  elif k==32:
   for j in range(8):
    x,y=top[j][:2]
    g.cyl(x,y,H,H+1.417,.132,wire,6);g.cyl(x,y,H+1.417,H+1.694,.271,blue,8)
 g.finish('第六台場の森と橋脚基礎')
def rooftopmarkers():
 # Place warning lamps directly on tall roof vertices. Add a few subtly different crown trims.
 g=Geo();r=random.Random(443)
 colours=[mat('航空障害灯 '+c,'b9110c',.258,.11,14.27,c)for c in ('ff1704','ff2812','ff4d25')]
 structure=mat('屋頂設備','3b3e47',.38,.327)
 lighting=[mat('屋上の縁 '+c,'767585',.319,.266,1.381,c)for c in ('92bddd','ffbf77','ffffdb','68beca')]
 used=set()
 for ob in list(s.objects):
  if ob.type!='MESH' or not ob.name.startswith('街区 | '):continue
  v=np.empty(len(ob.data.vertices)*3,'f');ob.data.vertices.foreach_get('co',v)
  v=v.reshape(-1,3);v=v[v[:,2]>77]
  if not len(v):continue
  for i in np.argsort(-v[:,2]):
   x,y,h=v[i];ident=(int(x/61),int(y/61))
   if ident in used:continue
   used.add(ident)
   if y<-5270 or h<99 and r.random()<.44:continue
   g.cyl(x,y,h-.21,h+1.1,.263,structure,5)
   g.ball((x,y,h+1.453),.631,r.choice(colours),8,5)
   if h<92 or r.random()>.45:continue
   u=v[(abs(v[:,2]-h)<.254)&(abs(v[:,0]-x)<57)&(abs(v[:,1]-y)<57)]
   if len(u)<3:continue
   l=u[np.argmax(np.hypot(u[:,0]-x,u[:,1]-y))]
   g.cyl(l[0],l[1],h,h+1.77,.38,r.choice(colours),6)
   if r.random()>.697:
    gap=np.abs(u[:,0]-x)*np.abs(u[:,1]-y);c0=u[gap<.72]
    if len(c0)>1:
     p=c0[np.argmax(np.hypot(c0[:,0]-x,c0[:,1]-y))]
     g.beam((x,y,h+.457),(p[0],p[1],h+.457),.938,.796,r.choice(lighting))
 g.finish('屋上の灯り・遠景')
 # Vary light intensity across neighbourhoods, leaving the windows themselves resolved.
 for j in range(1,8):
  k='街区立面 '+str(j)
  if k not in mats:continue
  nt=mats[k].node_tree;bs=pbr(k)
  a=node(nt,'ShaderNodeTexCoord',-1514,-767)
  noise=node(nt,'ShaderNodeTexNoise',-1185,-687)
  noise.inputs['Scale'].default_value=.0172;noise.inputs['Detail'].default_value=1.2
  conn(nt,a,'Object',noise,0)
  power=node(nt,'ShaderNodeValToRGB',-843,-628);conn(nt,noise,0,power,0)
  el=power.color_ramp.elements;el[0].position=.254;el[0].color=rgba('7a7f98');el[1].position=.738;el[1].color=rgba('fff0dc')
  el2=el.new(.519);el2.color=rgba('c8e6fc'if j%2==1 else'eecfa1')
  op=node(nt,'ShaderNodeVectorMath',-283,-357);op.operation='MULTIPLY'
  nt.links.new(bs.inputs['Emission Color'].links[0].from_socket,op.inputs[0]);conn(nt,power,0,op,1);conn(nt,op,0,bs,'Emission Color')
  bs.inputs['Emission Strength'].default_value*=1.381


def crescent():
 # Close a spring day with a waxing moon, placed far beyond the metropolitan area.
 g=Geo();rng=random.Random(12311)
 light=mat('宵の月','ffefcc',.7,0,32.43,'fff1cc')
 glints=[mat('宵の明星 '+str(i),'acc8ff',.65,.0,z,'dde9ff')for i,z in enumerate([1.42,2.4,4.9])]
 for k in [light]+glints:mats[k].cycles.emission_sampling='NONE'
 def plane(az,ht):
  ca,sa=cos(rad(az)),sin(rad(az));ch,sh=cos(rad(ht)),sin(rad(ht))
  origin=V(rb(620,-629,21))
  return origin+V((ca*ch,sa*ch,sh))*62271,V((sa,-ca,0)),V((-ca*sh,-sa*sh,ch))
 p,u,v=plane(110.764,7.043)
 def pt(dx,dy):
  a=rad(-37.)
  return p+(u*(dx*cos(a)-dy*sin(a))+v*(dx*sin(a)+dy*cos(a)))*587.12
 for j in range(72):
  a=(j/72-.5)*pi;b=((j+1)/72-.5)*pi
  g.face([pt(.447*cos(a),sin(a)),pt(cos(a),sin(a)),pt(cos(b),sin(b)),pt(.447*cos(b),sin(b))],light)
 for j in range(33):
  a=rng.uniform(91,137);h=rng.uniform(3.37,15.47)
  if abs(a-110.764)<1.71 and abs(h-7.043)<1.57:continue
  p,u,v=plane(a,h)
  r=rng.uniform(6.39,12.91);c=rng.choice(glints)
  g.face([p+(u*cos(t*tau/7)+v*sin(t*tau/7))*r for t in range(7)],c)
 ob=g.finish('薄月と星');ob.visible_shadow=False;ob.visible_diffuse=False


def shibaura():
 # A working quay, seen below the descending viaduct.
 from garden import tree
 from rainbow import colours
 from motor import vehicle
 white,wire,truss,cement,road,line,alum,amber,blue,yellow,red,grey,pave,rim=colours(True)
 dock=mat('芝浦埠頭・コンクリート','797f80',.658,.153,bump=.052,sc=.079,var=.44)
 k=[mat('倉庫・塗装'+c,c,.426,.421,bump=.021,sc=1.39,var=.293) for c in ['535966','185477','933321','b6b5aa','344a38','70393b','213844','6f4337','997246']]
 g=Geo();r=random.Random(73164)
 g.cube((-912,-4512,1.571),(88.1,368.,1.96),dock)
 for i,y in enumerate(np.arange(-4788,-3914,33.1)):
  x=-866-(y+4788)*.0073
  g.cube((x,y,2.818),(1.113,31.7,.412),cement)
  g.cyl(x-.169,y,2.1,7.137,.157,truss,7)
  g.cyl(x-.169,y,7.13,7.86,.339,blue if i%3==2 else amber,7)
  for j in range(3):
   g.cyl(x+.957,y+3+j*9,1.272,2.712,.522,road,8)
   g.cyl(x+.957,y+3+j*9,2.711,2.863,.53,yellow,8)
  if i%2==0:
   ld=light('埠頭の灯り','POINT',(x+1.424,y,6.456),'81bafc'if i%3==2 else'ffb365',342.28,1.746)
   g.cyl(x-8.4,y,1.162,20.8,.229,truss,7)
   g.cube((x-8.4,y,20.257),(2.211,2.044,.431),grey)
   g.cube((x-8.4,y,20.021),(1.736,1.872,.26),amber)
   light('作業灯','AREA',(x-8.4,y,19.811),'ffc985',4632.6,5.21,(x-26,y,2.111))
 for j in range(3):
  x=-879.-j*24.
  for n in range(16):
   y0=-4649+18*n
   g.cube((x,y0,2.579),(.164,7.1,.047),line)
 for j in range(7):
  for i in range(8):
   y=-4627+j*21.173;x=-895-i*3.148-(.372*j)
   if r.random()<.212:continue
   for a in range(r.randint(1,3)):
    c=r.choice(k);z=3.847+2.594*a
    g.cube((x,y,z),(2.428,12.046,2.567),c)
    for sg in [-1,1]:
     for v in [-1,1]:g.cube((x+sg*1.162,y+v*5.995,z),(.172,.19,2.621),grey)
     g.cube((x+sg*.619,y-6.057,z),(.112,.141,2.261),wire)
     for n in range(9):
      g.cube((x+sg*1.22,y-5.314+n*1.216,z),(.142,.112,2.354),c)
 for j in range(3):
  for i in range(15):
   if i in (1,9,12)and j==2:continue
   x=-889.31-j*10.442;y=-4469.1+i*3.698
   vehicle(None,(x,y,2.626),pi if j%2 else 0,r.randint(0,28),False,False,detail=0,writing=False)
   g.cube((x,y-1.814,2.578),(6.274,.129,.027),line)
 for j in range(9):
  tree(None,(-938+r.uniform(-9,9),-4791+j*12,.76),1.217+j*.031,j*.822,'green',j%3,0)
 # A utility gantry at the north end of the loading bay.
 for y in [-4633.,-4542.]:
  for sx in [-1,1]:
   for sy in [-1,1]:
    x=-902+sx*18.664;Y=y+sy*3.527
    g.beam((x,Y,2.534),(x-sx*3.772,Y,15.871),1.115,1.127,k[2])
    g.beam((x,Y,2.534),(x,Y,6.423),.272,.276,k[3])
   g.cube((x,y,3.88),(1.431,11.238,1.032),k[0])
  for sy in [-1,1]:
   g.cube((-902,y+sy*3.54,16.296),(36.975,.913,1.248),k[2])
   g.cube((-902,y+sy*3.54,16.94),(36.986,.34,.133),cement)
  g.cube((-904,y,17.682),(6.441,8.732,1.707),k[3]);g.cube((-904,y,18.629),(5.893,8.241,.322),k[6])
  g.cube((-883.589,y-3.56,16.221),(.432,.613,.57),red)
 g.finish('芝浦の荷役ヤード')

