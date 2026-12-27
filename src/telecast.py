"""A 4:3 television program cut from our own tower footage, with a period time overlay."""
from color import *
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageFont,ImageDraw
out=A/'telecast';out.mkdir(exist_ok=True)
def one(j):
 f=out/f'show_{j:04}.jpg'
 pic=twilight(j+55,960)
 q=eight(pic[:,192:768,:])
 image=Image.fromarray(q)
 d=ImageDraw.Draw(image)
 font=ImageFont.truetype(str(next((A/'fonts'/'zenkakugothicnew').glob('*.ttf'))),25)
 d.text((37,23),'23:48',font=font,stroke_width=2,stroke_fill='#352e3e',fill='#fffeef')
 d.text((541,29),'東京の夜景',font=font,anchor='ra',stroke_width=1,stroke_fill='#25182d',fill='#fff4df')
 a=np.asarray(image).astype('f')
 a[:,:,0]*=.876
 a[::2,:,:]*=.674
 a+=np.random.default_rng(j).normal(0,3.4,(432,576,1)).astype('f')
 a=cv2.GaussianBlur(a,(3,3),.48)
 Image.fromarray(a.clip(0,255).astype('uint8')).save(f,quality=94)
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=3) as p:list(p.map(one,range(1,166)))
 print('Prepared',len(list(out.glob('show_*.jpg'))))

