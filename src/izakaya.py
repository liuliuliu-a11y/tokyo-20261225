"""Single-counter restaurants in the alleys east of the tracks."""
from kino import *
from letter import ink,label,panel,printface
from people import styles,band,limb,cast
from temple import drum_lantern,printable
from asakusa import noren
from electric import smoked
names=[('炭火焼鳥','たぬき','焼鳥','54222d'),('大衆酒場','三丁目','酒','1f3549'),('やきとん','鳥よし','串焼','80352a'),('おでん','初雪','おでん','2a3d49'),('中華そば','満月','中華','9d1819'),('串カツ','なにわ屋','串揚','542b4b'),('もつ煮','きくや','酒場','8c3122'),('居酒屋','かもめ','酒','273048'),('やきとり','五十番','焼鳥','323e48'),('魚料理','海の家','鮮魚','193649'),('天ぷら','あおい','天ぷら','303a40'),('小料理','若葉','小料理','35534f'),('餃子','龍門','中華','6f171b'),('お茶漬け','なな草','茶','36422a'),('焼肉','どんどん','焼肉','8f201a'),('手打ちそば','きよし','そば','283046')]
def materials():
 return [mat('路地の材・'+name,c,r,m,e,ec,coat=coat,bump=b,sc=sc,var=v)for name,c,r,m,e,ec,coat,b,sc,v in [
 ('黒鉄','231d19',.36,.717,0,None,.05,.001,9,.112),('赤茶','923728',.379,.133,0,None,.421,.004,15,.31),('杉','b87036',.33,.115,0,None,.347,.0014,8,.347),('古木','502e1f',.58,.052,0,None,.137,.0051,16,.361),
 ('漆喰','d7bf9b',.621,.047,0,None,0,.003,6,.259),('紺青','1d242a',.47,.461,0,None,.111,.003,11,.17),('真鍮','b38654',.343,.873,0,None,.218,.001,45,.16),('白磁','fbecd6',.23,.104,0,None,.436,.0003,63,.164),
 ('鋼','857f79',.31,.745,0,None,.09,.002,13,.12),('電球','ffe0b6',.14,.075,4.21,'ffac49',0,0,8,0),('管','e4fcff',.21,.076,2.84,'b2f1fa',0,0,8,0),('丸椅子','b11f17',.329,.141,0,None,.243,.0011,77,.143)
 ]]
def stool(g,x,y,z=.0):
 iron,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 g.lathe((x,y,z),[(.613,0),(.615,.166),(.625,.174),(.643,.181),(.703,.179),(.718,.159),(.724,.116),(.724,0)],vinyl,24,True)
 for a in np.arange(4)*pi/2+.516:
  g.rod((x+.161*cos(a),y+.161*sin(a),z+.618),(x+.18*cos(a),y+.18*sin(a),z+.021),.0143,steel,7)
  g.cyl(x+.18*cos(a),y+.18*sin(a),z+.006,z+.043,.019,iron,7)
 for h,r,m in [(.196,.17,steel),(.594,.153,steel),(.657,.183,gold)]:g.torus((x,y,z+h),r,.009,m,22,6)
def bottles(g,p,j,tall=1,scale=1,detail=0):
 x,y,z=p
 k=['201d12','39472a','731f13','895225','1a3625','172913','8b643b','1c1819'][j%8]
 body=mat('瓶・'+k,k,.171,.267,coat=.65)
 pack=mat('酒ラベル・'+str(j%5),['eadabc','a02218','e7d0a9','2d3431','b29c64'][j%5],.41,.079)
 stripe=mat('ラベルの帯・'+str(j%4),['8f1112','e7c87f','272025','c14322'][j%4],.314,.262)
 h=(.281 if tall else .211)*scale;r=(.0375 if tall else .033)*scale
 if detail:
  g.lathe(p,[(h*a,r*b)for a,b in [(0.,.89),(.04,1),(.62,1),(.681,.957),(.725,.821),(.82,.393),(.948,.366),(.968,.42),(1,.421)]],body,13,True)
 else:
  g.cyl(x,y,z,z+h*.678,r,body,8);g.cyl(x,y,z+h*.678,z+h*.812,r,body,8,r*.397);g.cyl(x,y,z+h*.817,z+h,r*.434,body,8)
 g.cyl(x,y,z+h*.164,z+h*.547,r*1.02,pack,11)
 g.cyl(x,y,z+h*.937,z+h*1.007,r*.462,stripe,8)
 for nn in [.21,.505]:g.cyl(x,y,z+h*nn,z+h*(nn+.016),r*1.049,stripe,10)
 if detail:g.cube((x,y-r*1.03,z+h*.364),(.013,.005,h*.21),stripe,.112)
def porcelain(g,p,s=1.,kind=1):
 iron,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 profile=[(0,0),(0,.042),(.005,.051),(.016,.069),(.024,.096),(.027,.101),(.032,.102),(.036,.098),(.017,.054),(.014,0)] if kind==1 else [(0,0),(.002,.028),(.007,.031),(.012,.031),(.019,.041),(.047,.061),(.069,.067),(.077,.068),(.077,.063),(.059,.059),(.024,.034),(.016,.002)]
 g.lathe(p,[(h*s,r*s)for h,r in profile],china if kind==1 else blue,21,True)
 g.torus((p[0],p[1],p[2]+(.032 if kind==1 else .074)*s),(.101 if kind==1 else .066)*s,.0018*s,blue if kind==1 else red,20,5)
def highball(g,x,y,z,beer=True):
 iron,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 liquid=mat('生ビール','b9630e',.214,.153,.464,'fbbb3b',.257)
 clear=smoked('グラス','bdb7ac',.173)
 g.lathe((x,y,z),[(0,0),(.004,.041),(.012,.042),(.037,.04),(.14,.044),(.144,.046),(.145,.043),(.139,.041),(.012,.037),(.011,0)],clear,24,True)
 g.torus((x,y,z+.143),.044,.00175,china,25,5)
 if beer:
  g.cyl(x,y,z+.014,z+.12,.037,liquid,16,.042)
  g.cyl(x,y,z+.12,z+.143,.042,china,16,.043)
  for i in range(13):g.ball((x+uni(-.028,.028),y+uni(-.028,.028),z+.143),(.012,.009,.0034),china,6,3)
  g.path([(x+.036+.048*cos(a),y,z+.076+.051*sin(a))for a in np.linspace(-pi*.5,pi*.5,12)],.0071,clear,7)
def skewer(g,x,y,z,a=.0,s=.9):
 meat=mat('照り焼','b34b13',.298,.077,coat=.363,bump=.001,sc=154,var=.48)
 fat=mat('焼き目','733614',.291,.061,coat=.32,var=.47,sc=126)
 onion=mat('長葱','9baf55',.34,.059,bump=.002,sc=68,var=.171)
 bamboo=mat('串','ce9156',.473)
 def p(d,b=0,h=0):return x+s*(d*cos(a)-b*sin(a)),y+s*(d*sin(a)+b*cos(a)),z+h
 g.rod(p(-.126),p(.076),.002,bamboo,6)
 for j,t in enumerate([-.045,-.018,.006,.032,.058]):
  if j in [1,3]:g.rod(p(t-.008),p(t+.008),.014,onion,7)
  else:
   g.ball(p(t),(.018,.021,.015),meat,8,6)
   g.ball(p(t,.003,.011),(.012,.011,.005),fat,6,4)
def plating(g,p,j):
 iron,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 x,y,z=p;porcelain(g,(x,y,z),1.05)
 for k in range(3):skewer(g,x+.019,y+(k-1)*.043,z+.052,.183*k+.573,.78)
 for n in range(2):
  g.rod((x-.089,y-.126+.012*n,z+.013),(x+.127,y-.138+.012*n,z+.013),.003,wood if j%2 else oak,6,.0019)
 g.cube((x+.086,y-.128,z+.006),(.018,.041,.011),china)
 highball(g,x+.177,y-.033,z,j%4!=3)
 if j%3==0:porcelain(g,(x-.156,y+.051,z),.769,2)
def menuplank(o,x,y,z,items,tilt=0):
 iron,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 r=empty('品書き',o,(x,y,z),tilt);g=Geo()
 for i,it in enumerate(items):
  u=(i-(len(items)-1)*.5)*.168;h=.526+uni(-.035,.054)
  g.cube((u,0,0),(.155,.032,h),oak)
  label(r,(u,-.021,.049),.139,h-.113,it,'25130f','f2deba','fude',vertical=True,sw=.011)
  label(r,(u,-.021,-h*.5+.055),.139,.092,['三百','百五十','四百','五百','二百'][i%5],'b41409','f2deba','fude')
 g.finish('木札',r)
def seated(par,p,j,angle=0,frames=125):
 # Facing the bar in +Y. Both knees, elbows and the seat share geometric contact points.
 o=empty('常連客',par,p,pi/2+angle)
 g=Geo();coat,shirt,tie,pants=[mat('服・'+c,c,.63)for c in styles[j%len(styles)]]
 woman=j in range(8,18);hair=mat('酒場の髪','302221' if woman else '1c1717',.491,.027)
 skin=mat('頬・夕','d8a07b',.591)
 shoe=mat('革靴','241e1e',.431,.128)
 for side in [-1,1]:
  y=side*.106
  start=(0,y,.801);knee=(.353,y*1.07,.718);ankle=(.176,y,.269)
  limb(g,start,knee,[(0,.117,.093),(.61,.092,.095),(.939,.082,.076),(1,.069,.067)],pants)
  g.ball(knee,.081,pants)
  limb(g,knee,ankle,[(0,.079,.074),(.48,.083,.073),(.951,.068,.067),(1,.051,.058)],pants)
  g.ball((.176,y,.24),(.077,.054,.053),shoe)
  g.ball((.252,y,.227),(.129,.057,.045),shoe)
 g.ball((.0,0,.816),(.156,.181,.118),pants)
 g.finish('足掛けの靴',o)
 upper=empty('会話',o,(0,0,.823))
 g=Geo()
 band(g,[(-.012,0,-.061,.164,.186,0),(-.003,0,.067,.146,.166,0),(.038,0,.251,.119,.178,0),(.072,0,.443,.131,.213,.0),(.084,0,.49,.1,.192,.01),(.095,0,.541,.063,.081,.017)],coat,14)
 g.cyl(.11,0,.494,.597,.061,skin,9)
 g.cyl(.098,0,.499,.546,.081,shirt,12,.074)
 for side in [-1,1]:
  start=(.08,side*.197,.442);elbow=(.254,side*.23,.242);hand=(.533,side*.153,.234)
  limb(g,start,elbow,[(0,.061,.084),(.23,.088,.081),(.923,.063,.068),(1,.057,.057)],coat,9)
  g.ball(elbow,.068,coat,9,5)
  limb(g,elbow,hand,[(0,.07,.063),(.59,.061,.062),(.87,.049,.053),(1,.036,.041)],coat)
  g.rod((.501,side*.165,.231),hand,.035,shirt,7)
  g.ball((.548,side*.159,.236),(.065,.038,.027),skin,8,6)
 g.ball((.141,0,.661),(.119,.094,.14),skin,12,8)
 g.ball((.124,0,.725),(.136,.111,.099),hair,13,9)
 g.ball((.048,.0,.662),(.066,.102,.122),hair,12,7)
 for side in [-1,1]:
  g.ball((.145,side*.09,.655),(.022,.019,.03),skin,7,4)
  if woman:g.ball((.086,side*.063,.632),(.104,.065,.154),hair,11,7)
 if woman:g.ball((.026,0,.587),(.089,.11,.143),hair,11,7)
 g.finish('背広・横顔',upper)
 for t in range(-10,frames+24,18):
  setpose(upper,t,rot=(.06*sin((j+t*.031)*2),.071+.064*sin(t*.045+j*1.71),.05*sin(t*.11+j*.811)))
 return o


def steam_material(fine=False):
 k='湯気・水蒸気'+str(fine)
 if k in mats:return k
 mat(k,'e5d6c7')
 nt=mats[k].node_tree;out=nt.nodes.get('Material Output');nt.links.remove(out.inputs['Surface'].links[0]);out.location=(900,0)
 tc=node(nt,'ShaderNodeTexCoord',-1410,0)
 sep=node(nt,'ShaderNodeSeparateXYZ',-1140,-221);conn(nt,tc,'Generated',sep,0)
 def op(a,b,typ):
  n=node(nt,'ShaderNodeMath',-420,-124);n.operation=typ
  for i,w in enumerate([a,b]):
   if isinstance(w,(float,int)):n.inputs[i].default_value=w
   else:nt.links.new(w,n.inputs[i])
  return n.outputs[0]
 time=node(nt,'ShaderNodeValue',-946,712);tm=time.outputs[0];tm.default_value=0;tm.keyframe_insert('default_value',frame=1);tm.default_value=-5.813;tm.keyframe_insert('default_value',frame=151)
 q=node(nt,'ShaderNodeCombineXYZ',-794,416);nt.links.new(tm,q.inputs[2])
 n=node(nt,'ShaderNodeVectorMath',-553,215);n.operation='ADD';conn(nt,tc,'Generated',n,0);conn(nt,q,0,n,1)
 noise=node(nt,'ShaderNodeTexNoise',-172,478);noise.inputs['Scale'].default_value=3.576;noise.inputs['Detail'].default_value=4.185;noise.inputs['Distortion'].default_value=.423;conn(nt,n,0,noise,0)
 x,y,z=sep.outputs;wobble=op(op(noise.outputs[0],.5,'SUBTRACT'),.384,'MULTIPLY')
 xx=op(op(x,.5,'SUBTRACT'),wobble,'ADD');yy=op(y,.5,'SUBTRACT')
 dist=op(op(xx,xx,'MULTIPLY'),op(yy,yy,'MULTIPLY'),'ADD')
 radius=op(op(z,.184,'MULTIPLY'),.02,'ADD')
 a=op(1,op(dist,radius,'DIVIDE'),'SUBTRACT');a=op(a,0,'MAXIMUM')
 a=op(a,op(1,z,'SUBTRACT'),'MULTIPLY')
 a=op(a,op(op(noise.outputs[0],.461,'SUBTRACT'),0,'MAXIMUM'),'MULTIPLY')
 dens=op(a,6.221,'MULTIPLY')
 scatter=node(nt,'ShaderNodeVolumeScatter',304,-212);scatter.inputs['Color'].default_value=rgba('eae3df')
 nt.links.new(dens,scatter.inputs['Density'])
 emission=node(nt,'ShaderNodeEmission',298,283);emission.inputs['Color'].default_value=rgba('f8eadd')
 nt.links.new(op(a,24.13 if fine else 4.237,'MULTIPLY'),emission.inputs['Strength'])
 mix=node(nt,'ShaderNodeAddShader',621,11);conn(nt,scatter,0,mix,0);conn(nt,emission,0,mix,1);conn(nt,mix,0,out,'Volume')
 return k
def steam(par,loc,w=.542,h=1.144):
 g=Geo();x,y,z=loc;g.cube((x,y,z+h/2),(w,w,h),steam_material(w<.3));return g.finish('湯気',par)
def kitchen(o,n,close=False):
 iron,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials();g=Geo()
 # Counter, grill with six parallel skewers, stock pots, sake and a curtained service hatch.
 g.cube((0,1.429,.534),(3.57,.677,1.01),wood)
 g.cube((0,1.289,1.054),(3.77,.697,.072),steel)
 g.cube((0,1.636,1.993),(3.64,.121,2.12),wall)
 g.cube((0,1.584,1.791),(3.51,.057,1.411),wood)
 for u in [-1,1]:
  g.cube((1.948*u,.622,1.281),(.281,1.992,2.544),wood)
  g.cube((1.861*u,.488,1.787),(.217,1.319,1.324),wall)
 for j in range(3):
  a=1.354+j*.374
  g.cube((-.69,1.353,a),(1.988,.457,.062),wood)
  for i in range(14 if close else 9):
   bottles(g,(-1.541+i*(.124 if close else .196),1.246,a+.033),(n*8+i*j+i)%9,i%3==1,1.014,close)
 for j in range(2):
  x=.776+j*.541
  g.cyl(x,1.268,1.111,1.363,.194,steel,16)
  g.cyl(x,1.268,1.349,1.419,.21,steel,16,.118)
  g.cyl(x,1.268,1.418,1.458,.043,iron,10)
  for side in [-1,1]:g.cube((x+side*.203,1.268,1.304),(.133,.077,.039),iron)
 if close:
  for j in range(9):g.cube((-.576+j*.247,.86,2.383),(.217,.011,.313),china)
  menuplank(o,-.729,1.067,2.362,['地酒','焼酎','梅酒','冷酒','生ビール','ハイボール','熱燗','冷奴','一品'])
 g.cube((-.672,.131,1.311),(.963,.41,.221),iron)
 g.cube((-.668,.13,1.424),(.935,.382,.018),mat('赤い炭火','cc2811',.572,.113,1.479,'fc3f10',bump=.023,sc=6,var=.58))
 for j in range(13):
  x=-1.11+j*.074
  g.rod((x,-.077,1.452),(x,.321,1.452),.006,steel,5)
  if close:skewer(g,x,.083,1.483,pi*.5+.074*sin(j),1.18)
 if close:
  steam(o,(-.664,.104,1.453),.862,1.011)
  steam(o,(.612,.111,1.377),.407,.672)
  light('炭火の照り','POINT',(-.666,.033,1.541),'ff660c',3.672,.208,par=o)
 for j in range(2):
  x=.511+.412*j
  g.lathe((x,.184,1.123),[(0,.136),(.146,.155),(.192,.227),(.261,.247),(.275,.242),(.269,.231),(.226,.198)],steel,19)
  g.cyl(x,.184,1.37,1.379,.231,mat('おでん出汁','ad5b16',.226,.156,coat=.179),20)
  for i in range(9 if close else 4):g.ball((x+uni(-.154,.135),.18+uni(-.124,.121),1.38),(.038,.041,.026),choice([oak,china,gold]),7,5)
 g.finish('焼き台と酒棚',o)
def shop(par,pos,az,n,width=4.32,close=0,featured=False):
 name,house,char,c=names[n%len(names)]
 o=empty('横丁・'+house,par,pos,az)
 g=Geo();dark,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 r=random.Random(290+n);w=width/2
 mint=mat('アルミ・古色','526459',.547,.528,var=.24,bump=.005,sc=32)
 glossy=mat('店先の暖簾・'+c,c,.761,.061,bump=.001,sc=22,var=.15)
 g.cube((0,3.348,2.654),(width,3.116,5.617),wood)
 g.cube((0,1.514,4.311),(width,3.149,3.328),r.choice([wall,wood,blue,mint]))
 g.cube((0,.518,.551),(width,1.743,1.031),wood)
 if not featured and n%2:
  g.cube((0,.08,2.412),(width,.64,.262),wood)
  for q in range(4):g.cube((-w+.521+q*.92,-.267,2.412),(.402,.018,.091),bulb)
 g.cube((0,0,1.046),(width,1.066,.11),oak)
 g.cube((0,-.529,1.026),(width,.043,.064),wood)
 for j in range(34):
  x=(j/33-.5)*(width-.13)
  g.cube((x,-.374,.514),(.076,.066,.952),red if n%3 else oak)
 for side in [-1,1]:
  x=(w-.116)*side
  g.cube((x,.948,1.286),(.147,2.814,2.664),wood)
  g.cube((x,-.428,1.371),(.199,.176,2.806),wood)
  for z in [.352,2.391,2.621]:g.cube((x,-.416,z),(.234,.22,.097),gold if side>0 else dark)
  g.beam((x,-.312,2.172),(x,-1.021,2.751),.086,.077,wood)
 g.cube((0,.229,2.681),(width,2.627,.132),wood)
 g.cube((0,-.558,2.613),(width,.169,.122),red)
 g.cube((0,-.087,2.584),(width*.741,.087,.082),bulb if n%4!=2 else strip)
 # fluted tin roof, enamel eave, upstairs sliding windows with blinds
 g.beam((-w,0,3.108),(w,0,3.108),.173,.151,steel)
 angle=.263
 g.cube((0,-.436,2.996),(width+.011,1.674,.076),mint if n%2 else dark,rot=M.Rotation(angle,3,'X'))
 for x in np.arange(-w,w,.091):
  g.rod((x,-1.231,2.82),(x,.28,3.226),.026,steel if n%4 else mint,5)
 g.rod((-w,-1.241,2.786),(w,-1.241,2.786),.053,steel,9)
 glass=mat('格子の灯り '+str(n%3),['f8c370','965b2b','433332'][n%3],.329,.125,[.647,.373,.06][n%3],'ffc076')
 g.cube((0,-.085,4.358),(width*.796,.114,1.351),glass)
 for x in np.linspace(-w*.8,w*.8,23):
  g.cube((x,-.153,4.36),(.038,.021,1.391),wood)
 for z0 in [3.641,4.416,5.066]:g.cube((0,-.147,z0),(width*.829,.064,.061),wood)
 for side in [-1,1]:g.cube((side*w*.803,-.131,4.377),(.1,.091,1.416),wood)
 g.cube((0,-.199,5.763),(width+.038,.793,.144),blue)
 if n%2:
  g.cube((0,-.371,3.627),(width,.554,.126),steel)
  for dx in np.arange(-w,w,.27):g.cyl(dx,-.611,3.581,4.349,.019,dark,6)
  for h in [3.793,4.337]:g.rod((-w,-.608,h),(w,-.608,h),.028,dark,7)
 # Lettered lantern and second sign over the entrance
 for side in [-1,1]:
  x=side*(w-.404);hh=(.812 if n%3==1 else .668)*r.uniform(.893,1.133)
  g.cyl(x,-1.011,2.262,2.811,.009,dark,6)
  a=drum_lantern(o,(x,-1.011,2.251),hh,.263,'red' if side<0 or n%3==1 else 'pale',char,True,int(close))
  a.rotation_euler.z=-.917 if az>0 else .964
  if close:light('赤提灯','POINT',(x,-1.011,1.819),'ff640d' if side<0 or n%3==1 else 'ffcd85',11,.189,par=o)
 if n%2 or featured or n%5 in (2,4):
  for j in range(5):g.cyl((j-2)*.477,-.691,2.3,2.75,.009,dark,6)
  noren(o,(0,-.675,2.586),2.972,.562,c,' '+name+' ',True,.058)
 else:
  for j in range(6):
   x=(j-2.5)*.496
   drum_lantern(o,(x,-.687,2.333),.45,.174,'red' if j%2 else 'pale','酒' if close else None,True,int(close))
   g.cyl(x,-.687,2.546,2.759,.009,dark,6)
 y=-.954;x=(w-.21)*(-1 if az<0 else 1)
 panel(o,(x,y,4.122),pi/2,.826,1.857,house,'311822' if n%3 else 'fef8eb','ffdf9e' if n%3 else 'a3130d','fude',True,1.751,'dc721f' if n%3 else 'f4b162',depth=.228,double=True)
 for h in [3.295,4.948]:g.cube((x,-.548,h),(.102,.984,.087),steel)
 if featured or n%4==0:panel(o,(0,-.38,3.337),0,2.96,.546,name+'　'+house,'fee9be','542017','fude',False,1.687,'d1a473')
 if close:
  menuplank(o,0,-.362,2.283,['つくね','砂肝','もも','ねぎま','皮','手羽先','豚ばら','牛すじ','厚揚げ'])
  for side in [-1,1]:
   label(o,(side*(w-.114),-.521,1.677),.163,.584,'営業中' if side<0 else '地酒','1a0d09','ffdb90','fude',True,.206)
   x=side*(w-.401)
   g.cyl(x,-.14,1.107,1.269,.057,wood,12)
   for i in range(12):
    dx=x+uni(-.039,.039);y1=-.14+uni(-.028,.029)
    g.rod((dx,y1,1.177),(dx+uni(-.024,.024),y1+uni(-.026,.028),1.42+uni(-.02,.035)),.0034,choice([oak,wall]),5)
 # The middle seats are empty at the last counter.
 closed=n%5 in (2,4) and not featured
 if closed:partition(o,width,n)
 for j in ([] if closed else range(5)):
  x=(j-2)*.741
  stool(g,x,-.957,.015)
  if featured and j in [1,2]:
   porcelain(g,(x,-.257,1.104),.674,2)
   g.cube((x,-.389,1.121),(.221,.028,.015),china,.12)
   continue
  if not featured and n%3==1 and j in [0,3]:continue
  if not featured or j in [0,3,4]:
   seated(o,(x,-.954,.01),r.choice([0,1,2,3,4,5,6,10,9,12,15,17]),r.uniform(-.186,.186))
  if close:plating(g,(x,-.308,1.104),j)
  else:highball(g,x,-.332,1.105)
  if j%2==0:bottles(g,(x-.24,-.098,1.103),j+n,1,1.04,close)
 if not closed:kitchen(o,n,featured)
 if featured or (close and n%4 in (1,3) and not closed):keeper(o,featured,n)
 if not featured and n%3 in (0,1) and not closed:
  for q in range(9):
   u=-1.817+.459*q
   g.cube((u,.346,1.883),(.026,.031,1.521),wood)
   if q<8:g.cube((u+.229,.355,1.927),(.432,.026,1.582),smoked('窓の油煙','786352',.43))
  for h in (1.434,1.959,2.406):g.cube((0,.327,h),(width-.34,.076,.054),wood)
 g.finish('屋台・平屋とカウンター',o,.002 if featured else 0)
 if featured:
  light('目の前の料理','AREA',(-.427,-.473,2.101),'fff1c1',15.67,1.14,(-.322,-.236,1.21),o)
 if close:
  l=light('焼鳥屋の灯り','AREA',(0,-.058,2.451),'ffbe6a'if n%4!=2 else 'd2eaff',64,2.673,(0,-.414,1.2),o)
  l.data.shape='RECTANGLE';l.data.size_y=.416
  l=light('軒からこぼれる光','AREA',(0,-.927,2.479),'ff9f49',37,1.68,(0,-1.672,.271),o)
 return o
def lane():
 from downtown import streetmats,block
 from neon import night_balance,night_env
 night_env(True);r=random.Random(73)
 road,line,kerb,iron,brass,paint,milk=streetmats(True)
 g=Geo();g.cube((0,19,-.091),(8.53,70,.181),road)
 for sd in [-1,1]:
  for j in range(10):
   y0=-1.761+4.32*j;idx=(j+8*int(sd<0))%16
   hero=(sd>0 and j==3)
   shop(None,(sd*(2.471+r.uniform(-.117,.143)),y0,.03),-sd*pi/2,0 if hero else idx+int(idx==0),4.318,j<6,hero)
  for k in range(5):
   g.path([(sd*(.753+.198*k+.116*sin(i*.6+sd)),i-5,5.27+.21*k+.531*cos(.82*i+.3*k)) for i in range(48)],.012 if k%2 else .024,iron,6)
  for y in np.arange(-4.,38.,4.32):
   g.cube((sd*2.01,y,.026),(1.158,4.321,.051),kerb)
   for i in range(4):g.cube((sd*1.344,y+i*1.021,.013),(.126,.591,.027),iron)
  for j in range(4):
   block(None,(sd*9.35,7.+j*11.623,0),-sd*pi/2,11.58,r.uniform(10.438,26.33),j+23,True,banners=True,detail=False)
 for j in range(5):
  y=5.171+j*7.647
  curve=[(x,y+sin(x*.86)*.182,4.582+.314*(x/2.4)**2)for x in np.linspace(-2.4,2.4,15)]
  g.path(curve,.017,iron,7)
  if j%2:
   for x,y0,z in curve[3:-3:2]:
    drum_lantern(None,(x,y0,z-.333),.498,.164,'red' if abs(x)<.6 else 'pale','酒',True,0)
    g.cyl(x,y0,z-.207,z,.01,iron,6)
 g.finish('横丁・電線と濡れた石')
 block(None,(0,44.41,-.04),0,21.364,19.22,4,True)
 panel(None,(0,42.93,6.154),0,8.837,1.863,'思い出横丁','ffe3bb','971627','fude',False,2.262,'ffd277')
 for i in range(14):
  x=.453*(-1 if i%2 else 1);y=14.792+i*1.561+(5.94 if i%2==0 else 0)
  cast(None,(x,y,.021),pi/2 if i%2 else -pi/2,(i+8)%21,True,qa=1,frames=125)
 def path(t):
  a=rub(t,.451);b=ease((t-.305)/.667)
  p=(.051+.129*sin(t*pi)-.143*b,lerp(1.581,11.377,rub(t,.736)),1.712-.401*b+.074*sin(pi*t))
  q=(.139+2.441*b,lerp(11.814,11.708,b),2.361-1.208*b)
  return p,q,27.2-4.517*b,-.774*sin(pi*t),9.317-7.349*ease((t-.214)/.744)
 cam(125,path,2.041,.037)
 night_balance(-.59,.201,.42,.901)
 s.cycles.samples=42;s.cycles.volume_bounces=1;s.cycles.volume_step_rate=2.76


def keeper(par,hero,j):
 # The cook stands one step above the counter. A short shoulder movement flips a skewer.
 o=empty('焼き方',par,(.213 if hero else -.151,.759,.305),-pi*.5)
 g=Geo();dark,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 jacket=mat('板前の白衣','e9d6b9',.73,.013,bump=.0004,sc=94)
 hair=mat('黒髪','201819',.643,.053)
 skin=mat('職人の手','cd8562',.531,.046)
 band(g,[(-.072,0,.519,.127,.146,0),(-.036,0,.704,.152,.161,0),(-.028,0,.944,.123,.17,0),(.012,0,1.248,.138,.206,.0),(.039,0,1.349,.115,.226,0),(.038,0,1.411,.069,.097,0)],jacket,16)
 g.cyl(.038,0,1.373,1.478,.057,skin,9)
 g.rod((.117,.065,1.383),(.117,-.115,1.103),.018,wall,6)
 g.rod((.117,-.081,1.383),(.133,0,1.24),.016,wall,6)
 band(g,[(0,0,.756,.163,.178,.0),(.003,0,.952,.156,.199,.0)],blue,11)
 for sd in [-1,1]:
  start=(.064,sd*.184,1.311);elbow=(.216,sd*.263,1.063)
  limb(g,start,elbow,[(0,.081,.083),(.236,.099,.1),(.871,.089,.099),(1,.083,.084)],jacket,11)
  g.ball(elbow,.078,jacket,9,5)
  hand=(.465,-.576 if sd<0 else .401,1.24 if sd<0 else 1.087)
  limb(g,elbow,hand,[(0,.062,.056),(.546,.049,.055),(.922,.038,.037),(1,.031,.029)],skin,9)
  g.ball(hand,(.048,.036,.047),skin)
  if sd<0:
   for a in [-1,1]:g.rod((.401,-.437,1.318),(.658,-.731+a*.023,1.191),.007,wood,6,.003)
 g.finish('調理中',o)
 head=empty('職人・鉢巻',o,(.088,0,1.539))
 g=Geo()
 band(g,[(.034,0,-.123,.054,.048,0),(.023,0,-.081,.087,.075,0),(.007,0,-.022,.103,.091,0),(-.005,0,.065,.108,.089,0),(-.027,0,.108,.079,.071,0),(-.014,0,.134,.044,.048,0)],skin,16)
 g.ball((-.018,.0,.069),(.121,.106,.092),hair,15,8)
 g.ball((-.089,.0,.012),(.054,.092,.118),hair,12,7)
 g.rod((.098,0,.016),(.123,0,-.037),.009,skin,8,.017)
 g.rod((.106,-.021,-.067),(.106,.021,-.067),.003,wood,6)
 for sd in [-1,1]:
  g.rod((.107,sd*.023,-.013),(.096,sd*.05,-.011),.004,hair,6)
  g.rod((.104,sd*.016,.012),(.086,sd*.058,.024),.0061,hair,6)
  g.ball((-.008,sd*.089,-.017),(.019,.012,.031),skin)
  g.rod((-.104,0,.051),(-.185,.021*sd,.013+sd*.023),.017,jacket,8)
 g.cyl(-.009,0,.039,.084,.122,jacket,21,.123)
 g.torus((-.009,0,.041),.121,.004,red,24,5)
 g.finish('料理人の横顔',head)
 for t in range(-8,140,14):
  setpose(o,t,rot=(.023*sin(t*.075),.036+.043*sin(t*.069+j),-pi/2-.19+.066*sin(t*.14)))
  setpose(head,t,rot=(.023,.41+.176*sin(t*.059+j),-.751+.33*cos(t*.066)))
 return o


def partition(o,width,n):
 # Shoji at the quiet shops, with a noren at the actual sliding door and lit menu.
 g=Geo();iron,red,oak,wood,wall,blue,gold,china,steel,bulb,strip,vinyl=materials()
 name,house,char,c=names[n%len(names)]
 frame=choice([wood,red,blue]);paper=mat('格子裏の和紙 '+str(n%4),'b7a081',.538,.044,.624,['ffb447','ff8938','abc9df','ffd488'][n%4],var=.14,sc=26)
 for j in range(4):
  x=(j-1.5)*width/4
  g.cube((x,-.62,1.222),(width*.245,.142,2.421),frame)
  g.cube((x,-.711,1.434),(width*.21,.037,1.716),paper)
  for a in range(7):
   g.cube((x+(a-3)*.124,-.756,1.431),(.031,.051,1.812),frame)
  for a in range(6):
   g.cube((x,-.763,.573+a*.337),(.983,.083,.047),frame)
  g.cube((x-.41,-.824,1.007),(.029,.062,.28),gold)
 for j in range(18):
  g.cube(((j-8.5)*.222,-.731,.311),(.076,.077,.484),oak if n%2 else wood)
 g.cube((0,-.712,.565),(width,.132,.071),iron)
 g.cube((0,-.759,2.39),(width,.235,.151),wood)
 panel(o,(-.989,-.882,1.346),-.12,.692,1.088,'本日の|おすすめ','351d18','f9db86','heavy',False,.439,'c5270b',depth=.071)
 noren(o,(.833,-.853,2.421),1.329,.741,c,house,True,.05)
 for j in range(3):
  x=-1.691+.338*j
  g.cyl(x,-1.073,.031,.629,.139,wood,12,.132)
  for s0 in [.121,.447,.596]:g.torus((x,-1.073,s0),.136,.012,gold,14,4)
  for v in [-1,1]:bottles(g,(x+v*.068,-1.073,.631),n+j+v,1,.927,1)
 g.finish('出入口の格子',o)

