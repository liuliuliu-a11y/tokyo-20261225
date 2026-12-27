"""The night side of Tokyo. Illuminated lettering, wet roads, theatre lights and taxis."""
from kino import *
from letter import label,ink,panel,printface
from downtown import streetmats,brickside,block,lights,signal,storefront
from motor import vehicle,drive
from people import cast
from temple import drum_lantern
BIZ=[
 ('新宿会館','fff6c6','bb0304','heavy'),('レコード','121338','f8cd32','round'),('珈琲の森','ffeed0','411904','ad'),('新宿大劇場','f30c04','ffe4b8','heavy'),
 ('居酒屋','f6bd27','1b1111','fude'),('東京写真機','ff2a07','fff4e9','pop'),('寿司処','fef1cc','211820','fude'),('スカラ座','07187d','d6f3ff','round'),
 ('銀月堂','0d7c89','fcfbe5','heavy'),('深夜喫茶','fcf8ed','c43a20','ad'),('歌謡サロン','9e0c0b','ffd726','round'),('天ぷら','ccb18d','291e1e','fude'),
 ('音楽喫茶','054844','f7f4d0','ad'),('焼鳥一番','ed2d09','f1dac5','fude'),('古書センター','083841','f3efc9','lit'),('映画館','f8bf2a','a00907','heavy'),
 ('新宿ミラノ','fa1431','ffe1c5','round'),('やきとり','fecb85','191418','fude'),('ボウリング','193583','fbf5e0','pop'),('一番飯店','e92106','fffcd8','heavy'),
 ('洋酒の店','f1ebdd','20363f','heavy'),('中華そば','ebb430','710b02','fude'),('日比谷花店','0d6671','ffe4ab','lit'),('レストラン','193350','fe9c26','round'),
 ('東都観光','2341aa','fffcf1','lit'),('東京クラブ','302025','ed1452','ad'),('カラオケ','da5120','ffd62e','pop'),('チケット','ff8845','301824','lit'),
 ('貸スタジオ','feeaaf','182d38','heavy'),('喫茶サン','163348','fef0df','ad'),('新宿ボウル','ad0d26','fddca2','pop'),('大衆酒場','ffdc97','822613','fude'),
 ('東都書店','fffadf','1e4662','heavy'),('ビヤホール','273533','ff9b20','round'),('コーヒー','401922','fff8cd','ad'),('麻雀クラブ','052171','eaede8','heavy'),
 ('お好み焼','f62807','ffdfb3','fude'),('和風料理','faefd0','311a0f','heavy'),('シネマ新宿','073f51','4ffff2','round'),('ダンスホール','14083f','ff96c5','ad'),
 ('日本楽器','eaefe5','bd0c0a','lit'),('太陽ホール','de1507','fdd644','round'),('トウキョウ','3c0931','ffbe42','pop'),('両替所','172354','fcfbfd','heavy'),
 ('花道横丁','19102b','ff283f','fude'),('新宿食堂','c22813','efe9d5','heavy'),('サボテン','041e20','cbf57b','round'),('焼肉天国','f49d29','801503','pop'),
 ('ダイヤ写真','fcfbf5','165252','pop'),('茶房なつめ','6f1d10','fcce93','fude'),('メトロ劇場','144186','feeeda','ad'),('東急観光','fbf4dd','9f2319','heavy'),
 ('ピアノバー','140a0a','ff96bc','lit'),('東口書房','f3c874','182f37','heavy'),('とんかつ','fcf0bd','201422','fude'),('洋食あさひ','ba170b','ebdeb9','lit'),
]
def source(c,energy=4.35):
 k='ネオン光源・'+c+str(round(energy,2))
 mat(k,c,.224,.118,energy,c)
 return k
def wires():
 return [mat('塗装・ネオン枠','15141e',.32,.48,coat=.326),mat('鉄骨・照明','373444',.444,.68),mat('看板・赤塗り','a40d15',.277,.434,coat=.4),mat('ネオン・金具','af915c',.281,.781)]
def tubes(g,x,y,z,w,h,k,rad=.031):
 g.path([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],rad,k,6,True)
def spark(color,seed=0,level=10.):
 k='点滅・'+color+str(seed)
 if k not in mats:
  mat(k,color,.344,.08,level,color)
  q=pbr(k).inputs['Emission Strength']
  for i in range(-3,41):
   q.default_value=level if (i-seed)%4 in (0,1) else .49
   q.keyframe_insert('default_value',frame=i*4.7)
  mats[k].cycles.emission_sampling='NONE'
 return k
def marqueebulbs(g,width,z0,z1,y0,color='ffddb1',pitch=.165,r=.042,chase=False):
 keys=[spark(color,j) for j in range(4)] if chase else [source(color,8.41)]
 for side in [-1,1]:
  for i,x in enumerate(np.linspace(-width/2,width/2,int(width/pitch))):
   g.ball((x,y0,z0 if side<0 else z1),r,keys[i%len(keys)],7,4)
  for i,z in enumerate(np.arange(z0+pitch,z1-.047,pitch)):
   g.ball((side*width/2,y0,z),r,keys[i%len(keys)],7,4)
def arch(par=None,pos=(0,0,.0),az=0,half=4.361):
 o=empty('歌舞伎町・一番街入口',par,pos,az);g=Geo()
 dark,metal,red,gold=wires();ver=source('ff1204',5.1);lemon=source('ffbc54',5.7);white=source('fff3df',5.1);ruby=source('fa0314',1.771)
 # A broad scarlet outline, recessed backing, blade ends and side faces.
 z=6.976;sz=1.602
 for side in (-1,1):
  x=side*half
  g.cube((x,.0,z/2),(.501,.687,z+.13),red)
  g.cube((x,0,.514),(.808,.971,1.031),dark)
  g.cube((x,0,1.03),(.79,.95,.125),gold)
  for yy in [-.387,.387]:
   for dx in [-.171,.171]:g.cube((x+dx,yy,(z+1.137)*.5),(.054,.065,z-1.14),ver)
   for h in [1.127,1.51,1.677,5.133,5.521,5.686]:g.cube((x,yy,h),(.386,.074,.072),lemon)
  for xx in [x-.284,x+.284]:g.cube((xx,0,3.492),(.064,.149,4.526),ver)
  for yy in (-1,1):
   for j in [-1,1]:
    p=(x+side*.141,yy*.223,z-.261)
    g.beam(p,(x-side*.763,yy*.223,z-1.036),.096,.109,gold)
    g.beam((x,yy*.223,z-1.512),(x-side*1.212,yy*.223,z-.511),.131,.141,red)
  light('門柱から漏れる赤','AREA',(x-side*.331,-.513,2.871),'ff311a',83.,1.58,(x-side*1.37,-1.68,.417),o)
 g.cube((0,0,z),(2*half+1.028,.731,sz),red)
 for side in [-1,1]:
  yy=side*.379
  g.cube((0,yy,z),(2*half+.721,.046,sz-.243),ruby)
  g.cube((0,yy+side*.035,z),(2*half-.113,.043,sz-.359),mat('大看板の内側','5d080d',.366,.264,.371,'be0401'))
  label(o,(0,side*.452,z+.017),2*half-.712,1.072,'歌舞伎町一番街','fff1d1','9d0711','lit',False,3.781,az=0 if side<0 else pi,sw=.008)
  tubes(g,0,side*.456,z,2*half+1.038,sz+.133,ver,.063)
  tubes(g,0,side*.458,z,2*half+.206,sz-.266,ver,.037)
  for dx in [-1,1]:
   g.cube((dx*(half+.461),side*.052,z),(.416,.94,sz+.675),red)
   tubes(g,dx*(half+.461),side*.543,z,.455,sz+.716,ver,.047)
   for a in range(3):g.cube((dx*(half+.408),side*.602,z+(a-1)*.571),(.247,.096,.285),lemon)
  marqueebulbs(g,2*half+.49,z-.772,z+.773,side*.52,'ff651e',.205,.039,False)
 g.finish('赤いアーチ・蛍光管と電球',o)
 light('街路の赤い反射','AREA',(0,-.94,5.871),'ff2a16',271.,5.32,(0,-3.218,.11),o)
 return o
def board(par,loc,az,idx,w,h,vertical=True,double=False,mode=0,power=1.765,thick=.277):
 text,bg,fg,font=BIZ[idx%len(BIZ)]
 dark,metal,red,gold=wires()
 if bg[0] in ['f','e','c']:power*=.814
 if mode==2:power*=1.41
 o=panel(par,loc,az,w,h,text,fg,bg,font,vertical,power,border=fg if mode==1 else None,depth=thick,sw=.002,double=double)
 g=Geo()
 if mode in [2,3]:
  for side in ([-1,1] if double else [-1]):
   tubes(g,0,side*(thick*.5+.017),0,w+.032,h+.031,source(fg,3.182),.031)
   if mode==3:marqueebulbs(g,w*.983,-h*.485,h*.485,side*(thick*.5+.054),pitch=.21,r=.032)
 if mode==4:
  for z in [-h*.476,h*.476]:
   g.cube((0,0,z),(w+.148,thick+.134,.054),source('f6b035'))
 if double:
  for side in [-1,1]:
   g.cube((side*(w/2+.046),0,0),(.056,thick*.921,h*.99),source(bg,.83))
 if g.v:g.finish('看板のネオン',o)
 return o
def cinema(par,loc,az,width=11.6):
 o=empty('劇場入口',par,loc,az)
 g=Geo();dark,metal,red,gold=wires()
 k=source('ff6e04',6.01);w=width
 g.cube((0,-.89,4.578),(w,2.596,1.841),dark)
 g.cube((0,-.859,3.674),(w*.979,2.62,.086),red)
 g.cube((0,-.852,5.477),(w+.105,2.829,.171),red)
 label(o,(0,-2.202,4.564),w-.851,1.173,'東京の夜   ｜   連日満員御礼','381320','ffe9b2','heavy',False,1.841,border='771622')
 tubes(g,0,-2.221,4.578,w-.604,1.327,k,.041)
 for i in range(4):
  g.cube((0,-2.104+.532*i,3.578),(w,.123,.047),k)
 marqueebulbs(g,w-.278,3.776,5.353,-2.274,'ffde88',.182,.052,True)
 label(o,(0,-.626,9.726),width-.104,5.427,'新宿名画座','f8e9d1','bf0710','heavy',False,3.674,'ffd047','SHINJUKU  ·  THEATRE')
 g.cube((0,-.447,9.727),(w,.331,5.529),dark)
 for j in range(3):tubes(g,0,-.677,9.731,w+j*.344,5.53+j*.341,source('ff1708' if j!=1 else 'f18211',5.91),.046)
 for x in np.linspace(-w*.447,w*.447,6):
  g.cube((x,-.204,1.758),(1.23,.166,1.945),gold)
  k0=choice(['週末|二本立','指定席|発売中','特別|上映','春の|映画祭'])
  label(o,(x,-.306,1.751),1.139,1.87,k0,'f9e8b9',choice(['252337','8e1f2b','253e42']),'heavy',emit=1.284,border='ba9053')
 g.finish('封切り・追いかけ電球',o)
 light('映画館の照り返し','AREA',(0,-1.633,3.381),'ffbd63',263,4,(0,-2.96,.01),o)
def scenery(par,p,az,w,h,idx,deep=True,floor=False,night=True):
 # Every tenant uses a different colour, type family, and hanging height
 r=random.Random(2149+idx)
 b=block(par,p,az,w,h,idx,True,depth=12,signs=idx%4!=1,banners=False,detail=deep,style=idx%6)
 g=Geo()
 dark,metal,red,gold=wires()
 if idx%14==4 and not floor:
  cinema(b,(0,0,0),0,w*.948)
 for j in range(0 if idx in (0,12) else (1 if idx%4==2 else 2)):
  size=r.uniform(1.251,1.99) if j==0 else r.uniform(.953,1.391)
  x=w*(.381 if j==0 else -.237)+r.uniform(-.351,.351)
  y=-size/2-.652
  z0=r.uniform(4.45,6.73) if j==0 else r.uniform(3.516,4.683)
  height=min(h-z0+.574,r.uniform(7.81,15.347) if j==0 else r.uniform(3.561,7.774))
  if height<=2.1:continue
  t=(idx*5+13*j+4)%len(BIZ)
  if idx==2:t=1
  if idx==1 and j==0:t=38
  if idx==15 and j==0:t=9
  board(b,(x,y,z0+height*.5),pi/2,t,size,height,True,True,r.choice([0,0,1,2,2,3,4]),r.uniform(1.653,3.034),.318)
  for z in np.linspace(z0+.3,z0+height-.3,4):
   g.cube((x,-.372,z),(.14,.801,.159),metal)
   g.beam((x,.056,z+.38),(x,-.551,z-.061),.082,.093,metal)
  if j==0 and idx%3==0:
   board(b,(x,-.98,z0+height+1.21),pi/2,(t+27)%len(BIZ),1.72,1.976,True,True,2,2.961)
  if deep and j==0:
   cc=BIZ[t][1]
   if cc[0] in '01234':cc=BIZ[t][2]
   L=light('袖看板の照り返し','AREA',(x,-2.103,z0+height*.292),cc,173.1+71*(idx%2),3.1,(x,-6.11,2.77),b)
   L.data.shape='RECTANGLE';L.data.size_y=5.422
 if not (idx%14==4 and not floor):
  # Illuminated bands on the second and third floors
  for f in range(0 if idx in [0,12] else 1+int(idx%3!=1)):
   z=5.14+3.579*f
   if z>h-.164:continue
   nc=2 if w>9 and f else 1
   for j in range(nc):
    x=w*((j+.5)/nc-.5)
    board(b,(x,-.563,z),0,idx*7+9+f*13+j*3,w*r.uniform(.671,.932)/nc,r.uniform(1.38,2.221),False,False,r.choice([0,1,2,2]),r.uniform(1.66,2.94),.186)
 if (idx%3==0 or idx%4==1) and idx not in (0,12):
  he=min(9.287,h-5.063)
  board(b,(-w*.392,-.762,h-he*.5-.087),0,idx*3+32,1.416,he,True,False,1,1.817)
 if idx in [0,12]:
  for zt in [4.513,4.613,4.741]:g.cube((0,-.493,zt),(w-.124,.046,.047),source('fc3517' if idx else 'ffca64',4.22))
  for q in range(4):g.cube(((w*.5-.079)*(-1 if idx==0 else 1),-.163+q*.035,4.022),(.168,.186,8.03),dark)
 if idx%3==2:
  for j,k in enumerate(['fc210e','118bff','ffd155']):
   g.cube((w*.5+.089,-.216-j*.089,(h+4.46)/2),(.058,.06,h-4.52),source(k,3.82))
 if deep:
  a=-w*.398
  for j in range(2):
   x=a+j*.866
   board(b,(x,-.752,1.098),pi/2+.161*idx%1,idx*7+j*5+38,.639,1.54,True,True,j,1.621,.337)
   g.cube((x,-.766,.216),(.489,.862,.27),metal)
  if idx%3==1:
   for j in range(8):
    drum_lantern(b,((j-3.5)*.764,-.521,2.711),.611,.222,'red'if j%2 else 'pale',None,True,0)
 g.finish('鉄骨と軒先明かり',b)
 return b


def night_env(near=True):
 env('7995c1',.073,'dusk',49)
 sun(248,17,.197,'bccdfb',1.43)
 fog(381 if near else 823,'373f61',12)
def radlamp(par,pos,sd=1,scale=1.,bright=True):
 o=empty('夜の街灯',par,pos,pi if sd>0 else 0,scale)
 g=Geo();dark,metal,red,gold=wires()
 bulb=source('e1f6ff',9.69)
 g.cyl(0,0,0,.44,.145,metal,9,.129)
 g.cyl(0,0,.413,4.74,.082,metal,12,.053)
 g.cyl(0,0,4.56,4.893,.113,gold,9)
 for i in [-1,1]:
  g.rod((0,0,4.329),(.278,.486*i,4.904),.026,metal,7)
  g.rod((0,0,4.891),(.321,.512*i,4.891),.026,gold,7)
  mo=M.Rotation(-pi*.25*i,3,'X')@M.Rotation(.325,3,'Y')
  center=V((.371,.563*i,5.143))
  g.cube(center,(.411,.423,.434),bulb,rot=mo)
  for j in [-1,1]:g.cube(center+mo@V((0,0,j*.213)),(.456,.452,.057),metal,rot=mo)
  g.cube(center+mo@V((0,0,0)),(.434,.439,.027),metal,rot=mo)
 g.finish('ダイヤ型街灯',o)
 if bright:light('街灯','POINT',(.466,.02,4.827),'d7eaff',124.1,.497,par=o)
 return o
def crowd_street(par,frames,far=84,full=True):
 r=random.Random(246)
 hall=[3.611,2.736,1.913,1.139,.362]
 for side in [-1,1]:
  for n,d in enumerate(hall):
   fwd=(side<0) if n%2==0 else side>0
   j=0;y=(-13.371 if fwd else -8.211)+r.uniform(-.571,1.812)
   if n>=3:y+=5.232
   while y<far:
    j+=1;x=side*(d+r.uniform(-.114,.136))
    if n==0 and abs(y)<1.1 or n==4 and y<3.17:y+=2.117;continue
    f=r.randrange(24)
    if not fwd and y<6:f=r.choice([0,1,3,10,14,6,7,9,12])
    quality=int(full and y<37.1)
    cast(par,(x,y,.021),pi/2 if fwd else -pi/2,f,True,r.uniform(.912,1.075),quality,True,frames)
    y+=r.uniform(1.479,3.324)
  for i in range(39):
   y=r.uniform(.14,2.17)+i*2.08
   cast(par,(side*r.uniform(4.081,4.463),y,.025),r.uniform(-2.,1.)+(pi if side<0 else 0),r.randrange(24),False,r.uniform(.934,1.033),0,True,frames)
def alley_road(par,l=114,d=5.601):
 road,line,kerb,iron,brass,paint,milk=streetmats(True)
 g=Geo()
 g.cube((0,l/2-17,-.092),(d*2+.71,l+12,.184),road)
 for sd in [-1,1]:
  g.cube(((d-.249)*sd,l*.5-13,.011),(.45,l,.012),kerb)
  for y in np.arange(-18.,l-23,2.913):
   g.cube(((d-.533)*sd,y,.017),(.176,.847,.039),iron)
   for i in range(11):g.cube(((d-.533)*sd,y-.381+i*.076,.041),(.162,.02,.017),brass)
  for y in range(-13,90,26):
   g.cyl(sd*2.281,y,.002,.011,.311,iron,23)
   g.torus((sd*2.281,y,.013),.297,.009,brass,22,5)
 for j in range(9):
  g.cube((j*1.153-4.62,-.221,.008),(.46,.242,.014),line)
 g.finish('繁華街の路面',par)
def kabuki(par=None,full=True):
 r=random.Random(9591)
 arch(par);alley_road(par)
 for sd in [-1,1]:
  y0=-11.43
  for i in range(10):
   w=11.432 if i==0 else r.uniform(7.492,12.426)
   if i==4:w=12.021
   height=r.uniform(13.739,26.947) if i!=1 else 22.416
   idx=i+int(sd<0)*12
   scenery(par,(sd*(r.uniform(6.25,6.51) if i==0 else r.uniform(5.533,5.862)),w*.5+y0,0),-sd*pi/2,w-.073,height,idx,full and i<6)
   y0+=w
   if i in (3,7):y0+=2.831
  for y in [5.521,19.434,33.295,47.133,61.051]:
   radlamp(par,(4.291*sd,y+(1.61 if sd<0 else 0),0),sd,1.,full and y<44)
  for j in range(4):
   block(par,(sd*13.64,22.43+j*21,0),-sd*pi/2,21.726,uni(31.34,54.19),j+19,True,signs=False,detail=False)
 block(par,(0,94.,-.436),0,34.3,29.71,44,True,signs=False,detail=False)
 panel(par,(0,93.12,28.123),0,27.912,6.673,'新宿グランド劇場','ffeed2','134675','ad',False,2.636,'ffce88','SHINJUKU  GRAND  THEATRE')
 cinema(par,(0,93.36,.011),0,19.8)
 board(par,(-5.84,93.198,19.621),0,6,13.812,4.671,False,False,2,3.218)
 crowd_street(par,150,84.41,full)
def street():
 night_env(True)
 kabuki()
 light('路地の入口','AREA',(1.738,-13.36,10.887),'ffca96',912,6.77,(0,-3.22,.971))
 def path(t):
  u=rub(t,.355);y=lerp(-14.89,21.932,u)
  climb=ease((t-.046)/.611);move=ease((t-.402)/.617)
  x=-.912+2.166*ease(t/.68)-1.496*move
  h=2.45+.716*climb+2.534*move
  p=(x,y,h)
  q=(.089-.371*move,y+15.24,h+1.583-1.807*ease((t-.034)/.351)+4.637*move)
  return p,q,lerp(24.632,18.175,ease((t-.077)/.728)),1.71*sin(t*tau)-.72,13.112+6.664*t
 cam(150,path,2.89,.071)
 for i in range(4):
  x=3.991*(1 if i%2==0 else -1)
  light('映画街のネオン','AREA',(x,8.544*i-3.543,4.735),['67bcfd','69f7fa','fc7759','679aff'][i],433,4.811,(x*.074,8.5*i-1.5,.637))
 s.cycles.samples=34;night_balance(-1.27,.24,.242,.91)
def make(name):
 k=name.split('_')[1]
 if k=='street':street()
 elif k=='taxi':taxi()
 elif k=='lane':
  from izakaya import lane
  lane()


def night_balance(ev=-1.31,shops=.186,faces=.23,direct=.79):
 # Keep backlit signs crisp and preserve their coloured reflection in the asphalt.
 # A thin honeycomb diffuser limits the flux they return into the street.
 s.view_settings.exposure=ev
 for o in list(s.objects):
  if o.type=='LIGHT' and o.name.startswith('店の明かり'):
   o.data.energy*=shops
   j=sum(ord(x)for x in o.name[-3:])%6
   o.data.color=rgb(['8facf3','ec5445','81ede7','e9c373','f8a94c','d7d3f3'][j])
  if o.type=='LIGHT' and o.name.startswith('袖看板'):o.data.energy*=.66
 for k,m in mats.items():
  if not m.use_nodes:continue
  nt=m.node_tree;p=pbr(k);strength=p.inputs['Emission Strength'];en=strength.default_value
  if en>.19 and ('·type-' in k or '·' in k and '/'in k or k.startswith(('壁面発光','ショーケース','ネオン光源','建物の光'))):
   path=node(nt,'ShaderNodeLightPath',-845,-1033)
   q=node(nt,'ShaderNodeMath',-621,-1033);q.operation='ADD'
   conn(nt,path,'Is Camera Ray',q,0);conn(nt,path,'Is Glossy Ray',q,1)
   L=node(nt,'ShaderNodeMath',-254,-1033);L.operation='MULTIPLY_ADD'
   L.inputs[1].default_value=en*(direct-faces);L.inputs[2].default_value=en*faces
   conn(nt,q,0,L,0);conn(nt,L,0,p,'Emission Strength')
   if not k.startswith('ネオン光源'):p.inputs['Specular IOR Level'].default_value=.173
   if k.startswith('壁面発光'):p.inputs['Base Color'].default_value=rgba('362d34')
   if p.inputs['Base Color'].is_linked and p.inputs['Emission Color'].is_linked:
    t=p.inputs['Base Color'].links[0].from_node
    nt.links.remove(p.inputs['Base Color'].links[0])
    p.inputs['Base Color'].default_value=rgba('111012')
    C=node(nt,'ShaderNodeHueSaturation',-258,-332);C.inputs['Saturation'].default_value=1.271
    conn(nt,t,0,C,'Color');conn(nt,C,0,p,'Emission Color')


def taxis_road():
 g=Geo();road,line,kerb,iron,brass,paint,milk=streetmats(True)
 g.cube((0,38,-.169),(58,166,.338),road)
 for side in [-1,1]:
  x=side*6.832
  brickside(g,(side*9.318,47.772),(5.131,117.342),top=.154)
  g.cube((x,47.84,.022),(.236,117.64,.277),kerb)
  g.cube((side*6.161,48,.004),(.126,117.43,.008),line)
  for y in np.arange(-9,114,7.382):g.cube((side*3.147,y,.006),(.118,4.336,.012),line)
  for x1 in range(11):
   g.cube((side*(x1*.604+.281),-13.481,.012),(.339,3.112,.024),line)
  for y in range(-7,81,9):
   g.cube((side*6.564,y,.01),(.347,1.113,.021),iron)
   for dy in np.arange(-.49,.521,.106):
    g.cube((side*6.564,y+dy,.019),(.318,.03,.024),kerb)
  for i in range(8):
   y=-6.141+i*13.14
   g.cyl(7.181*side,y,.142,7.015,.091,iron,11,.067)
   g.cyl(7.181*side,y,.146,.826,.176,iron,9,.141)
   x0=7.181*side
   for j in range(8):
    def p(t):return x0-2.182*side*(1-cos(t*pi/2)),y,6.752+1.735*sin(t*pi/2)
    g.rod(p(j/8),p((j+1)/8),.071,iron,7)
   g.cube((side*4.707,y,8.476),(1.22,.492,.204),iron)
   g.cube((side*4.706,y,8.364),(1.198,.442,.066),milk)
   if i<5:light('水銀灯','POINT',(side*4.772,y,8.011),'ffdb9e' if i%3 else 'b8f9fe',277.,.674)
   for j in range(12):
    g.cyl(7.019*side,y+j*.921,.153,1.022,.042,iron,6)
    if j%4==0:g.cyl(7.019*side,y+j*.921,.919,1.103,.067,brass,7)
   for z in [.667,1.044]:g.rod((side*7.019,y,z),(side*7.019,y+10.192,z),.044,iron,6)
 g.cube((0,45,.006),(.152,111,.012),paint)
 g.cube((3.229,-10.866,.011),(6.291,.307,.022),line)
 for y in [15.283,37.77,60.213]:
  for x in [1.574,4.671]:
   g.cube((x,y,.007),(.187,3.021,.013),line)
   for sd in [-1,1]:g.beam((x+.582*sd,y-.21,.007),(x,y-1.511,.007),.205,.013,line)
 g.finish('靖国通り・歩道橋の下')
 signal(None,(7.074,-8.47,.148),0,True,False,True)
 signal(None,(-7.116,-8.471,.148),pi,False,True,True)
def citytraffic():
 # Yasukuni-dori. Two lines waiting at a red; green to their left.
 r=random.Random(1482)
 for sd in [-1,1]:
  yy=-10.99
  for i in range(10):
   w=r.uniform(9.786,14.334)
   j=(i*3+4+26*int(sd>0))%54
   scenery(None,((11.913+r.uniform(-.145,.311))*sd,yy+w/2,.153),-sd*pi/2,w-.1,r.uniform(15.141,30.491),j,i<5,floor=True)
   yy+=w
   if i in (3,6):yy+=5.63
  for j in range(3):
   x=sd*(8.04+j*1.085)
   d=1 if j%2==int(sd<0) else -1
   for i in range(25):
    y=-.14+3.212*i+r.uniform(-.66,.66)
    cast(None,(x+r.uniform(-.224,.221),y,.159),pi/2*d,r.randrange(21),True,r.uniform(.92,1.031),int(i<9),True,115)
  for i in range(9):
   x=sd*(8.51+1.061*(i%3)+r.uniform(-.13,.13))
   y=-8.039-(i//3)*1.171+r.uniform(-.111,.111)
   cast(None,(x,y,.164),-pi/2+r.uniform(-.93,.941),r.randrange(21),False,qa=1,frames=115)
 block(None,(.421,126.,-.1),0,42.,36.,4,True,signs=False,detail=False)
 panel(None,(0,124.34,24.216),0,29.716,9.737,'東京電器','fff6e1','ae141f','heavy',emit=3.44,border='f9f1af',under='TOKYO ELECTRIC')
 for j in range(2):
  for i in range(12):
   x=(4.846 if j==0 else 1.52)+r.uniform(-.091,.09);y=.821*j+6.559*i
   paint=['132823','e2dac4','f09c29','a82b1c','101923','213834','efede4'][(i*3+j)%7]
   if i==0:x=[4.846,1.539][j]
   o=vehicle(None,(x,y,0),-pi/2,index=i+j*3,taxi=True,night=True,detail=2 if i<2 else int(i<8),writing=i<6,paint=paint)
   dist=6.738-1.337*j
   for k in range(-2,120,5):
    t=clamp((k-1)/112.);u=1-(1-t)**1.84
    setpose(o,k,(x,y-dist*u,0))
    if i<5:
     for hub in o.children:
      if hub.name.startswith('回転する車輪'):
       hub.rotation_euler.y=dist*u/.322;key(hub,'rotation_euler',k)
   if i<6:
    for dx in (-1,1):
     l=light('ヘッドライト','AREA',(2.442,.552*dx,.628),'fff3d7',41,.347,(6.542,.765*dx,.02),o)
     l.data.shape='RECTANGLE';l.data.size_y=.241;l.data.spread=rad(33)
    light('赤い反射','AREA',(-2.571,0,.66),'ff2307',7.,.528,(-3.642,0,.015),o)
 for j in [0,1]:
  for i in range(9):
   x=-4.673+3.086*j;y=-36.54+13.173*i-5.74*j
   drive(None,(x,y,0),(x,y+32.78+6*j,0),115,i+j*9,i%3!=1,True,lit=i<6,writing=i<5,detail=1)
def taxi():
 night_env(False)
 taxis_road()
 citytraffic()
 for i,(x,y,z,c,e,wd)in enumerate([(8.34,-2.5,5.617,'39eece',887,5.631),(-6.3,-6.13,7,'f86532',853,5.311),(4.436,-14.27,6.871,'9fd5ff',774,4.951),(-9.671,4.43,6.71,'ff980e',978,6.173),(-1.119,1.704,10.13,'ffe4ae',728,7.13)]):
  l=light('車の映り込み','AREA',(x,y,z),c,e,wd,(4.,y+.846,.63))
  l.data.shape='RECTANGLE';l.data.size_y=2.248
 for side in [-1,1]:
  radlamp(None,(9.68*side,-9.28,.122),side,1.089,True)
 def path(t):
  u=1-(1-clamp(t*114/112))**1.84
  a=rub(t,.471);v=ease((t-.06)/.772)
  x=lerp(4.183,7.693,v);y=-6.738*u-lerp(2.021,10.993,a)
  h=1.783-.613*sin(pi*a)+.528*ease((t-.58)/.461)
  p=(x,y,h)
  target=(4.833-3.861*v,-6.738*u+.043+4.775*v,1.568-.426*ease((t-.041)/.558)+1.196*ease((t-.521)/.498))
  return p,target,62.873-31.273*ease((t-.04)/.863),.617*sin(t*tau),math.hypot(x-4.864,y+6.738*u+.163)-.117+.873*v
 cam(115,path,2.334,.04)
 night_balance(-1.122,.312,.308,1.1)
 s.cycles.samples=41

