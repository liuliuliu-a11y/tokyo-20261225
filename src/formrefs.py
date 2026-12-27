import requests, re, io
from PIL import Image, ImageOps
from urllib.parse import urljoin
from bs4 import BeautifulSoup
from worldgeo import *
from concurrent.futures import ThreadPoolExecutor
def writephotos(url,prefix,limit=30):
 page=requests.get(url,timeout=16);doc=BeautifulSoup(page.content,'html.parser')
 paths={urljoin(url,p.get('src','')):p.get('alt','') for p in doc.find_all('img') if re.search(r'(?i)\.(jpe?g|webp|png)',p.get('src','')) and not re.search(r'common|/logo|icon|banner|footer',p.get('src',''))}
 paths=list(paths)[:limit]
 print(prefix,paths[:3])
 def capture(pair):
  i,path=pair
  fil=P/'reference'/(prefix+str(i)+'.jpg')
  try:
   if fil.exists():return str(fil)
   d=requests.get(path,timeout=15).content
   pic=Image.open(io.BytesIO(d))
   if pic.width<190 or pic.height<170:return
   pic.thumbnail((1500,1350),Image.Resampling.LANCZOS)
   pic.convert('RGB').save(fil,quality=93)
   return str(fil)
  except Exception:return
 with ThreadPoolExecutor(4) as pool:
  a=[x for x in pool.map(capture,enumerate(paths))if x]
 print(prefix,len(a))
 if not a:return
 from PIL import ImageDraw
 sheet=Image.new('RGB',(4*218,158*((len(a)+3)//4)))
 for i,f in enumerate(a):
  p=Image.open(f);p.thumbnail((216,132))
  sheet.paste(p,(i%4*218,i//4*158));ImageDraw.Draw(sheet).text((i%4*218,i//4*158+132),Path(f).stem)
 sheet.save(P/'tmp'/(prefix+'.jpg'),quality=93)
if __name__=='__main__':
 for url,prefix in [('https://www.jbec.or.jp/photoarchives/13_sumidagawa-tobuisesaki/','railref'),('https://www.seiko.co.jp/csr/magazine/article/00078.html','ginzaref'),('https://www.seiko-stc.co.jp/works/detail/case_1219.html','wakoref')]:
  try:writephotos(url,prefix,14)
  except Exception as e:print(e)

