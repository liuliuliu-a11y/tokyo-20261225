"""Independent per-tile decode, mesh conversion and RGB atlas preparation."""
from worldgeo import *
import os,sys,cv2,io,struct,traceback,time
sys.path.insert(0,str(P/'tmp/deps'))
import DracoPy as dp
from pyproj import Transformer
from cityfetch import bldg,dest
from PIL import Image
from concurrent.futures import ThreadPoolExecutor,as_completed
conv=Transformer.from_crs('EPSG:4978','EPSG:4979',always_xy=True)
dout=W/'tiles';dout.mkdir(exist_ok=True)
def ftid(f):
 a=f.relative_to(dest).parts
 return a[0][:5]+'_'+'_'.join(a[1:]).split('_bldg')[0].split('.')[0]
def read_tile(f):
 data=f.read_bytes()
 if data[:4]==b'b3dm':
  h=struct.unpack('<6I',data[4:28]);data=data[28+sum(h[2:]):]
 if data[:4]!=b'glTF':raise ValueError(f)
 n=int.from_bytes(data[12:16],'little');g=json.loads(data[20:n+20]);raw=data[n+28:]
 def view(idx):
  b=g['bufferViews'][idx];x=b.get('byteOffset',0);return raw[x:x+b["byteLength"]]
 vertices=[];faces=[];texcoord=[];ids=[];images={}
 for seg in g['meshes'][0]['primitives']:
  if 'extensions' in seg and 'KHR_draco_mesh_compression' in seg['extensions']:
   d=seg['extensions']['KHR_draco_mesh_compression'];a=dp.decode(view(d['bufferView']))
   pos=a.points;tri=a.faces
   lookup={e['unique_id']:e['data'] for e in a.attributes}
   def attr(key):
    if key in d['attributes']:return lookup[d['attributes'][key]]
  else:
   def val(i):
    a=g['accessors'][i];b=g['bufferViews'][a['bufferView']];step={'VEC3':3,'VEC2':2,'SCALAR':1,'VEC4':4}[a['type']];dt=np.dtype({5126:'f',5125:'I',5123:'H',5121:'B'}[a['componentType']]);return np.ndarray((a['count'],step),dt,buffer=view(a['bufferView']),offset=a.get('byteOffset',0),strides=(b.get('byteStride',step*dt.itemsize),dt.itemsize))
   def attr(key):
    if key in seg['attributes']:return val(seg['attributes'][key])
   pos=attr('POSITION');tri=val(seg['indices']).reshape(-1,3)
  xyz=(pos+g['nodes'][0].get('translation',[0,0,0]))[:,[0,2,1]]*[1,-1,1]+g.get('extensions',{}).get('CESIUM_RTC',{}).get("center",[0,0,0])
  lon,lat,height=conv.transform(*xyz.T);xx,yy=xym(lon,lat);pts=np.c_[xx,yy,height-37.0].astype('f')
  i=attr('_BATCHID')
  if i is None:i=attr('_FEATURE_ID_0')
  if i is None:i=np.zeros((len(pts),1))
  i=i.ravel().astype('i')
  if f.name=='data248.b3dm' and '13103' in str(f):
   tri=tri[i[tri[:,0]]!=95]
  if f.name=='data131.b3dm' and '13107' in str(f):
   # retain the Solamachi shopping block, replace lattice tower
   tri=tri[~((i[tri[:,0]]==178)&(pts[tri][:,:,2].max(axis=1)>44)&(np.linalg.norm(pts[tri].mean(axis=1)[:,:2]-np.array([3675.6,3350.0]),axis=1)<57))]
  if not len(tri):continue
  uv=attr('TEXCOORD_0')
  tex=g['materials'][seg['material']]['pbrMetallicRoughness'].get('baseColorTexture')
  if uv is None or not tex:uv=np.full((len(pts),2),-1,dtype='f')
  else:
   j=g['textures'][tex['index']];ix=j.get('extensions',{}).get('EXT_texture_webp',{}).get('source',j.get('source',0))
   if ix not in images:images[ix]=view(g['images'][ix]['bufferView'])
   uv=uv.copy().astype('f');uv[:,0]+=2*ix;uv[:,1]=1-uv[:,1]
  faces.append((tri+sum(len(t) for t in vertices)).astype('i'));vertices.append(pts);texcoord.append(uv);ids.append(i)
 if not vertices:return
 v=np.vstack(vertices);fi=np.vstack(faces);uv=np.vstack(texcoord);ids=np.concatenate(ids)
 if np.max(abs(v[:,:2]))>40000 or np.max(v[:,2])>850:raise ValueError('transform '+str(f))
 # Height interval by feature id. Collapse small terrain variation only along the waterfront.
 z0=np.full(ids.max()+1,1e6,dtype='f');z1=-z0.copy()
 np.minimum.at(z0,ids,v[:,2]);np.maximum.at(z1,ids,v[:,2])
 zshift=np.maximum(1.7-z0[ids],0)
 v[:,2]+=zshift
 # Dropping low coplanar bottom walls gives cleaner white models.
 fi=fi[~(v[fi,2].max(axis=1)<=z0[ids[fi[:,0]]]+zshift[fi[:,0]]+.045)]
 # small coordinate sort and deduplication of vertices minimizes Blender memory
 u,idx,ia=np.unique(np.ascontiguousarray(v).view('V12').ravel(),return_index=True,return_inverse=True)
 i2=ia.ravel()[fi].astype('i')
 use=((i2[:,0]!=i2[:,1])&(i2[:,1]!=i2[:,2])&(i2[:,2]!=i2[:,0]))
 v=v[idx];tr=i2[use];uvf=uv[fi[use]].astype('f')
 heights=z1[ids[fi[use,0]]]-z0[ids[fi[use,0]]]
 # Extend the bottom into the ground mesh to avoid levitating or floating buildings.
 lo=z0[ids[idx]]+zshift[idx]
 foot=v[:,2]<=lo+.10
 v[foot,2]-=np.minimum(7.,np.maximum(.45,lo[foot]*.55))
 if images:
  w=max(1,math.ceil(math.sqrt(max(images)+1)))
  wh=1536 if (('13107' in str(f) and f.name=='data131.b3dm')or ('13103' in str(f) and f.name=='data248.b3dm')) else 1024
  np.nan_to_num(uvf,copy=False,nan=-1.0);ixarr=np.floor(uvf[:,:,0].clip(0)/2).astype(int)
  has=uvf[:,:,0]>-.5;uvf[:,:,0][has]=(ixarr[has]%w+(uvf[:,:,0][has]-ixarr[has]*2).clip(0,1))/w
  uvf[:,:,1][has]=1-(ixarr[has]//w+(1-uvf[:,:,1][has]).clip(0,1))/w
  im=Image.new('RGB',(wh,wh),(145,150,153))
  for ix,blob in images.items():
   t=Image.open(io.BytesIO(blob));tsize=wh//w
   t=t.convert('RGB').resize((tsize,tsize),Image.Resampling.LANCZOS)
   im.paste(t,(ix%w*tsize,ix//w*tsize))
  im.save(dout/(ftid(f)+'.jpg'),quality=93,subsampling=0)
 p=dout/(ftid(f)+'.npz')
 np.savez(p.with_suffix('.tmp.npz'),v=v,f=tr,uv=(uvf*32760).clip(-32760,32760).astype('int16'),h=heights.astype('float16'),foot=lo[foot].astype('f'),xy=v[foot,:2],count=(z1>z0).sum(),bounds=np.r_[v.min(0),v.max(0)])
 os.replace(p.with_suffix('.tmp.npz'),p)
 return len(v),len(tr),int((z1>z0).sum())
def build_series():
 jobs=list(bldg())
 print('tiles planned',len(jobs))
 data=[]
 for url,f,b in jobs:
  a,c=xy(b[0],b[1]);x,y=xy(b[2],b[3]);data.append([ftid(f),a,c,x,y,b[5]-37])
 (W/'catalog.json').write_text(json.dumps(data))
 rest=[f for url,f,b in jobs if not (dout/(ftid(f)+'.npz')).is_file() and f.is_file()]
 print('new files',len(rest),flush=True)
 with ThreadPoolExecutor(3) as ex:
  jobs={ex.submit(read_tile,f):f for f in rest}
  for i,fut in enumerate(as_completed(jobs)):
   try:obj=fut.result()
   except Exception as e:print('error',jobs[fut],e);traceback.print_exc();continue
   if i%50==0:print(i,obj,flush=True)
 print('done',len(list(dout.glob('*.npz'))))
if __name__=='__main__':build_series()

