"""Optional low-sample motion proofs. Keep completely separate from the 4K camera files."""
import sys,time,os
from pathlib import Path
import bpy
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P/'src'))
from render import setup_gpu
def roll(spec):
 name,_,k=spec.partition(':');name,_,span=name.partition('@')
 path=P/'blend'/(name+'.blend')
 bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
 s=bpy.context.scene
 setup_gpu(s)
 width=1024 if name.startswith(('metropolis_map','table_')) else 1280
 h=round(width*s.render.resolution_y/s.render.resolution_x)
 s.render.resolution_x=width;s.render.resolution_y=h;s.render.resolution_percentage=100
 s.render.use_persistent_data=True;s.render.threads=6
 s.cycles.samples=int(k or 6)
 s.cycles.max_bounces=3
 s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=2
 s.cycles.use_auto_tile=False
 # Save linear EXR for the actual colour pipeline and for the iris composite.
 folder=P/'tmp'/'rushes'/name;folder.mkdir(exist_ok=True,parents=True)
 if span:
  fr,to=map(int,span.split('-'))
 else:fr=1;to=s.frame_end
 t=time.perf_counter();num=0
 for f in range(fr,to+1):
  target=folder/f'{f:04}.exr'
  if target.exists() or (P/'renders'/name/f'{f:04}.exr').exists():continue
  stage=target.with_suffix('.part.exr')
  s.frame_set(f)
  s.render.filepath=str(stage)
  bpy.ops.render.render(write_still=True,scene=s.name)
  if not stage.exists():raise FileNotFoundError(stage)
  os.replace(stage,target);num+=1
  if num%10==0 or num==1:print('RUSH',name,f,round((time.perf_counter()-t)/num,3),flush=True)
 print('RUSH-END',name,num,round(time.perf_counter()-t,3),flush=True)
if __name__=='__main__':
 for spec in sys.argv[sys.argv.index('--')+1:]:roll(spec)

