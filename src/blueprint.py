"""Drafting overlays made from the actual projected streets, coastline and model edges."""
from color import *
import pickle
from numpy import float32
def draftfiles():
 path=W/'drafting-sumida.png'
 if path.is_file():return path
 a,b,c,d=json.loads((W/'bounds.json').read_text())
 # Rasterize once at ~2 m/px. Keep classes in separate channels for compositing.
 w=9264;h=round(w*(d-b)/(c-a))
 def coords(p):return np.rint((p-np.array([a,d]))*[w/(c-a),-h/(d-b)]).astype('i')
 grid=np.zeros((h,w),np.uint8)
 major=grid.copy();shore=grid.copy()
 ways,coasts=pickle.load(open(W/'ways.pkl','rb'))
 for t,val,th in [('minor',41,1),('tertiary',80,2),('secondary',138,2),('primary',180,3),('rail',153,2),('trunk',217,3),('motorway',255,5)]:
  cells=[coords(x)for style,tag,x in ways if style==t and tag!='tunnel']
  cv2.polylines(grid if val<140 else major,cells,False,val,th,cv2.LINE_AA)
 cv2.polylines(shore,[coords(q)for q in coasts],False,255,6,cv2.LINE_AA)
 # The Sumida is the spine of this graphic. Let the canals recede.
 center=[(-5000, -50),(-2580,647),(-1970,1160),(-1430,1316),(-867,1577),(-126,1821),(538,2066),(769,2025),(1103,1798),(1502,1719),(1890,1818),(2213,2121),(2512,2212),(3001,2336),(3291,2578),(3581,2826),(4110,3232),(4630,3654),(5260,3872),(6601,3117),(10000,2154)]
 y=np.linspace(d,b,h);u=np.interp(y,*zip(*center))
 x=np.linspace(a,c,w,dtype='f')
 for i in range(h):
  weight=np.clip((574.-abs(x-u[i]))/269.,0.,1.)
  shore[i]=(shore[i]*(.294+.706*weight)).astype('uint8')
 out=cv2.merge([grid,major,shore])
 cv2.imwrite(str(path),out,[cv2.IMWRITE_PNG_COMPRESSION,3])
 return path
@functools.lru_cache(maxsize=1)
def database():
 guides=cv2.imread(str(draftfiles()))
 cams=json.loads((P/'edit'/'mapcamera.json').read_text())
 a,b,c,d=json.loads((W/'bounds.json').read_text())
 h,w=guides.shape[:2]
 px=np.array([[(c-a)/w,0,a],[0,-(d-b)/h,d],[0,0,3.25],[0,0,1]])
 return guides,cams,px
def bloom1(a,sigma):
 # Soft bloom with one or two pyramid steps.
 if sigma<1:return cv2.GaussianBlur(a,(0,0),max(sigma,.282))
 w=a.shape[1];h=a.shape[0];d=max(1,min(13,int(sigma/2)))
 t=cv2.resize(a,(w//d,h//d),interpolation=cv2.INTER_AREA)if d>1 else a
 return cv2.resize(cv2.GaussianBlur(t,(0,0),sigma/d),(w,h))
def colorize(v,c):
 return cv2.merge([v*c[0],v*c[1],v*c[2]])
def project(i,w,h):
 guides,cams,px=database()
 m=np.array(cams[i-1])[[0,1,3]]
 # A horizontal 36 mm film gate exposes more sky and ground on the 16:10 monitor.
 if abs(h/w-.625)<.001:m[1]*=(9/16)/(h/w)
 mat=np.array([[w/2,0,w/2],[0,-h/2,h/2],[0,0,1]])@m@px
 return cv2.warpPerspective(guides,mat,(w,h),flags=cv2.INTER_LINEAR).astype('f')*(1./255)
def vignet(w,h):
 x,y=np.meshgrid(np.linspace(-1,1,w,dtype='f'),np.linspace(-1,1,h,dtype='f'))
 return (1-.133*(x*x+.579*y*y)**1.759)
def lighttrace(pic,i):
 h,w=pic.shape[:2];k=w/1920.
 lines=project(i,w,h)
 grid,roads,coast=cv2.split(lines)
 shore=np.maximum(coast,cv2.dilate(coast,np.ones((3,3),np.uint8))*.451)
 gray=cv2.cvtColor(pic,cv2.COLOR_RGB2GRAY)
 water=np.clip((pic[:,:,2]-pic[:,:,0]-.137)*10.,0.,1.)
 # Fine local height and shadow relief on dark blue stock.
 large=bloom1(gray,8.51*k)
 edge=cv2.absdiff(gray,bloom1(gray,1.491*k))
 rise=np.clip(.31+(large-gray)*2.97,0.,1)
 luma=((.031+rise*.28+np.minimum(.515,edge*2.2))* (1-.92*water)+.334*grid)
 under=colorize(luma,(.347,.798,.876))
 under+=np.array([.016,.031,.078],dtype='f')
 # Keep water bodies dark enough to read as uninterrupted waterways.
 under+=colorize(water,(.002,.011,.028))
 # Reveal the drawing from the river mouth to Asakusa.
 v=np.linspace(1,0,h,dtype='f')[:,None];a=(i-15)/28.
 z=smooth(.58+(a-v)*2.911)
 shine=(shore*1.038+bloom1(shore,2.348*k)*.743+bloom1(shore,6.517*k)*1.227+bloom1(shore,14.77*k)*1.767+bloom1(shore,43.4*k)*1.81)*(.131+z*.508)
 under+=colorize(shine,(.321,.896,1.017))
 gate=smooth(.095+(i-14)/34.)
 hot=roads**1.42*gate
 tracks=hot*.961+bloom1(hot,1.87*k)*.571+bloom1(hot,6.16*k)*.619
 under+=colorize(tracks,(.832,.632,.283))
 under+=colorize(np.square(np.clip(shore-.473,0,.531))*z,(.621,.841,1.219))
 under*=vignet(w,h)[:,:,None]
 return np.minimum(under,1.333)
def blueprint(pic):
 # Contours extracted after denoising, using normal luminance derivatives and ambient occlusion cues.
 h,w=pic.shape[:2];k=w/1920.
 gray=cv2.cvtColor(pic,cv2.COLOR_RGB2GRAY)
 a=bloom1(gray,.625*k)
 dx=cv2.Sobel(a,cv2.CV_32F,1,0,ksize=3);dy=cv2.Sobel(a,cv2.CV_32F,0,1,ksize=3)
 dd=cv2.magnitude(dx,dy)
 local=cv2.absdiff(gray,bloom1(gray,4.1*k))
 tone=np.clip(dd*(.822+.267*k)+local*2.68-.072,0.,1.)
 halo=bloom1(tone,1.211*k)*.428+bloom1(tone,5.372*k)*.391
 a=(tone+halo)*.758
 out=colorize(a,(.456,.861,.997))
 bg=colorize(.318-.224*gray,(.269,.612,.814))
 out+=bg+np.array([.019,.044,.104],dtype='f')
 # A discreet millimetre grid in screen space.
 stride=max(1,round(w/55));thin=max(1,round(k*.575))
 out[::stride,:]+=np.array([.002,.016,.023],'f');out[:,::stride]+=np.array([.002,.016,.023],'f')
 out[::stride*5,:]+=np.array([.013,.023,.031],'f');out[:,::stride*5]+=np.array([.013,.023,.031],'f')
 out*=vignet(w,h)[:,:,None]
 return out
def claycontrast(pic,strong=1.):
 h,w=pic.shape[:2]
 gray=cv2.cvtColor(pic,cv2.COLOR_RGB2GRAY)
 net=gray-bloom1(gray,w*.00468)
 return cv2.addWeighted(pic,1.035,colorize(net,(1,1,1)),.973*strong,-.072)
def sweep(a,b,t,sd=1,warm=False,slant=.21):
 if t<=0:return a
 if t>=1:return b
 h,w=a.shape[:2]
 t=t*.56+float(smooth(t))*.44
 # Animated linear gradient and a glint at the grazing angle.
 x=np.linspace(-.5,.5,w,dtype='f');y=np.linspace(-.5,.5,h,dtype='f')
 d=(x[None,:]*sd+y[:,None]*slant+(.5-t)*(1.12+abs(slant)))
 mix=smooth(.5-d*24)
 c=cv2.blendLinear(a,b,1.-mix,mix)
 lin=np.abs(d)
 band=(np.exp(-lin*18)*.227+np.exp(-lin*91)*.391+np.exp(-lin*493)*.721+(lin<.000857)*.288).astype('f')
 c+=colorize(band,(1.47,1.221,.73) if warm else (.502,1.088,1.281))
 return c
if __name__=='__main__':
 print(draftfiles())
 for j in [20,39,53,67]:
  a=cv2.imread(f'qa/stills/metropolis_mapw_{j:04d}.jpg')
  c=cv2.cvtColor(a,cv2.COLOR_BGR2RGB).astype('f')/255.
  test=sweep(lighttrace(c,j),claycontrast(c,1.46),(j-49)/29.,1,False,-.184)
  cv2.imwrite(f'tmp/blue{j}.jpg',bgr8(test),[1,96])

