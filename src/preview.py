from color import *
import subprocess,concurrent.futures as cf
out=P/'qa'/'东京塔_暮色亮灯_试剪.mp4'
def pic(i):
 rgb=twilight(i,1600)
 if i in (1,50,70,90,108,119,128,145,160,185,225):cv2.imwrite(str(P/'qa'/('tower'+str(i)+'.jpg')),bgr8(rgb),[1,97])
 return eight(dither(rgb,i))
if __name__=='__main__':
 ff=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s:v','1600x720','-r','25','-i','pipe:0','-an','-c:v','libx264','-threads','5','-crf','14','-pix_fmt','yuv420p','-preset','fast','-movflags','+faststart',str(out)],stdin=subprocess.PIPE)
 with cf.ThreadPoolExecutor(4) as pool:
  for i,im in enumerate(pool.map(pic,range(1,226),buffersize=8)):
   ff.stdin.write(im)
   if i%25==0:print(i,time.strftime('%X'),flush=True)
 ff.stdin.close();print(ff.wait())

