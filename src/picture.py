"""OpenEXR to AgX, restrained lens halation, travelling wipes, optical iris, colour and grain."""
from color import *
from sequence import *
import blueprint as bp
LOOKS={
 # f-stop offset, halation, chroma, horizontal reflection
 'bay_morning':(-.049,.302,1.112,.072),'metropolis_sky':(.041,.303,1.134,.011),
 'metropolis_skyfix':(.067,.337,1.128,.011),
 'rail_river':(.016,.282,1.104,.086),'rail_train':(-.032,.284,1.081,.067),
 'asakusa_spring':(-.028,.279,1.041,.01),'asakusa_gate':(.004,.293,1.064,.021),
 'asakusa_market':(-.051,.261,1.047,.0),'asakusa_pagoda':(.012,.312,1.075,.047),
 'ginza_clock':(-.011,.324,1.092,.124),'ginza_sun':(-.016,.367,1.097,.146),
 'rail_return':(.09,.616,1.112,.229),'ginza_night':(-.12,.574,1.08,.244),
 'neon_street':(-1.331,.483,1.113,.272),'neon_taxi':(-1.201,.561,1.102,.271),
 'neon_lane':(-.65,.483,1.056,.167),'record_bar':(-.033,.446,1.057,.102),
 'record_needle':(-.012,.534,1.061,.123),'record_room':(.041,.526,1.079,.188),
 'homes_window':(.143,.458,1.074,.058),'homes_lane':(.152,.591,1.139,.136),
 'bay_lights':(.146,.784,1.12,.319),'rail_boat':(.096,.762,1.113,.311),
 'bay_end':(.156,.811,1.126,.291),
 'metropolis_mapw':(.079,.193,1.04,0),
 'metropolis_map':(.065,.32,1.112,.061),'table_cinema':(.063,.541,1.087,.134),
 'table_orbit':(.062,.476,1.127,.117),'table_dolly':(.043,.431,1.087,.119),'table_track':(.051,.468,1.087,.108)
}
def exposed(k,q):
 ev,glow,sat,streak=LOOKS.get(k,(.005,.232,1.065,0))
 return grade(q,ev,glow,sat,streak=streak)
def center_crop(a,w=0):
 h,orig=a.shape[:2];target=round(h*16/9)
 st=(orig-target)//2
 if st<0:raise ValueError('Unexpected aspect '+str(a.shape))
 pic=a[:,st:st+target]
 w=w or orig
 return pic if pic.shape[1]==w else cv2.resize(pic,(w,w*9//16),interpolation=cv2.INTER_CUBIC)
@functools.lru_cache(maxsize=80)
def charts(name):
 return sorted((int(p.stem[-4:]),p)for p in (P/'qa/stills').glob(name+'_????.jpg'))
def still(name,j,w,interpolate=False):
 opts=charts(name)
 _,f=min(opts,key=lambda z:abs(z[0]-j))
 x=cv2.cvtColor(cv2.imread(str(f)),cv2.COLOR_BGR2RGB)
 return cv2.resize(x,(w,round(w*(9/16 if name.startswith(('table_','metropolis_map'))else .45))),interpolation=cv2.INTER_AREA if w<x.shape[1]else cv2.INTER_CUBIC).astype(np.float32)*(1/255)
def expose(name,j,w=3840,proof=False):
 if name.startswith('metropolis_tokyo+'):return twilight(j,w)
 if proof and not (P/'renders'/name/f'{j:04}.exr').is_file():return still(name,j,w)
 return exposed(name,readexr(name,j,w))


def develops(f,w=3840,proof=False):
 sh,j=loc(f)
 if sh.ix>=10:
  pic=expose(sh.name,j,w,proof)
  if sh.ix==10:pic*=float(smooth((j+.26)/8.41))
  # A slight darkening as the bay recedes. The fade to black follows the end titles.
  if sh.name=='bay_end':pic*=1.-.421*float(smooth((j-82)/91.))
 else:pic=process(sh,j,w,proof)
 return pic
def process(sh,j,w,proof):
 k=sh.name
 if sh.ix==9:return np.zeros((w*9//16,w,3),'f')
 if sh.ix==0:
  if j<=31:
   main=center_crop(twilight(172+j,w))
   if j<=14:return main
  if j<=116:
   raw=expose('metropolis_mapw',j,w,proof)
   if j<=78:
    lines=bp.lighttrace(raw,j)
    if j<=31:
     a=float(smooth((j-14)/17.))
     return cv2.addWeighted(main,1.-a,lines,a,0.)
    if j<=49:return lines
   clay=bp.claycontrast(raw,1.255)
   if j<=78:return bp.sweep(lines,clay,(j-49)/29.,1,False,-.184)
   if j<=81:return clay
  color=expose(k,j,w,proof)
  if j<=116:return bp.sweep(clay,color,(j-81)/35.,1,True,.193)
  return color
 if sh.ix in (1,2,3):
  blue,st,stop=[(22,45,80),(0,7,37),(0,4,33)][sh.ix-1]
  if j<stop:
   gray=bp.claycontrast(expose(k+'w',j,w,proof),.87)
   if blue and j<=blue:
    ink=bp.blueprint(gray)
    return bp.sweep(ink,gray,(j-6.)/(blue-6.),-1,False,.144)
   if j<=st:return gray
  full=expose(k,j,w,proof)
  if j>=stop:return full
  return bp.sweep(gray,full,(j-st)/(stop-st),-1 if sh.ix==2 else 1,True,.179*(-1 if sh.ix==2 else 1))
 if sh.ix==4:
  pic=center_crop(expose('neon_street',j,w,proof))
  if j>=53:return pic
  # Power up the rows of signage from the vanishing point outwards.
  v,u=np.ogrid[0:pic.shape[0],0:pic.shape[1]]
  dist=np.abs(u.astype('f')/w-.5)*1.426+(.655-v.astype('f')/pic.shape[0])*.576
  uv=smooth((j/36.-dist-.06)*5.4).astype('f')
  fac=float(smooth((j-39.)/14.))
  mix=fac+uv*(1-fac)
  gray=cv2.cvtColor(pic,cv2.COLOR_RGB2GRAY)
  if j<27:cold=bp.blueprint(pic)
  else:cold=None
  gel=bp.colorize(gray,(.386,.501,.609))
  if cold is not None:
   q=float(smooth((j-3.)/24.))
   gel=cv2.addWeighted(cold,1.-q,gel,q,0.)
  glow=4*mix*(1.-mix)
  out=cv2.blendLinear(gel,pic,1.-mix,mix)
  return out+bp.colorize(glow*np.clip(gray-.289,0,1),(.434,.235,.112))
 if sh.ix==5:
  if j>11:return expose(k,j,w,proof)
  if proof and not(P/'renders'/k/f'{j:04}.exr').exists():
   front=still(k,j,w)
   red,g,b=cv2.split(front)
   mat=np.clip((g-.5*(red+b)-.042)/.114,0.,1.)
   front[:,:,1]=np.minimum(g,np.maximum(red,b)+.031)
  else:
   frame=readexr(k,j,w)
   r,g,b=cv2.split(frame)
   key=(g-(r+b)*.5)
   mat=np.clip(key/7.,0.,1.)
   mat[mat<.004]=0.
   mat[mat>.991]=1.
   frame[:,:,1]=np.clip(g-mat*7.,np.minimum((r+b)*.386,g),np.maximum(r,b)*1.084+.0007)
   frame/=np.maximum(.019,1.-mat)[:,:,None]
   front=exposed(k,np.maximum(0,frame))
   mat=cv2.GaussianBlur(mat,(0,0),max(.236,w/6400.))
  neon=center_crop(expose('neon_street',70+j,w,proof))
  if j>2:neon=cv2.GaussianBlur(neon,(0,0),max(.23,(j-2.)**1.4*w/8753.))
  return cv2.blendLinear(front,neon,1.-mat,mat)
 n=(71,72,74)[sh.ix-6]
 if j<=n:return expose(k,j,w,proof)
 t=(j-n-1)/(sh.num-n-1)
 if sh.ix==6:a=twilight(round(65+t*96),w)
 elif sh.ix==7:a=expose('rail_train',round(48+t*56),w,proof)
 else:a=expose('asakusa_gate',round(82+t*57),w,proof)
 pic=center_crop(a)
 if j-n<=4:
  pic*=1+(.151*(1-float(smooth((j-n)/4))))
 if sh.ix==8 and j>sh.num-6:pic*=1.-float(smooth((j-(sh.num-6))/7.))
 return pic
def pixels(f,w=3840,proof=False,bits=16,grain=True):
 a=develops(f,w,proof)
 if grain and not 880<=f<890:
  amt=.00281 if f<890 else .00383
  # Calibrated for UHD. Average grain in downscaled review copies.
  a=dither(a,483370+f,amt*min(1.,w/3012.))
 a=np.clip(a,0.,1.,out=a)
 return (a*((1<<bits)-1)+.5).astype('uint16'if bits>8 else'uint8')

