"""The prologue: assembly, machine and camera movements."""
from kino import *
def studio():
 env('f5faff',.693,'dawn',28)
 sun(319,29,4.87,'ffebcb',4.5)
 backdrop('背景台','d6d7d1',(0,0,-.037),2000)
def kitpath(t):
 a=rad(-121+57*t)
 z=34.231+6.230*ease(t/.165)-11.402*ease((t-.5)/.473)
 d=lerp(152,133.142,ease(t))
 return (cos(a)*d,sin(a)*d,lerp(120,98.453,t)),(0,0,z),40+6*ease((t-.59)/.41)
def make(name):
 k=name.split('_')[1]
 s.render.resolution_y=2160
 if k.startswith('pagodakit'):
  from temple import pagoda
  root,parts=pagoda(explode=True)
  studio();cam(128,kitpath);s.render.use_motion_blur=False
  if k.endswith('w'):clay()
  s.cycles.samples=17
 else:
  stage(k)


def cyclorama(col='dddad1',radius=100.,floor=0):
 g=Geo();k=mat('ホリゾント '+col,col,.661)
 coords=[(-radius*2.,floor)]
 for t in np.linspace(0,pi/2,49):
  coords.append((radius*(.276+.329*sin(t)),floor+.329*radius*(1-cos(t))))
 coords.append((.605*radius,floor+radius*2.))
 g.put([(x,y,z)for y,z in coords for x in [-radius*2,radius*2]],[(j*2,j*2+1,j*2+3,j*2+2)for j in range(len(coords)-1)],k,True)
 g.finish('ホリゾント・曲面')
def workshop(k):
 env('f6f9ff',.746,'dawn',282)
 sun(315,38,5.464,'ffeedb',3.312)
 if k.startswith('gate'):
  from temple import kaminarimon
  kaminarimon()
  cyclorama('dfd7c5',72)
  def pose(t):
   a=rub(t,.617)
   d=lerp(28.124,6.035,a);ang=rad(-109.8+24.527*a+3.5*sin(t*pi))
   return (d*cos(ang),d*sin(ang),10.371-6.361*a),(0,-.684*a,5.287-1.048*a),36.874+8.537*ease((t-.427)/.54),-1.3*sin(t*pi)
  cam(62,pose,3.681,.194)
 elif k.startswith('dial'):
  from ginza import timepiece
  base=timepiece(None,False,True);base.location=(0,0,-30.065);base.rotation_euler.z=0
  for ob in s.objects:
   if ob.name[:2] in ['時針','分針']:
    ob.animation_data_clear();is_min=ob.name.startswith('分')
    for f in range(0,72):
     u=ease((f-9)/48.);a=-390*(1-u)
     ob.rotation_euler.y=rad(a if is_min else 180+a/12)
     key(ob,'rotation_euler',f)
    linear(ob)
  cyclorama('dfd7c5',46.)
  def pose(t):
   a=rub(t,.559);r=2.453+3.936*a;angle=rad(-55.6-36.336*a)
   p=V((0,-2.643,5.717))+V((r*cos(angle),r*sin(angle),.414-.825*sin(pi*.776*a)))
   return p,(.179-.231*a,-2.744,5.723-.066*a),38.211+.566*sin(pi*t),.84*sin(t*pi)
  cam(70,pose,5.412,.0432)
 s.render.use_motion_blur=False
 if k.endswith('w'):clay(c='d5e1e7')
 s.cycles.samples=21
def stage(k):
 if k.startswith(('gate','dial')):workshop(k)
 elif k=='cinema':
  from optics import objective
  objective()
 else:
  from choreography import move
  move(k)

