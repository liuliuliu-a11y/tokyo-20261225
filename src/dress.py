from worldgeo import *
import cv2, pickle, time,sys
from scipy.ndimage import distance_transform_edt,median_filter,gaussian_filter
from PIL import Image
from collections import Counter
def ground():
 a,b,c,d=json.loads((W/'bounds.json').read_text());dx,dy=c-a,d-b
 img=cv2.imread(str(W/'aerial.jpg'));h,w=img.shape[:2]
 mw=cv2.imread(str(W/'water.png'),0)
 road=cv2.imread(str(W/'roads.png'),0)
 vw=1024;vh=round(vw*dy/dx)
 z=np.full((vh,vw),1e4,dtype='f');j=0;count=0
 for filename in (W/'tiles').glob('*.npz'):
  with np.load(filename) as npz:
   xy=npz['xy'];f=npz['foot'];count+=int(npz['count'])
  rx=np.round((xy[:,0]-a)/dx*(vw-1)).astype(int).clip(0,vw-1);ry=np.round((d-xy[:,1])/dy*(vh-1)).astype(int).clip(0,vh-1)
  np.minimum.at(z,(ry,rx),f);j+=1
 low=cv2.resize(mw,(vw,vh),interpolation=cv2.INTER_AREA)
 z[low>80]=1.55
 valid=(z<65)&(z>0)
 z[~valid]=z[tuple(distance_transform_edt(~valid,return_distances=False,return_indices=True))][~valid]
 z=gaussian_filter(median_filter(z,3),.95)
 z[low>180]=1.45
 z=np.minimum(z,48).astype('float32')
 print('heights',z.min(),z.mean(),z.max(),count,j)
 np.save(W/'heights.npy',z)
 cv2.imwrite(str(P/'tmp/relief.png'),np.round(z*5).astype('uint8'))
 # Off-white winter foliage tints in the aerial data identify larger tree clusters.
 bl,gr,re=cv2.split(cv2.GaussianBlur(img,(3,3),.55).astype('f'))
 veg=((gr>=re*.924)&(gr>bl+4.5)&(re>bl+2)&(gr<136)&(gr>29)&(mw<15)&(road<9)&(gr>bl*1.071))
 veg=cv2.morphologyEx(veg.astype('uint8'),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
 yy,xx=np.where(veg>0);gen=np.random.default_rng(44)
 choose=gen.choice(len(yy),size=min(len(yy),600000),replace=False);yy=yy[choose];xx=xx[choose]
 offsets=gen.uniform(-1.1,1.1,(len(choose),2))
 xy=np.c_[a+xx/w*dx,d-yy/h*dy]+offsets;alt=z[(yy/h*(vh-1)).astype(int),(xx/w*(vw-1)).astype(int)]
 trees=np.c_[xy,alt,gen.uniform(2.35,6.36,len(choose)),gen.integers(0,5,len(choose))].astype('f')
 np.save(W/'canopy.npy',trees);print('canopy',trees.shape)
 x=road.astype('f')/255
 ng=np.random.default_rng(109)
 spots=(ng.random(road.shape,dtype='f')>.87)*x
 lit=cv2.GaussianBlur(spots,(0,0),.66)*2.35+cv2.GaussianBlur(x,(0,0),3.0)*.067+cv2.GaussianBlur(x,(0,0),7.0)*.06
 lit=np.minimum(lit,1)
 cv2.imwrite(str(W/'streetglow.png'),(255*np.sqrt(lit)).astype('uint8'))
def facade():
 # Created from scratch: a tiled facade, with unilluminated glass and lit interiors on separate channels.
 re=np.random.default_rng(118)
 for kind in range(7):
  dim=1024;v=np.zeros((dim,dim,3),'f');light=v.copy()
  spec=np.zeros((dim,dim),'f')
  colors=[[173,163,152],[136,136,130],[130,137,138],[68,81,94],[96,117,126],[140,151,161],[92,103,115]]
  v[:]=colors[kind];v*=re.uniform(.91,1.07,(dim,1,1))
  w=64 if kind in (0,2) else 32
  h=64
  for y in range(0,1024,h):
   gap=int([10,8,3,2,1,3,2][kind])
   y0=y+[16,14,7,6,2,5,4][kind];y1=y+[54,54,43,52,54,55,62][kind]
   if kind in (1,2,3):v[y+2:y+5]*=.34
   v[y:y+2]*=.45;v[y+60:y+63]*=1.2
   prob=re.uniform(.038,.45) if kind<3 else re.choice([.09,.16,.31,.62,.88,.48]);lcol=re.choice([[255,189,119],[244,211,170],[210,219,239],[213,235,237],[255,231,201],[248,177,85]])
   tint=re.uniform(.65,1.17)
   for x in range(0,1024,w):
    x0=x+gap;x1=x+w-gap
    v[y0-2:y1+3,x0-1:x1+2]=[46,49,51]
    v[y0:y1,x0:x1]=np.array([65,84,96])*re.uniform(.74,1.25)*tint
    v[y1-2:y1,x0:x1]*=1.7
    if kind in (0,2,5):v[y0:y1,x0+w//2-gap:x0+w//2-gap+2]*=.42
    spec[y0:y1,x0:x1]=235
    if re.random()<prob:
     level=re.uniform(.31,1.0)
     light[y0:y1,x0:x1]=lcol*level
     if kind>=3:
      light[y1-9:y1,x0:x1]*=.3
      if re.random()<.43:light[y0+4:y0+8,x0+3:x1-3]*=1.9
      light[y0:y1,x1-4:x1-2]*=.36
     if re.random()<.6:light[y1-re.integers(8,21):y1,x0:x1]*=.31
     light[y0:y0+5,x0+1:x1-1]*=1.6
     light[y0:y1,x1-3:x1]*=.32
    if kind==0:
     v[y1:y1+4,x:x+w]*=.45
     for dx in range(1,w-2,5):v[y1-11:y1+2,x+dx:x+dx+1]*=1.8
    if kind==4:v[y:y+h,x:x+3]*=.29
    if kind==6:v[y+48:y+54,x:x+w]*=.26
  for name,pic in [('base',v),('light',light),('gloss',spec)]:
   Image.fromarray(pic.clip(0,255).astype('uint8')).save(W/f'fa{kind}{name}.png')
if __name__=='__main__':
 if 'facade' in sys.argv:facade()
 ground()
