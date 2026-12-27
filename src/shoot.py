"""Render independent Blender scenes. Syntax: python src/shoot.py scene@1-99:24 scene:18 ..."""
import os, sys,subprocess,time
from pathlib import Path
P=Path(__file__).resolve().parents[1]
B=Path(os.environ.get('TOKYO_BLENDER','E:/VideoProjects/tools/blender/blender-4.5.16-windows-x64/blender.exe'))
def render(spec,width=3840):
 name,_,samples=spec.partition(':');name,_,span=name.partition('@')
 if not (P/'blend'/(name+'.blend')).exists():raise RuntimeError('scene missing '+name)
 cmd=[str(B),'-t','12','-b','--factory-startup','--python-exit-code','2','-P','src/render.py','--',name]
 if span:
  a,b=span.split('-');cmd+=['range',a,b,str(width),samples or '18']
 else:cmd+=['render','0','0',str(width),samples or '18']
 log=P/'tmp'/('render_'+name+'.log')
 print(time.strftime('%H:%M:%S'),spec,'开始渲染',flush=True)
 with open(log,'wb') as file:
  ret=subprocess.call(cmd,cwd=P,stdout=file,stderr=subprocess.STDOUT)
 if ret:
  print('ERROR',str(log),ret,log.read_text('utf-8',errors='ignore')[-1150:],flush=True)
  return False
 print(time.strftime('%H:%M:%S'),spec,'完成',log.read_text('utf-8',errors='ignore')[-160:],flush=True)
 return True
if __name__=='__main__':
 failures=[]
 jobs=sys.argv[1:]
 if '--from-plan' in jobs:
  pick=set(jobs)-{'--from-plan'}
  all_shots=not pick
  jobs=[]
  for line in (P/'edit'/'render-plan.tsv').read_text('utf-8-sig').splitlines()[1:]:
   if not line:continue
   name,lo,hi,spp,w,h=line.split()
   if not all_shots and name not in pick:continue
   pick.discard(name)
   d=P/'renders'/name
   if all(x.is_file() and x.stat().st_size>256 for x in (d/(str(j).zfill(4)+'.exr') for j in range(int(lo),int(hi)+1))):
    print('complete',name,flush=True);continue
   jobs.append(f'{name}@{lo}-{hi}:{spp}')
  if pick:raise ValueError('Unknown shot(s): '+str(pick))
 for job in jobs:
  if not render(job):failures.append(job)
 print('未完成镜头',failures)
 sys.exit(1 if failures else 0)

