from fetch import *
from PIL import Image
import cv2
def ofm():
 folder=root/'assets'/'ofm';folder.mkdir(parents=True,exist_ok=True)
 source=json.loads((root/'tmp/planet.json').read_bytes())
 (folder/'planet.json').write_text(json.dumps(source))
 total=0
 s=requests.Session();s.headers.update({'User-Agent':'Tokyo3D-RiverFilm/1.0 (offline local short film)'})
 for x in range(7274,7279):
  for y in range(3223,3228):
   u=source['tiles'][0].format(z=13,x=x,y=y);p=folder/f'13_{x}_{y}.pbf'
   if p.is_file():total+=p.stat().st_size;continue
   for i in range(3):
    try:
     r=s.get(u,timeout=15);r.raise_for_status()
     if total+len(r.content)>48e6:print("stopping at limit");return
     total+=len(r.content);p.write_bytes(r.content);print(p.name,total,flush=True);break
    except Exception as e:print(e);time.sleep(2)
def skyfetch(name):
 folder=root/'assets'/'sky';folder.mkdir(exist_ok=True,parents=True)
 j=json.loads(dl('https://api.polyhaven.com/files/'+name,folder/(name+'.json')))
 info=j['hdri']['4k']['hdr'];f=folder/(name+'.hdr')
 url=info['url'];print(name,url,flush=True)
 dl(url,f)
 img=cv2.imread(str(f),cv2.IMREAD_UNCHANGED)
 if img is None:raise ValueError(name+' read error')
 im=img[:img.shape[0]//2];l=im.mean(axis=2)
 lo=np.mean(np.minimum(l,np.percentile(l,98)));print(name, img.shape,'mean',lo,'peak',l.max(),'sun',np.unravel_index(l.argmax(),l.shape))
 thumb=cv2.resize(im,(800,200),interpolation=cv2.INTER_AREA)*.38/max(lo,.00001)
 thumb=(np.power(np.clip((thumb*(2.51*thumb+.03))/(thumb*(2.43*thumb+.59)+.14),0,1),1/2.2)*255).astype('uint8')
 cv2.putText(thumb,name,(15,28),cv2.FONT_HERSHEY_SIMPLEX,.6,(0,0,0),2,cv2.LINE_AA)
 cv2.imwrite(str(folder/(name+'.jpg')),thumb)
if __name__=='__main__':
 skies=['evening_road_01_puresky','qwantani_dusk_2_puresky','kloppenheim_06_puresky','qwantani_moonrise_puresky','kloofendal_48d_partly_cloudy_puresky','belfast_sunset_puresky']
 with ThreadPoolExecutor(3) as e:
  jobs=[e.submit(ofm)]+[e.submit(skyfetch,k) for k in skies]
  for j in as_completed(jobs):
   try:j.result()
   except Exception as ex:print(ex)
 cv2.imwrite('tmp/skies.jpg',np.vstack([cv2.imread(str(v)) for v in sorted((root/'assets/sky').glob('*.jpg'))]))
