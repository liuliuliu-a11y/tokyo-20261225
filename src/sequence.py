"""Picture lock, camera extraction and frame providers. Timeline uses zero-based frames."""
import json,os,math,functools,collections,sys
from pathlib import Path
import numpy as np
from worldgeo import P,A
FPS=25
Shot=collections.namedtuple("Shot",'ix start num name place tag')
SHOTS=[Shot(i,int(a),int(n),k,title,tag)for i,(a,n,k,title,tag) in enumerate([line.split('\t') for line in (P/'edit/shotplan.tsv').read_text(encoding='utf-8-sig').splitlines() if line and not line.startswith('#')])]
def loc(f):
 if not 0<=f<4400:raise ValueError(f)
 sh=next(z for z in SHOTS if z.start+z.num>f)
 return sh,f-sh.start+1
assert sum(s.num for s in SHOTS)==4400 and all(a.start+a.num==b.start for a,b in zip(SHOTS,SHOTS[1:]))
def master_path(i):
 s=SHOTS[i]if isinstance(i,int)else i
 return P/'edit'/'panel'/(str(s.ix+1).zfill(2)+'_'+s.name.split('+')[0]+'.mov')
def smooth(x):
 u=np.clip(x,0,1)
 return u*u*(3.-2.*u)
def framewindow(q,shot,j,full=False,keep_native=False):
 """Crop with headroom, or drop a full 2.22:1 negative into a UHD canvas."""
 import cv2
 h,w=q.shape[:2]
 if h==w*9//16:return q
 if full:
  width=round(h*16/9)
  bias={
   'bay_morning':(.527,.503),'metropolis_skyfix':(.506,.537),
   'rail_river':(.438,.446),'rail_train':(.453,.493),
   'asakusa_spring':(.525,.523),'asakusa_gate':(.494,.5),
   'asakusa_market':(.5,.5),'asakusa_pagoda':(.566,.567),
   'ginza_clock':(.505,.513),'ginza_sun':(.511,.5),
   'metropolis_tokyo+metropolis_tokyon':(.5,.5),'rail_return':(.523,.456),
   'ginza_night':(.49,.493),'neon_street':(.495,.5),
   'neon_taxi':(.514,.533),'neon_lane':(.5,.5),'record_bar':(.482,.501),
   'record_needle':(.508,.509),'record_room':(.505,.483),'homes_window':(.492,.509),
   'homes_lane':(.49,.5),'bay_lights':(.506,.49),'rail_boat':(.52,.509),'bay_end':(.51,.519)}
  a,b=bias.get(shot.name,(.5,.5))
  t=float(smooth((j-1)/(shot.num-1)))
  center=w*(a+t*(b-a))
  x=min(w-width,max(0,center-width*.5))
  k=int(x)
  # Fractional shifts matter while panning slowly across a vertical skyline.
  render=q[:,k:k+width]
  if x-k>.0001 and k<w-width-1:render=cv2.addWeighted(render,1-(x-k),q[:,k+1:k+1+width],x-k,0)
  if keep_native:return np.ascontiguousarray(render)
  return cv2.resize(render,(w,w*9//16),interpolation=cv2.INTER_CUBIC)
 return cv2.copyMakeBorder(q,(w*9//16-h)//2,w*9//16-h-(w*9//16-h)//2,0,0,cv2.BORDER_CONSTANT)

