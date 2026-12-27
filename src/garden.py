"""Wind-shaped deciduous trees. Geometry is instanced per tree, including twigs."""
from kino import *
templates={}
def petals(c,rose=False,index=0):
 ks=[]
 for i,v in enumerate(c):
  k=mat(('花'if rose else '緑葉')+'・'+v,v,.53,.055)
  if i==0 or i>0:
   nt=mats[k].node_tree;out=nt.nodes.get('Material Output');out.location=(820,415)
   if len(nt.nodes)<4:
    tr=node(nt,'ShaderNodeBsdfTranslucent',96,617);tr.inputs['Color'].default_value=rgba(v)
    f=node(nt,'ShaderNodeMixShader',551,437);f.inputs[0].default_value=.315 if rose else .252
    conn(nt,pbr(k),0,f,1);conn(nt,tr,0,f,2);conn(nt,f,0,out,0)
  ks.append(k)
 return ks
def treeform(j,kind,quality=1):
 rd=random.Random(9801+394*j+(9 if kind=='sakura' else 0))
 R=rd.uniform;g=Geo()
 rose=kind=='sakura';con=kind=='shrub'
 bark=mat('樹皮 · 焦茶' if not rose else '桜の樹皮','473934' if rose else '4d4734',.76,var=.59,bump=.042,sc=7)
 branch=mat('枝先','554432',.68,var=.39,bump=.011,sc=15)
 f0=rd.uniform(0,pi)
 def axis(a):return V((cos(a),sin(a),0))
 # Different age and growth patterns; in metres
 height=R(6.2,7.45) if not con else 1.75
 tilt=R(-.63,.63)
 def trunk(t):return V((.21*sin(t*6+f0)+tilt*t,.23*sin(t*3.8),t*height))
 for i in range(13):
  t=i/13;u=(i+1)/13
  g.rod(trunk(t),trunk(u),.245*((1-t)**1.14)+.028,bark,11,.245*((1-u)**1.14)+.028,True,True)
  if i in [3,5,7,9,11]:g.ball(trunk(t),.253*((1-t)**1.14)+.026,bark,7,4)
 for i in range(7):
  u=axis(f0+i*tau/7)
  g.rod(trunk(.164),trunk(0)+u*R(.68,1.1)+V((0,0,-.14)),.168,bark,8,.078)
 clusters=[]
 n=16 if not con else 7
 for i in range(n):
  t=.23+(i/n)*.695
  ang=f0+i*2.39996+R(-.42,.42)
  radius=sqrt(1-(t-.38)**2*1.9)*R(2.18,3.733)
  if con:radius*=.34
  root=trunk(t);tip=root+axis(ang)*radius+V((0,0,R(1.25,3.19)*(1-.53*t)))
  if rose:tip.z-=.29
  knee=root.lerp(tip,.33)+V((R(-.3,.3),R(-.3,.3),R(-.4,.5)))
  last=root.lerp(tip,.66)+V((R(-.21,.21),R(-.21,.21),R(-.31,.31)))
  scale=1-t*.71
  for z,(p,q) in enumerate([(root,knee),(knee,last),(last,tip)]):
   g.rod(p,q,scale*[.133,.091,.065][z],bark,7,scale*[.093,.064,.038][z],smo=True)
  for l in range(5):
   p=knee if l==0 else last if l in (1,2) else tip
   dir=ang+(-1 if l%2 else 1)*R(.35,1.83)
   a=p+axis(dir)*R(.19,1.08)+V((0,0,R(.19,1.21)))
   g.rod(p,a,.039*scale,branch,6,.021*scale)
   for k in range(4 if quality else 2):
    q=a+axis(dir+R(-2.43,2.43))*R(.24,.92)+V((0,0,R(-.43,.82)))
    g.rod(a,q,.019*scale,branch,5,.006)
    mid=a.lerp(q,.42)
    if quality:
     for t0 in (-1,1):
      bb=mid+axis(dir+R(.51,1.97)*t0)*R(.25,.54)+V((0,0,R(-.04,.42)))
      g.rod(mid,bb,.011*scale,branch,4,.003)
    clusters.append((q.x,q.y,q.z,R(.51,.94)))
 g.finish('桜の樹幹' if rose else '広葉樹の枝')
 wood=bpy.context.scene.objects[-1]
 gen=np.random.default_rng(42+j+quality*71)
 c=np.array(clusters);n=int(len(c)*(116 if quality==2 else 60 if quality==1 else 21))
 order=gen.integers(0,len(c),n)
 r=c[order,3];offset=gen.normal(0,1,(n,3));offset/=np.linalg.norm(offset,axis=1)[:,None]
 rf=gen.uniform(.16,1.0,n)**.62
 pos=c[order,:3]+offset*(rf*r)[:,None]*[1.,1.,.68]
 dim=.099 if quality==2 else .139 if quality==1 else .223
 if rose:dim*=.85
 w=gen.uniform(.66,1.21,n)*dim
 d=gen.uniform(.62,1.31,n)*dim
 az=gen.uniform(0,tau,n);tilt=gen.uniform(-1.29,1.29,n)
 a=np.stack([np.cos(az)*np.cos(tilt),np.sin(az)*np.cos(tilt),np.sin(tilt)],axis=1)*d[:,None]
 b=np.stack([-np.sin(az),np.cos(az),gen.uniform(-.62,.62,n)],axis=1)*w[:,None]*.622
 if rose:
  coords=[(-.95,0),(-.41,-.92),(.44,-1),(.98,-.31),(.82,.7),(.01,1.16),(-.82,.77)]
  leaves=petals(['e9a7ad','ffdad9','f7c7d7','f5ddd7','fff6f2','d78c9b'],True)
 else:
  coords=[(-1,0),(.08,-.9),(1,0),(-.08,1)] if quality<2 else [(-1,0),(-.34,-.76),(.19,-.96),(1,0),(.32,.83),(-.24,.79)]
  leaves=petals([['3d4d19','54642a','78813a','7e933d','63742c','455522'],['324718','334122','4f681d','788032','899942','616a28'],['30451a','3e5434','648444','75904b','92a453','365732']][j%3])
 vs=np.stack([pos+t*a+u*b for t,u in coords],axis=1)
 fs=np.arange(n*len(coords)).reshape(n,-1)
 ix=gen.choice(6,n,p=[.12,.25,.25,.2,.1,.08])
 ob=prepared_mesh('桜花' if rose else '木の葉',vs.reshape(-1,3),fs,leaves,ix)
 return wood,ob

def tree(par,p,scale=1.,az=0,kind='green',j=0,quality=1):
 seed=(kind,j,quality)
 group=empty('桜' if kind=='sakura' else '街路樹',par,p,az,scale)
 if seed not in templates:
  ob=treeform(j,kind,quality)
  for o in ob:o.parent=group
  templates[seed]=ob
 else:
  for o in templates[seed]:duplicate(o,o.name,group)
 return group
def shrubs(par,p,size=(2,1,1),j=1,az=0,kind='green'):
 # ground-cover cluster, leaves and blooms
 tag=('h',kind,j)
 if tag in templates:
  ob=duplicate(templates[tag],'生垣',par,p,az)
 else:
  gen=np.random.default_rng(236+j)
  n=2800
  pos=gen.uniform(-1,1,(n,3));pos=pos[np.sum(pos**2,axis=1)<1]*[.549,.553,.617]+[0,0,.398]
  pos=pos[pos[:,2]>.003];n=len(pos)
  a=gen.normal(0,1,(n,3));b=gen.normal(0,1,(n,3));a/=np.maximum(np.linalg.norm(a,axis=1,keepdims=True),.01);b/=np.maximum(np.linalg.norm(b,axis=1,keepdims=True),.01)
  vs=np.stack([pos+a*.068,pos+b*.064,pos-a*.074,pos-b*.044],axis=1)
  vs0=np.vstack([vs.reshape(-1,3)])
  leaves=petals(['253419','27391f','475b21','557027','78933c','b7374a'if kind=='azalea'else'44602a'])
  ix=gen.choice(6,n,p=[.17,.18,.24,.18,.15,.08])
  ob=prepared_mesh('植込み',vs0,np.arange(n*4).reshape(n,-1),leaves,ix,par=par)
  ob.location=p;ob.rotation_euler.z=az;templates[tag]=ob
 ob.scale=size;return ob

