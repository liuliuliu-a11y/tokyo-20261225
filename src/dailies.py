"""Check native Cycles frames against the locked edit, without opening a Blender UI."""
from sequence import P,SHOTS,master_path
from pathlib import Path
import os,sys,json,collections,re
Plan=collections.namedtuple('Plan','name lo hi maxspp w h')
PLAN=[Plan(n,*map(int,nums))for n,*nums in (q.split() for q in (P/'edit/render-plan.tsv').read_text('utf-8-sig').splitlines()[1:]if q)]
def fset(p,scan=False):
 d=P/'renders'/p.name
 span=set(range(p.lo,p.hi+1));ok=set();bad=[]
 if d.exists():
  if scan:import OpenEXR
  for f in d.glob('*.exr'):
   if not f.stem.isdigit():continue
   k=int(f.stem)
   if k not in span:continue
   if f.stat().st_size<300:bad.append(k);continue
   if scan:
    try:
     with OpenEXR.File(str(f),header_only=True)as fp:
      hdr=fp.header()
      lo,hi=hdr['dataWindow'];w,h=map(int,hi-lo+1)
      if (w,h)!=(p.w,p.h)or not {'R','G','B'}.issubset(c.name for c in hdr['channels']):raise ValueError(str(f))
    except Exception as err:bad.append(k);continue
   ok.add(k)
 log=P/'tmp'/('render_'+p.name+'.log')
 info={}
 if log.exists():
  with log.open('rb') as g:
   head=g.read(1024*1024).decode('utf-8','ignore')
   g.seek(max(0,log.stat().st_size-512*1024))
   tail=g.read().decode('utf-8','ignore')
  timing=re.findall(r'FRAME \S+ (\d+) \d+ cost ([\d.]+) average ([\d.]+)',tail)
  samples=re.search(r'\| Sample \d+/(\d+)',head)
  if samples:info['samples_in_log']=int(samples[1])
  if timing:
   k,c,t=timing[-1]
   info.update(avg_seconds=float(t),last_frame=int(k),recent_seconds=round(sum(float(z[1])for z in timing[-10:])/min(10,len(timing)),3))
 return dict(name=p.name,expected=len(span),frames=len(ok),missing=sorted(span-ok),invalid=bad,**info)
def status(scan=False):
 results=[fset(p,scan) for p in PLAN]
 count=sum(g['frames']for g in results);goal=sum(g['expected']for g in results)
 masters=[s for s in SHOTS if master_path(s).is_file()]
 print(f'EXR {count}/{goal}, {goal-count} left. ProRes {len(masters)}/{len(SHOTS)}, {sum(s.num for s in masters)}/4400 frames.')
 active=[g for g in results if g['frames']and g['missing']]
 for g in active:print(g['name'],str(g['frames'])+'/'+str(g['expected']),g.get('avg_seconds'),g.get('recent_seconds'),'s/f','invalid',g['invalid'][:2])
 nextup=[g for g in results if g['missing']]
 if nextup:print('Queue',', '.join(r['name'] for r in nextup[:4]))
 for g,p in zip(results,PLAN):
  if g.get('samples_in_log',p.maxspp)!=p.maxspp:print('Check sample limit',p.name,g['samples_in_log'],p.maxspp)
 if scan:
  dest=P/'qa/checks/render-source.json'
  dest.parent.mkdir(exist_ok=True,parents=True)
  dest.write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding='utf-8')
  if count!=goal:raise SystemExit(2)
 return results
if __name__=='__main__':status('scan' in sys.argv)

