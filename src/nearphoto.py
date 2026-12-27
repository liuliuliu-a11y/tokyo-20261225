from worldgeo import *
from cityfetch import ortho,batch
import cv2, pickle
zones={'shiba':(TT,1900,18),'sumida':((3070,3540),1700,18),'bay':((-650,-4780),2550,17),'ginza':((20,-620),2120,17)}
def jobs(zone):
 (x,y),d,z=zones[zone]
 return list(ortho(z,(*geocoord(x-d,y-d),*geocoord(x+d,y+d))))
def build(zone):
 tasks=jobs(zone);xs,ys=zip(*[t[2] for t in tasks]);u=min(xs);v=min(ys);w=max(xs)+1;h=max(ys)+1
 p,q=tile(u,v,zones[zone][2]);r,s=tile(w,h,zones[zone][2])
 Wpx=(w-u)*256;Hpx=(h-v)*256;a,b,c,d=json.loads((W/'bounds.json').read_text())
 base=cv2.imread(str(W/'aerial.jpg'));H,Wid=base.shape[:2]
 photo=cv2.warpAffine(base,np.array([[(r-p)*Wid/((c-a)*Wpx),0,(p-a)*Wid/(c-a)],[0,(q-s)*H/((d-b)*Hpx),(d-q)*H/(d-b)]]),(Wpx,Hpx),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
 for url,path,(x,y) in tasks:
  if not path.exists():continue
  im=cv2.imread(str(path),-1)
  if im is None:continue
  dest=photo[256*(y-v):256*(y+1-v),256*(x-u):256*(x+1-u)]
  if im.shape[2]==4:dest[im[:,:,3]>20]=im[im[:,:,3]>20,:3]
  else:dest[:]=im[:,:,:3]
 cv2.imwrite(str(W/(zone+'.jpg')),photo,[1,96])
 (W/(zone+'.json')).write_text(json.dumps([p,s,r,q]))
 print(zone,photo.shape,p,s,r,q,flush=True)
if __name__=='__main__':
 import sys
 for k in sys.argv[1:] or zones:
  batch(jobs(k),5);build(k)

