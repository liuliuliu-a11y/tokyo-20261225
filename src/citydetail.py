"""Close ground, roads & circulating traffic for the aerial photography unit."""
from kino import *
import pickle, itertools
def neartex(k,zone):
 if not zone or not (W/(zone+'.json')).exists():return
 a,b,c,d=json.loads((W/'bounds.json').read_text());u,v,w,h=json.loads((W/(zone+'.json')).read_text())
 nt=mats[k].node_tree;p=pbr(k)
 initial=p.inputs[0].links[0].from_node;initial.location=(-520,860)
 tc=node(nt,'ShaderNodeTexCoord',-1240,500)
 coords=node(nt,'ShaderNodeVectorMath',-1000,610);coords.operation='MULTIPLY_ADD'
 coords.inputs[1].default_value=((c-a)/(w-u),(d-b)/(h-v),1)
 coords.inputs[2].default_value=((a-u)/(w-u),(b-v)/(h-v),0)
 conn(nt,tc,'UV',coords,0)
 shot=imgtex(nt,W/(zone+'.jpg'),-670,546)
 shot.extension='CLIP';conn(nt,coords,0,shot,0)
 blend=node(nt,'ShaderNodeMixRGB',-240,680);conn(nt,shot,1,blend,0);conn(nt,initial,0,blend,1);conn(nt,shot,0,blend,2)
 conn(nt,blend,0,p,0)

def arterial(pos,rad,night=False,rainbow=False,excludes=()):
 from metropolis import elev
 ways,shores=pickle.load(open(W/'ways.pkl','rb'));r=np.random.default_rng(8881)
 xx,yy=pos
 lam=[];vehicles=[]
 for style,tag,pts in ways:
  if style not in ('trunk','primary','secondary','tertiary','motorway') or len(pts)<2:continue
  mx,my=pts[len(pts)//2]
  d=math.hypot(mx-xx,my-yy)
  if d>rad+470:continue
  if rainbow and -5440<my<-4300 and -1360<mx<200:continue
  if any(math.hypot(mx-a,my-b)<rd for a,b,rd in excludes):continue
  e=np.diff(pts,axis=0);Ls=np.linalg.norm(e,axis=1);L=np.cumsum(Ls);length=L[-1]
  if length<14:continue
  wid={'trunk':5,'motorway':4,'primary':6,'secondary':5,'tertiary':3.5}[style]
  br=(tag=='bridge');lo=(14.35 if style=='motorway' else 7.93) if br else 0
  if night or d<1120:
   x=np.arange(r.uniform(.5,32),length,33. if style!='tertiary' else 54.)
   if len(x):
    i=np.searchsorted(L,x);dir=e[i]/np.maximum(Ls[i,None],.001);side=dir[:,::-1]*[-1,1]
    side*=wid*(1 if r.random()>.5 else -1)
    now=pts[i]+dir*(x-L[i]+Ls[i])[:,None]+side
    lam.extend((a,b,lo,1 if wid>4 else 0) for a,b in now)
  if d>rad*.74 or length<37 or (style=='tertiary' and r.random()>.38):continue
  # Each lane stays on a straight sub-section for the entire brief flyby.
  for li in np.where(Ls>30)[0]:
   ll=Ls[li];u=e[li]/ll;n=np.array([-u[1],u[0]])
   both=style not in ('trunk','motorway')
   for sign in ((1,-1) if both else (1,)):
    if r.random()<.17:continue
    speed=r.uniform(.08,.43) if ll<52 else r.uniform(.23,.54)
    travel=min(.74*ll,speed*200)
    space=r.uniform(14,28)
    for at in np.arange(r.uniform(3.,9.),ll-travel-1.8,space):
     p=pts[li]+n*sign*(.42*wid if both else r.choice([-1.6,1.6]))+u*(at if sign>0 else ll-at)
     moving=(r.random()>.25)
     if np.hypot(p[0]-xx,p[1]-yy)>rad*.8:continue
     vehicles.append([*p,*(u*sign),lo,travel*moving])
 if len(lam):
  glow=mat('水銀灯・琥珀','dbbb88',.3,.1,5.2 if night else 0,'ffb968')
  cool=mat('街路灯・白','e4e2d3',.3,.1,6.3 if night else 0,'d2eeff')
  pole=mat('街路灯・柱','4e565c',.5,.56)
  l=np.array(lam);x,y,lo,kind=l.T;z=np.maximum(elev(x,y)+.14,lo)+(lo>0)*.51
  radius=.26+.2*kind
  h=z+5.25+kind*1.9
  vs=np.array([np.stack([x+radius*i,y+radius*j,h+radius*k],axis=1) for i,j,k in [(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,.7),(0,0,-.6)]]).transpose(1,0,2)
  tri=np.array([(i,(i+1)%4,4) for i in range(4)]+[((i+1)%4,i,5)for i in range(4)])
  f=np.arange(len(l))[:,None,None]*6+tri[None,:,:]
  prepared_mesh('沿道 | lamps',vs.reshape(-1,3),f.reshape(-1,3),[glow,cool],np.repeat(r.random(len(l))>.74,len(tri)))
  g=Geo()
  for t in np.where(np.hypot(x-xx,y-yy)<950)[0]:g.cyl(x[t],y[t],z[t]-2.0,h[t],.095,pole,4)
  g.finish('Poles')
 if not vehicles:return
 vs=np.array(vehicles)
 print('traffic | cars, lamps',len(vs),len(lam))
 x,y,u,v,lo,travel=vs.T
 z=np.maximum(elev(x,y)-.13,lo);zh=np.maximum(elev(x+u*travel,y+v*travel)-.13,lo)
 col=[mat('Traffic '+str(i),c,.27,.42)for i,c in enumerate(['dedad2','c4ae82','393739','8c9ea5','962b1b'])]
 windows=mat('Traffic glass','233243',.21,.55)
 red=mat('Traffic rear','bb1b0a',.21,.22,6.6 if night else 1,'ff2609')
 front=mat('Traffic front','dadad2',.19,.35,9.5 if night else .47,'ffe3b1')
 g=Geo();trav=[];az=np.arctan2(v,u)
 for i in range(len(vs)):
  start=len(g.v)
  g.cube((x[i],y[i],z[i]+.51),(4.68,1.79,.9),col[r.choice(5,p=[.43,.04,.305,.16,.065])],az[i])
  g.cube((x[i]-.22*u[i],y[i]-.22*v[i],z[i]+1.07),(2.42,1.64,.67),windows,az[i])
  if night:
   for ds,k in ((-1,red),(1,front)):
    g.cube((x[i]+ds*2.28*u[i],y[i]+ds*2.28*v[i],z[i]+.78),(.55,1.6,.49),k,az[i])
  trav.extend([(u[i]*travel[i],v[i]*travel[i],zh[i]-z[i])]*(len(g.v)-start))
 o=g.finish('都内を行くクルマ | traffic')
 o.shape_key_add(name='Basis');sk=o.shape_key_add(name='Along roads')
 sk.data.foreach_set('co',np.ascontiguousarray(np.array(g.v)+np.array(trav),dtype='f').ravel())
 sk.value=0;sk.keyframe_insert('value',frame=0);sk.value=1;sk.keyframe_insert('value',frame=235)
 linear(o.data.shape_keys)

