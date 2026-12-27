"""Sound edit for 《灯火正盛时》. All timecodes are local to our own 25 fps cut.
The user's two local recordings are referenced. Neither track is redistributed on its own.
"""
from soundstage import *
import csv
import argparse
from scipy.ndimage import maximum_filter1d, gaussian_filter1d
BASE=35.054; LIFT=135.08
STYLES={'film':'主剪 · 原唱和七句旁白','record':'原唱与城市环境声','narrated':'完整旁白与伴奏','voice':'完整旁白与城市环境声','city':'只听城市'}
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def scale(x,ticks):
 t,g=zip(*ticks)
 k=np.interp(np.arange(len(x),dtype='f')/S,t,10**(np.array(g)*.05)).astype('f')
 x*=k[:,None] if x.ndim==2 else k
 return x
def measure(x):
 # BS.1770 K weighting at 48k. 400 ms gating blocks with 75% overlap.
 sos=np.array([[1.53512485958697,-2.69169618940638,1.19839281085285,1,-1.69065929318241,.73248077421585],[1,-2,1,1,-1.99004745483398,.99007225036621]])
 y=signal.sosfilt(sos,x,axis=0)
 q=(y[:len(y)//4800*4800].reshape(-1,4800,2)**2).sum(axis=2).mean(axis=1)
 m=np.convolve(q,np.full(4,.25),mode='valid')
 m=m[m>10**((-70.+.691)/10)]
 l=-.691+10*np.log10(m[m>=m.mean()*.1].mean())
 return l
def limit(x,ceil=-1.87):
 # RMS mixing is fixed before the limiter. Only catch isolated transients.
 k=48
 peak=np.max(abs(x.reshape((-1,k*2))),axis=1)
 a=np.minimum(0.,ceil-20*np.log10(np.maximum(peak,1.e-8)))
 need=-a
 out=np.zeros_like(need)
 g=0.
 for i,v in enumerate(need):
  g=max(float(v),g*.99137)
  out[i]=g
 out=maximum_filter1d(out,size=25)
 out=np.maximum(gaussian_filter1d(out,4),maximum_filter1d(need,size=3))
 g=np.interp(np.arange(len(x),dtype='f')/k,np.arange(len(out))+.5,10**(-out/20)).astype('f')
 x*=g[:,None]
 return float(out.max()),float(np.mean(out>.1)),g
def finish(x,goal=-16.7,split=None):
 x=filt(x,27,0.)
 base=db(goal-measure(x));x*=base
 limitdb,part,atten=limit(x)
 if split:
  base_dir=P/'edit'/'stems';base_dir.mkdir(exist_ok=True)
  test=np.zeros_like(x)
  for k,b in split.items():
   buf=filt(b,27,0.)*base
   buf*=atten[:,None]
   if np.max(np.abs(buf))>=1.:raise ValueError('check '+k+' gain')
   test+=buf
   wave(base_dir/(k+'.wav'),buf)
  err=level(np.max(abs(x-test)))
  if err> -90.:raise ValueError('stem error '+str(err))
  print('Sum compared to film mix, maximum difference',round(float(err),2),'dBFS',flush=True)
 vals={'integrated':round(float(measure(x)),2),'sample_peak':round(float(level(np.max(abs(x)))),3),'limit_peak':round(limitdb,2),'limited_pc':round(part*100,3)}
 return x,vals
def srt_time(t):
 ms=round(t*1000)
 return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def words(style):
 speech=json.loads((D/'voice_edit.json').read_text(encoding='utf8'))
 if style in ('city','record'):return []
 if style=='film':
  # The place where the backing voices in the introduction recede.
  new={5:45.405,6:48.748,19:164.386}
  return [(i,new.get(i,a),round(new.get(i,a)+b-a,4),txt) for i,(a,b,txt)in enumerate(speech,1)if i<=6 or i==19]
 return [(i,a,b,txt)for i,(a,b,txt)in enumerate(speech,1)]
def narration(style):
 x=np.zeros(N,'f');mask=np.zeros(N,'f')
 cue=words(style);out=''
 for n,(i,a,b,txt) in enumerate(cue,1):
  sr,q=wavfile.read(D/'clean'/f'{i:02}.wav')
  if sr!=S:raise RuntimeError('speech rate')
  u=duration(a);x[u:u+len(q)]=q.astype('f')/32768.*db({4:-.43,5:.32,6:.25,8:-.45,15:-.07,19:-.74}.get(i,0))
  i0=duration(a-.421);i1=duration(b+.574)
  tt=np.arange(i0,i1)/S
  g=smooth((tt-a+.421)/.416)*smooth((b+.574-tt)/.685)
  mask[i0:i1]=np.maximum(mask[i0:i1],g)
  out+=f'{n}\n{srt_time(a)} --> {srt_time(b)}\n{txt}\n\n'
 if out:
  (D/f'{style}.srt').write_text(out,encoding='utf-8-sig')
  (D/f'{style}-cues.json').write_text(json.dumps(cue,indent=2,ensure_ascii=False),encoding='utf-8')
  # Short, low-level reflections stop the voice sounding detached from the location.
  x=stereo(x)
  early=filt(x,200,4364)
  for i,ms,amt in [(0,21.4,.052),(1,28.3,.048),(1,43.71,.032),(0,61.2,-.021)]:
   n=round(ms*S/1000)
   x[n:,i]+=early[:-n,i]*amt
  if style!='voice':wave('vo-'+style+'.wav',x)
 return stereo(x),mask
def score(style,src=None):
 q=json.loads((P/'edit/music-sources.json').read_text('utf-8-sig'))
 sung=style!='narrated'
 path=Path(src or q['master' if sung else'instrumental'])
 if not path.is_file():raise FileNotFoundError('本机音源未就位 '+str(path))
 a=read_audio(path)
 if len(a)<duration(304.3) or len(a)>duration(313.8):raise ValueError('此剪辑需 5:10 左右的原版。请核对歌曲版本及时间码。')
 x=np.zeros((N,2),'f')
 # The sung pickup lands at 35.60 s. Instrumental recorded to a slightly different clock.
 lead=BASE if sung else BASE+.003
 head=a[:duration(99.851 if sung else 99.782)].copy()
 # The record in the coffee shop becomes the source of the soundtrack.
 scale(head,[(0,-.58),(7,-.58),(11,-1.652),(15,-2.68),(52,-2.68),(59.73,-2.825),(61,-2.082),(74.19,-2.082),(91.751,-2.63),(93.49,-3.12),(96.49,-3.96),(98.64,-5.181),(99.265,-8.72),(99.547,-13.6),(99.78,-28.)])
 pos=duration(96.8);p=head[pos:];thin=filt(p,337.,3814.)
 n=len(p);u=np.linspace(0,1,n,dtype='f')
 k=smooth(u*.934+.181)[:,None]
 p[:]=p*(1-k)+(.279*thin+.721*thin.mean(axis=1,keepdims=True))*.912*k
 fade(head,.074,.251)
 x[duration(lead):duration(lead)+len(head)]=head
 # The last line of the previous verse ends before the needle. Resume on the last refrain,
 # retaining the guitar fade of the original, after a brief exposed groove.
 jump=272.615 if sung else 272.384
 pos=duration(135.357)
 y=a[duration(jump):duration(jump)+N-pos].copy()
 z=y[:duration(3.424)];thin=filt(z,196,5752.)
 k=smooth(np.linspace(.0,1.394,len(z),dtype='f'))[:,None]
 z[:]=z*k+(.654*thin+.346*thin.mean(axis=1,keepdims=True))*(1-k)
 scale(y,[(0,-9.76),(.526,-5.38),(2.42,-3.78),(11.599,-3.47),(17.731,-3.427),(23.774,-3.106),(28.42,-2.25),(33.,-1.925),(36.,-2.58)])
 fade(y,.136,.193)
 x[pos:pos+len(y)]+=y
 return x
def cut(style,src=None,dest=None):
 amb=read_audio(D/'city.wav')
 assert len(amb)==N
 vo,mask=narration(style)
 active=style in ('film','record','narrated')
 msc=score(style,src) if active else np.zeros_like(amb)
 if active:
  scale(amb,[(0,4.817),(20,4.21),(33.82,4.56),(35.38,2.72),(36.884,-2.19),(41.617,-2.086),(46.891,-3.654),(50.28,-2.17),(55.27,-1.467),(56.393,-3.295),(59.527,-3.974),(61.696,-1.769),(67.55,-3.077),(74.896,-2.225),(76.232,-1.46),(80.7,-4.64),(84.52,-2.947),(84.86,.179),(85.743,-1.43),(88.563,-4.116),(92.93,-4.657),(96.261,-5.573),(101.46,-2.372),(105.75,-4.317),(117.882,-3.583),(119.23,-4.827),(122.7,-3.27),(124.293,-1.182),(126.61,-3.139),(130.355,-1.081),(134.028,1.887),(135.347,4.677),(136.8,.417),(139.21,-2.051),(142.781,-2.776),(146.015,-1.738),(151.836,-1.832),(155.65,-4.167),(161.423,-2.456),(165.8,1.326),(168.24,3.083),(171.,3.689),(175.,3.839)])
  # Window the clock, doors and trolley joints through the track without losing the beat.
  scale(amb,[(0,0),(55.13,0),(55.8,1.36),(57.47,1.),(59.34,0),(83.881,0),(84.801,3.19),(85.37,2.83),(86.618,1.31),(87.7,.46),(88.74,0),(101.02,0),(101.88,2.15),(103.05,2.26),(104.66,.27),(106.2,0),(123.5,0),(124.204,2.23),(124.65,1.77),(125.22,0),(137.32,0),(138.73,1.14),(140.62,0),(175.,0)])
  scale(msc,[(0,0),(55.263,0),(55.87,-1.),(56.77,-.73),(57.38,0),(84.17,0),(84.84,-1.963),(85.457,-1.417),(86.698,-.714),(88.66,0),(101.17,0),(101.86,-1.416),(102.91,-1.115),(103.89,0),(123.76,0),(124.245,-1.04),(124.79,-.68),(125.57,0),(176.,0)])
  if style=='narrated':msc*=db(.692)
  if len(words(style)):
   if style=='film':mask[duration(161.6):]*=.59
   msc*=np.power(10.,mask[:,None]*(-.4 if style=='narrated'else -.442))
   amb*=np.power(10.,mask[:,None]*(-.158))
  g=1.146 if style=='narrated' else 1.124
 else:
  scale(amb,[(0,4.413),(33.952,4.34),(41.254,5.9),(54.3,4.61),(56.528,2.534),(61.8,4.826),(80.93,4.772),(84.5,4.172),(97.4,4.263),(100.719,2.771),(106.432,3.743),(114.918,3.45),(119.,2.696),(123.57,4.047),(132.583,4.913),(135.353,4.914),(139.472,3.612),(143.,5.26),(152.5,6.2),(158.311,3.731),(169.17,5.623),(175.833,4.718)])
  amb*=np.power(10.,mask[:,None]*(-.197));g=1.071
 x=vo*g+amb+msc
 goal=-16.71 if active else (-17.76 if style=='voice' else -20.157)
 x,m=finish(x,goal,split={'Film-VO':vo*g,'Film-FX':amb,'Film-MX':msc}if style=='film'else None)
 file=Path(dest)if dest else D/('mix-'+style+'.wav')
 wave(file,x)
 m.update({'style':style,'name':STYLES[style],'seconds':len(x)/S,'channels':2,'rate':S,'voice_lines':len(words(style)),'song_in':BASE if active else None,'needle':LIFT,'refrain_in':135.357 if active else None})
 file.with_suffix('.json').write_text(json.dumps(m,indent=2,ensure_ascii=False),encoding='utf-8')
 print(str(file),m,flush=True)
 return file
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('styles',nargs='*')
 ap.add_argument('--source')
 ap.add_argument('--out')
 opt=ap.parse_args()
 for s in (opt.styles or list(STYLES)):cut(s,opt.source,opt.out)

