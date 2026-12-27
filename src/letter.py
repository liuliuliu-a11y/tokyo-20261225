from kino import *
from signs import stamp,D
import subprocess
waiting={}
def ink(text,w,h,fg='efe9db',bg=None,style='lit',vertical=False,emit=0.,border=None,under=None,edge=None,sw=0,rough=.36,metal=.08):
 desc=[text,style,fg,bg,round(w/h,4),vertical,border,under,edge,sw]
 name=stamp(desc);k=text+'·'+name[-7:]+'/'+str(emit)
 if k in mats:return k
 mat(k,bg or fg,rough,metal,emit)
 waiting[k]=(name,desc)
 return k
def flush(label):
 if not waiting:return
 todo={n:q for n,q in waiting.values()if not (D/(n+'.png')).exists()}
 if todo:
  js=P/'tmp'/('lettering_'+label+'.json');js.write_text(json.dumps(list(todo.values()),ensure_ascii=False),encoding='utf-8')
  subprocess.run([r'C:/Program Files/Python314/python.exe',str(P/'src'/'signs.py'),str(js)],check=True)
 for k,(n,spec) in waiting.items():
  nt=mats[k].node_tree;p=pbr(k);t=imgtex(nt,D/(n+'.png'))
  conn(nt,t,0,p,'Base Color')
  if p.inputs['Emission Strength'].default_value:conn(nt,t,0,p,'Emission Color')
  if not spec[3]:conn(nt,t,1,p,'Alpha')
 waiting.clear()
def printface(p,w,h,k,par=None,az=0,rot=None,name=None,uv=None):
 if rot is None:rot=M.Rotation(az,3,'Z')
 if uv is None:uv=[[0,0],[1,0],[1,1],[0,1]]
 pts=[V(p)+rot@V((w*.5*t,0,h*.5*b)) for t,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 return prepared_mesh(name or k,pts,[[0,1,2,3]],[k],uv=uv,par=par)
def label(par,loc,w,h,text,fg='efe9db',bg=None,style='lit',vertical=False,emit=0.,border=None,under=None,az=0,rot=None,edge=None,sw=0):
 return printface(loc,w,h,ink(text,w,h,fg,bg,style,vertical,emit,border,under,edge,sw),par,az,rot,name='字 · '+text)
def panel(par,loc,az,w,h,text,fg='fff7e6',bg='8f211d',style='lit',vertical=False,emit=.18,border=None,under=None,depth=.16,edge=None,sw=0,double=False):
 o=empty('看板 · '+text,par,loc,az)
 k=mat('ホーロー · trim','3d4043',.3,.62);g=Geo()
 g.cube((0,0,0),(w+.075,depth,h+.075),k)
 g.finish('Lightbox · body',o)
 for i in ([1,-1]if double else [1]):
  label(o,(0,-i*(depth/2+.003),0),w,h,text,fg,bg,style,vertical,emit,border,under,az=pi if i==-1 else 0,edge=edge,sw=sw)
 return o

