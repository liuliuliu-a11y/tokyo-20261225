"""Cache public PLATEAU 3D tiles and orthophotos locally. No authentication."""
import json,sys,threading,requests,re,math,time,struct
from pathlib import Path
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor,as_completed
from math import radians, degrees
import numpy as np
root=Path(__file__).resolve().parents[1];dest=root/'assets'/'plateau';dest.mkdir(parents=True,exist_ok=True)
tls=threading.local()
def dl(url,path,attempts=3):
 path=Path(path)
 if path.exists() and path.stat().st_size>5:return path.read_bytes()
 if not hasattr(tls,'s'): tls.s=requests.Session()
 for i in range(attempts):
  try:
   r=tls.s.get(url,timeout=(7,24))
   r.raise_for_status()
   data=r.content
   if not data or data[:6].lower() in (b'<html>',b'<!doct'):raise ValueError(str(data[:100]))
   path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
   return data
  except Exception as e:
   if i==attempts-1:raise
   time.sleep(0.7*(i+1))
def catalog(area,spec='bldg-lod2-latest'):
 f=dest/f'{area}-{spec}.json'
 u='https://api.plateauview.mlit.go.jp/datacatalog/3dtiles/'+str(area)+'-'+spec+'/tileset.json'
 j=json.loads(dl(u,f))
 if 'content' in j['root']:a=j['root']['content']['uri']
 else:a=j['root']['children'][0]['content']['uri']
 return a
def container(area,spec='bldg-lod2-latest'):
 u=catalog(area,spec)
 data=json.loads(dl(u,dest/f'{area}-{spec}-index.json'))
 return u,data
def leaves(node,level):
 obj=node.get('content',{})
 path=obj.get('uri',obj.get('url',''))
 children=node.get('children',[])
 if path and (not children or (path.split('/')[0].isdigit() and int(path.split('/')[0])>=level)):
  yield path,node['boundingVolume'].get('region',[])
 else:
  for child in children: yield from leaves(child,level)
def tasks(area,level=15,spec='bldg-lod2-latest'):
 url,index=container(area,spec)
 for uri,bounds in leaves(index['root'],level):
  yield urljoin(url,uri),dest/f'{area}-{spec}'/uri,([degrees(v) for v in bounds[:4]]+bounds[4:])
def overview(area):
 try:
  uri,data=container(area)
  print(area,uri,[(i,len(list(leaves(data["root"],i)))) for i in [15,16,17,18]],flush=True)
 except Exception as exc:print(str(exc)[:250],flush=True)
def get_ortho(z,x,y):
 return dl(f'https://tile.plateauview.mlit.go.jp/tiles/plateau-ortho-2023/{z}/{x}/{y}.webp',dest/f'ortho/{z}/{x}_{y}.webp')
def merc(lon,lat,z):return [(lon+180)/360*(2**z),(1-math.asinh(math.tan(math.radians(lat)))/math.pi)*.5*(2**z)]
def test():
 with ThreadPoolExecutor(5) as p:list(p.map(overview,[13101,13102,13103,13104,13105,13106,13107,13108,13109,13113,13118,13114]))
 for i in [15,18]:
  try:
   u,f,b=next(tasks(13106,i));d=dl(u,f);print(f,b,len(d))
   if d[:4]==b'glTF': 
    j=json.loads(d[20:20+int.from_bytes(d[12:16],'little')])
    print(j.keys(),str(j['nodes'])[:400],str(j['meshes'])[:350],str(j.get('images'))[:300],str(j.get('materials'))[:400],j.get('extensionsUsed'))
  except Exception as exc:print(exc)
 x,y=map(int,merc(139.78,35.69,15));print(x,y,len(get_ortho(15,x,y)))
if __name__=='__main__':test()
