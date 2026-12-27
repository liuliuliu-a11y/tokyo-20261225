"""Blender driver. Built shots remain independently editable."""
import sys,os,bpy,time,json,math,traceback
from pathlib import Path
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P/'src'))
import kino as k
from importlib import import_module
def setup_gpu(s):
 prefs=bpy.context.preferences.addons['cycles'].preferences
 prefs.compute_device_type='OPTIX';prefs.get_devices()
 for d in prefs.devices:d.use=(d.type=='OPTIX')
 s.cycles.device='GPU'
 bpy.context.preferences.filepaths.save_version=0
 s.render.threads_mode='FIXED';s.render.threads=12
def run(args):
 name=args[0]
 mode=args[1] if len(args)>1 else 'test'
 if mode in ('render','review','bench','range'):
  bpy.ops.wm.open_mainfile(filepath=str(P/'blend'/(name+'.blend')),load_ui=False)
 else:
  k.clean()
  mod=import_module(name.split('_')[0])
  mod.make(name)
  if 'letter' in sys.modules:sys.modules['letter'].flush(name)
 s=bpy.context.scene
 setup_gpu(s)
 print('Geometry:',sum(len(m.polygons) for m in bpy.data.meshes),'polys',len(s.objects),'obj',s.frame_end,'frames',s.cycles.samples,'spp',flush=True)
 if mode in ('build','both'):k.save(name)
 if mode=='build':return
 origpath=s.render.filepath
 preview=mode in ('review','test','both','bench')
 if preview:
  dest=P/'qa'/'stills';dest.mkdir(exist_ok=True)
  frames=[int(z) if z.isdigit() else max(1,round(float(z)*s.frame_end)) for z in args[2].split(',')] if len(args)>2 else [1,s.frame_end//2,s.frame_end]
  width=int(args[3]) if len(args)>3 else 1280
  samples=int(args[4]) if len(args)>4 else 5
  if mode!='bench':
   s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
 else:
  dest=P/'renders'/name;dest.mkdir(exist_ok=True,parents=True)
  frames=range(1,s.frame_end+1)
  if mode=='range':frames=range(int(args[2]),int(args[3])+1)
  width=int(args[4]) if len(args)>4 else s.render.resolution_x
  samples=int(args[5]) if len(args)>5 else s.cycles.samples
 ratio=s.render.resolution_y/s.render.resolution_x
 s.render.resolution_x=width;s.render.resolution_y=round(width*ratio)
 profile=P/'edit'/'display.json'
 plan=P/'edit'/'render-plan.tsv'
 # When picking up a missing source frame, preserve the original lens and pixel grid.
 target=None
 if not preview and plan.exists():
  target=next((r for r in (line.split() for line in plan.read_text('utf-8-sig').splitlines()[1:]) if r and r[0]==name),None)
 if target and target[-2:]==['3840','1728']:
  s.render.resolution_x=3840;s.render.resolution_y=1728
  print('ORIGINAL NEGATIVE',3840,1728,s.camera.data.sensor_width,flush=True)
 elif not preview and profile.exists():
  panel=json.loads(profile.read_text(encoding='utf-8-sig'))
  s.render.resolution_x=panel['width'];s.render.resolution_y=panel['height']
  s.camera.data.sensor_fit='HORIZONTAL'
  s.camera.data.sensor_width=panel['openingSensor' if name.startswith(('table_','metropolis_map'))else'filmSensor']
  print('NATIVE DISPLAY',s.render.resolution_x,s.render.resolution_y,s.camera.data.sensor_width,flush=True)
 s.cycles.samples=samples
 s.render.use_persistent_data=True
 s.cycles.use_auto_tile=False
 start=time.perf_counter();done=0;total=len(frames)
 for j in frames:
  path=dest/((name+'_')*preview+str(j).zfill(4)+('.jpg' if preview and mode!='bench' else '.exr'))
  if not preview and path.exists() and path.stat().st_size>256:continue
  t=time.perf_counter()
  s.frame_set(j);out=path if preview else path.with_name("temp_"+path.name);s.render.filepath=str(out)
  bpy.ops.render.render(write_still=True,scene=s.name)
  if not preview:os.replace(out,path)
  if not path.is_file():raise FileNotFoundError(str(path))
  done+=1
  print('FRAME',name,j,s.frame_end,'cost',round(time.perf_counter()-t,3),'average',round((time.perf_counter()-start)/done,3),'size',path.stat().st_size,flush=True)
 print('FINISHED',name,done,'frames',round(time.perf_counter()-start,2),'sec',flush=True)
if __name__=='__main__':run(sys.argv[sys.argv.index('--')+1:])
