"""A set of original circular travel stamps. Each vignette uses the same 100-unit compass."""
from PIL import Image,ImageDraw
from math import sin,cos,pi
import functools
GOLD=(255,223,156,255);IVORY=(255,247,218,255)
def mon(name,n=360):
 r=n/100
 image=Image.new('RGBA',(n,n))
 d=ImageDraw.Draw(image)
 def pts(coords):return [(round(x*r),round(y*r))for x,y in coords]
 def L(*args,c=GOLD,w=2.05):
  d.line(pts(list(zip(args[::2],args[1::2]))),fill=c,width=max(1,round(w*r)),joint='curve')
 def dot(x,y,a,c=IVORY):
  d.ellipse(((x-a)*r,(y-a)*r,(x+a)*r,(y+a)*r),fill=c)
 def circ(x,y,a,c=GOLD,w=2.,p=0,q=360):
  d.arc(((x-a)*r,(y-a)*r,(x+a)*r,(y+a)*r),p,q,fill=c,width=max(1,round(w*r)))
 def box(x,y,x1,y1,rad=0,w=2,c=GOLD):
  d.rounded_rectangle((x*r,y*r,x1*r,y1*r),rad*r,outline=c,width=max(1,round(w*r)))
 def star(x,y,l=5):
  d.polygon(pts([(x,y-l),(x+.238*l,y-.21*l),(x+l,y),(x+.222*l,y+.188*l),(x,y+l),(x-.222*l,y+.188*l),(x-l,y),(x-.222*l,y-.21*l)]),fill=IVORY)
 def wave(a=15,b=85,y=70,q=1,amp=1.77):
  for i in range(q):
   d.line(pts([(x,y+i*5+amp*sin((x-13)*.211))for x in range(a,b+1)]),fill=IVORY,width=round(1.95*r),joint='curve')
 def roof(x,y,span,up=8):
  for side in [-1,1]:
   def D(k):return x+k*span*side
   L(D(1),y-3,D(.79),y-1,D(.59),y-2,D(.2),y-up,x,y-up-.3,w=2.)
   L(D(1),y-3,D(.89),y+.72,D(.35),y+2,x,y+2)
 def flat(x,y,a,b):
  box(x,y,a,b,w=2.4)
  for xx in range(x+5,a-2,6):
   for yy in range(y+5,b-4,8):
    L(xx,yy,xx,yy+2.7,c=IVORY,w=1.7)
 def lamp(x,y,s):
  def xy(dx,dy):return x+dx*s,y+dy*s
  box(*xy(-6,-19),*xy(6,-14),1.2*s,w=1.8)
  box(*xy(-6,14),*xy(6,19),1.2*s,w=1.8)
  box(*xy(-10.45,-14.3),*xy(10.45,14.3),7.67*s,w=2.4)
  for py in [-8.,-3.,2.,7.]:L(*xy(-8,py),*xy(8,py),c=IVORY,w=1.66)
  L(*xy(0,19),*xy(0,25))
 def bridge(a,b,y,h=38):
  L(11,y,89,y,w=2.6)
  for i in (a,b):
   L(i-1.838,y+9,i-1.838,y-h,i+1.838,y-h,i+1.838,y+9,w=2.)
   side=-1 if i==a else 1
   L(i+1.9*side,y-h+5,i+15*side,y-.571,c=IVORY,w=1.72)
  def U(u):return y-h+5+(h-11)*(1-((u-(a+b)*.5)/((b-a)*.5))**2)
  d.line(pts([(x,U(x))for x in range(a,b+1)]),fill=IVORY,width=round(2*r))
  for x in range(a+5,b-3,5):L(x,U(x),x,y,w=1.23)
 def roofhouse(x,y,h=29,a=16):
  L(x-a-3,y-h+3,x,y-h-10,x+a+4,y-h+4,w=2.8)
  L(x-a,y-h,x-a,y,x+a,y,x+a,y-h,w=2.)
  box(x-8,y-h+10,x+8,y-h+20,1,w=1.8,c=IVORY)
  L(x,y-h+10,x,y-h+20,c=IVORY)
 def watercraft(x,y):
  L(x-25,y,x+25,y,x+17,y+8,x-18,y+8,x-25,y,w=2.4)
  box(x-17,y-12,x+13,y,1.5,w=2.05)
  L(x-22,y-12,x+18,y-12)
  for i in range(-12,11,6):L(x+i,y-8,x+i,y-4,c=IVORY,w=2.42)
 def tky():
  for s in (-1,1):
   L(50+s*24.5,78,50+s*15,61,50+s*8.74,43,50+s*2,23,50+s*1.5,19,w=2.72)
   L(50+s*16,78,50+s*6.4,62,50+s*3.7,43,50,30,w=1.91)
   L(50+s*16,64,50-s*8,46,w=1.57)
  L(50,25,50,11,w=2.63)
  L(46,29,54,29,w=3.4)
  box(37,42,63,47,1.28,w=2.34,c=IVORY)
  L(32,63,68,63,w=2.65)
  circ(50,83,14,w=2.193,p=192,q=348)
  star(69,27,5.31);star(31,40,3.33)
  L(25,79,75,79)
 circ(50,50,48.12,w=1.71)
 circ(50,50,44.17,w=.78,p=203,q=293)
 circ(50,50,44.17,w=.78,p=23,q=113)
 if name=='bay_morning':
  circ(52,47,18,w=2.66,p=176,q=364);L(52,19,52,25)
  for ang in [208,232,308,332]:
   a=ang*pi/180;L(52+23*cos(a),47+23*sin(a),52+29*cos(a),47+29*sin(a),c=IVORY,w=1.96)
  L(14,50,86,50);wave(17,83,57,3);wave(30,68,73)
 elif name=='metropolis_skyfix':
  for s in [-1,1]:
   L(50+9.471*s,77,50+3*s,44,50+5.11*s,34,50+2*s,33,50+1.9*s,25)
   L(50+5.5*s,75,50-4*s,56,w=1.41)
  L(50,27,50,10,w=2.76)
  box(44,28.4,56,32.2,.7,w=1.82,c=IVORY);box(41.4,40.2,58.6,45.46,1.02,w=2.48,c=IVORY)
  flat(22,57,35,74);flat(64,51,76,74);L(18,75,81,75,w=2.46)
  star(30,33,4.61)
 elif name=='rail_river':
  for x,y,w in [(39,31,16),(65,38,10),(39,45,6)]:
   L(x-w,y-4,x-w*.34,y-2,x,y+2.16,x+w*.34,y-2,x+w,y-4,w=2.31)
  L(13,54,86,54,86,59,13,59,13,54,w=1.818)
  for x in (26,69):box(x,59,x+5,68,w=1.79)
  wave(18,83,68,2)
 elif name in ('rail_train','rail_return'):
  if name=='rail_return':
   star(80,35,4.7);star(19,49,4.3)
  box(29,23,71,68,6,w=2.89)
  box(34,32,66,50,1,w=2.18,c=IVORY)
  L(50,32,50,50,c=IVORY);L(44,27.7,56,27.7,w=2.68)
  for x in [38,62]:
   dot(x,59,2.93)
   L(x,68,x+(-8 if x==38 else 8),81,w=2.45)
  L(33,75,67,75);L(31,79,69,79,c=IVORY,w=1.94)
 elif name=='asakusa_spring':
  for z in range(5):
   def point(dx,dy):
    t=2*pi*z/5
    return 50+dx*cos(t)-dy*sin(t),50+dy*cos(t)+dx*sin(t)
   pp=[point(*x)for x in [(-1,1),(-8,-12),(-10,-22),(-8,-28),(-4.2,-31),(0,-26.7),(4.2,-31),(8,-28),(10,-22),(8,-12),(1,1)]]
   d.line(pts(pp),fill=GOLD,width=round(2.3*r),joint='curve')
   L(*point(0,-4),*point(0,-13),c=IVORY,w=1.83);dot(*point(0,-14),1.875)
  dot(50,50,4.73)
 elif name=='asakusa_gate':
  roof(50,35,35,11)
  L(19,41,81,41,w=2.646)
  for x in [27,71]:
   box(x-2,41,x+3,74,w=2.087)
   L(x-5,74,x+6,74)
  lamp(50,54,.761);L(39,77,61,77)
 elif name=='asakusa_market':
  L(16,36,50,27,84,36)
  for x,y,sc in [(26,51,.746),(50,49,1.173),(74,51,.746)]:lamp(x,y,sc)
  L(34,80,66,80,c=IVORY,w=1.77)
 elif name=='asakusa_pagoda':
  L(50,12,50,32,w=2.136)
  for y in (18,21,24):L(46,y,54,y,w=1.69)
  for i in range(5):
   roof(50,33+9.28*i,14+2.42*i,5.5)
   L(43,35+9.28*i,43,40+9.28*i);L(57,35+9.28*i,57,40+9.28*i)
  L(29,78,71,78,c=IVORY,w=2.34)
 elif name=='ginza_clock':
  circ(50,49,31,w=2.51)
  for i in range(12):
   t=i*pi/6
   L(50+27*sin(t),49+27*cos(t),50+23*sin(t),49+23*cos(t),c=IVORY,w=2.73 if not i%3 else 1.56)
  L(50,49,50,30,w=2.12);L(50,49,50,64,w=3.43);dot(50,49,3.31)
 elif name in ('ginza_sun','ginza_night'):
  box(43,27,57,40,w=2.1);circ(50,33.7,4.56,c=IVORY,w=1.5)
  L(41,27,59,27,53,23,47,23,41,27,w=2.1);L(51,22,51,17)
  L(18,47,40,39,60,39,82,47,82,71,60,75,40,75,18,71,18,47,w=2.44)
  for i in range(25,81,5):
   v=max(0,abs(i-50)-11)
   L(i,43+.303*v,i,69-.167*v,c=IVORY,w=1.62)
  for j in [49,56,63]:L(18,j+5,40,j,60,j,82,j+5,w=1.768)
  if name.endswith('night'):star(72,31,5.6);star(30,34,3.7)
 elif name.startswith('metropolis_tokyo'):tky()
 elif name=='neon_street':
  flat(20,37,33,71);flat(67,30,79,73)
  L(37,74,37,33,47,26,59,26,59,74,37,74,w=2.83)
  for u in (35,46,57,68):L(42,u+1,54,u-4,w=2.68,c=IVORY)
  L(18,76,82,76,w=2.1);star(29,24,5);star(64,48,5)
 elif name=='neon_taxi':
  box(17,48,83,68,5,w=2.79)
  L(23,48,31,32,69,32,77,48,w=2.81);box(43,24,57,31,1.67)
  for x in (28,72):circ(x,58,4.91,c=IVORY,w=2.23);L(x,69,x,74,w=5.39)
  for i in range(3):L(40,56+3.4*i,60,56+3.4*i,w=1.494)
 elif name=='neon_lane':
  L(48,10,48,20);lamp(48,47,1.463);L(23,36,18,32,23,29,w=1.83);L(73,46,80,41,w=1.9)
 elif name=='record_bar':
  L(24,43,65,43,63,54,59,62,54,67,36,67,31,63,27,55,24,43,w=2.64)
  L(66,46,76,46,78,50,77,55,72,59,62,59)
  for x in [38,48,58]:L(x,36,x-3,31,x,26,x-2,21,c=IVORY,w=2.11)
  L(22,73,74,73,w=2.71)
 elif name=='record_needle':
  circ(48,52,30,w=2.41);circ(48,52,11,w=2.21,c=IVORY);dot(48,52,2.19)
  for r0 in [18,22,26]:
   circ(48,52,r0,p=175,q=255,w=1.85);circ(48,52,r0,p=24,q=95,w=1.75)
  L(78,30,74,53,64,58,w=3.04);dot(78,29,4.24);dot(63,59,2.4)
 elif name in ('record_room','homes_window'):
  box(24,24,76,75,w=2.84);L(50,25,50,75)
  if name=='record_room':
   L(24,49,76,49,w=2.11);L(24,26,32,45,34,55,28,75);L(76,26,68,45,66,55,72,75)
   star(60,37,5.51)
  else:
   L(30,28,36,43,36,52,29,73);L(70,28,65,49,72,73)
   L(47,71,43,63,44,58,43,51,49,54,54,54,60,51,59,61,62,72,w=2.27,c=IVORY)
   circ(64,67,5.3,w=2.22,p=234,q=450)
  L(18,77,82,77,w=2.91)
 elif name=='homes_lane':
  roofhouse(53,72,31,19)
  L(15,43,27,36,35,40,28,46,25,46,25,71,35,71)
  star(37,23,5.1);star(70,31,3.5)
 elif name=='bay_lights':
  bridge(29,71,60,36);wave(20,80,70,2)
 elif name=='rail_boat':
  watercraft(50,55)
  wave(18,82,67,2)
  circ(36,28,7.9,c=IVORY,w=1.897)
  star(62,27,3.683)
 else:
  circ(52,36,15.9,p=5,q=261,w=2.43)
  circ(63,25,17,p=76,q=194,w=2.43)
  star(69,23,4.95);star(28,41,3.61)
  wave(17,83,60,3);wave(34,66,76)
 return image
if __name__=='__main__':
 import sequence
 pic=Image.new('RGB',(6*120,4*120),'#12212c')
 for i,x in enumerate(sequence.SHOTS[10:]):
  m=mon(x.name,380).resize((104,104),Image.Resampling.LANCZOS)
  pic.paste(m,((i%6)*120+8,(i//6)*120+8),m)
 pic.save('tmp/badges.png')

