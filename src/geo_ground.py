import sys
from worldgeo import *
sys.path.insert(0,str(P/'tmp/deps'))
import cv2,mapbox_vector_tile as mvt
from PIL import Image
from shapely import geometry as sg, affinity as aff,ops
from shapely.ops import unary_union
from shapely import set_precision,get_parts,get_coordinates
import mapbox_earcut as ec
import itertools
def getways():
 WAYS=[];GREEN=[];WATER=[]
 for fname in sorted((A/'ofm').glob('*.pbf')):
  z,cx,cy=map(int,fname.stem.split('_'));ox,oy=tile(cx,cy,z);ex,ey=tile(cx+1,cy+1,z)
  d=mvt.decode(fname.read_bytes(),default_options={'y_coord_down':True})
  for k,key in [('water',WATER),('transportation',WAYS),('landcover',GREEN)]:
   if k not in d:continue
   ext=d[k]['extent'];bounds=sg.box(0,0,ext,ext)
   for f in d[k]['features']:
    attrs=f['properties'];cl=attrs.get('class','');style=attrs.get('brunnel','')
    if cl in ('pier','ferry','swimming_pool') or (k=='transportation' and (cl not in ('trunk','primary','secondary','motorway','tertiary','minor','rail','transit','bridge','service') or style=='tunnel')):continue
    try:
     geom=sg.shape(f['geometry'])
     if not geom.is_valid:geom=geom.buffer(0)
     geom=geom.intersection(bounds)
    except Exception:continue
    if geom.is_empty:continue
    geom=aff.affine_transform(geom,[(ex-ox)/ext,0,0,(ey-oy)/ext,ox,oy])
    for g in get_parts(geom):
     if k=='transportation':
      if g.geom_type=='LineString':WAYS.append((cl,style,np.array(g.coords,dtype='float32')))
     elif g.geom_type=='Polygon' and g.area>22:key.append(g)
 water=unary_union(WATER).buffer(0.4).buffer(-0.4).simplify(.9,preserve_topology=True)
 green=unary_union(GREEN).simplify(1.2)
 return WAYS,water,green
def polys(geom):
 v=[];faces=[];num=0
 for polygon in get_parts(geom):
  if polygon.geom_type!='Polygon' or polygon.area<8:continue
  a=[np.asarray(r.coords,dtype='float64')[:-1] for r in [polygon.exterior,*polygon.interiors]]
  flat=np.vstack(a)
  fi=ec.triangulate_float64(flat,np.cumsum([len(r) for r in a],dtype='uint32')).reshape(-1,3)
  v.append(flat);faces.append(num+fi);num+=len(flat)
 return np.vstack(v).astype('f'),np.vstack(faces).astype('i')
def draw_polys(im,geom,xf,col):
 for g in get_parts(geom):
  if g.geom_type!='Polygon' or g.area<2:continue
  cv2.fillPoly(im,[xf(get_coordinates(r)) for r in [g.exterior,*g.interiors]],col)
def mosaic():
 from cityfetch import ortho,area
 z,box=area();tasks=list(ortho(z,box));xs,ys=zip(*[t[2] for t in tasks]);u=min(xs);v=min(ys);w=max(xs)+1;h=max(ys)+1
 photo=np.zeros(((h-v)*256,(w-u)*256,3),np.uint8);photo[:]=[83,70,49]
 for url,path,(x,y) in tasks:
  if not path.exists():continue
  im=cv2.imread(str(path),-1)
  if im is None:continue
  if im.shape[2]==4:im[im[:,:,3]==0,:3]=[83,70,49]
  photo[256*(y-v):256*(y+1-v),256*(x-u):256*(x+1-u)]=im[:,:,:3]
 cv2.imwrite(str(W/'aerial.jpg'),photo,[1,98])
 a,b=tile(u,v,z);c,d=tile(w,h,z)
 print('bounds_ortho',a,b,c,d)
 (W/'bounds.json').write_text(json.dumps([a,d,c,b]))
 return photo,(a,b,c,d)
def process():
 photo,(a,b,c,d)=mosaic()
 ways,water,green=getways()
 print(len(ways),'ways',len(get_parts(water)),'water',len(get_parts(green)),'green')
 v,f=polys(water)
 near=water.boundary
 shores=[np.asarray(l.coords,dtype='f') for l in get_parts(near) if l.length>100]
 print('water',v.shape,f.shape)
 np.savez(W/'water.npz',verts=v,faces=f)
 import pickle
 with open(W/'ways.pkl','wb') as g:pickle.dump((ways,shores),g,protocol=4)
 M=photo.shape[1]/(c-a);xf=lambda arr:np.round((arr-[a,b])*[M,-M]).astype('i')
 m=np.zeros(photo.shape[:2],np.uint8)
 draw_polys(m,water,xf,255)
 cv2.imwrite(str(W/'water.png'),m)
 gn=np.zeros_like(m);draw_polys(gn,green,xf,255)
 pic=photo.astype('f');bgr=cv2.GaussianBlur(pic,(3,3),1);bl,gr,re=cv2.split(bgr)
 veg=(gr-re>5)&(gr-bl>5)&(gr<145)&(gr>27)&(m<64)&((gn>0)|((gr>bl*1.19)&(gr>re*1.12)))
 print('vegetation',veg.sum())
 cv2.imwrite(str(W/'trees.png'),(veg*255).astype('uint8'))
 rd=np.zeros_like(m)
 for cl,st,pts in ways:
  val={'motorway':255,'trunk':238,'primary':204,'secondary':165,'tertiary':115,'rail':200,'transit':172,'minor':65}.get(cl,30)
  cv2.polylines(rd,[xf(pts)],False,val,max(1,int(val*.019)),cv2.LINE_AA)
 cv2.imwrite(str(W/'roads.png'),rd)
 out=cv2.resize(photo,(1640,int(1640*photo.shape[0]/photo.shape[1])),interpolation=cv2.INTER_AREA)
 s=out.shape[1]/photo.shape[1]
 for dot,label in [(ST,'Sky tree'),(TT,'Tokyo tower'),(KM,'Kaminari'),(xy(139.76315,35.6361),'rainbow')]:
  x,y=(xf(np.asarray(dot))*s).astype(int);cv2.circle(out,(x,y),5,(0,85,255),-1);cv2.putText(out,label,(x+5,y-8),0,.6,(0,200,255),1,cv2.LINE_AA)
 cv2.imwrite(str(P/'tmp/ground.jpg'),out)
if __name__=='__main__':process()
