"""Tokyo motion unit. Blender 4.5, metres, 25 fps. Render frames are linear EXR."""
import sys,bpy,mathutils,random,os,time,gc
from worldgeo import *
from mathutils import Vector as V,Matrix as M,Quaternion
from math import sin,cos,tan,radians as rad,degrees as deg,pi,sqrt,acos,atan2,exp,floor
rng=random.Random(3439)
rand=rng.random
uni=rng.uniform
choice=rng.choice
tau=2*pi
fps=25
s=bpy.context.scene
mats={}
matslots={}
def clean():
 global s
 bpy.ops.wm.read_factory_settings(use_empty=True)
 s=bpy.context.scene
 bpy.context.preferences.filepaths.save_version=0
 s.unit_settings.system='METRIC'
 s.render.fps=fps
 s.render.engine='CYCLES';s.cycles.device='GPU'
 prefs=bpy.context.preferences.addons['cycles'].preferences
 prefs.compute_device_type='OPTIX';prefs.get_devices()
 for dev in prefs.devices:dev.use=(dev.type=='OPTIX')
 assert any(d.use for d in prefs.devices),'GPU required'
 s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.transmission_bounces=3
 s.cycles.transparent_max_bounces=6;s.cycles.volume_bounces=0;s.cycles.sample_clamp_indirect=2.5
 s.cycles.use_denoising=True;s.cycles.denoiser='OPTIX';s.cycles.denoising_use_gpu=True
 s.cycles.use_animated_seed=False;s.cycles.use_adaptive_sampling=False
 s.cycles.samples=8
 s.render.use_motion_blur=True;s.render.motion_blur_shutter=.43
 s.render.use_persistent_data=True
 s.render.resolution_x=3840;s.render.resolution_y=1728;s.render.resolution_percentage=100
 s.render.film_transparent=False
 s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_mode='RGB'
 s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='DWAA'
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.world=bpy.data.worlds.new('Atmosphere')
 mats.clear();matslots.clear()
 rng.seed(9193)
def link(data,name,par=None,loc=(0,0,0)):
 ob=bpy.data.objects.new(name,data);s.collection.objects.link(ob)
 if par:ob.parent=par
 ob.location=loc
 return ob
def empty(name,par=None,loc=(0,0,0),az=0,scale=1):
 o=link(None,name,par,loc);o.rotation_euler.z=az;o.scale=(scale,)*3
 o.empty_display_size=.15
 return o
def rgb(c):
 if isinstance(c,str):
  a=bytes.fromhex(c.lstrip('#'));return tuple((v/255)**2.20 for v in a[:3])
 if isinstance(c,(float,int)):return (c,)*3
 return tuple(c[:3])
def rgba(c):return (*rgb(c),1.0)
def node(nt,kind,x,y,name=None):
 n=nt.nodes.new(kind);n.location=(x,y)
 if name:n.label=name;n.name=name
 return n
def conn(nt,a,ao,b,bi):nt.links.new(a.outputs[ao],b.inputs[bi]);return b
def imgtex(nt,path,x=-650,y=180,non=False):
 t=node(nt,'ShaderNodeTexImage',x,y)
 t.image=bpy.data.images.load(str(path),check_existing=True)
 if non:t.image.colorspace_settings.name='Non-Color'
 return t
def mat(k,c,rough=.54,metal=0,emit=0,ec=None,coat=0,bump=0,sc=8,tex=None,var=0,glass=0):
 if k in mats:return k
 m=bpy.data.materials.new(k);mats[k]=m
 m.use_nodes=True;m.diffuse_color=rgba(c)
 nt=m.node_tree;p=nt.nodes.get('Principled BSDF');p.location=(50,400)
 nt.nodes.get('Material Output').location=(400,400)
 p.inputs['Base Color'].default_value=rgba(c);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 p.inputs['Coat Weight'].default_value=coat
 if glass:p.inputs['Transmission Weight'].default_value=glass
 if emit:
  p.inputs['Emission Color'].default_value=rgba(ec if ec!=None else c);p.inputs['Emission Strength'].default_value=emit
 if tex:
  t=imgtex(nt,tex);conn(nt,t,0,p,0)
  if emit and ec==None:conn(nt,t,0,p,'Emission Color')
 if bump or var:
  n=node(nt,'ShaderNodeTexNoise',-720,-220)
  co=node(nt,'ShaderNodeTexCoord',-1000,-260);conn(nt,co,'Object',n,'Vector')
  n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=4;n.inputs['Roughness'].default_value=.68
  if bump:
   b=node(nt,'ShaderNodeBump',-200,-200);b.inputs['Distance'].default_value=bump;b.inputs['Strength'].default_value=.48
   conn(nt,n,0,b,'Height');conn(nt,b,0,p,'Normal')
  if var:
   r=node(nt,'ShaderNodeValToRGB',-395,80);conn(nt,n,0,r,0)
   for i,sign in [(0,-1),(1,1)]:
    el=r.color_ramp.elements[i];el.position=.5+sign*.31
    el.color=tuple(max(0,v*(1+sign*var))for v in rgb(c))+(1,)
   conn(nt,r,0,p,0)
 return k
def pbr(key):return mats[key].node_tree.nodes['Principled BSDF']
def prepared_mesh(name,vs,fs,keys,indices=None,uv=None,par=None,smooth=False):
 me=bpy.data.meshes.new(name);pts=np.ascontiguousarray(vs,dtype=np.float32).reshape(-1,3)
 fs=np.ascontiguousarray(fs,dtype=np.int32)
 me.vertices.add(len(pts));me.vertices.foreach_set('co',pts.ravel())
 me.loops.add(fs.size);me.loops.foreach_set('vertex_index',fs.ravel())
 me.polygons.add(fs.shape[0]);me.polygons.foreach_set('loop_start',np.arange(0,fs.size,fs.shape[1],dtype=np.int32))
 for k in keys:me.materials.append(mats[k])
 if len(keys)>1 and indices is not None:me.polygons.foreach_set('material_index',np.ascontiguousarray(indices,dtype='i').ravel())
 if smooth:me.polygons.foreach_set('use_smooth',np.ones(fs.shape[0],dtype=bool))
 if uv is not None:
  lay=me.uv_layers.new(do_init=False);lay.data.foreach_set('uv',np.ascontiguousarray(uv,dtype='f').ravel())
 me.update(calc_edges=True)
 return link(me,name,par)
class Geo:
 def __init__(g):
  g.v=[];g.f=[];g.m=[];g.lut={};g.smooth=[]
 def put(g,verts,faces,k,smo=False):
  idx=g.lut.setdefault(k,len(g.lut));o=len(g.v);g.v.extend(verts)
  g.f.extend(tuple(o+t for t in f)for f in faces);g.m.extend([idx]*len(faces))
  if smo:g.smooth.extend(range(len(g.m)-len(faces),len(g.m)))
 def face(g,vs,k):g.put(vs,[tuple(range(len(vs)))],k)
 def cube(g,p,size,k,az=0,rot=None):
  x,y,z=p;dx,dy,dz=(v*.5 for v in size)
  if rot is not None:
   frame=[V(p)+rot@V((dx*i,dy*j,dz*l))for l in (-1,1)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  else:
   c=cos(az);sn=sin(az)
   frame=[(x+i*dx*c-j*dy*sn,y+i*dx*sn+j*dy*c,z+dz*l) for l in (-1,1)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  g.put(frame,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],k)
 def beam(g,a,b,w,h,k):
  d=V(b)-V(a)
  if d.length<1e-6:return
  g.cube((V(a)+V(b))*.5,(w,h,d.length),k,rot=d.to_track_quat('Z','Y').to_matrix())
 def rod(g,a,b,r,k,n=8,rr=None,cap=True,smo=False):
  ab=V(b)-V(a)
  if ab.length<1e-6:return
  if abs(ab.x)+abs(ab.y)<1e-7:
   u=V((1,0,0));v=V((0,1 if ab.z>0 else -1,0))
  else:
   u=V((-ab.y,ab.x,0)).normalized();v=ab.normalized().cross(u)
  ring=[u*cos(t*tau/n)+v*sin(t*tau/n)for t in range(n)]
  vs=[V(a)+r*w for w in ring]+[V(b)+(rr if rr!=None else r)*w for w in ring]
  fs=[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)]
  if cap:fs+=[tuple(reversed(range(n))),tuple(range(n,n*2))]
  g.put(vs,fs,k,smo)
 def cyl(g,x,y,z0,z1,r,k,n=16,rr=None,cap=True,smo=False):g.rod((x,y,z0),(x,y,z1),r,k,n,rr,cap,smo)
 def path(g,ps,r,k,n=7,closed=False):
  for a,b in zip(ps,ps[1:]+([ps[0]] if closed else [])):g.rod(a,b,r,k,n,cap=False)
 def lathe(g,center,profile,k,n=32,smooth=False):
  x,y,z=center
  vs=[(x+r*cos(t*tau/n),y+r*sin(t*tau/n),z+h)for h,r in profile for t in range(n)]
  fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(profile)-1)for i in range(n)]
  g.put(vs,fs,k,smooth)
 def ball(g,p,rads,k,n=10,l=7):
  x,y,z=p
  if type(rads) in (int,float):rx=ry=rz=rads
  else:rx,ry,rz=rads
  angles=[-pi/2+.0001+(pi-.0002)*i/l for i in range(l+1)]
  vs=[(x+cos(a)*rx*cos(t*tau/n),y+cos(a)*ry*sin(t*tau/n),z+rz*sin(a))for a in angles for t in range(n)]
  fs=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)for j in range(l)for i in range(n)]
  g.put(vs,fs,k,True)
 def torus(g,p,rad1,rad2,k,n=32,m=8):
  g.lathe(p,[(rad2*sin(i*tau/m),rad1+rad2*cos(i*tau/m))for i in range(m+1)],k,n,True)
 def clone(g,other,off=(0,0,0),scale=1,az=0):
  c=cos(az)*scale;st=sin(az)*scale;a,b,d=off
  o=len(g.v);faceoff=len(g.f)
  g.v.extend((x*c-y*st+a,x*st+y*c+b,z*scale+d) for x,y,z in other.v)
  g.f.extend(tuple(o+t for t in f)for f in other.f)
  mapping=[g.lut.setdefault(k,len(g.lut)) for k in other.lut]
  g.m.extend(mapping[i]for i in other.m)
  g.smooth.extend(faceoff+i for i in other.smooth)
 def finish(g,name,par=None,bevel=0):
  if not g.f:return
  me=bpy.data.meshes.new(name)
  me.from_pydata(g.v,[],g.f)
  for k in g.lut:me.materials.append(mats[k])
  if len(g.lut)>1:me.polygons.foreach_set('material_index',np.array(g.m,dtype=np.int32))
  if len(g.smooth)>0:
   masks=np.zeros(len(g.f),bool);masks[g.smooth]=True;me.polygons.foreach_set('use_smooth',masks)
  me.update()
  ob=link(me,name,par)
  if bevel:
   mod=ob.modifiers.new('Edge glints','BEVEL');mod.width=bevel;mod.segments=2;mod.limit_method='ANGLE';mod.harden_normals=True
   mod=ob.modifiers.new('Face normals','WEIGHTED_NORMAL')
  return ob
def duplicate(ob,name,par=None,loc=(0,0,0),az=0,scale=1):
 new=link(ob.data,name,par,loc);new.rotation_euler.z=az;new.scale=(scale,)*3;return new
def light(name,typ,p,color,energy,sz,aim=None,par=None):
 ld=bpy.data.lights.new(name,typ);ld.energy=energy;ld.color=rgb(color)
 if typ=='AREA':ld.shape='DISK';ld.size=sz
 elif typ=='SUN':ld.angle=sz
 else:ld.shadow_soft_size=sz
 ob=link(ld,name,par,p)
 if aim!=None:ob.rotation_euler=(V(aim)-V(p)).to_track_quat('-Z','Y').to_euler()
 return ob
def sun(theta=140,alt=27,power=4.0,color='ffdbab',radius=.7):
 return light('Sunlight','SUN',(cos(rad(theta))*cos(rad(alt)),sin(rad(theta))*cos(rad(alt)),sin(rad(alt))),color,power,rad(radius),(0,0,0))
def env(c='9eb9d2',strength=.65,hdri=None,theta=90,ev=0):
 s.view_settings.exposure=ev
 w=s.world;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();o=node(nt,'ShaderNodeOutputWorld',450,0)
 bg=node(nt,'ShaderNodeBackground',200,0);conn(nt,bg,0,o,0);bg.inputs[1].default_value=strength
 bg.inputs[0].default_value=rgba(c)
 if hdri:
  k={'sun':'evening_road_01','late':'belfast_sunset','dawn':'kloppenheim_06','dusk':'qwantani_dusk_2','night':'qwantani_moonrise','day':'kloofendal_48d_partly_cloudy'}[hdri]
  sky=node(nt,'ShaderNodeTexEnvironment',-450,0);sky.image=bpy.data.images.load(str(A/'sky'/(k+'_puresky.hdr')),check_existing=True)
  co=node(nt,'ShaderNodeTexCoord',-1140,0);m=node(nt,'ShaderNodeMapping',-880,0)
  delta={'sun':2444,'late':2477,'dawn':2506,'dusk':2473,'night':2460,'day':2437}[hdri]
  m.inputs['Rotation'].default_value=(0,0, -tau*(delta/4096-.5)-rad(theta))
  conn(nt,co,'Generated',m,0);conn(nt,m,0,sky,0)
  t=node(nt,'ShaderNodeVectorMath',-120,0);t.operation='MULTIPLY';t.inputs[1].default_value=rgb(c)
  conn(nt,sky,0,t,0);conn(nt,t,0,bg,0)
  w.cycles.sampling_method='MANUAL';w.cycles.sample_map_resolution=512
 return bg
def fog(distance,col,base=0.0,falloff='LINEAR'):
 w=s.world;w.mist_settings.start=base;w.mist_settings.depth=distance*1.2;w.mist_settings.falloff=falloff
 s.use_nodes=True;s.view_layers[0].use_pass_mist=True;s.view_layers[0].use_pass_z=True
 n=s.node_tree;n.nodes.clear();r=node(n,'CompositorNodeRLayers',-540,0);o=node(n,'CompositorNodeComposite',320,0)
 mix=node(n,'CompositorNodeMixRGB',30,0);mix.inputs[2].default_value=rgba(col)
 # exponential scattering, easing at sky. Preserve full environment on sky pixels.
 cr=node(n,'CompositorNodeValToRGB',-280,-80);cr.color_ramp.interpolation='LINEAR'
 for i,(x,y) in enumerate([(0,0),(1,.847),(.05,.082),(.16,.232),(.34,.512),(.59,.741),(.82,.814)]):
  el=cr.color_ramp.elements[i] if i<2 else cr.color_ramp.elements.new(x);el.position=x;el.color=(y,y,y,1)
 conn(n,r,'Mist',cr,0);mask=node(n,'CompositorNodeMath',-350,-480);mask.operation='LESS_THAN';mask.inputs[1].default_value=240000;conn(n,r,'Depth',mask,0)
 scale=node(n,'CompositorNodeMath',-120,-360);scale.operation='MULTIPLY';conn(n,cr,0,scale,0);conn(n,mask,0,scale,1);conn(n,scale,0,mix,0);conn(n,r,0,mix,1);conn(n,mix,0,o,0)
def key(ob,prop,t):
 ob.keyframe_insert(data_path=prop,frame=t)
def setpose(ob,t,pos=None,rot=None,scale=None):
 if pos!=None:ob.location=pos;key(ob,'location',t)
 if rot!=None:ob.rotation_euler=rot;key(ob,'rotation_euler',t)
 if scale!=None:ob.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale;key(ob,'scale',t)
def linear(ob):
 if ob.animation_data and ob.animation_data.action:
  for fc in ob.animation_data.action.fcurves:
   for p in fc.keyframe_points:p.interpolation='LINEAR'
def lerp(a,b,t):return a+(b-a)*t
def mix(a,b,t):return V(a).lerp(V(b),t)
def clamp(a):return min(1,max(0,a))
def ease(t):
 t=clamp(t);return t*t*(3-2*t)
def rub(t,f=.62):return t*(1-f)+ease(t)*f
def cam(frames,func,aperture=None,clip=.06):
 data=bpy.data.cameras.new('Cinema · 36 mm gate');ob=link(data,'CAMERA · track')
 s.camera=ob;s.frame_start=1;s.frame_end=frames
 data.sensor_width=36;data.clip_end=245000;data.clip_start=clip;ob.rotation_mode='QUATERNION'
 if aperture:
  data.dof.use_dof=True;data.dof.aperture_fstop=aperture;data.dof.aperture_blades=8;data.dof.aperture_ratio=1.15
 prev=None
 for j in range(frames+2):
  t=(j-1)/(frames-1)
  a=func(t);p,q,mm=a[:3];roll=a[3] if len(a)>3 else 0;dist=a[4] if len(a)>4 else (V(q)-V(p)).length
  rotation=(V(q)-V(p)).to_track_quat('-Z','Y') @ Quaternion((0,0,1),rad(roll))
  if prev!=None and rotation.dot(prev)<0:rotation.negate()
  prev=rotation.copy()
  ob.location=p;ob.rotation_quaternion=rotation;key(ob,'location',j);key(ob,'rotation_quaternion',j)
  data.lens=mm;key(data,'lens',j)
  if aperture:
   data.dof.focus_distance=max(.05,dist);data.dof.keyframe_insert('focus_distance',frame=j)
 linear(ob);linear(data);s.frame_set(1)
 return ob
def clay(k='plaster',c='d6e1e5'):
 mat(k,c,.56)
 s.view_layers[0].material_override=mats[k]
def backdrop(k='ivory',color='d3c7b7',p=(0,0,0),radius=1000):
 g=Geo();g.face([(-radius,-radius,p[2]),(radius,-radius,p[2]),(radius,radius,p[2]),(-radius,radius,p[2])],mat(k,color,.72));return g.finish('Cyclorama · matte')
def save(name,samples=None):
 if samples:s.cycles.samples=samples
 s.name=name;s.frame_set(1)
 s.render.filepath='//../renders/'+name+'/'
 path=P/'blend'/(name+'.blend')
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=False,relative_remap=True)
 bpy.ops.file.make_paths_relative()
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=False)
 print('SAVED',name,'objects',len(s.objects),'samples',s.cycles.samples,'frames',s.frame_end,flush=True)

