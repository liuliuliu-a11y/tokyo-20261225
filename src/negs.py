"""Create portable, editable 2560 x 1600 intermediates for the BOE panel."""
from picture import *
from native import panel_pixels,WIDTH,HEIGHT
import subprocess,concurrent.futures as cf
from collections import deque
from datetime import datetime
def mark(*args):print(time.strftime('%H:%M:%S'),*args,flush=True)
def metadata(file):
 a=subprocess.check_output(['ffprobe','-loglevel','error','-of','json','-show_entries','stream=width,height,nb_frames,codec_name,pix_fmt,r_frame_rate,color_space,color_transfer,color_primaries',str(file)])
 return json.loads(a)['streams'][0]
def verify(file,w,h,n):
 info=metadata(file)
 if (info['width'],info['height'],int(info['nb_frames']),info['codec_name'],info['r_frame_rate'])!=(w,h,n,'prores','25/1'):raise ValueError(info)
 return info
def run(ix,threads=2,replace=False):
 s=SHOTS[ix];w=WIDTH;h=HEIGHT
 path=master_path(s)
 path.parent.mkdir(exist_ok=True,parents=True)
 if path.exists() and not replace:
  verify(path,w,h,s.num)
  mark('valid',ix,s.name);return
 tmp=path.with_suffix('.part.mov')
 mark('start',ix,s.name,s.num)
 args=['ffmpeg','-v','error','-hide_banner','-nostdin','-y','-f','rawvideo','-pixel_format','rgb48le','-framerate','25','-video_size',f'{w}x{h}','-i','pipe:0','-an','-filter_threads','3','-vf','format=gbrp16le,zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=ordered,format=yuv444p10le,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709','-c:v','prores_ks','-profile:v','4','-quant_mat','hq','-alpha_bits','0','-vendor','apl0','-threads','5','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+write_colr','-metadata','title='+s.place+' / '+s.name,'-timecode',f'00:{s.start//1500:02}:{s.start//25%60:02}:{s.start%25:02}',str(tmp)]
 # Keep CPU use moderate during concurrent Cycles renders.
 ff=subprocess.Popen(args,stdin=subprocess.PIPE,creationflags=getattr(subprocess,'BELOW_NORMAL_PRIORITY_CLASS',0))
 t0=time.time()
 try:
  with cf.ThreadPoolExecutor(threads) as pool:
   for i,q in enumerate(pool.map(panel_pixels,range(s.start,s.start+s.num),buffersize=threads+1),1):
    if q.shape!=(h,w,3):raise ValueError((s,i,q.shape))
    ff.stdin.write(memoryview(q))
    if i%25==0 or i==s.num:mark('grade',s.name,i,round((time.time()-t0)/i,3),'s/f')
  ff.stdin.close()
  if ff.wait():raise RuntimeError(path)
 except:
  if ff.poll() is None:ff.kill();ff.wait()
  raise
 verify(tmp,w,h,s.num)
 os.replace(tmp,path)
 mark('master',ix,path.name,round(path.stat().st_size/1024**2,1),'MB')
if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser()
 ap.add_argument('shots',nargs='+',type=int)
 ap.add_argument('--threads',default=2,type=int);ap.add_argument('--replace',action='store_true')
 opts=ap.parse_args()
 for ix in opts.shots:run(ix,opts.threads,opts.replace)

