"""Sound for the original short 《灯火正盛时》. All cues in seconds from the head at 25 fps.
48 kHz stereo. Generated effects are deterministic. Local field recordings are film sources only.
"""
from pathlib import Path
import json,math,subprocess,sys,os,functools
from scipy.io import wavfile
from scipy import signal,ndimage
import numpy as np
P=Path(__file__).resolve().parents[1]
D=P/'audio';FIELD=P/'tmp'/'sounds'
S=48000;L=176;N=S*L
db=lambda value:10**(value/20)
def rms(x):return np.sqrt(np.mean(np.square(x),dtype='d')+1.e-16)
def level(x):return 20*np.log10(max(x,1.e-10))
def fade(x,aa=.012,bb=.057):
 n=len(x)
 for v,t in [(x,aa),(x[::-1],bb)]:
  k=min(n//2,round(t*S))
  if k:v[:k]*=np.sin(np.linspace(0,np.pi*.5,k,dtype='f')).reshape(-1,*([1]*(x.ndim-1)))**1.57
 return x
def filt(x,hp=0,lp=0,order=2):
 for f,mode in ((hp,'high'),(lp,'low')):
  if f>0:
   sos=signal.butter(order,f,btype=mode,fs=S,output='sos')
   x=signal.sosfilt(sos,x,axis=0).astype('f')
 return x
def stereo(x):
 return np.repeat(x[:,None],2,axis=1) if x.ndim==1 else x
def duration(t):return int(round(t*S))
def read_audio(file,offset=0,seconds=None,rate=S):
 cmd=['ffmpeg','-hide_banner','-v','error','-nostdin']
 if offset:cmd+=['-ss',str(offset)]
 cmd+=['-i',str(file),'-vn','-sn','-dn','-ac','2','-ar',str(rate)]
 if seconds:cmd+=['-t',str(seconds)]
 return np.frombuffer(subprocess.check_output(cmd+['-f','f32le','-']),'<f4').reshape(-1,2).copy()
def wave(name,x,bits=24):
 file=Path(name)
 if not file.is_absolute():file=D/file
 if bits==16:wavfile.write(file,S,np.int16(np.round(np.clip(x,-1.,1.)*32766.)))
 elif bits==32:wavfile.write(file,S,x.astype('f'))
 else:
  ch=1 if x.ndim==1 else x.shape[1]
  subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(S),'-ac',str(ch),'-i','pipe:0','-c:a','pcm_s24le',str(file)],input=x.astype('<f4',copy=False).tobytes(),check=True)
def pan(x,p,width=1):
 x=stereo(x)
 if width!=1.:
  m=np.mean(x,axis=1,keepdims=True)
  x=m+width*(x-m)
 if isinstance(p,(list,tuple)):
  p=np.interp(np.linspace(0,1,len(x)),np.linspace(0,1,len(p)),p).astype('f')
  x[:,0]*=np.sqrt(1-p);x[:,1]*=np.sqrt(1+p)
 elif p:
  x*=np.sqrt([1-p,1+p])
 return x
def ambience(x,rt=.582,wet=.23,delay=.019,lp=6100.,seed=737):
 # Decorrelated diffuse field and two early reflections. Return tails at natural length.
 n=duration(rt)
 r=np.random.default_rng(seed)
 t=np.arange(n)/S
 ir=r.normal(size=(n,2)).astype('f')*(np.exp(-t*7/rt)*np.clip((t-delay)*64,0,1))[:,None]
 ir=filt(ir,138.,lp)
 ir*=.935/(1.e-9+np.sqrt((ir**2).sum(axis=0)))
 ir[int(S*delay),0]+=.313
 ir[int(S*delay*1.38),1]+=.372
 out=signal.oaconvolve(x,ir,axes=0).astype('f')*wet
 out[:len(x)]+=x
 return out
def span(x,n):
 # For continuous beds only. Overlap the loop by a fraction of its duration.
 if len(x)<4:raise ValueError('empty take')
 while len(x)<n:
  m=min(len(x)//6,duration(.725))
  u=np.linspace(0,1,m,endpoint=False,dtype='f')[:,None]
  x=np.vstack((x[:-m],np.sqrt(1.-u)*x[-m:]+np.sqrt(u)*x[:m],x[m:]))
 return x[:n]
class Stage:
 def __init__(self):
  self.buses={k:np.zeros((N,2),'f') for k in ('air','street','detail','build','distance')}
  self.cues=[];self.rng=np.random.default_rng(1926012)
  self.index=json.loads((FIELD/'lablist.json').read_text('utf8'))
 def spot(self,key,t,vol,dur=0,at=0,*,p=0,w=1,hp=32,lp=0,rate=1,env=(.008,.031),pk=False,bus='detail',verb=0,tail=.53,curve=None,loop=False,delay=0,src=None,desc=''):
  x=src
  if x is None:
   path=FIELD/(key+'.mp3') if key in self.index else D/'anyaudio'/(key+'.wav')
   x=read_audio(path,at,(dur*rate+.063) if dur else None,round(S/rate))
  if not len(x):raise ValueError(key+' has no audio')
  x=stereo(x.copy().astype('f',copy=False))
  if dur:
   n=duration(dur)
   if loop:x=span(x,n)
   else:x=x[:n]
  x=filt(x,hp,lp)
  if delay:
   c=1 if delay>0 else 0;k=int(S*abs(delay))
   x[k:,c]=x[:-k,c];x[:k,c]=0.
  s=max(.0000001,rms(x));peak=np.max(np.abs(x))
  gain=db(vol)/(max(peak,1e-6) if pk else max(s,peak/9))
  x*=gain
  if curve is not None:
   xp,yp=zip(*curve)
   x*=np.interp(np.linspace(0,1.,len(x)),xp,np.power(10.,np.array(yp)*.05)).astype('f')[:,None]
  fade(x,*env)
  x=pan(x,p,w)
  if verb:x=ambience(x,tail,verb,seed=int(t*300)+4964)
  self.put(bus,t,x)
  self.cues.append([round(t,4),round(t+len(x)/S,4),bus,key,vol,'peak' if pk else 'rms',at,rate,desc or self.index.get(key,[key])[0]])
  return len(x)/S
 def put(self,bus,t,x):
  a=duration(t);b=min(a+len(x),N)
  if a<0:x=x[-a:];a=0
  if a>=b:return
  self.buses[bus][a:b]+=x[:b-a]
 def air(self,key,a,b,vol,at=0,env=(1.2,1.7),**kw):
  return self.spot(key,a,vol,b-a,at,loop=True,bus='air',env=env,**kw)
 def field(self,key,a,b,vol,at=0,env=(.54,.71),**kw):
  return self.spot(key,a,vol,b-a,at,bus='street',env=env,**kw)
 def note(self,t,f,vol,dur=3.8,kind='bell',p=0,verb=.37):
  # Inharmonic partials of a struck bell, wood or brass tool. The night clocks share a casting.
  spectra={
   'bell':[(.4998,.41,2.96),(1,.98,3.2),(1.004,.44,2.61),(1.188,.38,1.95),(1.512,.145,1.41),(2.016,.81,1.31),(2.625,.235,.93),(3.037,.39,.817),(3.96,.183,.298),(4.526,.193,.25),(5.202,.121,.113),(6.98,.051,.072)],
   'temple':[(.999,.94,4.25),(1.008,.463,4.75),(1.664,.61,2.08),(2.313,.183,1.61),(2.95,.273,.881),(3.284,.267,.757),(4.211,.11,.433),(5.391,.079,.312),(6.21,.056,.41),(7.2,.076,.176)],
   'glass':[(1,1.,.81),(1.0018,.465,.61),(2.583,.381,.31),(3.91,.103,.261),(4.77,.053,.081)],
   'wood':[(1,1,.028),(2.137,.455,.014),(3.539,.733,.011),(4.23,.471,.013),(7.14,.246,.004),(12.791,.248,.003)],
   'brass':[(1,.396,.0444),(1.508,.292,.0251),(2.4,.227,.0931),(2.767,.19,.029),(3.619,.163,.069),(4.224,.238,.021),(6.603,.214,.018),(8.457,.103,.083)]}
  u=np.arange(duration(dur))/S
  y=0.
  for h,q,e in spectra[kind]:
   if h*f>18500:continue
   y=y+np.sin(2*np.pi*(f*h)*u+self.rng.random()*.215)*q*np.exp(-u/e)
  y+=filt(self.rng.standard_normal(len(u)),f,6820.)*.152*np.exp(-u/.006)
  long=kind in ('bell','temple','glass')
  return self.spot('modal-'+kind,t,vol,src=y,p=p,env=((.011 if long else .00089),min(.93,dur*.36)),pk=True,verb=verb,tail=2.6 if long else .39,bus='distance'if long else'build')
 def swish(self,t,dur,vol,low=134.,hi=2100.,p=(-.6,.6),peak=.64,bus='build',desc='掠过'):
  n=duration(dur);r=self.rng
  x=r.normal(size=(n,2));x[:,1]=.64*x[:,0]+.744*x[:,1]
  u=np.linspace(0,1,n,dtype='f')
  x=filt(x,low*.463,low*1.963)*.81+filt(x,low,hi)*.27
  lift=np.exp(-((u-peak)/(.237 if peak<.81 else .263))**2)
  x*=lift[:,None]
  return self.spot('air-swish',t,vol-(2.88 if bus=='build'else 0),dur,src=x,p=p,w=.775,bus=bus,env=(dur*.28,dur*.23),desc=desc)
 def motor(self,t,dur,vol,hz=313.,p=0,rev=False):
  u=np.arange(duration(dur))/S
  f=hz*(.59+.463*np.sin(u*np.pi/dur)**.51+.18*u/dur)
  ph=2*np.pi*np.cumsum(f)/S
  y=.135*np.sin(ph)+.116*np.sin(ph*1.994)+.035*np.sin(ph*3.1)
  y+=filt(self.rng.standard_normal(len(u)),233.,2181.)*(.527+np.sin(ph*.346)*.317)
  if rev:y=y[::-1]
  self.spot('focus-servo',t,vol-2.1,src=y,p=p,env=(.023,.063),bus='build',verb=.23)
 def disc(self,t=135.08):
  n=duration(7.841);r=self.rng
  h=np.arange(n)/S
  rumble=filt(r.normal(size=n),29,104)*.672
  static=filt(r.normal(size=(n,2)),180,9120)*.112
  y=static+rumble[:,None]
  for i in range(1032):
   a=int(r.uniform(0,n-100))
   w=int(r.uniform(4,87));k=np.arange(w)
   pulse=r.choice([-1,1])*(r.pareto(2.)+.065)*np.exp(-k/(w*.261))
   y[a:a+w]+=np.minimum(pulse,1.65).clip(-1.7,1.65)[:,None]*np.array([1.,r.uniform(.321,1.241)])
  # A dust spot returns once per revolution at 45 RPM.
  for i in range(6):
   a=duration(.204+4*i/3)
   y[a:a+910]+=np.exp(-np.arange(910)[:,None]/117.)*r.normal(size=(910,1))*.88
  self.spot('vinyl-groove',t,-36.6,src=y,hp=36,lp=8500,env=(.003,1.592),w=.715,curve=[(0,0),(.19,2),(.46,-2),(.95,-5)],desc='唱片底噪及周期间隙')
  k=np.arange(duration(.409))/S
  hit=filt(r.normal(size=len(k)),316,8061)*1.7*np.exp(-k/.0065)
  hit+=np.sin(2*np.pi*(169+116*np.exp(-k/.001))*k)*.78*np.exp(-k/.026)
  hit+=np.sin(2*np.pi*81*k)*.316*np.exp(-k/.047)
  self.spot('needle-drop',t,-12.8,src=hit,pk=True,p=-.09,env=(.00024,.1),verb=.135,desc='唱针接触')


def prologue(s:Stage):
 play=s.spot;air=s.air;field=s.field
 # From a city at night to pencil, paper, timber and machinery.
 air('e1-1',0,7.63,-36.3,.89,(.17,1.8),hp=65,lp=1250,rate=.849)
 air('e1-7',0,1.48,-32.3,45.77,(.19,.82),hp=118,lp=3350)
 s.swish(0,1.63,-28.,65,680,p=(.18,-.22),peak=.22)
 s.note(.18,425.2,-22.5,3.91,'bell',.12,.463)
 play('v2-83',.579,-19.7,rate=.876,p=-.14,pk=True,bus='build')
 play('v2-75',.893,-29.4,1.54,.04,rate=1.19,p=(-.47,.18),lp=5990,bus='build',env=(.045,.287))
 s.swish(1.833,1.399,-31.4,192,2630,(-.71,.626))
 s.swish(3.146,1.592,-31.0,111,3240,(-.83,.674))
 for k,t in enumerate([1.3,1.47,1.64,1.741,1.868,2.018,2.156,2.5,3.28,4.43,4.52,4.62,4.8,5.07]):
  s.note(t,495+13*(k%6),-28.1+(k%3),.215,'brass',math.sin(k*2)*.42,.31)
 air('e1-5',4.09,11.26,-37.4,17.27,(1.211,1.4),hp=89,lp=4200)
 play('a1-58',5.21,-35.8,2.31,.521,rate=.972,p=-.417,lp=6511,verb=.336,env=(.271,.723))
 play('cut-noise',6.754,-20.8,rate=.678,p=-.071,pk=True,verb=.264,bus='build')
 s.swish(6.48,1.282,-29.8,204,2330,(0.,-.314))
 s.swish(7.678,2.32,-33.1,98,1280,(-.362,.544))
 # Eaves and beams seat at Blender frames 93 + level * 2.41.
 for i in range(12):
  t=(170+92+2.41*i)/25
  pan=(-1 if i%2 else 1)*(.48-i*.028)
  s.note(t,203.5+i*15.,-19.1-(i%2)*3.13,.21,'wood',pan,.261)
  play('v3-26',t+.002,-18.4-(i%2)*2.845,pk=True,rate=.612+.036*i,p=pan,env=(.0008,.041),bus='build')
 s.note(11.571,1397.21,-23.41,1.87,'glass',.051,.521)
 air('e1-4',10.521,14.947,-36.,18.22,(1.622,.91),hp=93.,lp=2180.)
 play('v1-6',11.75,-24.4,2.141,2.62,rate=.84,p=(-.68,.13),pk=True,verb=.221,env=(.18,.282))
 s.swish(11.614,1.353,-32.1,170,2710,p=(-.744,.62))
 s.swish(13.461,1.573,-30.9,84,1774,p=(.539,-.697))
 air('e1-3',13.247,20.32,-35.8,45.24,(1.457,1.01),lp=2628,hp=95)
 for i in range(38):
  t=14.425+2.2*(.37*i/38+.63*(.5-.5*math.cos(np.pi*i/38)))
  s.note(t,636+30*(i%2),-29.62+(i%7==0)*3,.096,'brass',.093*math.sin(i*.9),.162)
 play('v3-84',14.363,-23.2,2.48,.05,pk=True,rate=1.436,p=.178,bus='build')
 play('v3-113',16.622,-19.74,rate=.895,pk=True,bus='build')
 s.note(16.64,329.635,-13.72,3.71,'bell',-.115,.493)
 field('e1-7',16.68,20.596,-31.64,16.41,env=(1.12,.431),hp=165,lp=4580)
 play('v3-113',17.394,-21.7,pk=True,p=-.737,rate=1.118,bus='build')
 for k,t in enumerate([17.582,17.677,17.98,18.33,18.46,18.881,18.941,19.105,19.207]):
  play('key-click',t,-24.39+k%3,pk=True,rate=.619+k%5*.128,p=.72*math.sin(k*2.437),env=(.00043,.073),bus='build')
  s.note(t,1196.+(k*952.)%1152,-29.24,.183,'brass',-.621*math.sin(k*1.21),.3)
 play('interference',17.227,-41.2,.901,.02,lp=1874,bus='build',env=(.095,.245))
 # Closing iris, exploded objective, focus rings and reset.
 air('e1-1',19.66,35.41,-37.36,.12,(.613,.561),hp=54,lp=832,rate=.664)
 s.motor(19.976,.433,-28.5,582,.026)
 play('v3-136',20.144,-20.4,.435,.594,rate=1.,pk=True,bus='build')
 play('m1-115',20.351,-14.67,rate=.868,pk=True,verb=.246,bus='build')
 s.motor(20.723,.694,-33.68,362.,(-.086,-.47))
 s.swish(20.412,1.019,-30.16,217,2551,(.481,-.487))
 for k in range(9):
  s.note(20.767+k*.0718,553+k*61,-23.86,.171,'brass',.351-.068*k,.234)
 play('v3-136',21.055,-22.4,.942,1.412,rate=1.07,pk=True,bus='build')
 s.motor(21.771,.453,-31.5,479.,(-.527,.028),True)
 s.swish(21.631,.774,-28.87,164.,1469.,(-.43,.16))
 play('v3-113',22.196,-15.71,pk=True,rate=.721,verb=.247,bus='build')
 play('cut-noise',22.342,-19.47,pk=True,rate=.617,verb=.372,bus='build')
 # Three camera travel patterns. Full colour rushes come in on the detent.
 for i,(a,b) in enumerate([(22.48,25.32),(26.6,29.48),(30.8,33.76)]):
  s.motor(a+.058,b-a-.119,-39.5,[153.,192.,161.][i],(-.457,.481))
  s.swish(a-.216,1.151,-33.8,156.,2280.-243*i,(-.326,.6))
  for k in range(12):
   s.note(a+.068+k*.227,333.+k%3*91,-36.+k%4*.791,.13,'wood',-.42+.079*k,.365)
  s.swish(b-.613,.786,-28.61+i*.2,109.+52*i,3610.-612*i,(-.773,.462),peak=.754)
  play('m1-115',b-.063,-17.52,pk=True,rate=1.012+i*.074,verb=.203,bus='build')
  play('filter-snap',b+.003,-19.527,pk=True,rate=.613+i*.05,verb=.423,bus='build')
 air('e1-2',23.54,26.743,-31.64,23.04,(1.783,.48),hp=144,lp=2312)
 field('m1-3',26.382,31.146,-30.3,.373,env=(.877,.832),p=(.726,.224,-.4),lp=3641,curve=[(0,-5),(.532,-5),(.71,4),(1,0)])
 play('m1-9',29.122,-30.3,1.891,6.79,env=(.282,.448),p=(.531,-.49),hp=68.,w=.751)
 field('e1-4',31.152,35.388,-33.21,47.23,env=(1.38,.462),lp=4410)
 play('v1-6',33.124,-23.2,2.224,7.05,rate=1.168,p=(.448,-.394),pk=True,verb=.331,env=(.231,.18))
 s.swish(34.595,.778,-30.74,91,2071,(.614,-.133))
 play('cut-noise',35.174,-19.1,pk=True,rate=.547,verb=.425,tail=1.41,bus='build')


def morning(s:Stage):
 play=s.spot;air=s.air;field=s.field
 # At the bay, water and an answering horn establish depth. Overlap leads cuts by a few frames.
 air('e1-29',35.266,45.41,-32.217,4.7,(1.268,2.691),lp=3264,hp=45,p=.147,curve=[(0,-2),(.189,3),(.331,0),(.65,-2),(1,1)])
 air('e1-25',35.125,43.415,-33.72,46.9,(1.955,1.834),p=-.091,lp=3565.,hp=153)
 air('e1-1',37.269,52.97,-32.67,1.23,(4.731,3.328),rate=.834,lp=1430.,hp=59.)
 s.swish(40.04,6.385,-37.41,76,573,(-.36,.23),peak=.53,bus='air',desc='海风')
 play('a1-82',40.638,-34.4,2.847,9.64,p=(-.482,-.08),rate=.957,lp=4992,env=(.241,.498),verb=.45,tail=1.68)
 field('e1-2',42.198,51.187,-35.634,34.4,env=(2.737,1.382),hp=118,lp=1133,rate=.843,w=.82)
 s.swish(45.68,5.441,-38.1,129.,819.,(.29,-.39),peak=.665,bus='air',desc='高空风')
 play('m2-5',46.224,-39.3,5.41,.441,env=(.431,1.21),rate=.848,p=(.37,-.67),lp=900.,verb=.29,tail=1.411)
 # The white birds, the wake and the deck on the Sumida.
 air('e1-25',49.229,58.13,-30.9,15.41,(1.171,2.935),hp=83,lp=6247,p=.037)
 air('e1-30',49.635,56.242,-35.2,36.11,(1.81,1.17),lp=4922,p=(.15,.38))
 play('a1-82',50.533,-33.4,3.683,.982,p=(-.617,-.379,.336,.683),rate=.843,lp=4440.,env=(.449,1.051),verb=.343,tail=1.341)
 play('a1-97',51.336,-20.18,1.611,.023,p=(-.432,.661),pk=True,rate=.927,env=(.027,.563),verb=.34,tail=.931)
 play('a1-97',52.228,-23.13,1.312,.121,p=(-.614,.337),pk=True,rate=1.147,env=(.027,.368),verb=.23,tail=1.04)
 field('e1-3',50.247,61.69,-36.5,27.67,env=(1.907,1.429),lp=1472,hp=95)
 field('m1-4',50.928,56.995,-35.42,.01,p=(.348,-.114,-.41),env=(1.57,1.198),lp=1157.,hp=67)
 play('m1-2',54.428,-25.42,1.657,.275,p=.309,rate=.932,lp=3431.,pk=True,verb=.613,tail=1.923,env=(.13,.623))
 field('m1-3',53.379,61.441,-25.2,.113,env=(1.753,1.221),p=(.487,.196,-.286,-.58),lp=7837,hp=41,w=.83,verb=.17,tail=1.57,curve=[(0,-9),(.174,-8),(.32,-.81),(.636,1.39),(.89,-1.6),(1,-5)])
 play('m1-9',55.432,-28.9,5.389,15.423,env=(.481,.698),p=(.29,-.413),lp=2031.)
 # A brief breath among the petals.
 air('e1-56',59.93,66.562,-33.75,13.24,(1.414,2.81),hp=210,lp=7239)
 air('e1-5',59.914,67.322,-33.24,27.16,(2.07,1.276),lp=3261)
 play('a1-58',60.827,-32.2,4.411,6.33,rate=.974,p=.492,verb=.337,tail=1.287,env=(.17,.728))
 s.swish(61.37,2.442,-37.1,253.,2706.,(-.447,.738),peak=.41,bus='distance',desc='花枝上的风')
 field('e1-19',61.879,66.288,-37.62,33.647,env=(1.27,1.389),lp=4124,hp=221)
 # Kaminarimon to Nakamise. Passing wooden geta are heard beneath the red lantern.
 air('e1-4',63.614,76.628,-31.63,9.111,(2.421,1.687),lp=5420,hp=108,w=1.196)
 field('e1-7',65.184,76.922,-32.05,31.59,env=(2.422,1.43),lp=4961,hp=142)
 play('v1-6',65.527,-21.11,5.42,9.251,p=(-.63,-.337,.419,.78),pk=True,rate=.91,env=(.826,.612),verb=.326,tail=.823)
 play('v1-1',66.131,-25.22,8.813,2.006,env=(.916,1.186),p=(.346,-.376),verb=.283,tail=.64,lp=5691,pk=True,rate=1.131)
 play('v3-186',67.168,-25.73,3.269,1.27,p=(.326,.798),rate=.815,env=(.341,1.563),pk=True,verb=.39,tail=1.93)
 play('e1-71',69.814,-32.83,6.619,6.041,env=(.72,1.427),p=(-.337,.229),w=.718,hp=221,lp=4920)
 play('v1-6',70.581,-22.61,4.675,1.871,p=(.739,-.773),pk=True,rate=1.071,env=(.935,.89),verb=.236,tail=.73)
 play('m2-41',73.561,-26.71,.832,.065,p=-.377,pk=True,lp=6617.,verb=.451,tail=1.33)
 air('e1-56',74.462,82.687,-37.9,21.89,(2.284,1.627),hp=147,lp=5543)
 air('e1-1',75.968,84.123,-34.84,.45,(1.714,2.581),hp=52,lp=2016)
 s.note(75.996,112.42,-14.7,6.954,'temple',-.196,.653)
 play('a1-58',78.104,-37.94,3.931,2.449,p=(.714,.44),rate=.909,verb=.362,env=(1.156,1.491))
 play('v3-186',78.787,-28.15,2.696,.06,p=.446,rate=.69,env=(.117,1.316),pk=True,verb=.437,tail=1.806)
def town(s:Stage):
 play=s.spot;air=s.air;field=s.field
 # The tower clock chimes, then joins the sounds of a busy crossing.
 air('e1-3',80.422,93.891,-30.64,6.621,(2.232,2.198),hp=58,lp=4837.,curve=[(0,-6),(.42,-3),(.57,1),(1,0)])
 play('v3-84',81.573,-23.82,3.232,.011,env=(.016,.068),rate=.987,p=-.274,pk=True,lp=6187,verb=.351,tail=.94)
 s.note(84.88,329.635,-13.16,4.141,'bell',-.074,.56)
 s.note(86.736,246.942,-17.43,4.591,'bell',.09,.601)
 field('e1-4',85.865,93.591,-31.47,61.71,env=(.964,1.701),hp=89,lp=5142.)
 field('e1-7',86.297,94.14,-33.26,41.946,env=(1.144,2.11),hp=189,lp=6745)
 play('v1-0',86.338,-25.7,6.471,3.22,env=(.82,1.291),p=(.683,-.428),verb=.214,pk=True)
 play('m2-5',88.913,-33.8,4.68,.473,p=(.64,-.437),rate=.934,env=(.48,1.217),lp=3310.)
 # Low road noise recedes to a long reflected toll, then the last few windows light up.
 air('e1-1',91.827,102.79,-31.24,.481,(1.672,1.317),hp=48,lp=1431,rate=.675)
 air('e1-3',92.927,102.66,-36.371,61.053,(1.663,1.268),rate=.93,lp=1063)
 s.swish(93.62,6.19,-35.43,94,661.,(-.433,.427),peak=.516,bus='distance',desc='塔边晚风')
 play('m1-43',93.087,-35.3,4.08,.125,rate=.815,env=(1.028,2.27),lp=835.,p=-.26,verb=.716,tail=3.24)
 for i,(a,hz) in enumerate([(95.48,653.77),(97.21,975.64),(98.877,1312.6)]):
  s.note(a,hz,-28.86+i*.513,2.842,'glass',[-.46,.237,.53][i],.74)
 play('m2-5',97.458,-36.75,5.022,.066,p=(-.58,.68),rate=.867,env=(1.417,1.437),lp=1411,verb=.399,tail=1.484)
 # A short return to the bridge, with the carriage much closer than in the day.
 field('m1-4',100.873,107.003,-26.79,.018,p=(.374,.038,-.51),env=(1.329,.781),lp=5851.,hp=58.,verb=.374,tail=1.088)
 play('m1-9',101.247,-30.32,5.873,23.813,p=(.531,-.28),env=(.446,.901),lp=3821)
 air('e1-69',104.457,108.16,-34.87,5.267,(1.243,1.029),hp=154,lp=3721,p=-.435)
 # Ginza shop windows and Shinjuku Station pavement. The crowd crosses the cut to the alley.
 field('e1-3',105.784,113.681,-30.88,81.366,env=(1.243,1.183),hp=76,lp=6293)
 field('e1-7',106.356,120.003,-31.867,18.423,env=(1.237,1.636),lp=6713,w=1.278,hp=128)
 play('v1-0',107.843,-22.64,4.454,.368,p=(-.428,.693),pk=True,rate=1.061,env=(.634,.72),verb=.251)
 play('m2-5',108.619,-33.38,5.928,.074,p=(-.721,.67),env=(.833,1.59),rate=.948,lp=4831.)
 play('m2-41',111.915,-24.79,rate=.826,p=(.56,.871),pk=True,lp=8141,verb=.293,tail=.724)
 field('e1-2',111.716,123.933,-29.64,7.536,env=(1.276,1.29),hp=69,lp=6775)
 play('v1-0',112.821,-22.52,6.124,4.319,p=(.61,-.68),pk=True,rate=1.117,env=(.872,1.197),verb=.181)
 play('v1-1',114.325,-24.981,6.041,6.497,env=(.953,1.029),p=(-.743,.574),pk=True,rate=.877)
 field('e1-3',117.877,123.686,-31.31,33.18,env=(.73,1.01),hp=47,lp=4714)
 play('m2-5',116.773,-30.8,6.157,.181,p=(.746,.361,-.38,-.826),rate=.921,env=(1.332,.931),lp=5124.)
 play('m2-9',121.729,-21.71,pk=True,p=-.41,rate=.961,verb=.511,tail=.878)
 play('m2-5',120.617,-35.12,3.423,.912,p=(.714,-.531),rate=1.077,env=(.448,1.043),lp=3724)
 # Griddle, glasses, and two vacant seats.
 field('e1-71',122.704,129.037,-28.99,.857,env=(.813,.981),hp=96,lp=7149)
 field('e1-7',122.838,128.443,-34.38,11.465,env=(.874,.916),hp=233,lp=5534)
 play('v2-26',123.03,-34.58,5.495,7.463,p=(.703,.112,-.667),rate=.877,env=(1.014,.894),lp=6289,hp=279,verb=.118)
 play('v2-41',124.287,-19.37,rate=.987,pk=True,p=.34,verb=.291,tail=.714,lp=8728)
 play('v2-36',126.615,-24.7,rate=.699,pk=True,p=-.46,verb=.222)
 play('v2-41',127.626,-23.34,rate=.857,pk=True,p=-.628,verb=.461,tail=1.03,lp=6478)


def return_home(s:Stage):
 play=s.spot;air=s.air;field=s.field
 # Quiet coffee shop. Traffic reaches the room through glass; turntable at arm's length.
 air('e1-2',127.583,144.147,-36.646,39.124,(1.772,1.638),hp=47,lp=956,w=.684)
 field('e1-71',128.034,134.654,-34.18,7.814,env=(1.177,1.482),hp=142,lp=2970,p=-.326)
 play('v2-36',128.754,-22.33,p=.32,pk=True,rate=.972,verb=.231,tail=.581)
 play('v2-83',129.712,-29.63,.665,.056,lp=3473.,p=-.417,pk=True,rate=.718,env=(.018,.327))
 play('v2-47',130.47,-25.57,p=.238,pk=True,rate=.791,verb=.259)
 play('v3-136',131.978,-28.33,.431,.018,rate=.823,pk=True,p=-.183,lp=5016)
 play('key-click',134.757,-22.83,.457,p=.148,pk=True,rate=.615,lp=6522,verb=.187)
 s.disc(135.08)
 # Last train passes from the right behind the cafe window.
 field('m1-4',137.28,143.44,-27.26,.08,p=(.811,.453,-.241,-.781),env=(1.66,1.199),lp=2522.,hp=71.,rate=.921,verb=.196,tail=.755)
 play('m1-9',138.143,-33.59,5.171,10.32,p=(.626,-.376),env=(.862,.783),lp=1670.,hp=41,rate=.893)
 play('v2-36',142.739,-26.45,pk=True,rate=.771,p=.135,verb=.092,lp=4461)
 # A hand sets down the lid of a teapot. Drift out of the window and down the lane.
 air('e1-5',141.253,157.972,-34.21,13.881,(2.526,2.691),lp=3031,hp=71,curve=[(0,-4),(.32,-6),(.58,2),(1,1)])
 field('e1-75',142.432,147.42,-35.4,10.726,env=(1.25,2.192),hp=291,lp=3548,p=(-.212,-.368),w=.686)
 play('v2-47',143.626,-22.49,p=.268,pk=True,rate=.841,verb=.136)
 play('v3-84',143.212,-25.74,5.705,.389,env=(.381,1.646),p=-.473,pk=True,lp=2683.,verb=.241,tail=.687)
 play('v3-186',146.95,-27.92,4.305,.061,p=(.431,.639),rate=.769,pk=True,env=(.112,1.917),verb=.273,tail=1.679)
 air('e1-56',146.327,155.749,-37.24,6.419,(1.769,1.953),lp=4253,hp=236.)
 play('v1-1',149.414,-23.688,6.762,.821,p=(.23,-.275,-.621),rate=.941,pk=True,env=(.433,2.182),lp=5443,verb=.347,tail=.819,curve=[(0,-.73),(.44,1.8),(1,-6.6)])
 play('m2-9',152.808,-30.4,pk=True,p=.441,rate=.891,lp=1694,verb=.66,tail=1.011)
 # The bridge cuts across the frame. Slow down in the wake of a lit boat.
 air('e1-1',154.187,163.781,-32.38,1.891,(1.781,2.672),hp=44.,lp=1931,rate=.758)
 air('e1-29',154.427,171.603,-33.53,25.103,(2.294,3.126),hp=52.,lp=2627.)
 air('e1-22',155.09,164.26,-37.63,15.18,(3.29,1.663),hp=117,lp=2188.)
 play('m2-5',154.748,-30.35,6.881,.098,p=(-.573,.454),rate=.864,env=(1.747,1.723),lp=2436,hp=82,verb=.354,tail=1.725)
 play('m2-5',157.887,-31.67,5.87,.355,p=(.52,-.664),rate=.948,env=(1.533,1.872),lp=2361.,hp=108)
 play('m1-43',159.431,-31.643,3.631,.064,p=-.324,env=(.799,1.812),rate=1.17,lp=1696,verb=.44,tail=2.36)
 air('e1-25',161.626,175.986,-29.83,28.37,(1.418,3.68),hp=89,lp=6267,p=(.27,.127,-.27),curve=[(0,2),(.46,-2),(.63,1),(1,-1)])
 field('e1-30',162.49,169.558,-33.99,53.731,env=(1.326,1.846),lp=3751,hp=94,p=(.411,-.288))
 play('m1-4',161.93,-34.87,6.193,.013,p=(.414,-.314),env=(1.447,1.73),rate=.919,lp=1481.,hp=65.,verb=.294,tail=1.079)
 air('e1-1',166.841,175.99,-36.15,1.422,(1.811,3.461),hp=53,lp=1163,rate=.65)
 air('e1-25',168.124,175.923,-35.34,71.434,(1.927,2.957),hp=216,lp=3212,p=(-.482,.04),rate=.87)
 play('m1-43',168.754,-33.81,5.367,.012,p=.276,env=(1.19,2.493),rate=.834,lp=1238,verb=.637,tail=2.166)
 s.note(171.741,329.635,-25.34,4.083,'bell',-.143,.662)
def assemble():
 stage=Stage()
 for fn in [prologue,morning,town,return_home]:
  fn(stage);print('recorded',fn.__name__,len(stage.cues),flush=True)
 x=sum(stage.buses.values())
 x=filt(x,34.,0.)
 fade(x,.098,.893)
 wave('city.wav',x)
 stage.cues.sort()
 local={i[3] for i in stage.cues if i[3] in stage.index}
 # Reference category pages, never hotlink or redistribute source samples.
 with open(P/'edit'/'录音来源.tsv','w',encoding='utf-8-sig')as f:
  f.write('本机编号\t効果音ラボ\t类别页\n')
  for k in sorted(local):
   title,page,_,_=stage.index[k]
   f.write('\t'.join([k,title.strip(),page])+'\n')
 with open(P/'edit'/'声音事件.tsv','w',encoding='utf-8-sig')as f:
  f.write('入点秒\t尾音止秒\t声部\t本机编号\t音量dB\t参考\t起始秒\t变速\t说明\n')
  for row in stage.cues:
   f.write('\t'.join(str(x) for x in row)+'\n')
 print('city',len(x)/S,'seconds. Cues',len(stage.cues),'recordings',len(local),'max',level(abs(x).max()),'rms',level(rms(x)))
if __name__=='__main__':assemble()

