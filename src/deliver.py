"""Final editorial assembly. Every shot is rendered once for each distinct set of visible captions."""
from online import *
import shutil,hashlib
R=E=P/'edit'
CACHE=P/'tmp'/'screen-cuts'
EXTRA=O/'可选版本'
BASENAME='东京·灯火正盛时'
VERSIONS={
 'native': O/(BASENAME+'_电影版_2560x1600.mp4'),
 'film': O/(BASENAME+'_满屏横版_1080p.mp4'),
 'cinema': EXTRA/(BASENAME+'_多音轨_2560x1600.mp4'),
 'record': EXTRA/(BASENAME+'_原唱无旁白_1080p.mp4'),
 'narrated': EXTRA/(BASENAME+'_完整旁白与伴奏_1080p.mp4'),
 'voice': EXTRA/(BASENAME+'_旁白与城市声_无配乐_1080p.mp4'),
 'city': EXTRA/(BASENAME+'_纯城市声_1080p.mp4'),
}
def effect(sh,flavour):
 if flavour in ('cinema','native'):return flavour
 if sh.ix==33:return {'film':'scored','record':'scored','narrated':'narrated','voice':'credits','city':'credits'}[flavour]
 if flavour in ('record','city'):return 'silent'
 active=tuple((a,b,t)for n,a,b,t in titles.captions(flavour)if a*25<sh.start+sh.num+1 and b*25>=sh.start)
 if not active:return 'silent'
 if all(t in [(a,b,c)for i,a,b,c in titles.captions('film')] for t in active):return 'film'
 return 'narrated'
def viz_file(sh,key):
 return CACHE/(f'{sh.ix+1:02}_{key}.mp4')
def do_shot(ix,profiles,redo=False):
 sh=SHOTS[ix]
 for key in sorted(set(effect(sh,v)for v in profiles),reverse=True):
  out=viz_file(sh,key)
  if key=='cinema':
   encode(out,[ix],2560,True,'film','h265',False,replace=redo,threads=7)
  elif key=='native':
   encode(out,[ix],2560,True,'film','hd',True,replace=redo,threads=6)
  else:
   style={'silent':'record','film':'film','narrated':'narrated','credits':'voice','scored':'film'}[key]
   encode(out,[ix],1920,True,style,'hd',key in ('film','narrated'),replace=redo,threads=6)
def chapters():
 rows=[';FFMETADATA1','title=东京 · 灯火正盛时','comment=东京日夜三维城市印象']
 cc=[(0,'从图纸到城市'),(500,'镜头与光圈'),(890,'灯火正盛时'),(1265,'电车与樱花'),(1615,'浅草雷门'),(2040,'六点，银座四丁目'),(2315,'东京塔亮了'),(2665,'百货店的橱窗'),(2815,'新宿不夜街'),(3080,'横丁里的两个空位'),(3205,'咖啡馆与旧唱片'),(3440,'末班车与灯下的家'),(3890,'两岸灯火'),(4215,'明天见，东京'),(4400,'')]
 for (f,c),(b,_) in zip(cc,cc[1:]):
  rows+=['[CHAPTER]','TIMEBASE=1/1000','START='+str(f*40),'END='+str(b*40),'title='+c]
 file=E/'chapters.ffmeta';file.write_text('\n'.join(rows)+'\n',encoding='utf8')
 return file
def concat(files,out):
 ff=out.with_suffix('.ffconcat')
 ff.write_text('ffconcat version 1.0\n'+''.join('file '+f.name+'\n' for f in files),encoding='utf-8')
 tmp=out.with_suffix('.part.mp4')
 args=['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-xerror','-y','-f','concat','-safe','1','-i',str(ff),'-map','0:v:0','-c:v','copy','-movflags','+faststart+write_colr','-video_track_timescale','25000',str(tmp)]
 subprocess.run(args,check=True,creationflags=PRI)
 os.replace(tmp,out);return out
def publish(flavour,replace=False):
 out=VERSIONS[flavour]
 uhd=flavour=='cinema'
 w=2560 if flavour in ('native','cinema') else 1920
 h=1600 if w==2560 else 1080
 files=[viz_file(sh,effect(sh,flavour))for sh in SHOTS]
 for f,sh in zip(files,SHOTS):verify(f,w,h,sh.num)
 video=concat(files,CACHE/('picture-'+flavour+'.mp4'));verify(video,w,h,4400)
 alt=['film','record','narrated','voice','city']if uhd else ['film'if flavour=='native' else flavour]
 mux(video,out,alt,subs=['film','narrated']if uhd else [],chapter=chapters(),replace=replace)
 return out
def preview_collection(indices,style='film'):
 # QC only. No inference about unrendered scenes.
 files=[viz_file(SHOTS[ix],effect(SHOTS[ix],style))for ix in indices]
 a=SHOTS[indices[0]].start;b=SHOTS[indices[-1]].start+SHOTS[indices[-1]].num
 if b-a!=sum(SHOTS[ix].num for ix in indices):raise ValueError('use contiguous shots')
 check=concat(files,CACHE/('slice-'+style+'.mp4'))
 is4=style in ('native','cinema')
 verify(check,2560 if is4 else 1920,1600 if is4 else 1080,b-a)
 dest=P/'tmp'/('mux-slice-'+style+'.mp4')
 mux(check,dest,['film','record','narrated','voice','city']if style=='cinema' else ['film' if style=='native'else style],offset=a/25.,secs=(b-a)/25.,excerpt=True,replace=True)
 return dest
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('mode',choices=['build','publish','slice','chapters','status'])
 ap.add_argument('shots',type=int,nargs='*')
 ap.add_argument('--versions',default='all')
 ap.add_argument('--replace',action='store_true')
 opt=ap.parse_args()
 profiles=list(VERSIONS)if opt.versions=='all'else [k for k in opt.versions.split(',') if k in VERSIONS]
 if not profiles:raise ValueError(opt.versions)
 indices=opt.shots or [s.ix for s in SHOTS if master_path(s).exists()]
 if opt.mode=='build':
  for ix in indices:do_shot(ix,profiles,opt.replace)
 elif opt.mode=='publish':
  for mode in profiles:publish(mode,opt.replace)
 elif opt.mode=='chapters':print(chapters())
 elif opt.mode=='status':
  for ix in indices:
   print(ix,SHOTS[ix].name,' '.join(k+('+' if viz_file(SHOTS[ix],k).exists()else '-')for k in sorted(set(effect(SHOTS[ix],v)for v in profiles))))
 elif opt.mode=='slice':
  for v in profiles:print(preview_collection(indices,v))

