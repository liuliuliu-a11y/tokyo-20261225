"""Read-only inspection of the shot files. Run in background Blender with scripts disabled."""
import bpy,sys,os,json,re,time
from pathlib import Path
P=Path(__file__).resolve().parents[1]
out=P/'qa'/'checks'/'blender-sources.json'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
plan={c[0]:[int(v) for v in c[1:]]for c in [s.split()for s in (P/'edit'/'render-plan.tsv').read_text(encoding='utf-8-sig').splitlines()[1:]if s]}
res={}
for file in sorted((P/'blend').glob('*.blend')):
 name=file.stem
 if args and name not in args:continue
 bpy.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
 s=bpy.context.scene
 n=s.frame_end
 miss=[];linked=[];abi=[]
 for paths in bpy.utils.blend_paths(absolute=False,packed=False):
  if not paths or paths.startswith('<'):continue
  path=Path(bpy.path.abspath(paths)).resolve()
  if str(path) not in linked:linked.append(str(path))
  if not path.is_file():miss.append(str(path))
  if not paths.startswith('//'):abi.append(str(path))
 seq=[]
 for im in bpy.data.images:
  if im.source!='SEQUENCE':continue
  f=Path(bpy.path.abspath(im.filepath))
  match=re.match(r'(.+?)(\d+)$',f.stem)
  if not match:continue
  files=list(f.parent.glob(match[1]+'*'+f.suffix))
  seq.append((im.name,len(files)))
  if len(files)<n:miss.append('Image sequence '+im.name)
 lo,hi,spp,w,h=plan.get(name,[1,s.frame_end,s.cycles.samples,s.render.resolution_x,s.render.resolution_y])
 if hi>n or lo<s.frame_start:miss.append('Frame range')
 if s.camera is None:miss.append('Active camera')
 if abs(s.render.fps/s.render.fps_base-25)>.0001:miss.append('Time base')
 res[name]=dict(in_film=name in plan,source_start=lo,source_end=hi,frame_end=n,planned_width=w,planned_height=h,rate=s.render.fps/s.render.fps_base,objects=len(s.objects),polygons=sum(len(m.polygons)for m in bpy.data.meshes),camera=s.camera.name if s.camera else '',linked_files=len(linked),absolute_paths=abi,missing=miss,images=seq)
 print('READ',name,len(linked),'missing',len(miss),miss[:2],flush=True)
if not args:
 out.write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
 if set(plan)-set(res):raise RuntimeError('Not found '+str(set(plan)-set(res)))
print('FILES',len(res),'Bad links or metadata',sum(bool(q['missing'])for q in res.values()),'Absolute paths',sum(len(q['absolute_paths'])for q in res.values()),flush=True)
