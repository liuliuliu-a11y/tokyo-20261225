"""Shot-local assembly of Tokyo. Metric +Z, river and coastline from OpenStreetMap."""
from kino import *
from towers import stree,tokyo_tower
import pickle, itertools
from collections import defaultdict
catalog=json.loads((W/'catalog.json').read_text())
bounds=json.loads((W/'bounds.json').read_text())
heights=np.load(W/'heights.npy')
def elev(x,y):
 a,b,c,d=bounds
 h,w=heights.shape
 return heights[np.clip(np.round((d-y)/(d-b)*(h-1)).astype(int),0,h-1),np.clip(np.round((x-a)/(c-a)*(w-1)).astype(int),0,w-1)]
def xyuv(pts):
 a,b,c,d=bounds;return (pts[...,:2]-np.array([a,b],dtype='f'))/np.array([c-a,d-b],dtype='f')
def surface(typename,k,night,detail=False):
 nt=mats[k].node_tree;p=pbr(k)
 if typename=='road':
  t=imgtex(nt,W/'streetglow.png',-670,-200)
  tint=node(nt,'ShaderNodeVectorMath',-260,-200);tint.operation='MULTIPLY';tint.inputs[1].default_value=(1,.53,.245)
  conn(nt,t,0,tint,0);conn(nt,tint,0,p,'Emission Color');p.inputs['Emission Strength'].default_value=.29
 if typename=='water':
  co=node(nt,'ShaderNodeTexCoord',-1370,170)
  m=node(nt,'ShaderNodeMapping',-1120,150);m.inputs['Scale'].default_value=(.56,1.8,1.)
  conn(nt,co,'Object',m,0)
  if detail:
   for j in (1,401):
    m.inputs['Location'].default_value=(.004*j,.018*j,0)
    m.inputs['Location'].keyframe_insert('default_value',frame=j)
  pr=None
  for i,(freq,am) in enumerate([(.071,.44),(.45,.077),(1.85,.016)]):
   noise=node(nt,'ShaderNodeTexNoise',-800,-200*i)
   conn(nt,m,0,noise,0)
   noise.inputs['Scale'].default_value=freq;noise.inputs['Detail'].default_value=2.6;noise.inputs['Roughness'].default_value=.57
   b=node(nt,'ShaderNodeBump',-570+170*i,-160*i)
   b.inputs['Strength'].default_value=.42;b.inputs['Distance'].default_value=am*(1.2 if detail else 1)
   conn(nt,noise,0,b,'Height')
   if pr:conn(nt,pr,0,b,'Normal')
   pr=b
  conn(nt,pr,0,p,'Normal')
def sea_mat(night,detail=True):
 key=mat('隅田川 → 東京湾','173845' if not night else '111e32',.115 if detail else .215,.43 if night else .23,coat=.12)
 surface('water',key,night,detail)
 return key
def earth(night=False,detail=False,draft=False,zone=None):
 k=mat('東京都23区 · ortho','878b83',.83,tex=W/'aerial.jpg')
 if night:surface('road',k,True)
 from citydetail import neartex
 neartex(k,zone)
 a,b,c,d=bounds
 # Ground and water follow the original tile system.
 z=heights[::3,::3];h,w=z.shape
 x=np.linspace(a,c,w).astype('f');y=np.linspace(d,b,h).astype('f')
 x,y=np.meshgrid(x,y);v=np.stack([x,y,z-.58],axis=-1).reshape(-1,3)
 i=(np.arange(h-1)[:,None]*w+np.arange(w-1)).ravel();f=np.stack((i,i+w,i+w+1,i+1),axis=1)
 prepared_mesh('東京 · ground',v,f,[k],uv=xyuv(v)[f],smooth=True)
 q=np.load(W/'water.npz');v=q['verts'];f=q['faces']
 # The local water table is intentionally a little above the aerial photograph.
 k=sea_mat(night,detail)
 wv=np.c_[v,np.full(len(v),1.475)]
 prepared_mesh('東京湾と隅田川 · water mesh',wv,f,[k],uv=xyuv(wv)[f])
 mountains(night)
def facades(night):
 keys=[]
 for i in range(7):
  k=mat(f'街区立面 {i+1}','889199',.49 if i<3 else .31,.1 if i<3 else .37,coat=.15,tex=W/f'fa{i}base.png')
  nt=mats[k].node_tree;p=pbr(k)
  if night:
   t=imgtex(nt,W/f'fa{i}light.png',-520,-260)
   conn(nt,t,0,p,'Emission Color')
   p.inputs['Emission Strength'].default_value=(.64 if i<3 else 1.22)
   mats[k].cycles.emission_sampling='NONE'
  keys.append(k)
 keys.append(mat('屋上 / aerial roofs','737476',.77,tex=W/'aerial.jpg'))
 for i,c in enumerate(('999086','73777a','6d777e','8a8782','666664')):keys.append(mat('屋上 / '+str(i),c,.69))
 return keys
def buildings(pos=(0,0),far=4700,near=1450,night=False,cull=None,photo=True,holes=[],draft=False):
 keys=facades(night)
 index=[];uvs=[];verts=[];faces=[];tex=[];count=0;nv=0;ntri=0
 def create(textures,parts):
  nonlocal uvs,index,verts,faces,tex,nv
  if len(verts)==0:return
  v=np.vstack(verts);f=np.vstack(faces);idx=np.concatenate(index)
  group=keys.copy()
  if textures:
   from math import ceil
   T=len(textures);m=ceil(sqrt(T));ts=1024
   from os.path import basename
   # Cache combined atlases externally. The original is kept editable.
   import subprocess
   import hashlib
   tlist=[Path(x).name for x in textures]
   sha=hashlib.sha1(('|'.join(tlist)+':1024').encode()).hexdigest()[:15]
   atlas=W/'atlases'/(sha+'.jpg')
   if not atlas.exists():
    atlas.parent.mkdir(exist_ok=True)
    spec=atlas.with_suffix('.json');spec.write_text(json.dumps(tlist))
    subprocess.run([r'C:/Program Files/Python314/python.exe',str(P/'src'/'atlas.py'),str(spec),str(ts)],check=True)
   kind='東京 · PLATEAU / '+sha
   mat(kind,'aeaeae',.53,.105,tex=atlas)
   group.append(kind)
   for i,arr in enumerate(uvs):
    itex=parts[i]
    if itex<0:continue
    mask=index[i]==len(keys)
    arr[mask,0::1,0]=(arr[mask,0::1,0].clip(.001,.999)+itex%m)/m
    arr[mask,0::1,1]=(arr[mask,0::1,1].clip(.001,.999)+m-1-itex//m)/m
  ob=prepared_mesh('街区 | '+str(len(bpy.data.meshes)),v,f,group,idx,np.vstack(uvs))
  ob.data.polygons.foreach_set('use_smooth',np.zeros(len(f),dtype=bool))
  ob.data.update()
  uvs=[];index=[];verts=[];faces=[];tex=[];nv=0
 filt=[]
 for nm,a,b,c,d,z in catalog:
  cx=(a+c)*.5;cy=(b+d)*.5
  dist=math.hypot(cx-pos[0],cy-pos[1]);diag=math.hypot(c-a,d-b)*.5
  if dist>far+diag and (dist>far*1.55 or z<122):continue
  if cull and cull(cx,cy,diag,z):continue
  f=W/'tiles'/(nm+'.npz')
  if not f.exists():continue
  filt.append((dist,f,nm,z))
 atlasfiles=[]
 parts=[]
 for dist,f,nm,z in sorted(filt):
  with np.load(f) as r:
   v=r['v'];tri=r['f'];h=r['h'].astype('f');uv=r['uv'];n=int(r['count'])
  if not len(tri):continue
  # The Taito delivery has a second coincident triangle per surface.
  # A single face keeps the rooftop from casting a shadow on itself.
  if nm.startswith('13106_'):
   _,unique=np.unique(np.ascontiguousarray(np.sort(tri,axis=1)).view('V12').ravel(),return_index=True)
   unique.sort()
   tri=tri[unique];uv=uv[unique];h=h[unique]
  thresh=max(0,(dist-far*.62)/far*74)
  if draft:thresh+=4
  ok=(h>=thresh)
  for x,y,r in holes:
   if not (abs(v[0,0]-x)<r+1050 and abs(v[0,1]-y)<r+1050):continue
   pts=v[tri].mean(1)
   ok&=np.hypot(pts[:,0]-x,pts[:,1]-y)>r
  if not np.all(ok):
   tri=tri[ok];uv=uv[ok];h=h[ok]
   if not len(tri):continue
   u,ii=np.unique(tri.ravel(),return_inverse=True);v=v[u];tri=ii.reshape(-1,3).astype('i')
  count+=n;ntri+=len(tri)
  xyz=v[tri];norm=np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0]);norm/=np.maximum(1e-9,np.linalg.norm(norm,axis=1,keepdims=True))
  roofs=abs(norm[:,2])>.69
  proj=np.where((abs(norm[:,0])>abs(norm[:,1]))[:,None],xyz[:,:,1],xyz[:,:,0])
  uv2=np.stack([proj/55.,xyz[:,:,2]/55.],axis=2).astype('f')
  rands=(np.floor((h+.03)*11)).astype('i')%3
  m=np.where(h<24,rands,np.where(h<59,2+rands,3+(rands+int(dist))%4)).astype('i')
  m[roofs]=7
  uv2[roofs]=xyuv(xyz[roofs])
  photo_ok=(uv.min(axis=(1,2))>=-100)&(uv.max(axis=(1,2))>0)
  use=photo and not night and (dist<near or (dist<near*1.6 and z>132)) and photo_ok.any() and f.with_suffix('.jpg').is_file()
  if use:
   m[photo_ok]=len(keys)
   uv2[photo_ok]=uv[photo_ok].astype('f')/32760.
   parts.append(len(atlasfiles));atlasfiles.append(f.with_suffix('.jpg'))
  else:parts.append(-1)
  verts.append(v);faces.append(tri+nv);nv+=len(v);uvs.append(uv2);index.append(m)
  if len(atlasfiles)>=16 or nv>380000:
   create(atlasfiles,parts);atlasfiles=[];parts=[]
 create(atlasfiles,parts)
 print("loaded",len(filt),"tiles",count,"features before clipping;",ntri,"triangles",flush=True)
def greenery(pos,radius,night=False,exclude=0,bridge=False):
 v=np.load(W/'canopy.npy')
 dist=np.hypot(v[:,0]-pos[0],v[:,1]-pos[1]);v=v[(dist<radius)&(dist>exclude)]
 if bridge:v=v[np.hypot(v[:,0]+311,v[:,1]+5158)>121]
 if not len(v):return
 ms=[mat("街路樹 "+str(i),c,.81)for i,c in enumerate(['354926','43562b','485836','2c4231','556837'])]
 r=np.random.default_rng(8162)
 import mathutils.geometry
 # irregular icosahedral crowns, individually scaled
 a=(1+5**.5)*.5
 ps=np.asarray([(0,i,j*a)for i in (-1,1)for j in (-1,1)]+[(i,j*a,0)for i in (-1,1)for j in (-1,1)]+[(i*a,0,j)for i in (-1,1)for j in (-1,1)],'f')*.526
 tris=np.array([(i,j,k) if np.dot(np.cross(ps[j]-ps[i],ps[k]-ps[i]),ps[i])>0 else (i,k,j) for i,j,k in itertools.combinations(range(12),3)if max(np.linalg.norm(ps[i]-ps[j]),np.linalg.norm(ps[i]-ps[k]),np.linalg.norm(ps[j]-ps[k]))<1.1])
 verts=ps[None,:,:]*(r.uniform(.74,1.28,(len(v),12,1))*v[:,None,3:4])*[1,1,1.23]+v[:,None,:3];verts[:,:,2]+=v[:,3:4]*1.25
 f=tris[None,:,:]+np.arange(len(v))[:,None,None]*12
 prepared_mesh('東京の緑 · tree clusters',verts.reshape(-1,3),f.reshape(-1,3),ms,np.repeat(v[:,4],len(tris)),smooth=True)
def crossings(pos,radius,night,bridge=False,rail=False):
 ways,shores=pickle.load(open(W/'ways.pkl','rb'))
 road=mat('Overpass asphalt','646566',.68);edge=mat('Overpass concrete','b7b7ae',.56);lamp=mat('Sodium arc','ffe6bc',.42,0,3.3 if night else .1)
 line=mat('Lane line','d3d0b6',.6)
 obs=Geo();e=Geo()
 for style,tag,pts in ways:
  if tag!='bridge' or len(pts)<2:continue
  w={'motorway':8,'primary':11,'secondary':14,'trunk':10,'minor':5.8,'rail':4.6,'transit':4.6,'service':4.9,'tertiary':8}.get(style)
  if not w:continue
  xx,yy=pts[len(pts)//2]
  if math.hypot(xx-pos[0],yy-pos[1])>radius:continue
  if bridge and -5440<yy<-4300 and -1360<xx<200:continue
  if rail and style=='rail' and 3432<yy<3650 and 2500<xx<3112:continue
  h=13.5 if style=='motorway' else 10.0 if style in ('rail','transit') else 7.2
  for a,b in zip(pts[:-1],pts[1:]):
   ax,ay=a;bx,by=b;lx=bx-ax;ly=by-ay;d=math.hypot(lx,ly)
   if d<.1:continue
   if rail and style=='motorway' and math.hypot(ax-2799,ay-3578)<400:continue
   z=max(h,(float(elev(np.array([ax,bx]),np.array([ay,by])).max())+.3))
   orient=atan2(ly,lx)
   c=((ax+bx)/2,(ay+by)/2)
   obs.cube((*c,z),(d+1,w,1.2),road,orient)
   for i in [-1,1]:
    ox=-ly/d*w*.49*i;oy=lx/d*w*.49*i
    obs.cube((c[0]+ox,c[1]+oy,z+.6),(d+.5,.4,1.65),edge,orient)
   if d>10:
    obs.cube((*c,z+.64),(d,.18,.05),line,orient)
    for t in np.arange(31,d,58):obs.cyl(ax+t*lx/d,ay+t*ly/d,.5,z,1.73,edge,6)
    if night:
     for t in np.arange(5,d,22):obs.cube((ax+t*lx/d+ox,ay+t*ly/d+oy,z+2.25),(1,.52,.54),lamp,orient)
  if len(obs.f)>160000:obs.finish('都市高速 · elevated roads');obs=Geo()
 obs.finish('都市高速 · elevated roads')
 for pts in shores:
  mask=(pts[:,0]-pos[0])**2+(pts[:,1]-pos[1])**2<radius**2
  if not mask.any():continue
  for i in np.flatnonzero(mask[:-1]):
   a,b=pts[i],pts[i+1];d=math.hypot(*(b-a));x,y=(a+b)*.5
   if d>.15:e.cube((x,y,1.3),(d+.2,1.4,2.85),edge,atan2(*(b-a)[::-1]))
 e.finish('護岸 · seawall')
def skyline(center,far,near,night=False,cull=None,trees=2350,photo=True,holes=[],detail=False,bridge=False,rail=False,draft=False):
 from citydetail import arterial
 zone="shiba" if math.hypot(center[0]-TT[0],center[1]-TT[1])<1200 else "sumida" if center[1]>2550 and center[0]>1600 else "bay" if center[1]<-3920 else "ginza"
 earth(night,detail,draft,zone)
 if not draft:arterial(center,2900 if night else 2220,night,bridge,holes)
 hinterland(center,far,night)
 buildings(center,far,near,night,cull,photo,holes,draft)
 if trees>0:greenery(center,trees,night,525 if rail else 0,bridge)
 crossings(center,far*.79,night,bridge,rail)
 stree(pos=(3675.6,3350.,1.8),night=night)
 tokyo_tower(pos=(*TT,17.6),night=night)
def lighting(kind,theta):
 if kind=='gold':
  env('fbe0d3',.62,'dawn',theta)
  sun(theta,10,7.5,'ffbc73',1.1);fog(12100,'b69890',250)
 elif kind=='day':
  env('c6dfff',.72,'dawn',theta);sun(theta,25,5.75,'ffdbb5',.78);fog(12200,'a4b3c6',250)
 elif kind=='blue':
  env('7998de',.104,'dusk',theta);sun(theta,7,.5,'ffae87',1.5);fog(10100,'3d4866',120)
 elif kind=='night':
  env('7185b4',.18,'night',theta)
  sun(theta,16,.17,'95b2db',1.2);fog(11000,'192540',60)
def make(name):
 key=name.split('_')[1]
 night=key.endswith('n')
 if key.startswith('map'):return atlasfly(key)
 if key.startswith('sky'):
  if key=='skyfix':
   bg=env('c6dfff',.753,'dawn',197);sun(197,25,5.83,'ffdbb5',.78);fog(13167,'9db0c5',259)
   horizon(bg,'9db1c6',.083,.563)
  elif key=='skyblue':
   env('f7fcff',.47,'day',121);sun(121,39,4.2,'ffe1bc',.66);fog(14000,'a3bed5',285)
  else:lighting('night' if night else 'day',197)
  skyline(ST,5500,1360,night=night)
  def path(t):
   a=rad(20+68*t);r=lerp(1810,1430,t)
   return (ST[0]+cos(a)*r,ST[1]+sin(a)*r,430-100*t),(ST[0]-240+t*420,ST[1],321-3*t),33-4.8*t,-2*sin(t*pi)
  cam(200,path,clip=1.5)
 if key.startswith('tokyo'):
  lighting('blue' if night else 'gold',200)
  skyline(TT,5500,1210,night=night)
  def path(t):
   a=rad(48-56*t);r=lerp(904,705,t)
   return (TT[0]+cos(a)*r,TT[1]+sin(a)*r,270+16*t),(TT[0],TT[1]-148+225*t,184-7*t),31-4.75*t,-2.3*sin(t*pi)
  cam(225,path,clip=1.5)
 s.cycles.samples=18

def mountains(night=False):
 # Kanto basin, DEM in metres with long-range Earth curvature correction.
 data=np.load(W/'terrain.npz')
 zfull=data['z'];a,b,c,d=data['bounds']
 z=zfull[::3,::3];h,w=z.shape
 x,y=np.meshgrid(np.linspace(a,c,w),np.linspace(d,b,h))
 dist=np.hypot(x,y);height=np.where(dist<13200,-35,np.maximum(-5,z)-(dist**2/14800000.))
 height=np.where(dist<17500,np.minimum(height,(dist-13200)/35.-40),height)
 v=np.stack([x,y,height],axis=-1).reshape(-1,3)
 i=(np.arange(h-1)[:,None]*w+np.arange(w-1)).ravel();f=np.stack((i,i+w,i+w+1,i+1),axis=1)
 key=mat('関東山地 · elevation','394764' if night else '536374',.92)
 snow=mat('Fuji · snow','75829b' if night else 'fff7f2',.92)
 idx=(height.ravel()[i]>2370).astype('i')
 prepared_mesh('Kanto basin · DEM 10',v,f,[key,snow],idx,smooth=True)
def hinterland(pos,radius,night):
 # City silhouette beyond the hero tiles; actual hydrography and open space are respected.
 a,b,c,d=bounds;xx,yy=pos
 gen=np.random.default_rng(182)
 h=heights
 samples=84000
 x=gen.uniform(a,c,samples);y=gen.uniform(b,d,samples)
 dist=np.hypot(x-xx,y-yy)
 path=W/'hints.npy'
 if path.exists():
  mask=np.load(path);i=((x-a)/(c-a)*(mask.shape[1]-1)).astype(int);j=((d-y)/(d-b)*(mask.shape[0]-1)).astype(int)
  allowed=mask[j,i]>0
 else:allowed=np.ones(len(x),bool)
 keep=(((dist>radius*.783)|((x>5650)|(x<-7240)|(y>6100)|(y<-6560)))&allowed)&(dist>1800)
 n=int(np.sum(keep));x=x[keep];y=y[keep]
 z=elev(x,y)-.8
 scale=gen.uniform(.8,1.75,n);w=gen.uniform(4,14,n)*scale;h=gen.uniform(6,16,n)*scale
 H=(gen.uniform(6,21,n)+np.clip(gen.exponential(6,n)-4,0,68))*scale
 H*=np.interp(np.hypot(x-xx,y-yy),[radius*.74,radius*1.25],[.7,1.22])
 az=np.floor((x+90*y)/140000)*.1+gen.choice([0,0,0,.25,.5,-.4],n)
 u=np.cos(az);o=np.sin(az)
 v=np.stack([np.stack([x+i*w*u-j*h*o,y+i*w*o+j*h*u,z+l*H],axis=1)for l in (0,1)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],axis=1).reshape(-1,3)
 f=(np.arange(n)[:,None,None]*8+np.array([(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])[None,:,:]).reshape(-1,4)
 keys=[mat('遠景 · '+str(i),c,.6) for i,c in enumerate(['7c817f','a39e91','777473','596a74','635f57','acaa9f'])]
 inds=np.repeat(gen.integers(0,len(keys),n),5).astype('i')
 if night:
  k=mat('Distant windows','384047',.6,0,1.1,tex=W/'fa3light.png')
  mats[k].cycles.emission_sampling='NONE'
  keys.append(k);inds.reshape(-1,5)[:,1:]=len(keys)-1
  uv=np.zeros((len(f),4,2),'f')
  uv[:,:,0]=[[0,.7,.7,0]];uv[:,:,1]=[[.01,.01,.93,.93]]
  prepared_mesh('遠景の街並み · districts in haze',v,f,keys,inds,uv)
 else:prepared_mesh('遠景の街並み · districts in haze',v,f,keys,inds)


def mappath(t):
 # Follow the river north into the Asakusa neighbourhood, with a continuously changing pitch.
 a=clamp(rub(t,.731))
 h=514.+8241.*(1-a)**1.76
 cx=2311+1487*(1-a)**2.31+319*sin(t*pi*1.31)
 cy=1771-4462*(1-a)-1233.*sin(t*pi)
 return (cx,cy,h),(2061+713*a,1234+2182*a,62+154*a),31.6-3.42*a,-1.277*sin(t*tau)
def atlasfly(name):
 white=name.endswith('w')
 s.render.resolution_y=2160
 s.render.use_motion_blur=False
 if white:
  env('d4ebff',.981)
  sun(311,32,4.29,'fff6e7',2.32)
  fog(21350,'b0ccda',9603)
 else:
  bg=env('f6f9ff',.849,'day',113)
  horizon(bg,'afc8de',.149)
  sun(156,31,6.283,'ffe2b4',.871)
  fog(13726,'abc3da',1024)
 center=(1801.,1885.)
 skyline(center,5680,1881,night=False,trees=2561 if not white else 0,photo=False,detail=False,draft=white)
 if white:
  k=mat('塗装前・石膏','e0e7ee',.814)
  sea=mat('水域・輪郭','397088',.296,.24,coat=.146)
  for ob in list(bpy.data.objects):
   if ob.type!='MESH':continue
   od=ob.data
   for i in range(len(od.materials)):
    od.materials[i]=mats[sea if 'water mesh' in ob.name else k]
 cam(170,mappath,clip=3.731)
 if not white:
  for i in range(1,172,4):
   h=mappath((i-1)/169.)[0][2];s.world.mist_settings.start=max(943,h*.986)
   s.world.mist_settings.keyframe_insert('start',frame=i)
 s.cycles.samples=16 if not white else 10
 # Use each real camera matrix, not an independently animated flat map.
 out=[]
 for j in range(1,171):
  s.frame_set(j)
  deps=bpy.context.evaluated_depsgraph_get();ob=s.camera.evaluated_get(deps)
  proj=ob.calc_matrix_camera(deps,x=3840,y=2160) @ ob.matrix_world.inverted()
  out.append([list(row) for row in proj])
 (P/'edit'/'mapcamera.json').write_text(json.dumps(out),encoding='utf-8')
 s.frame_set(1)


def horizon(bg,c,alt=.14,power=.95):
 nt=s.world.node_tree
 co=node(nt,'ShaderNodeTexCoord',-1152,-197)
 sep=node(nt,'ShaderNodeSeparateXYZ',-951,-211)
 conn(nt,co,'Generated',sep,0)
 conv=node(nt,'ShaderNodeMapRange',-741,-387);conv.interpolation_type='SMOOTHSTEP'
 for i,q in enumerate([.0,alt,power,.0]):conv.inputs[i+1].default_value=q
 conn(nt,sep,'Z',conv,0)
 balance=node(nt,'ShaderNodeMixRGB',-69,-453)
 balance.inputs[2].default_value=tuple(q/bg.inputs[1].default_value for q in rgb(c))+(1.,)
 nt.links.new(bg.inputs[0].links[0].from_socket,balance.inputs[1]);conn(nt,conv,0,balance,0)
 conn(nt,balance,0,bg,0)

