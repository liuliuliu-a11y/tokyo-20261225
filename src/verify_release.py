"""Inspect the exported MP4, including packet timestamps, chapter text, captions and decoded sound."""
from deliver import *
from qc import Q,video_qc
from functools import lru_cache
from pathlib import Path
import re,sys
def capture(cmd):
 return subprocess.check_output(cmd,creationflags=PRI)
def probe(path,*args):
 return json.loads(capture(['ffprobe','-v','error','-of','json',*args,str(path)]))
def sections(path,secs):
 rows=probe(path,'-show_chapters')['chapters']
 return [(int(round(float(t['start_time'])*1000)),min(int(round(float(t['end_time'])*1000)),round(secs*1000)),t['tags']['title']) for t in rows if float(t['start_time'])<secs]
def picture_times(path,n=4400):
 packets=probe(path,'-show_packets','-show_entries','packet=pts_time,dts_time,duration_time,flags','-select_streams','v:0')['packets']
 seq=sorted(round(float(r['pts_time'])*1000000)for r in packets)
 if seq!=list(range(0,40000*n,40000)):raise ValueError('presentation timestamps '+str(path))
 dt=[round(float(r['dts_time'])*1000000)for r in packets]
 if not all(a<b for a,b in zip(dt,dt[1:])):raise ValueError('decode timestamps '+str(path))
 keys=set(round(float(r['pts_time'])*25)for r in packets if 'K'in r['flags'])
 if n==4400:
  absent=[s.ix for s in SHOTS if s.start not in keys]
  if absent:raise ValueError(('no keyframe at cut',absent))
 if max(np.diff(sorted(keys|{n})))>51:raise ValueError('GOP '+str(path))
 return dict(first_pts_ms=seq[0]/1000,last_pts_ms=seq[-1]/1000,frames=n,key_frames=len(keys),frame_time_ms=40)
def decode(path,stream,secs):
 b=capture(['ffmpeg','-v','error','-xerror','-nostdin','-threads','2','-i',str(path),'-map',f'0:a:{stream}','-t',str(secs),'-ar','12000','-ac','2','-f','f32le','-'])
 data=np.frombuffer(b,'<f4').reshape(-1,2)
 if abs(len(data)-12000*secs)>3:raise ValueError(('audio duration',path,len(data)))
 return data
@lru_cache(maxsize=5)
def reference(style,secs):return decode(soundtrack(style),0,secs)
def compare(path,i,style,secs):
 a=reference(style,secs);b=decode(path,i,secs)
 n=min(len(a),len(b));a=a[:n];b=b[:n]
 def corr(u,v):return round(float(np.sum(u*v,dtype='d')/np.sqrt(np.sum(u*u,dtype='d')*np.sum(v*v,dtype='d'))),7)
 both=[corr(a[:,j],b[:,j])for j in (0,1)]
 per=[]
 for k in range(0,n,12000*4):
  u=a[k:k+48000];v=b[k:k+48000]
  if np.mean(u*u)>.000002:per.append(corr(u,v))
 if min(both)<.99 or min(per)<.965:raise ValueError(('sound does not match',path,style,both,min(per)))
 return dict(name=style,stereo_correlation=both,worst_4s=min(per))
def paragraphs(raw):
 txt=raw.replace('\r','').strip().lstrip('\ufeff')
 return [(m.group(1),m.group(2).strip())for m in re.finditer(r'(\d\d:\d\d:\d\d,\d\d\d --> \d\d:\d\d:\d\d,\d\d\d)\n([^\n]+)',txt)]
def subtitles(path,sublist,secs):
 res=[]
 for k,title in enumerate(sublist):
  got=capture(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(path),'-map',f'0:s:{k}','-c:s','srt','-f','srt','-']).decode('utf8')
  expected=paragraphs((P/'audio'/(title+'.srt')).read_text(encoding='utf-8-sig'))
  if secs!=176:
   def start(tc):return 60*int(tc[3:5])+float(tc[6:12].replace(',','.'))
   expected=[e for e in expected if start(e[0])<secs]
  actual=paragraphs(got)
  if actual!=expected or not actual:raise ValueError(('captions',title,actual[:2],len(actual),len(expected)))
  res.append(len(expected))
 return res
def inspect(path,mode,secs=176):
 info=probe(path,'-show_streams','-show_format','-show_chapters')
 streams=info['streams'];by=lambda kind:[g for g in streams if g['codec_type']==kind]
 (v,)=by('video');audio=by('audio');sub=by('subtitle')
 big=mode in ('native','cinema')
 multi=mode=='cinema'
 src=['film','record','narrated','voice','city'] if multi else ['film' if big else mode]
 sublist=['film','narrated'] if multi else []
 verify(path,2560 if big else 1920,1600 if big else 1080,int(25*secs),len(src))
 if abs(float(info['format']['duration'])-secs)>.041:raise ValueError('duration '+str(path))
 if (v['codec_name'],v['pix_fmt'])!=(('hevc','yuv420p10le')if multi else ('h264','yuv420p')):raise ValueError(v['codec_name'])
 if any(v.get(p)!='bt709'for p in ('color_transfer','color_space','color_primaries')):raise ValueError('color')
 if any(int(a['sample_rate'])!=48000 or a['channels']!=2 or a['codec_name']!='aac' or a['tags']['handler_name']!=options(t)or bool(a['disposition']['default'])!=(i==0) for i,(a,t) in enumerate(zip(audio,src))):raise ValueError('audio tags')
 if len(sub)!=len(sublist):raise ValueError('subtitle count')
 ch=sections(path,secs)
 if ch!=sections(E/'chapters.ffmeta',secs)or (secs==176 and len(ch)!=14):raise ValueError(('chapters',ch))
 out=dict(file=path.name,bytes=path.stat().st_size,picture=picture_times(path,int(25*secs)),chapter_count=len(ch),width=v['width'],height=v['height'],codec=v['codec_name'],color=v['color_space'],pixel_format=v['pix_fmt'],captions=subtitles(path,sublist,secs),mix=[compare(path,i,t,secs)for i,t in enumerate(src)])
 if secs==176:
  with path.open('rb')as f:out['sha256']=hashlib.file_digest(f,'sha256').hexdigest()
  (Q/(path.stem+'-mux.json')).write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf-8')
 return out
def release(modes):
 for key in modes:
  video=VERSIONS[key]
  muxinfo=inspect(video,key)
  print(key,'packets, chapter titles and audio references OK',muxinfo['captions'],flush=True)
  log=Q/(video.stem+'.json')
  if not log.exists() or log.stat().st_mtime<video.stat().st_mtime:
   qc=video_qc(video,0,480 if key in ('native','cinema')else 384,True)
  else:qc=json.loads(log.read_text('utf8'))
  if qc['unexpected_dark']or qc['green_areas']or qc['changes_to_review']:
   print(key,'review flagged frames',qc['unexpected_dark'][:4],qc['green_areas'][:4],qc['changes_to_review'][:7],flush=True)
  if any(s['true_peak_dBTP']>=0. for s in qc['sound_checks']):raise ValueError(('peak',key))
if __name__=='__main__':
 if 'test'in sys.argv:
  for m in ('native','cinema'):
   out=inspect(P/('tmp/mux-smoketest-'+m+'.mp4'),m,31)
   print(m,out['captions'],[s['stereo_correlation']for s in out['mix']])
 else:release(sys.argv[1:] or list(VERSIONS))
