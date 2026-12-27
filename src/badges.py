"""Place index and title safe area proof for the editor."""
from sequence import *
from mon import *
from PIL import ImageFont
from signs import fonts
def index(path):
 R=2;w,h=1780,1180
 q=Image.new('RGB',(w*R,h*R),'#0d1a26');d=ImageDraw.Draw(q)
 def label(x,y,text,size,fill='#f6e6c9',family='cn',anchor='mm',gap=0):
  f=ImageFont.truetype('C:/Windows/Fonts/NotoSerifSC-VF.ttf'if family=='cn'else str(fonts[family]),size*R)
  if family=='cn':f.set_variation_by_axes([560])
  if not gap:d.text((x*R,y*R),text,fill,font=f,anchor=anchor)
  else:
   for j,c in enumerate(text):d.text(((x+(j-(len(text)-1)/2)*(size+gap))*R,y*R),c,fill,font=f,anchor='mm')
 def line(x,y,a,b,c='#675d48',w=1):d.line((x*R,y*R,a*R,b*R),c,w*R)
 label(96,78,'东京  ·  灯火正盛时',49,anchor='lm')
 label(1680,81,'24   /   東 京 の 風 景',26,'#eac18d','serif','rm')
 line(98,139,1682,139,'#ae8655')
 for i,s in enumerate(SHOTS[10:]):
  cell=(w-140)/6;x=round(70+(i%6+.5)*cell);y=250+i//6*235
  icon=mon(s.name,640).resize((123*R,123*R),Image.Resampling.LANCZOS)
  q.paste(icon,((x-61)*R,(y-61)*R),icon)
  label(x,y+94,s.place,27,gap=2)
  mins=s.start//1500;secs=s.start//25%60;fr=s.start%25
  label(x,y+132,f'{mins:02} : {secs:02} : {fr:02}',15,'#a9b9be','narrow')
 line(98,1110,1682,1110)
 label(98,1141,'T O K Y O     /     F R O M    D A W N    T O    M I D N I G H T',14,'#a9b9be','narrow','lm')
 label(1682,1141,'25   FPS',16,'#a9b9be','narrow','rm')
 q.resize((w,h),Image.Resampling.LANCZOS).save(path)
if __name__=='__main__':index(P/'qa'/'东京二十四景_分镜索引.png')

