"""Graphics for three-dimensional props. Artwork is typeset & drawn locally."""
from worldgeo import *
import hashlib,sys
D=A/'lettering';D.mkdir(exist_ok=True)
fonts={k:next((A/'fonts'/v).glob('*.ttf')) for k,v in {
 'pop':'delagothicone','fude':'yujisyuku','serif':'shipporimincho','roman':'bodonimoda','ad':'kaiseidecol','heavy':'zenantique','lit':'zenkakugothicnew','narrow':'barlowcondensed','round':'rocknrollone'}.items()}
def stamp(spec):
 return 'type-'+hashlib.sha1(json.dumps(spec,ensure_ascii=False).encode('utf-8')).hexdigest()[:16]
def paint(spec):
 from PIL import Image,ImageFont,ImageDraw,ImageFilter,ImageColor
 text,style,fg,bg,ratio,vertical,border,under,edge,sw=spec
 filename=D/(stamp(spec)+'.png')
 if filename.exists():return filename
 width=int(round(max(68,min(1536,760*ratio)))) if not vertical else int(round(max(90,min(850,1560*ratio))))
 height=round(width/ratio)
 if height>2400:height=2400;width=int(round(height*ratio))
 def color(c):return ImageColor.getrgb('#'+c)+(255,) if c else (0,0,0,0)
 pic=Image.new('RGBA',(width,height),color(bg));draw=ImageDraw.Draw(pic)
 m=min(width,height);pad=m*.062
 if style=='lantern':
  font=ImageFont.truetype(str(fonts['heavy']),650)
  tmp=Image.new('RGBA',(823,822));d=ImageDraw.Draw(tmp)
  at=(410,367)
  d.text(at,text,font=font,stroke_width=21,fill=color(fg),stroke_fill=color('fbf1de'),anchor='mm')
  d.text(at,text,font=font,stroke_width=9,fill=color(fg),anchor='mm')
  cut=tmp.crop(tmp.getbbox()).resize((int(width*.92),int(height*.929)),Image.Resampling.LANCZOS)
  pic.alpha_composite(cut,(int(width*.04),int(height*.04)));pic.save(filename);return filename
 if border:
  w=max(2,round(m*.022));j=max(3,round(m*.036));draw.rounded_rectangle((j,j,width-j-1,height-j-1),radius=round(w*.6),outline=color(border),width=w)
  pad=m*.11
 if under:pad+=m*.018
 tw=width-2*pad;th=height-2*pad
 def typeblock(txt,sty,ink,box,vert=False,bw=0,outline=None,kerning=.04):
  if not txt:return
  font=ImageFont.truetype(str(fonts[sty]),220)
  xx,yy,ww,hh=box
  stroke=int(220*bw)
  if vert:
   take=[c for c in txt if c!=' ']
   h=hh/max(1,len(take))
   for i,c in enumerate(take):
    source=Image.new('RGBA',(370,370));d=ImageDraw.Draw(source)
    d.text((185,177),'｜' if c=='ー' else c,font=font,fill=color(ink),anchor='mm',stroke_width=stroke,stroke_fill=color(outline or ink))
    bb=source.getbbox()
    if not bb:continue
    source=source.crop(bb)
    sc=min(ww/219,h/226)
    xsize=max(1,round(source.width*sc));ysize=max(1,round(source.height*sc))
    source=source.resize((xsize,ysize),Image.Resampling.LANCZOS)
    pic.alpha_composite(source,(int(xx+(ww-xsize)*.5),int(yy+h*i+(h-ysize)*.5)))
  else:
   chars=txt.split('|')
   for i,section in enumerate(chars):
    if not section:continue
    size=round(font.getlength(section)+len(section)*220*kerning)
    src=Image.new('RGBA',(size+132,416));d=ImageDraw.Draw(src);x=57
    for glyph in section:
     d.text((x,182),glyph,anchor='lm',font=font,fill=color(ink),stroke_width=stroke,stroke_fill=color(outline or ink));x+=font.getlength(glyph)+220*kerning
    if not src.getbbox():continue
    src=src.crop(src.getbbox())
    lim=hh/len(chars)*(.86 if len(chars)>1 else 1)
    sc=min(ww/src.width,lim/src.height)
    wi=max(1,round(min(ww,sc*src.width*1.13)));hi=max(1,round(min(lim,sc*src.height*1.24)))
    src=src.resize((wi,hi),Image.Resampling.LANCZOS)
    pic.alpha_composite(src,(round(xx+(ww-wi)*.5),round(yy+hh*(i+.5)/len(chars)-hi*.5)))
 if under:
  under_h=min(height*.2,width*.36)
  typeblock(under,'narrow',border or fg,(pad,height-pad-under_h,tw,under_h*.82),kerning=.132)
  th-=under_h*1.34
 typeblock(text,style,fg,(pad,pad,tw,th),vertical,sw,edge)
 pic.save(filename,compress_level=3);return filename
if __name__=='__main__':
 import concurrent.futures
 jobs=json.load(open(sys.argv[1],encoding='utf-8'))
 with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(paint,jobs))

