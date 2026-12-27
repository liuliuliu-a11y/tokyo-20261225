from worldgeo import *
from fetch import dl,merc,ThreadPoolExecutor
from PIL import Image
from io import BytesIO
import cv2
def job(xy):
 x,y=xy
 url=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/10/{x}/{y}.png'
 f=A/'terrain'/f'z10_{x}_{y}.png'
 t=np.array(Image.open(BytesIO(dl(url,f))).convert('RGB')).astype('f')
 return t[:,:,0]*256+t[:,:,1]+t[:,:,2]/256-32768
def area():
 x,y=[int(v) for v in merc(LON,LAT,10)]
 xs=range(x-5,x+4);ys=range(y-4,y+4)
 with ThreadPoolExecutor(4) as pool:arr=list(pool.map(job,[(i,j) for j in ys for i in xs]))
 z=np.vstack([np.hstack(arr[i:i+len(xs)])for i in range(0,len(arr),len(xs))])
 ox,oy=tile(xs[0],ys[0],10);fx,fy=tile(xs[-1]+1,ys[-1]+1,10)
 print([ox,oy,fx,fy],z.max(),z.min())
 np.savez(W/'terrain.npz',bounds=[ox,fy,fx,oy],z=z)
 cv2.imwrite('tmp/mountains.png',cv2.resize((np.sqrt(z.clip(0))*4).astype('uint8'),(768,682)))
if __name__=='__main__':area()
