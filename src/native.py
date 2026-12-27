"""Native 16:10 conform for the user's panel. Never stretch a 16:9 or a scope negative."""
from sequence import *
from picture import *
import picture as base
DISPLAY=json.loads((P/'edit'/'display.json').read_text(encoding='utf-8-sig'))
WIDTH=DISPLAY['width'];HEIGHT=DISPLAY['height']
OLD={'asakusa_spring','rail_river','rail_train','rail_return','rail_boat','ginza_clock','ginza_sun','ginza_night','metropolis_tokyo','metropolis_tokyon'}
# The first 2.22:1 masters have enough resolution to extract the desktop field without enlarging.
# The lens centre is allowed to follow off-centre subjects, e.g. the cafe, tower and train.
CENTER={'rail_river':(.423,.46,125),'rail_train':(.46,.495,125),'rail_return':(.496,.451,125),
 'rail_boat':(.51,.498,150),'ginza_clock':(.502,.512,125),'ginza_sun':(.506,.5,150),
 'ginza_night':(.475,.492,150),'asakusa_spring':(.521,.519,100),'metropolis_tokyo':(.488,.513,225)}
def frame10(q,k='metropolis_tokyo',j=1,w=WIDTH):
 h=w*5//8
 if q.shape[:2]==(h,w):return q
 ih,iw=q.shape[:2]
 x0,x1,n=CENTER.get(k,(.5,.5,2))
 u=float(smooth((j-1)/(n-1)))
 cx=(x0+(x1-x0)*u)*iw
 factor=h/ih
 if factor*iw<w-.1:raise ValueError((k,j,q.shape))
 x=min(0.,max(w-iw*factor,w*.5-cx*factor))
 return cv2.warpAffine(q,np.float32([[factor,0,x+(factor-1)*.5],[0,factor,(factor-1)*.5]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def screen_light(j,w=WIDTH):
 q=twilight(j,3840)
 return frame10(q,'metropolis_tokyo',j,w)
def view(name,j,w=WIDTH,proof=False):
 if name.startswith('metropolis_tokyo+'):return screen_light(j,w)
 p=P/'renders'/name/f'{j:04}.exr'
 if proof and not p.exists():
  q=base.still(name,j,1280)
  if q.shape[0]==round(q.shape[1]*.45):return frame10(q,name,j,w)
  return frame10(q,name,j,w)
 raw=readexr(name,j,3840 if name in OLD else w)
 pic=exposed(name,raw)
 return frame10(pic,name,j,w)
def desktop(q,w=WIDTH):return frame10(q,w=w)
def screen(sh,j,w=WIDTH):
 if sh.ix==9:return np.zeros((w*5//8,w,3),'f')
 if sh.ix>=10:
  pic=view(sh.name,j,w)
  if sh.ix==10:pic*=float(smooth((j+.26)/8.41))
  if sh.name=='bay_end':pic*=1.-.421*float(smooth((j-82)/91.))
 else:
  # Switch only the providers in this process. Timing and cuts remain locked to the original edit.
  pic=base.process(sh,j,w,False)
 return pic
def setup():
 base.expose=view
 base.center_crop=desktop
 base.twilight=screen_light
def panel_pixels(f):
 sh,j=loc(f);pic=screen(sh,j,WIDTH)
 if pic.shape!=(HEIGHT,WIDTH,3):raise RuntimeError((f,pic.shape))
 if sh.ix!=9:pic=dither(pic,483370+f,.00272 if f<890 else .00302)
 pic=np.clip(pic,0,1,out=pic)
 return np.uint16(pic*65535.+.5)
def init():
 setup()
init()

