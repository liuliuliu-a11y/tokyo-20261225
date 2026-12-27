"""Set Rec.709 for intermediate files using FFmpeg bitstream metadata. No transcode."""
from negs import *
def hashes(file,frames):
 out=[]
 for j in frames:
  q=subprocess.check_output(['ffmpeg','-v','error','-threads','4','-ss',f'{j/25:.5f}','-i',str(file),'-map','0:v:0','-frames:v','1','-f','md5','pipe:1'])
  out.append(q.strip())
 return out
def run():
 for s in SHOTS:
  path=master_path(s)
  if not path.exists():continue
  info=metadata(path)
  if info.get('color_transfer')==info.get('color_primaries')=='bt709':continue
  tmp=path.with_suffix('.colors.mov')
  args=['ffmpeg','-loglevel','error','-y','-i',str(path),'-map','0:v:0','-c','copy','-bsf:v','prores_metadata=color_primaries=bt709:color_trc=bt709:colorspace=bt709','-color_trc','bt709','-colorspace','bt709','-color_primaries','bt709','-movflags','+write_colr','-timecode',f'00:{s.start//1500:02d}:{s.start//25%60:02d}:{s.start%25:02d}',str(tmp)]
  subprocess.run(args,check=True)
  tagged=verify(tmp,info['width'],info['height'],s.num)
  if tagged.get('color_transfer')!=tagged.get('color_primaries')or tagged.get('color_transfer')!='bt709':raise ValueError(tagged)
  checks=[0,s.num//2,s.num-1]
  if hashes(tmp,checks)!=hashes(path,checks):raise ValueError('image changed')
  os.replace(tmp,path)
  print('Rec.709, checked start/middle/end pixel hashes',path.name,flush=True)
if __name__=='__main__':run()

