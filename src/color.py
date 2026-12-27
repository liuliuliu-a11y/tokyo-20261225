"""Linear EXR handling and print emulation. Camera effects precede the AgX transform."""
from pathlib import Path
import os,sys,math,time,functools
from worldgeo import *
os.environ["OPENCV_IO_ENABLE_OPENEXR"]="1"
sys.path.insert(0,str(P/'tmp'/'deps'))
import cv2
import PyOpenColorIO as OC
cv2.setNumThreads(2)
config=os.environ.get("TOKYO_OCIO","E:/VideoProjects/tools/blender/blender-4.5.16-windows-x64/4.5/datafiles/colormanagement/config.ocio")
cf=OC.Config.CreateFromFile(config)
def get_processor(look='AgX - Medium High Contrast'):
 vt=OC.DisplayViewTransform(src='Linear Rec.709',display='sRGB',view='AgX')
 p=OC.LegacyViewingPipeline()
 p.setDisplayViewTransform(vt)
 p.setLooksOverride(look);p.setLooksOverrideEnabled(True)
 return p.getProcessor(cf,cf.getCurrentContext()).getDefaultCPUProcessor()
processor=get_processor()
def smooth(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def resize(pic,w,method=cv2.INTER_AREA):
 return pic if pic.shape[1]==w else cv2.resize(pic,(w,round(pic.shape[0]*w/pic.shape[1])),interpolation=method)
def readexr(name,j,w=3840,folder='renders'):
 path=P/folder/name/(str(j).zfill(4)+'.exr')
 if not path.exists():raise FileNotFoundError(str(path))
 pic=cv2.imread(str(path),-1)
 if pic is None:raise ValueError(str(path))
 pic=resize(pic,w,cv2.INTER_AREA if w<=pic.shape[1]else cv2.INTER_LANCZOS4)
 return cv2.cvtColor(pic,cv2.COLOR_BGR2RGB)
@functools.lru_cache(maxsize=8)
def lattice(w,h):
 y,x=np.ogrid[-1:1:complex(0,h),-1:1:complex(0,w)]
 r=.56*x*x+.44*y*y
 vig=1-.212*r**1.4
 return np.ascontiguousarray(np.repeat(vig[:,:,None],3,axis=2),dtype='f')
def glare(src,strength=1,streak=.0):
 h,w=src.shape[:2]
 s=cv2.resize(src,(w//3,h//3),interpolation=cv2.INTER_AREA)
 s=np.minimum(s,16)
 # The halation layer starts below clipping. Wide lobes stay very faint.
 lum=cv2.cvtColor(s,cv2.COLOR_RGB2GRAY)
 s*=np.clip((lum-.223)*1.35,0,1)[:,:,None]
 k=max(1,w/1800.0)
 out=cv2.GaussianBlur(s,(0,0),1.31*k)*.098
 for div,sigma,gain in [(2,2.81,.162),(5,4.84,.119),(12,5.48,.075)]:
  down=cv2.resize(s,(s.shape[1]//div,s.shape[0]//div),interpolation=cv2.INTER_AREA)
  g=cv2.GaussianBlur(down,(0,0),sigma*k)
  out=cv2.addWeighted(out,1.,cv2.resize(g,(s.shape[1],s.shape[0])),gain,0)
 if streak:
  low=cv2.GaussianBlur(s,(0,0),sigmaX=24.1*k,sigmaY=.58*k)
  out+=low*(streak*.062)
 out*=np.array([1.15,1,.938],'f')*strength
 return cv2.add(src,cv2.resize(out,(w,h),interpolation=cv2.INTER_LINEAR))
def grade(pic,ev=0.,bloom=.32,sat=1.08,night=0.,vignette=True,streak=0.,seed=0,proc=processor):
 if vignette:pic=cv2.multiply(pic,lattice(pic.shape[1],pic.shape[0]))
 pic*=float(2**ev)
 if bloom>0:pic=glare(pic,bloom,streak)
 proc.applyRGB(pic)
 # A subtle cool shoulder in the blacks and an amber bias higher up the curve.
 if sat!=1.:
  chroma=np.eye(3,dtype='f')*sat+np.array([.239,.673,.088],dtype='f')[None,:]*(1-sat)
  mat=np.c_[chroma*np.array([1.025,1.014,.978],dtype='f')[:,None],np.array([-.004,.001,.021],dtype='f')]
  pic=cv2.transform(pic,mat)
 return pic
def dither(pic,seed,am=.0032):
 h,w=pic.shape[:2]
 noise=np.random.default_rng(seed).standard_normal((h,w),dtype=np.float32)
 noise*=am
 return pic+noise[:,:,None]
def eight(pic):return (pic.clip(0,1)*255+.5).astype(np.uint8)
def bgr8(pic):return cv2.cvtColor(eight(pic),cv2.COLOR_RGB2BGR)
@functools.lru_cache(maxsize=2)
def times(w,h):
 rng=np.random.default_rng(168);y=np.linspace(0,1,h,dtype='f')[:,None];x=np.linspace(0,1,w,dtype='f')[None,:]
 micro=cv2.resize(rng.uniform(-1,1,(252,375)).astype('f'),(w,h),interpolation=cv2.INTER_NEAREST)
 region=cv2.resize(rng.uniform(-1,1,(18,32)).astype('f'),(w,h),interpolation=cv2.INTER_CUBIC)
 cross=.53+.35*(x-.5)-.19*(y-.5)+.075*region+.088*micro
 return cross
def twilight(j,w=3840):
 # Identical tracked camera, independent exposures. Only window highlights get local timing.
 tn=float(smooth((j-58)/96.))
 primary=float(smooth((j-52)/106.))
 if j<52:return grade(readexr('metropolis_tokyo',j,w),.061,.33,1.131)
 if j>161:return grade(readexr('metropolis_tokyon',j,w),.13,.91,1.157,1.,streak=.33)
 a=readexr('metropolis_tokyo',j,w)
 b=readexr('metropolis_tokyon',j,w);h=b.shape[0]
 # Blend diffuse daylight in exposure space. Local window ramp has no effect on the sky.
 u=(j-52)/106.
 t=times(w,h)
 lum=cv2.cvtColor(b,cv2.COLOR_RGB2GRAY)
 mask=np.clip((lum-.103)*6.5,0,1)
 envw=float(smooth((u-.064)/.94))
 # Night scene becomes visible from the river side towards the west.
 v=smooth((u-t+.11)*4.7)
 mod=np.clip(tn+(v-tn)*mask,0,1)
 a*=float((1-primary)**1.76)
 a=cv2.add(a,cv2.multiply(b,cv2.cvtColor(mod.astype(np.float32,copy=False),cv2.COLOR_GRAY2RGB)))
 if 0<tn<1:a*=np.array([1+.14*math.sin(tn*math.pi),1,1+.108*math.sin(tn*math.pi)],dtype='f')
 return grade(a,.061+.069*tn,.33+.58*tn,1.131+.026*tn,tn,streak=.33*tn)

