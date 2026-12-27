"""A modular motion-picture camera, designed for the opening of the film."""
from kino import *
from letter import label,printface
from electric import smoked
def stock():
 return [mat('撮影機・'+key,c,r,m,em,ec,coat=ct,bump=b,sc=s,var=v)for key,c,r,m,em,ec,ct,b,s,v in [
 ('硬質アルマイト','222730',.37,.55,0,None,.136,.000173,281,.14),('ゴム','15181d',.511,.12,0,None,.078,.000066,174,.088),
 ('塗装','393d46',.283,.717,0,None,.231,.000058,344,.063),('炭素','111419',.266,.76,0,None,.22,0,8,0),
 ('真鍮','eeb64f',.21,.817,.067,'ffc858',.277,.000034,388,.293),('目印','ffe0a4',.233,.741,.429,'ffbf5e',.139,0,8,0),
 ('銅','a15d28',.322,.755,.021,'ffbb62',.218,0,8,0),('クロム','c4c7c9',.17,.798,0,None,.257,.000029,301,.091),
 ('酸化塗膜','596274',.367,.623,0,None,.28,0,8,0),('白文字','f7f8e7',.371,.471,.16,'ffffef',.22,0,8,0),
 ('赤ボタン','af1f12',.288,.321,.33,'fc3431',.318,0,8,0),('作動ランプ','ea211c',.23,.15,3.05,'ff2106',.188,0,8,0),
 ('緑ランプ','37664b',.27,.123,2.73,'42fab8',.286,0,8,0),('案内','f3be53',.364,.45,1.17,'ffc45b',.07,0,8,0)]]
def rear(o,small=False):
 casing,rubber,slate,ebony,gold,grad,copper,steel,gun,ivory,red,tally,led,guide=stock()
 g=Geo()
 # Separate sensor block, battery and alloy frame.
 for p,d,k in [((0,.016,.002),(.23,.291,.2),casing),((0,-.127,0),(.221,.045,.191),slate),((0,.135,0),(.226,.074,.179),rubber),((0,.174,.0),(.191,.026,.157),casing),((0,.022,.105),(.195,.235,.028),slate),((0,.018,-.108),( .184,.193,.032),slate)]:
  g.cube(p,d,k)
 for y in [-.111,.142]:g.cube((0,y,0),(.233,.0048,.193),gold if y<0 else gun)
 g.cube((0,-.148,0),(.194,.016,.163),ebony)
 for sg in (-1,1):
  g.cube((.105*sg,-.008,.104),(.022,.233,.017),ebony)
  g.cube((.116*sg,-.015,-.004),(.009,.229,.163),rubber)
  g.cube((.119*sg,-.029,-.007),(.014,.141,.14),slate)
  g.cube((.125*sg,-.031,-.004),(.008,.134,.129),casing)
  g.cube((sg*.067,-.077,-.122),(.039,.184,.027),slate)
 g.finish('アルミボディ',o,.00534 if not small else .00251)
 g=Geo()
 for sd in [-1,1]:
  g.rod((sd*.066,-.388,-.13),(sd*.066,.129,-.13),.0093,steel,19)
  for y in [-.389,.129]:
   g.rod((sd*.066,y-.003,-.13),(sd*.066,y+.003,-.13),.0085,ebony,17)
  g.rod((sd*.066,-.303,-.13),(sd*.066,-.275,-.13),.0142,slate,13)
  g.beam((sd*.066,-.285,-.13),(sd*.041,-.285,-.057),.012,.017,casing)
  g.rod((sd*.066,-.304,-.13),(sd*.066,-.3,-.13),.0145,gold,17)
  g.cube((sd*.102,.028,.117),(.014,.206,.007),gold)
  for j in range(13):
   g.cube((sd*.116,.058+j*.0059,.013),(.011,.0033,.119),gun if j%2 else ebony)
  for j in range(15):
   g.cube((sd*.047,-.073+j*.0118,.121),(.032,.0054,.003),ebony)
  for y in [-.107,.143]:
   for z in [-.082,.08]:
    g.rod((sd*.117,y,z),(sd*.119,y,z),.00354,steel,8)
    g.rod((sd*.119,y,z),(sd*.12,y,z),.0018,ebony,6)
  for y,z,rs,k in [(-.064,.027,.0195,gold),(-.014,.025,.0138,red),(.011,-.028,.0137,gun),(-.071,-.024,.0071,ivory),(-.049,-.024,.0071,ivory),(-.027,-.024,.0071,gun)]:
   g.rod((sd*.128,y,z),(sd*.133,y,z),rs+.003,ebony,22)
   g.rod((sd*.133,y,z),(sd*.137,y,z),rs,k,28)
   if rs>.019:g.rod((sd*.137,y,z),(sd*.1376,y,z),rs*.89,casing,24)
   elif rs>.01:
    for a in np.linspace(0,tau,25):
     g.rod((sd*.132,y+rs*cos(a),z+rs*sin(a)),(sd*.1367,y+rs*cos(a),z+rs*sin(a)),.00047,rubber,4)
  g.cube((sd*.13,-.027,-.054),(.005,.118,.004),gold)
  for j in range(3):g.rod((sd*.127,.013+.009*j,.044),(sd*.132,.013+.009*j,.044),.00256,(tally,led,led)[j],10)
  if not small:
   label(o,(sd*.138,-.064,.027),.027,.021,'35','ffcf68',None,'roman',emit=.447,az=sd*pi/2)
   label(o,(sd*.13,-.024,-.004),.081,.012,'T O K Y O   •   3 5','e9e7d9',None,'narrow',emit=.068,az=sd*pi/2)
   label(o,(sd*.132,-.011,.05),.027,.007,'REC','eee9de',None,'narrow',emit=.091,az=sd*pi/2)
   label(o,(sd*.132,.006,-.048),.046,.007,'TOKYO OPTICS','eee9de',None,'narrow',emit=.091,az=sd*pi/2)
 g.cube((0,-.285,-.11),(.129,.022,.017),slate)
 # Handle with a ribbed grip, locating screws and viewfinder.
 for y in [-.069,.087]:
  g.cube((.0,y,.135),(.071,.038,.032),ebony)
  g.cube((.0,y,.155),(.042,.026,.046),slate)
 g.rod((.0,-.092,.176),(0,.128,.176),.0176,rubber,15)
 for y in [-.086,-.064,.088,.111]:g.rod((0,y,.176),(0,y+.006,.176),.018,gold,15)
 for j in range(23):
  y=-.055+j*.0057
  g.rod((0,y,.176),(0,y+.00118,.176),.0189,slate,16)
 g.cube((0,.19,.011),(.172,.012,.111),slate)
 g.cube((0,.1965,.011),(.161,.007,.101),rubber)
 g.cube((0,.202,-.046),(.159,.007,.007),gold)
 g.cube((0,.174,.093),(.062,.023,.012),tally)
 g.cube((.069,.177,.085),(.028,.013,.011),led)
 for j in range(6):g.cube((.076-j*.025,.192,-.064),(.017,.007,.009),ivory if j==2 else gun)
 g.finish('表示パネル・スイッチ・ハンドル',o)
 k=mat('ファインダー','141625',.207,.182,1.421)
 nt=mats[k].node_tree;pic=nt.nodes.get('Monitor')
 if not pic:
  pic=imgtex(nt,A/'monitor'/'tokyo.jpg');pic.name='Monitor'
  conn(nt,pic,0,pbr(k),'Emission Color')
 printface((0,.2003,.011),.151,.085,k,o,pi)
def barrel(par,thick,radius,inner,k,detail=False,n=62):
 g=Geo()
 t=thick;r=radius;s=inner;fil=min(.0018,(r-s)*.327,t*.256)
 g.lathe((0,0,0),[(0,s+fil),(0,r-fil),(fil,r),(t-fil,r),(t,r-fil),(t,s+fil),(t-fil,s),(fil,s),(0,s+fil)],k,n,True)
 return g.finish('鏡筒の環',par)
def focus(o,z,thick,radius,k,small,section,colour,marks=True):
 casing,rubber,slate,ebony,gold,grad,copper,steel,gun,ivory,red,tally,led,guide=stock()
 g=Geo();r=radius
 n=48 if small else 116
 for i in range(n):
  a=tau*i/n;u=cos(a);v=sin(a)
  g.cube((u*r,v*r,z+thick*.5),(.00172,tau*r*.497/n,thick),k,a)
  if not small and marks:
   t=.0072 if i%5==0 else .0037
   g.cube((u*(r-.00121),v*(r-.00121),z-.003-t*.5),(.0017,.00132,t),grad if i%5 else ivory,a)
   if i%10==0:
    text=str([.8,1,1.2,1.6,2,2.5,3.5,5,10,20,30,50][i//10])if section==1 else str([1.4,2,2.8,4,5.6,8,11,16,22,32,45,64][i//10])
    rot=M.Rotation(a+pi/2,3,'Z')@M.Rotation(pi,3,'Y')
    label(o,((r-.0006)*u,(r-.0006)*v,z-.014),.013,.0065,text,'ffeac3',None,'narrow',emit=.349,rot=rot)
 g.torus((0,0,z+thick+.00043),r-.0011,.00101,colour,67 if small else 116,6)
 g.finish('ピントリングと距離目盛',o)
def blades(o,small=False):
 casing,rubber,slate,ebony,gold,grad,copper,steel,gun,ivory,red,tally,led,guide=stock()
 if small:
  g=Geo();g.cyl(0,0,0,.003,.0611,ebony,41);g.finish('虹彩絞り',o);return
 n=11
 for i in range(n):
  # A slotted iris. The blades slide and rotate together around the entrance pupil.
  a0=i*tau/n;vs=[];closed=[];faces=[]
  k=mat('絞り羽・'+str(i),['222934','181c24','15181d','20242f'][i%4],.513,.519,coat=.119,bump=.000009,sc=729)
  for q in range(18):
   t=q/17
   for v in [0,.032,1]:
    a=a0+t*.594+v*(tau/n+.008)
    z=.004-t*.00078-v*.000243
    vs.append((cos(a)*lerp(.0562,.0751,t),sin(a)*lerp(.0562,.0751,t),z))
    a+=.946*(1.-t*.39)
    closed.append((cos(a)*lerp(.000032,.0751,t),sin(a)*lerp(.000032,.0751,t),z))
   if q:
    j=q*3;faces.extend([(j-3,j,j+1,j-2),(j-2,j+1,j+2,j-1)])
  ob=prepared_mesh('絞り羽・'+str(i),vs,faces,[k,gun],[1,0]*17,par=o)
  ob.shape_key_add(name='開放');sh=ob.shape_key_add(name='絞る');sh.data.foreach_set('co',np.array(closed,'f').ravel())
  for frame,val in [(0,.0),(2,.04),(10,.918),(12,1.),(20,1.),(30,.683),(47,.546),(61,.337),(64,.279)]:
   sh.value=val;sh.keyframe_insert('value',frame=frame)
 keymat=mat('合成用・開口部','000000',1.,0,1.,(0.,7.,0.))
 nt=mats[keymat].node_tree
 em=node(nt,'ShaderNodeEmission',0,120)
 em.inputs[0].default_value=(0.,7.,0.,1.);conn(nt,em,0,nt.nodes['Material Output'],0)
 mats[keymat].cycles.emission_sampling='NONE'
 g=Geo();g.cyl(0,0,-.0011,.0002,.064,keymat,111);hole=g.finish('撮影画像を合成する領域',o)
 hole.visible_shadow=False;hole.visible_diffuse=False;hole.visible_glossy=False
 for j in (1,11,12,63):
  hole.hide_render=j>=12;key(hole,'hide_render',j)


def lens(o,small=False):
 casing,rubber,slate,ebony,gold,grad,copper,steel,gun,ivory,red,tally,led,guide=stock()
 def section(name,pos,offset):
  par=empty(name,o,(0,-pos,0));par.rotation_euler.x=pi*.5
  if not small:
   for frame,d in [(1,0),(15,0),(22,.214),(34,.933),(39,1.),(44,.973),(50,.546),(54,.089),(57,0),(63,0)]:
    par.location.y=-pos-offset*d
    par.rotation_euler.y=offset*1.63*d
    key(par,'location',frame);key(par,'rotation_euler',frame)
  return par
 def ring(p,z,t,r,i,col):
  q=barrel(p,t,r,i,col,n=38 if small else 114)
  q.location.z=z
 def glass(p,z,r,col,opa):
  k=smoked('多層膜・'+col,col,opa)
  g=Geo()
  a=.008
  g.lathe((0,0,z),[(a*sqrt(max(0.,1.-u*u)),r*u)for u in np.linspace(.0001,1.,13)]+[(-a*.26-.0068*sqrt(max(0.,1.-u*u)),r*u)for u in np.linspace(1,.0001,13)],k,57,True)
  g.finish('多層膜レンズ',p)
 mount=section('マウント',.156,0.)
 ring(mount,0,.023,.077,.049,gun);ring(mount,.02,.009,.078,.051,gold)
 ring(mount,.029,.008,.074,.052,ebony)
 g=Geo()
 for j in range(13):
  a=j*tau/13
  g.cyl(.072*cos(a),.072*sin(a),.029,.03,.0025,ebony,7)
 g.cyl(0,0,-.001,.003,.052,ebony,36)
 g.cube((0,0,.004),(.065,.0381,.004),mat('撮像素子','225965',.096,.77,.219,'5fadae',.71))
 g.finish('光学系マウント',mount)
 pp=section('第一群',.194,.066)
 ring(pp,0,.068,.075,.045,casing);ring(pp,.001,.003,.076,.045,steel)
 ring(pp,.012,.052,.08,.063,ebony)
 focus(pp,.034,.026,.081,slate,small,1,gold)
 ring(pp,.064,.005,.076,.046,gold)
 glass(pp,.064,.0467,'253f42',.729)
 p=section('色収差補正',.264,.128)
 ring(p,.0,.017,.074,.054,copper);ring(p,.003,.012,.075,.052,gold)
 glass(p,.011,.055,'17364d',.284)
 pp=section('第二群・調整輪',.281,.207)
 ring(pp,.0,.073,.08,.057,casing);ring(pp,.0,.004,.081,.057,gold)
 ring(pp,.009,.046,.083,.061,rubber);ring(pp,.067,.006,.083,.057,steel)
 focus(pp,.033,.026,.084,slate,small,2,gold)
 glass(pp,.061,.058,'482c57',.34)
 pp=section('絞りユニット',.354,.299)
 ring(pp,0,.03,.078,.058,slate)
 ring(pp,.023,.004,.079,.057,grad)
 iris=empty('11枚の羽根',pp,(0,0,.034))
 blades(iris,small)
 ring(pp,.036,.011,.079,.057,ebony)
 pp=section('前玉',.402,.381)
 ring(pp,0,.032,.083,.06,casing)
 focus(pp,.002,.017,.084,rubber,small,2,gold,False)
 ring(pp,.028,.006,.084,.061,gold)
 if not small:
  n=section('コーティング',.439,.422)
  ring(n,0,.004,.068,.062,slate)
  glass(n,.001,.0628,'2f4977',.391)
  mist=next(a for a in mats['多層膜・2f4977'].node_tree.nodes if a.type=='MIX_SHADER')
  for j,b in [(15,.0),(17,.137),(20,.381),(30,.427),(60,.343)]:
   mist.inputs[0].default_value=b;mist.inputs[0].keyframe_insert('default_value',frame=j)
  for ob in n.children:
   if ob.name.startswith('多層膜'):
    for j in (1,15,16,64):
     ob.hide_render=j<=15;key(ob,'hide_render',j)
 pp=section('銘板',.445,.482)
 ring(pp,0,.015,.084,.061,ebony)
 ring(pp,.014,.0019,.083,.081,gold)
 ring(pp,.014,.0024,.064,.062,gun)
 if not small:
  for text,mid in [('TOKYO OPTICS',pi/2),('1 : 2.8    35 mm',-pi/2)]:
   for j,ch in enumerate(text):
    if ch==' ':continue
    angle=mid-(j-(len(text)-1)*.5)*.087
    M1=M.Rotation(angle-pi*.5,3,'Z')@M.Rotation(-pi/2,3,'X')
    label(pp,(.072*sin(pi*.5-angle),.072*sin(angle),.0157),.0056,.0082,ch,'f8e7ba',None,'narrow',emit=.213,rot=M1)
  g=Geo()
  for sg in [-1,1]:
   for j in range(9):
    a=-.231+j*.056
    g.cube((sg*.072*cos(a),.072*sin(a),.0153),(.0072 if j==4 else .0036,.001,.00097),gold if j==4 else gun,sg*a)
  g.finish('目盛線',pp)
def camera_model(parent=None,pos=(0,0,0),small=False,scale=1.):
 o=empty('東京三十五・シネマカメラ',parent,pos,0,scale)
 rear(o,small)
 lens(o,small)
 return o
def specmarks():
 stocklist=stock();glow=stocklist[-1]
 dim=mat('作図用金色','a17b3c',.4,.36,.75,'c28843')
 ghost=mat('作図用水色','538193',.391,.431,.792,'7cbfdb')
 g=Geo()
 for j,(z,radius)in enumerate([(-.058,.252),(-.173,.227),(-.616,.154),(-.936,.136)]):
  def pt(t,r):return V((r*cos(t),z,r*sin(t)))
  for a,b,c0 in [(-1.35,.241,glow),(.294,2.029,dim),(2.119,4.018,ghost),(4.13,4.84,glow)]:
   g.path([pt(t+j*.782,radius)for t in np.linspace(a,b,59)],.000516,c0,5)
  for i in range(96):
   a=i*tau/96.+1.233*j
   if sin(a*2+.924)<-.13:continue
   g.rod(pt(a,radius+.0051),pt(a,radius+.0172 if i%6==0 else radius+.0091),.000444,glow if i%6==0 else dim,4)
 for x in [-.044,.044]:
  for i in range(28):
   y=-.116-.029*i
   g.rod((x,y,.0),(x,y-.016,.0),.000391,dim,4)
 for r in [.542,.571]:
  g.path([(r*cos(a),r*sin(a)-.27,-.221)for a in np.linspace(-1.9,2.81,101)],.000656,dim,5)
 ob=g.finish('レンズ構成図・照準')
 for j in [1,24,25,50,51,63]:
  ob.hide_render=j<=24 or j>50;key(ob,'hide_render',j)
 for k in (glow,dim,ghost):
  nt=mats[k].node_tree
  sh=node(nt,'ShaderNodeMixShader',321,0);transparent=node(nt,'ShaderNodeBsdfTransparent',0,0)
  conn(nt,transparent,0,sh,1);conn(nt,pbr(k),0,sh,2);conn(nt,sh,0,nt.nodes['Material Output'],0)
  for j,a in [(22,0.),(24,0.),(27,.166),(31,.899),(46,.953),(50,.079),(51,0.)]:
   sh.inputs[0].default_value=a;sh.inputs[0].keyframe_insert('default_value',frame=j)
def objective():
 from table import cyclorama
 env('d9edff',.229,'dusk',131)
 g=Geo()
 m=mat('紺の背景','111d29',.682,.237,.232,'173349')
 g.lathe((0,0,0),[(-.364,.001),(-.364,1.235)]+[(-.364+.871*(1-cos(a)),1.449+.871*sin(a))for a in np.linspace(0,pi/2,44)]+[(3.0,2.32)],m,128,True)
 g.finish('円形のホリゾント')
 o=camera_model()
 specmarks()
 def area(loc,c,power,sz,aim,w=None):
  l=light('撮影用ソフトボックス','AREA',loc,c,power,sz,aim)
  if w:l.data.shape='RECTANGLE';l.data.size_y=w
 aim=(0,-.311,.0)
 area((.671,-.447,.796),'ffe8d5',24.98,.621,aim,.713)
 area((-.434,-.571,.456),'b6d4ff',15.821,.211,aim,1.512)
 area((.562,.392,.388),'ffda8d',12.6,.201,aim,.633)
 area((-.212,.893,.272),'85bcef',27.151,.259,aim,.796)
 area((-.016,-1.051,.261),'c2e2ff',3.07,.281,aim,.161)
 light('照り返し','POINT',(-.37,-.49,-.085),'8bcbd8',1.422,.161)
 area((.63,-.347,.217),'fff1d4',3.382,.087,aim,.363)
 def path(t):
  f=1+61*t
  off=ease((f-9)/23.7);orbit=ease((f-14)/38.61);step=ease((f-43)/19.1)
  u=min(1,max(0,(f-9)/23.7))
  d=.103+1.692*off**1.84-.666*step
  a=rad(65.2*orbit+54.319*step)
  z=rad(16.243*off-4.53*sin(pi*step))
  q=V((.0,-.389-.021*off+.274*step,-.072*off+.088*step))
  p=q+V((sin(a)*cos(z)*d,-cos(a)*cos(z)*d,sin(z)*d))
  return p,q,40.117+4.644*off-4.891*step,1.124*sin(pi*off)+1.314*sin(step*pi)
 cam(62,path,clip=.001)
 s.render.motion_blur_shutter=.242;s.cycles.samples=33

