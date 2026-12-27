"""Conform the 34 clean ProRes clips. Negative numbers are never used for timecodes."""
from sequence import *
import titles
import cv2,subprocess,threading,time,os,tempfile,queue,argparse
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(2)
O=P.parents[1]/'output'/'东京_灯火正盛时'
PRI=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0)
def message(*args):print(time.strftime('%H:%M:%S'),*args,flush=True)
def meta(file):
 return json.loads(subprocess.check_output(['ffprobe','-loglevel','error','-of','json','-show_entries','stream=index,codec_type,width,height,nb_frames,codec_name,pix_fmt,duration,r_frame_rate,color_space,color_transfer,color_primaries,sample_rate,channels',str(file)]))['streams']
def verify(file,w,h,n,ns=0):
 streams=meta(file)
 info=next(s for s in streams if s['codec_type']=='video')
 if (info['width'],info['height'],int(info['nb_frames']),info['r_frame_rate'])!=(w,h,n,'25/1'):raise ValueError(info)
 audio=[r for r in streams if r['codec_type']=='audio']
 if len(audio)!=ns or any(abs(float(r['duration'])-n/25)>.044 for r in audio):raise ValueError(audio)
 return info
def raster(w,full,ix):
 return (w,w*5//8)
def readneg(sh,w=1920,full=True,start=0,end=None,threads=4):
 iw,ih=raster(w,full,sh.ix);nf=(end or sh.num)-start;n=iw*ih*6
 path=master_path(sh)
 m=meta(path)[0]
 if int(m['nb_frames'])<start+nf:raise ValueError('short master '+str(path))
 # Resample before RGB conversion, retaining both chroma channels at their source sampling.
 filt=(f'zscale=w={iw}:h={ih}:f=lanczos:matrixin=709:matrix=gbr:rangein=limited:range=full:dither=ordered,format=gbrp16le,format=rgb48le')
 a=['ffmpeg','-v','error','-hide_banner','-nostdin','-threads',str(threads),'-ss',f'{start/25:.4f}','-i',str(path),'-map','0:v:0','-frames:v',str(nf),'-an','-filter_threads','3','-vf',filt,'-f','rawvideo','pipe:1']
 rd=subprocess.Popen(a,stdout=subprocess.PIPE,bufsize=2**20,creationflags=PRI)
 try:
  for j in range(start+1,start+nf+1):
   raw=rd.stdout.read(n)
   if len(raw)!=n:raise EOFError((sh.ix,j,len(raw),n))
   yield sh,j,np.frombuffer(raw,'<u2').reshape(ih,iw,3)
  rd.stdout.close()
  if rd.wait():raise RuntimeError(path)
 finally:
  if rd.poll() is None:rd.kill();rd.wait()
def normalize(q):
 return q.astype('f')*(1/65535.)
def compose(job,full,style,talk,place=True,extra=None):
 sh,j,m=job
 f=sh.start+j-1
 if m.shape[1]==1920:m=m[60:-60]
 pic=normalize(m)
 pic=titles.draw(pic,f,full,style,talk,place)
 if extra:pic=extra(pic,f)
 pic=np.clip(pic,0.,1.,out=pic)
 return np.uint16(pic*65535.0+.5)
def encoder(dest,w,h,mode='hd',vfilter='',threads=6):
 # Store Rec.709 matrices and range in the bitstream and MP4 colr box.
 head=['ffmpeg','-v','error','-hide_banner','-nostdin','-y','-f','rawvideo','-pixel_format','rgb48le','-framerate','25','-video_size',f'{w}x{h}','-i','pipe:0','-an','-filter_threads','3']
 tf='format=gbrp16le,zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=ordered:chromal=left'
 if vfilter:tf=vfilter+','+tf
 col=['-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-chroma_sample_location','left']
 if mode in ('hd','review'):
  pixfmt='yuv420p'
  enc=['-c:v','libx264','-threads',str(threads),'-crf','15.3' if mode=='hd' else '16.5','-preset','slow'if mode=='hd'else'fast','-profile:v','high','-level:v',('5.1' if w>2048 else '4.2'),'-maxrate',('70M' if w>2048 else '42M'),'-bufsize',('82M' if w>2048 else '52M'),'-g','50','-bf','3','-x264-params','aq-mode=3:aq-strength=0.84:deblock=-1,-1']
 elif mode=='h265':
  pixfmt='yuv420p10le'
  enc=['-c:v','libx265','-preset','medium','-crf','16.3','-tag:v','hvc1','-x265-params',f'log-level=error:pools={threads}:frame-threads=3:keyint=50:bframes=5:aq-mode=3:aq-strength=0.84:colorprim=bt709:transfer=bt709:colormatrix=bt709']
 elif mode=='nv265':
  pixfmt='p010le'
  enc=['-c:v','hevc_nvenc','-profile:v','main10','-tag:v','hvc1','-preset','p7','-tune','hq','-rc','vbr','-cq','15','-b:v','0','-rc-lookahead','24','-multipass','fullres','-g','50','-bf','4','-spatial-aq','1','-aq-strength','6','-temporal-aq','1']
 elif mode=='nv264':
  pixfmt='yuv420p'
  enc=['-c:v','h264_nvenc','-profile:v','high','-preset','p7','-tune','hq','-rc','vbr','-cq','14.3','-b:v','0','-rc-lookahead','24','-g','50','-bf','3','-spatial-aq','1','-aq-strength','7']
 else:raise ValueError(mode)
 args=head+['-vf',tf+',format='+pixfmt+',setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709']+enc+col+['-movflags','+faststart+write_colr','-video_track_timescale','25000',str(dest)]
 return subprocess.Popen(args,stdin=subprocess.PIPE,creationflags=PRI,bufsize=2**20)
def encode(path,indices,w=1920,full=True,style='film',mode='hd',talk=True,place=True,replace=False,threads=6,extra=None):
 shots=[SHOTS[i]for i in indices]
 h=w*5//8 if w==2560 else w*9//16
 n=sum(s.num for s in shots)
 if path.exists()and not replace:verify(path,w,h,n);return path
 path.parent.mkdir(exist_ok=True,parents=True)
 tmp=path.with_suffix('.part.mp4')
 ff=encoder(tmp,w,h,mode,threads=threads)
 t=time.time();count=0
 try:
  with ThreadPoolExecutor(2) as workers:
   for sh in shots:
    message('online',sh.name)
    for pic in workers.map(lambda job:compose(job,full,style,talk,place,extra),readneg(sh,w,full),buffersize=3):
     if pic.shape!=(h,w,3):raise ValueError((sh.ix,pic.shape))
     ff.stdin.write(memoryview(pic));count+=1
     if count%125==0:message('write',count,n,'frames',round(count/(time.time()-t),2),'fps')
  ff.stdin.close()
  if ff.wait():raise RuntimeError('encode failed')
 finally:
  if ff.poll() is None:ff.kill();ff.wait()
 verify(tmp,w,h,n)
 os.replace(tmp,path)
 message('picture',path,round(path.stat().st_size/1024**2,2),'MB')
 return path
def soundtrack(style):return P/'audio'/('mix-'+style+'.wav')
def options(selected):
 return {'film':'原唱 · 电影旁白','record':'原唱 · 无旁白','narrated':'中文讲述 · 伴奏','voice':'中文讲述 · 无音乐','city':'城市环境声'}[selected]
def mux(visual,out,styles,offset=0,secs=176,subs=None,chapter=None,excerpt=False,title='东京 · 灯火正盛时',replace=False):
 args=['ffmpeg','-v','error','-hide_banner','-nostdin','-y','-i',str(visual)]
 if out.exists() and not replace:raise FileExistsError(out)
 out.parent.mkdir(exist_ok=True,parents=True)
 tmp=out.with_suffix('.part.mp4')
 for style in styles:args+=['-ss',str(offset),'-t',str(secs),'-i',str(soundtrack(style))]
 for k in (subs or []):args+=['-i',str(P/'audio'/(k+'.srt'))]
 if chapter:args+=['-f','ffmetadata','-i',str(chapter)]
 args+=['-map','0:v:0','-c:v','copy']
 for i,style in enumerate(styles):
  lang='jpn' if style=='record' else 'und' if style=='city' else 'zho'
  args+=['-map',str(1+i)+':a:0',f'-metadata:s:a:{i}','language='+lang,f'-metadata:s:a:{i}','handler_name='+options(style),f'-disposition:a:{i}','default'if i==0 else'0']
 for i,k in enumerate(subs or []):
  args+=['-map',str(len(styles)+1+i)+':s:0',f'-metadata:s:s:{i}','language=zho',f'-metadata:s:s:{i}','handler_name='+options(k)+' · 字幕',f'-disposition:s:{i}','0']
 if chapter:args+=['-map_chapters',str(1+len(styles)+len(subs or []))]
 else:args+=['-map_chapters','-1']
 args+=['-c:a','aac','-b:a','320k','-ar','48000','-c:s','mov_text','-map_metadata:g','-1','-metadata','title='+title,'-metadata','comment=昭和末年的繁华与今天的东京。原创三维城市动画。','-movflags','+faststart+write_colr','-t',str(secs)]
 if excerpt:args+=['-af',f'afade=t=in:d=0.45,afade=t=out:st={secs-1.06}:d=1.06']
 args+=[str(tmp)]
 subprocess.run(args,check=True,creationflags=PRI)
 info=meta(visual)[0];verify(tmp,info['width'],info['height'],round(secs*25),len(styles))
 if chapter:
  def sections(f):
   j=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_chapters','-of','json',str(f)]))
   return [(round(float(r['start_time'])*1000),min(round(float(r['end_time'])*1000),round(secs*1000)),r.get('tags',{}).get('title','')) for r in j['chapters'] if float(r['start_time'])<secs]
  want=sections(chapter);got=sections(tmp)
  if want!=got or not all(t for a,b,t in got):raise ValueError(('chapters',want,got))
 os.replace(tmp,out)
 message('mux',out,round(out.stat().st_size/1024**2,2),'MB')
def excerpt():
 start=18;stop=22
 v=encode(P/'tmp/gin-test-video.mp4',range(start,stop),mode='review',replace=True)
 # Same soundtrack, same 25 fps in/out as the film, with short fades at the extract boundary.
 mux(v,P/'qa'/'从六点的银座到东京塔亮灯_正片试剪.mp4',['film'],SHOTS[start].start/25,(SHOTS[stop].start-SHOTS[start].start)/25,excerpt=True,title='灯火正盛时 · 银座到东京塔',replace=True)
if __name__=='__main__' and 'excerpt'in sys.argv:excerpt()

