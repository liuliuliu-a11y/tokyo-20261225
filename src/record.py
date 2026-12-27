"""A kissa after dark. Millimetre details on a 45 rpm deck and amplifiers."""
from kino import *
from letter import label,panel,printface,ink
from electric import smoked
def metals():
 return [mat('オーディオ・'+name,c,rough,metal,e,ec,coat=coat,bump=b,sc=sc,var=v)for name,c,rough,metal,e,ec,coat,b,sc,v in [
 ('シルバー','babbb6',.253,.842,0,None,.18,.000068,492,.054),('ステンレス','b0afab',.15,.933,0,None,.149,0,9,0),('黒い金属','191c21',.32,.623,0,None,.219,.00015,573,.172),('ウォールナット','6b381e',.296,.121,0,None,.446,.00021,32,.543),
 ('ゴム','19191b',.579,.049,0,None,0,.00006,210,.12),('黄銅','c99b53',.218,.852,0,None,.192,.000067,554,.064),('アイボリー','faf1d3',.31,.172,0,None,.237,0,1,0),('赤針','b30d08',.248,.134,0,None,.396,.000118,82,.19),
 ('目盛り','ffe8a0',.271,.178,1.412,'ffae4a',0,0,1,0),('赤い発光','ff2103',.193,.059,6.94,'ff1104',0,0,1,0),('緑の発光','5ae996',.228,.053,3.211,'53fdbd',0,0,1,0),
 ('スモーク','33302c',.442,.516,0,None,.201,.000094,392,.141)
 ]]
def beamlight(par,p,aim,energy,c,size,w=0):
 obj=light('反射板','AREA',p,c,energy,size,aim,par)
 if w:obj.data.shape='RECTANGLE';obj.data.size_y=w
 return obj
def recordwax():
 k='マイクログルーヴ'
 if k in mats:return k
 mat(k,'14151b',.206,.628,coat=.362)
 nt=mats[k].node_tree;p=pbr(k)
 p.inputs['Coat Roughness'].default_value=.123
 n=node(nt,'ShaderNodeTexCoord',-1278,80)
 v=node(nt,'ShaderNodeVectorMath',-1002,82);v.operation='MULTIPLY';v.inputs[1].default_value=(1.,1.,0.)
 conn(nt,n,'Object',v,0)
 l=node(nt,'ShaderNodeVectorMath',-801,55);l.operation='LENGTH';conn(nt,v,0,l,0)
 def mod(src,x,y,c,op):
  m=node(nt,'ShaderNodeMath',x,y);m.operation=op;nt.links.new(src,m.inputs[0]);m.inputs[1].default_value=c;return m.outputs[0]
 h=mod(mod(l.outputs[1],-676,40,18541,'MULTIPLY'),-468,40,0,'SINE')
 b=node(nt,'ShaderNodeBump',-184,156);b.inputs['Distance'].default_value=.000026;b.inputs['Strength'].default_value=.264
 nt.links.new(h,b.inputs['Height']);conn(nt,b,0,p,'Normal')
 u=mod(mod(h,-342,-109,.029,'MULTIPLY'),-112,-168,.227,'ADD')
 nt.links.new(u,p.inputs['Roughness'])
 return k
def faceup(par,p,w,h,text,c='eee2cf',font='narrow',strength=0,bg=None,sw=.0,a=0):
 return label(par,p,w,h,text,c,bg,font,emit=strength,rot=M.Rotation(a,3,'Z')@M.Rotation(-pi/2,3,'X'),sw=sw)
def disk(par,frames,needle=True):
 brush,chrome,dark,wood,rubber,gold,white,red,iv,lightred,lightgreen,graphite=metals()
 center=(-.044,.007,.0)
 spin=empty('45 rpm・レコードとターンテーブル',par,center)
 g=Geo()
 g.lathe((0,0,0),[(.072,.138),(.075,.144),(.076,.149),(.078,.15),(.087,.15),(.089,.148),(.095,.1445),(.096,.143),(.096,.011)],chrome,178,True)
 g.cyl(0,0,.079,.088,.1503,dark,144)
 if needle:
  for j in range(106):
   for row in range(2):
    t=(j+row*.451)*tau/106
    g.cube((.15043*cos(t),.15043*sin(t),.08161+row*.00384),(.00131,.00362,.00216),brush,t)
 g.cyl(0,0,.096,.1024,.142,rubber,160)
 for j in range(6):g.torus((0,0,.1024),.0962+j*.00738,.00069,dark,136,5)
 g.cyl(0,0,.1019,.10321,.0897,dark,192)
 g.lathe((0,0,0),[(.1031,.08962),(.10393,.08975),(.104547,.08952),(.10455,.08824),(.10437,.08796),(.10437,.0449)],mat('無音溝','080a0d',.103,.52,coat=.464),256,True)
 g.cyl(0,0,.10384,.104439,.08534,recordwax(),256)
 g.cyl(0,0,.10444,.10448,.047,mat('リードアウト','0c0e12',.148,.574,coat=.318),160)
 if needle:
  for j in (0,1,2,6,8,27,48,52,53,73,77,78,85,108,111):
   g.torus((0,0,.104438),.0464+j*.000344,.000049,dark,256,4)
  for i in range(34):
   g.torus((0,0,.104431),.08442-i*.001052,.000036,mat('溝の光','21232b',.345,.488),196,3)
 g.torus((0,0,.10447),.0864,.000063,graphite,196,5)
 # Original label with a rising sun over the city, printed directly on the record.
 vermilion=mat('レーベル・夕日','cb3822',.521,.061,var=.127,sc=173,bump=.000017)
 amber=mat('レーベル・光','f6a541',.598,.05)
 navy=mat('レーベル・藍','11283e',.613,.055)
 beige=mat('レーベル・波','fbc881',.498,.103)
 g.cyl(0,0,.10449,.104693,.04106,navy,145)
 g.cyl(0,0,.104692,.10472,.040044,vermilion,128)
 g.cyl(0,.019,.104725,.10474,.01683,amber,96)
 g.cyl(0,.019,.104746,.104753,.012046,beige,96)
 for j in range(4):
  y0=.0125+j*.001682
  g.cube((0,y0,.104777),(.03312-.00008*j,.000612,.000025),vermilion)
 for j in range(39):
  x=(j-19)*.001832;h=uni(.002,.0082)
  g.cube((x,.01147+h*.5,.104789),(.001853,h,.000039),navy)
  for z in range(3):
   if rand()>.41:g.cube((x,.01197+z*.000707,.104835),(.000793,.000329,.000028),beige)
 for j in range(3):
  g.torus((0,0,.104749),.039772-j*.000666,.000114,beige,119,4)
 g.cyl(0,0,.104804,.10488,.019,navy,96)
 g.cyl(0,0,.104881,.105416,.0184,brush,96)
 g.cyl(0,0,.105416,.1089,.0178,chrome,96,.017197)
 g.cyl(0,0,.1089,.10929,.017003,dark,96,.01627)
 g.cyl(0,0,.1093,.10951,.01582,brush,96)
 g.torus((0,0,.109518),.0146,.000264,chrome,88,6)
 g.cyl(0,0,.1095,.116,.00353,chrome,32,.00338)
 g.ball((0,0,.11593),(.00341,.0034,.00249),chrome,24,9)
 g.finish('ターンテーブル・溝の刻まれたレコード',spin)
 faceup(spin,(0,-.02446,.104961),.0441,.00679,'東京夜想曲','fff2cf','ad',sw=.011)
 faceup(spin,(0,-.03118,.104946),.0353,.00297,'MIDNIGHT  IN  TOKYO','ffd991','roman',sw=.007)
 faceup(spin,(0,.02591,.104957),.0246,.00443,'HIBIKI','4a2324','roman',sw=.014)
 faceup(spin,(-.02711,0,.104953),.0156,.00638,'SIDE A','f9ecdf','narrow',sw=.027)
 faceup(spin,(.02674,0,.104941),.01416,.00629,'45 RPM','f9ecdf','narrow',sw=.027)
 for j in [-1,frames+2]:
  setpose(spin,j,rot=(0,0,-(j-1)*.75*tau/25-.3))
 linear(spin)
 return spin
def arm(par,frames,offset=0):
 brush,chrome,dark,wood,rubber,gold,white,red,iv,lightred,lightgreen,graphite=metals()
 pivot=(.151,.108,.142)
 stand=empty('軸受け',par,pivot)
 g=Geo()
 for a,b,r,m in [(-.074,-.057,.0414,brush),(-.057,-.052,.0388,dark),(-.052,-.029,.0293,chrome),(-.029,-.021,.0273,gold),(-.021,.002,.0219,dark),(.002,.008,.01914,brush),(.008,.011,.0152,chrome)]:
  g.cyl(0,0,a,b,r,m,42)
 for i in range(24):
  a=i*tau/24;g.cube((.036*cos(a),.036*sin(a),-.051),(.0038 if i%6 else .0057,.001,.0018),white,a)
 g.rod((-.0268,.0,.0),(.0268,0,0),.006,chrome,22)
 g.cyl(.033,.002,-.072,-.028,.0094,graphite,18)
 g.rod((.033,.002,-.026),(.033,-.029,-.008),.0022,chrome,9)
 g.cyl(.038,-.111,-.072,-.002,.0061,dark,12);g.cyl(.038,-.111,-.06,-.054,.00834,gold,12)
 g.finish('トーンアーム台座',stand)
 rotor=empty('アームリフト・針を下ろす',stand)
 g=Geo()
 q=V((-.129,-.149,-.037591));axis=-.5192
 arr=[V((.023,.029,.0)),V((0,0,.0)),V((-.075,-.066,-.001)),V((-.091,-.08,-.001)),V((-.098,-.091,-.001)),V((-.106,-.105,-.002)),V((-.112,-.119,-.004)),V((-.119,-.13,-.006))]
 g.path(arr,.00514,chrome,17)
 for a in arr[2:-1]:g.ball(a,.005163,chrome,15,7)
 for a,b,r,m in [(.014,.024,.013,gold),(.024,.044,.021,brush),(.044,.049,.022,dark),(.049,.052,.0187,chrome)]:
  g.rod((a*.749,a*.663,0),(b*.749,b*.663,0),r,m,24)
 g.rod(arr[-3],arr[-1],.007844,graphite,22)
 for j in [0,1,2]:
  p=arr[-3].lerp(arr[-1],.142+j*.093);g.rod(p,p+V((-.0007,-.001,-.0001)),.00796,chrome,25)
 g.finish('S字パイプ・針圧調整',rotor)
 shell=empty('カートリッジ',rotor,q,axis)
 g=Geo()
 g.cube((0,.00242,.02649),(.0205,.03911,.00511),dark)
 g.cube((0,.00179,.02917),(.01976,.03529,.00106),brush)
 g.cube((0,.00198,.02185),(.01584,.02912,.00532),gold)
 g.cube((0,.00213,.01503),(.01527,.02412,.00944),dark)
 g.cube((0,-.0016,.00911),(.01366,.01732,.00468),red)
 g.cube((0,-.01029,.00906),(.01273,.00048,.00344),gold)
 g.cube((0,-.01023,.01528),(.01339,.000619,.00692),graphite)
 g.cube((0,.00376,.00616),(.00829,.00547,.00301),red)
 g.rod((0,.00542,.00505),(0,-.000061,.001294),.000474,chrome,10,.000368)
 g.rod((0,0,.001569),(0,0,.00003),.000329,mat('ダイヤモンド','fdf7ff',.096,.517,.119,coat=.334),11,.000057)
 g.cube((.01821,-.0088,.03112),(.01927,.006761,.00164),dark,rot=M.Rotation(-.272,3,'Y'))
 g.cube((.0291,-.0088,.03474),(.00483,.00961,.00187),dark,rot=M.Rotation(-.744,3,'Y'))
 for sign in [-1,1]:
  for j in range(3):
   x=.00541*sign;y=.006232-j*.007701
   g.cyl(x,y,.02951,.03009,.0022,chrome,12)
   g.cube((x,y,.030126),(.00311,.00052,.00018),dark,sign*.371)
  g.cube((.010294*sign,.00351,.02828),(.00081,.03215,.00194),gold)
 for i,k in enumerate([red,white,gold,dark]):g.rod(((i-1.5)*.00317,.0132,.012),((i-1.5)*.00291,.0201,.0234),.000681,k,5)
 g.finish('ヘッドシェル・紅色の唱針',shell,.000301)
 faceup(shell,(0,.00184,.029866),.00528,.01313,'A','0f1821','narrow',sw=.026)
 label(shell,(0,-.010734,.015841),.01103,.0048,'A-45','eec887',None,'narrow',sw=.022)
 for j in range(-1,frames+3):
  t=(j-1+offset)/25
  swing=.266*(1-ease((t-.103)/1.634))
  lift=-.085*(1-ease((t-1.797)/1.076))
  down=-.00021*abs(sin((t-2.88)*36))*exp(-max(0,t-2.88)*21) if 2.88<t<3.054 else 0
  setpose(rotor,j,rot=(lift+down,0,swing-.001412*max(0,t-2.872)))
 linear(rotor)
 return rotor


def turntable(par=None,p=(0,0,0),az=0,frames=135,offset=0,hero=True):
 brush,chrome,dark,wood,rubber,gold,white,red,iv,lightred,lightgreen,graphite=metals()
 o=empty('ダイレクトドライブ・レコードプレーヤー',par,p,az);g=Geo()
 g.cube((0,0,.039),(.455,.365,.049),wood)
 g.cube((0,0,.061),(.448,.358,.013),graphite)
 g.cube((0,0,.069),(.444,.354,.0047),brush)
 for x in [-.192,.192]:
  for y in [-.141,.141]:
   g.cyl(x,y,0,.018,.0224,rubber,20)
   g.cyl(x,y,.006,.013,.0228,chrome,20)
 for x,y in [(-.191,-.133),(.183,-.113),(.145,-.149)]:
  g.cyl(x,y,.071,.079,.01746,dark,24)
  g.cyl(x,y,.079,.094,.0158,chrome,24,.0153)
  g.cyl(x,y,.094,.095,.0148,brush,24)
  g.cube((x-.0075,y-.004,.095),(.00751,.00147,.000634),graphite,.554)
  for j in range(28):
   a=j*tau/28
   g.cyl(x+.015491*cos(a),y+.015491*sin(a),.0793,.09374,.000407,graphite,5)
 for j in range(2):
  x=-.144+j*.0247
  g.cube((x,-.1491,.072),(.024,.027,.0051),dark)
  g.cube((x,-.1491,.082),(.0217,.0257,.0153),brush)
  g.cube((x,-.1544,.08994),(.00789,.00179,.00096),lightred if j else rubber)
  faceup(o,(x,-.144,.08991),.01247,.00486,'45' if j else '33','161618','narrow',sw=.033)
 g.cube((.153,-.019,.073),(.0126,.11594,.0047),graphite)
 g.cube((.153,-.02,.076),(.00516,.10667,.00231),rubber)
 g.cube((.153,.01,.079),(.0294,.00928,.00982),brush)
 g.cube((.153,.01,.0845),(.0283,.00104,.001),dark)
 for j in range(23):
  g.cube((.166,-.02+(j-11)*.004743,.07153),(.0097 if j%5==1 else .0043,.000834,.00085),dark)
 g.cyl(.166,-.02,.072,.074,.00216,lightgreen,10)
 g.cyl(-.1915,-.091,.071,.076,.00403,lightred,10)
 g.finish('木目のキャビネット・速度切替とピッチ',o,.00043)
 faceup(o,(.108,-.103,.0718),.0711,.00698,'HI-FIDELITY  STEREO','202025','narrow',sw=.018)
 faceup(o,(.108,-.114,.0718),.05108,.00334,'DIRECT DRIVE  ·  PLAYER SYSTEM','242324','lit')
 faceup(o,(-.191,-.158,.0718),.044,.006,'START  /  STOP','161417','narrow',sw=.007)
 disk(o,frames,hero)
 arm(o,frames,offset)
 return o
def teststand(needle=True):
 g=Geo();g.cube((0,0,-.033),(1.7,.97,.066),metals()[3]);g.finish('棚')
 env('9083b7',.103,'dusk',231)
 beamlight(None,(-.241,-.216,.317),(.011,-.024,.131),1.652,'ffbe6e',.281,.134)
 beamlight(None,(.213,.161,.294),(.0,-.033,.104),1.953,'ffc77b',.091,.386)
 beamlight(None,(-.17,.181,.271),(-.033,.0,.101),1.243,'76ccff',.261,.096)
 beamlight(None,(.256,.034,.174),(-.064,.007,.105),.723,'fc412e',.171,.037)
 beamlight(None,(-.23,.207,.118),(-.072,-.069,.105),.426,'f98343',.327,.029)
 # A broken line of light beyond the pickup.
 for j in range(12):
  g=Geo()
  g.ball((-.54+j*.087,.461,uni(.111,.178)),uni(.007,.021),metals()[8+j%3],9,6)
  g.finish('ランプ')
 turntable()
def pickup(t):
 # 73rd frame at absolute time 135.08 seconds, stylus makes contact.
 u=rub(t,.576)
 a=ease((t+.067)/.62);pull=ease((t-.67)/.43)
 angle=rad(-75.443-17.929*u+24.642*pull)
 r=.261-.171*a+.018*pull
 x=lerp(-.004,.022,a)-.0025*pull
 y=lerp(-.018,-.04,a)+.0014*pull
 z=.1117+.0119*(1-ease((t-.319)/.235))+.0036*pull
 h=.232-.222*ease((t+.011)/.423)+.0037*pull
 p=(x+r*cos(angle),y+r*sin(angle),z+h)
 target=(x+.0117*(1-a),y,z)
 tip=V((.022+.149*.266*(1-ease((134*t/25-.103)/1.634)),-.041-.127*.266*(1-ease((134*t/25-.103)/1.634)),.10445+.0127*(1-ease((135*t/25-1.797)/1.076))))
 return p,target,49.162-8.172*ease((t-.144)/.541),-2.313+2.411*u,(V(p)-mix(target,tip,a)).length
def make(name):
 k=name.split('_')[1]
 if k in ('demo','needle'):
  teststand()
  cam(135,pickup,13.34,.00089)
  s.render.motion_blur_shutter=.16;s.cycles.samples=50
 elif k in ('bar','room'):coffeehouse(k)


def receiver(par,pos,az=0,frames=135):
 brush,chrome,dark,wood,rubber,gold,white,red,iv,lr,lg,grey=metals()
 o=empty('ステレオアンプ',par,pos,az)
 g=Geo();g.cube((0,.132,.075),(.474,.291,.142),wood)
 g.cube((0,-.015,.075),(.451,.018,.138),brush)
 for i in range(21):g.cube(((i-10)*.016,.126,.146),(.004,.149,.001),dark)
 for x in [-.178,.178]:
  for y in [.011,.245]:g.cyl(x,y,0,.012,.0214,dark,12)
 g.cube((-.041,-.025,.104),(.338,.008,.058),dark)
 for j in [-1,1]:
  x=-.126+j*.038
  g.cube((x,-.03,.104),(.068,.002,.048),iv)
  for i in range(23):
   a=(i/22.-.5)*1.6
   def u(r):return x+sin(a)*r,-.03133,.08442+cos(a)*r
   g.rod(u(.033),u(.031 if i%5 else .029),.00039,red if i>16 else dark,5)
  label(o,(x,-.0317,.09853),.0186,.00722,'VU','44231e',None,'narrow',sw=.028)
  g.cube((x,-.0321,.082),(.011,.001,.003),grey)
  p=Geo();p.rod((0,0,0),(0,0,.03531),.00057,mat('指針・深紅','712015'),6)
  needle=p.finish('VU指針',o);needle.location=(x,-.03253,.08442)
  for t in range(-3,frames+7,3):
   setpose(needle,t,rot=(0,.05+.16*sin(t*.388)+.22*cos(t*.273+j*.37)+.073*sin(.711*t+j),0))
 g.cube((.049,-.029,.106),(.141,.003,.031),grey)
 for j in range(47):
  x=-.018+j*.00293
  g.cube((x,-.0316,.108),(.0007,.0006,.008 if j%5 else .014),iv)
 g.cube((.029,-.032,.106),(.00107,.001,.027),lr)
 label(o,(.048,-.033,.096),.132,.00412,'76     78     80     82     84     86     88     90','fff1b1',None,'narrow',emit=.682,sw=.022)
 for j in range(8):
  r=.0159 if j<6 else .0243 if j==6 else .0424
  x=-.19+j*.0428 if j<6 else .076 if j==6 else .171
  z=.038 if j<7 else .078
  g.rod((x,-.024,z),(x,-.027,z),r+.0036,dark,22)
  g.rod((x,-.029,z),(x,-.055,z),r,chrome,32)
  g.rod((x,-.055,z),(x,-.057,z),r-.0011,brush,32)
  for q in range(23 if j<7 else 51):
   a=q*tau/(23 if j<7 else 51)
   g.rod((x+cos(a)*r,-.031,z+sin(a)*r),(x+cos(a)*r,-.052,z+sin(a)*r),.00058,grey,5)
  g.cube((x-.001,-.058,z+r*.77),(.0011,.00054,r*.22),dark)
  label(o,(x,-.0251,z-r-.0051),.022,.00414,['POWER','BASS','TREBLE','BALANCE','AUX','PHONO','INPUT','VOLUME'][j],'16171b',None,'narrow',sw=.031)
 g.rod((.135,-.024,.034),(.135,-.027,.034),.0033,lg,11)
 g.finish('メーターと操作盤',o,.000387);return o
def speaker(par,pos,az=0,scale=1.):
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 o=empty('スピーカー',par,pos,az,scale);g=Geo()
 g.cube((0,.135,.333),(.389,.310,.661),wd)
 g.cube((0,-.018,.333),(.362,.036,.636),black)
 paper=mat('ウーファー','413733',.623,.102,bump=.00022,sc=614,var=.22)
 for x,z,r in [(0,.211,.147),(-.079,.477,.077),(.088,.532,.061),(.076,.393,.036)]:
  g.rod((x,-.031,z),(x,-.052,z),r,rubber,36)
  for mult,th,k in [(.994,.009,b),(.953,.022,grey),(.917,.023,gold),(.864,.04,rubber),(.73,.096,paper),(.6,.12,paper),(.443,.17,paper),(.296,.24,black)]:
   g.rod((x,-.039,z),(x,-.053-th*r*.313,z),r*mult,k,42)
  g.ball((x,-.062,z),(r*.238,r*.167,r*.238),grey,22,9)
  for i in range(6):
   a=i*tau/6
   g.ball((x+r*1.054*cos(a),-.038,z+r*1.054*sin(a)),.00389,b,6,4)
 g.cube((0,-.04,.605),(.124,.006,.023),gold)
 label(o,(0,-.0435,.605),.106,.016,'HIBIKI  AUDIO','38261b',None,'roman',sw=.008)
 g.finish('コーンとバッフル',o,.001724);return o
def bookcase(par,pos,az=0,w=1.572,n=3,records=True,scale=1):
 o=empty('レコード棚'if records else'書棚',par,pos,az,scale)
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 g=Geo();r=random.Random(round((w+7*az)*71))
 ks=[mat('本の背・'+x,x,.551,.051,var=.096,sc=40)for x in ['57252a','1d2227','211b21','344234','bfa584','eee7c6','ede5ce','913a24','bd923b','313a57','1e2529','15141b','e8c59e','b06837','d18534','ab3346','3c3932','256161']]
 g.cube((0,.327,.191*n),(w,.028,.382*n),rubber)
 for sg in [-1,1]:
  g.cube((sg*w*.5,.156,.191*n),(.024,.366,.382*n),wd)
 for j in range(n+1):
  z=.383*j
  g.cube((0,.155,z),(w+.042,.388,.029),wd)
  if j==n:break
  for x in np.linspace(-.5*w,.5*w,4)[1:-1]:g.cube((x,.156,z+.189),(.021,.374,.383),wd)
  for c in range(3):
   limit=w/3;x0=-w*.5+limit*c;x=x0+.016
   while x<x0+limit-.048:
    thick=r.uniform(.008,.017)if records else r.uniform(.019,.048)
    h=r.uniform(.293,.328)if records else r.uniform(.174,.306)
    y=r.uniform(.137,.19)
    g.cube((x+thick*.5,y,z+.014+h/2),(thick-.0004,.308,h),r.choice(ks))
    if r.random()<.803:
     for k in range(r.randint(1,4)):
      g.cube((x+thick*.5,y-.155,z+.055+k*.058),(thick*.618,.004,r.uniform(.018,.046)),r.choice(ks))
    x+=thick
 g.finish('音の背表紙・棚板',o)
 return o
def lamp(par,p,az=0,scale=1,col='green',on=True,power=1.):
 o=empty('スタンドの灯り',par,p,az,scale)
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 g=Geo()
 g.lathe((0,0,0),[(0,0),(.002,.076),(.013,.079),(.017,.071),(.028,.062),(.033,.031),(.044,.019),(.054,.016)],gold,32,True)
 g.cyl(0,0,.028,.332,.0089,gold,16)
 for z in [.062,.092,.229,.273,.316]:
  g.cyl(0,0,z-.008,z+.007,.013,grey,16,.014)
  g.torus((0,0,z),.014,.00191,gold,16,6)
 if col=='green':
  shade=mat('ステンド硝子・深緑','095446',.23,.258,.497 if on else 0,'1bb467',coat=.724)
  g.path([(-.151,0,.322),(-.151,0,.266),(-.143,0,.244),(-.109,0,.227),(-.053,0,.214),(0,0,.21),(.053,0,.214),(.109,0,.227),(.143,0,.244),(.151,0,.266),(.151,0,.322)],.0059,gold,10)
  for side in (-1,1):g.rod((side*.126,0,.317),(side*.169,0,.317),.014,gold,15)
  def q(x,a,r):return x,r*sin(a),.318+r*cos(a)
  for j in range(36):
   a=-1.786+j*.098;b1=a+.098
   rr=.0857
   g.put([q(-.132,a,rr),q(.132,a,rr),q(.132,b1,rr),q(-.132,b1,rr)],[(0,1,2,3)],shade,True)
   g.face([q(-.129,a,rr-.0011),q(.129,a,rr-.0011),q(.129,b1,rr-.0011),q(-.129,b1,rr-.0011)],glow if on else iv)
   for side in (-1,1):g.face([q(.132*side,a,rr),q(.132*side,b1,rr),(.132*side,0,.299)],shade)
  for a in [-1.786,1.742]:g.rod(q(-.134,a,.0857),q(.134,a,.0857),.0022,gold,8)
  g.rod((-.109,0,.309),(.106,0,.309),.011,glow,16)
  for j in range(31):g.ball((.099,0,.327-j*.0041),.0023,gold,6,3)
  g.ball((.099,.0,.19),(.006,.006,.012),gold)
 else:
  shade=mat('絹笠・'+col,col,.592,.05,1.328 if on else 0,'ffb860',bump=.00061,sc=211,var=.156)
  g.lathe((0,0,.25),[(0,.153),(.187,.097)],shade,56)
  for j in range(46):
   a=j*tau/46
   g.rod((.153*cos(a),.153*sin(a),.25),(.097*cos(a),.097*sin(a),.437),.0019,shade,5)
  for h,r in [(.25,.153),(.437,.096)]:g.torus((0,0,h),r,.00359,gold,34,6)
  g.ball((0,0,.327),.042,glow,19,9)
 g.finish('ガラスと真鍮',o)
 if on:
  beamlight(o,(0,-.041,.275),(0,-.137,.046),power*1.61*scale*scale,'ffc069',.187,.091)
  if col!='green':light('スタンドの光','POINT',(0,.0,.46),'ffaf55',power*2.487*scale*scale,.151,par=o)
 return o


def cup(par,pos,az=0,scale=1,hot=True,colour='ffe8c6',black=True):
 o=empty('湯気の立つ珈琲',par,pos,az,scale)
 b,ch,black0,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 g=Geo()
 ka=mat('陶器・'+colour,colour,.191,.159,coat=.468,bump=.000071,sc=191,var=.094)
 rim=mat('陶器・模様','113a4b',.22,.127,coat=.381)
 beverage=mat('深煎り' if black else 'カフェオレ','21100a'if black else '764424',.133,.13,coat=.452,bump=.000071,sc=382,var=.217)
 film=mat('泡の輪','ad6c3f',.491,.063,coat=.226)
 g.lathe((0,0,0),[(0,0),(0,.0398),(.0019,.0431),(.0029,.0423),(.0054,.0493),(.0105,.0654),(.0141,.0771),(.0149,.0774),(.01673,.07639),(.01423,.0687),(.0083,.0472),(.0079,.0338),(.00586,.031),(.00586,0)],ka,62,True)
 for r0,z0,k0 in [(.0741,.01666,gold),(.0724,.01603,rim),(.0481,.00841,rim)]:
  g.torus((0,0,z0),r0,.000433,k0,64,5)
 g.lathe((0,0,.006),[(0,0),(0,.0272),(.0016,.02848),(.00481,.0282),(.00831,.03017),(.01618,.03544),(.026,.0387),(.0411,.0419),(.062,.0442),(.066,.04468),(.06846,.0437),(.06871,.0421),(.0678,.04104),(.058,.04055),(.0351,.03718),(.0223,.031),(.0122,.0211),(.0104,.0)],ka,56,True)
 for z0,r0,c in [(.0728,.04432,gold),(.07061,.04418,rim),(.06143,.04362,rim),(.05949,.04339,gold),(.0115,.02851,gold)]:
  g.torus((0,0,z0),r0,.000527,c,59,6)
 g.torus((0,0,.07428),.0428,.000559,gold,64,6)
 for j in range(33):
  a=j*tau/33.
  g.ball((.0386*cos(a),.0386*sin(a),.0332),(.00139,.00139,.00176),rim,6,4)
 p=[(.04469+.0212*cos(a),0,.0473+.01712*sin(a))for a in np.linspace(-1.996,1.763,17)]
 g.path(p,.00411,ka,10)
 for pt in p:g.ball(pt,.00412,ka,9,6)
 g.cyl(0,0,.0403,.0647,.04072,beverage,68)
 g.torus((0,0,.06474),.04038,.000332,film,63,4)
 for j in range(69):
  a=(j/55)*pi+uni(-.087,.028);r=uni(.03767,.04012)
  g.ball((cos(a)*r,sin(a)*r,.06472),uni(.00016,.000637),film,6,4)
 # spoon with a concave bowl
 spoon=empty('スプーン',o,(.0113,-.057,.0152),.138)
 g1=Geo()
 g1.ball((-.035,0,-.002),(.0162,.0107,.0027),ch,19,9)
 g1.rod((-.025,0,-.002),(.07,.0,.0051),.00191,ch,10,.003)
 g1.ball((.071,0,.005),(.0133,.0046,.00171),ch,14,6)
 g1.finish('磨いた銀',spoon)
 g.finish('磁器のデミタスと金彩',o)
 if hot:
  from izakaya import steam
  steam(o,(0,0,.0641),.188,.237)
 return o
def retroseat(par,loc,az=0,size=1.,wide=.546,high=.842):
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 o=empty('ビロードの椅子',par,loc,az,size)
 fabric=mat('ワインレッドのモケット','702426',.694,.032,bump=.001,sc=115,var=.156)
 g=Geo()
 for sx in [-1,1]:
  for sy in [-1,1]:
   g.beam((sx*wide*.369,sy*.181,.35),(sx*wide*.401,sy*.21,.039),.046,.043,wd)
   g.cyl(sx*wide*.401,sy*.21,.014,.055,.031,gold,9)
 g.cube((0,0,.362),(wide,.526,.092),wd)
 g.cube((0,-.244,.543),(wide,.109,.381),wd,rot=M.Rotation(.108,3,'X'))
 g.finish('喫茶椅子の木脚',o,.007)
 g=Geo()
 g.cube((0,0,.419),(wide-.022,.487,.122),fabric)
 for j in range(max(3,round(wide/.144))):
  n=max(3,round(wide/.144))
  g.cube(((j-(n-1)*.5)*wide/n,-.224,high*.5+.21),(wide/n-.002,.118,high-.318),fabric,rot=M.Rotation(.117,3,'X'))
 g.finish('背もたれ・座面',o,.038)
 return o
def curtain(par,loc,w,h,az=0,c='884d2c',steps=96,m=11,move=False,frames=165,phase=0):
 # Folded, weighted cotton hanging on a brass rail.
 o=empty('カーテン',par,loc,az)
 k=mat('織地・'+c,c,.734,.034,bump=.00048,sc=229,var=.221)
 p=pbr(k);p.inputs['Sheen Weight'].default_value=.313
 p.inputs['Sheen Tint'].default_value=rgba(c)
 nt=mats[k].node_tree
 if not nt.nodes.get('Textile'):
  transluc=node(nt,'ShaderNodeBsdfTranslucent',174,71);transluc.name='Textile'
  transluc.inputs['Color'].default_value=rgba(c)
  mix=node(nt,'ShaderNodeMixShader',448,493);mix.inputs[0].default_value=.296
  conn(nt,p,0,mix,1);conn(nt,transluc,0,mix,2);conn(nt,mix,0,nt.nodes.get('Material Output'),0)
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 n=int(max(5,w/.066));vs=[];fs=[]
 def vert(u,v,t):
  a=tau*n*u+sin(v*1.894+u*7.+phase)*.791;tuck=sin(v*pi)**3
  x=(u-.5)*w*(.984+.076*v-.069*tuck)+.014*sin(5*v+u*4.5)*v
  y=.046*cos(a)+.011*sin(a*2)+.013*sin(v*5.+u*3.)
  z=-v*h+.016*cos(a+.813)*v
  if move:
   y+=v**1.82*(.062+.071*sin(t+u*1.73+v+phase)+.011*sin(t*3+.1*v+phase))
   x+=v**2.36*(.049*cos(t*.824+u*2.37+phase))
   z+=v**3*.012*cos(t*1.829+u*2.541+phase)
  return (x,y,z)
 for j in range(m+1):
  for i in range(steps+1):
   vs.append(vert(i/steps,j/m,0))
   if i*j:
    ix=j*(steps+1)+i
    fs.append((ix-steps-2,ix-1,ix,ix-steps-1))
 cloth=prepared_mesh('カーテンのひだ',vs,fs,[k],par=o,smooth=True)
 if move:
  cloth.shape_key_add(name='Basis')
  for q in range(1,20):
   sh=cloth.shape_key_add(name='そよ風 '+str(q))
   buf=np.array([vert(i/steps,j/m,q*.457)for j in range(m+1)for i in range(steps+1)],'f')
   sh.data.foreach_set('co',buf.ravel())
   for off in [-1,0,1]:
    sh.value=1. if off==0 else 0.;sh.keyframe_insert('value',frame=1+(q+off)*frames/19.)
 g=Geo();g.rod((-w*.541,0,.043),(w*.541,0,.043),.011,gold,10)
 for i in range(n):
  u=(i+.5)/n
  g.rod(vert(u,0,0),((u-.5)*w,0,.044),.009,gold,6)
 g.finish('カーテンレール',o)
 return o
def window(par,loc,w=2.88,h=1.612,az=0,pieces=3,clear=False,openleft=-1,drop=0.,cross=None):
 from electric import smoked
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 o=empty('窓と建具',par,loc,az)
 g=Geo();g.cube((0,0,-.061),(w+.183,.271,.108),wd)
 for i in [-1,1]:
  g.cube((i*(w/2+.041),0,h*.5),(.087,.183,h+.228),wd)
  g.cube((0,0,h*(i+1)*.5),(w,.192,.087),wd)
  g.cube((0,-.091,h*(i+1)*.5),(w,.016,.011),gold)
 glass=smoked('建物窓 '+str(round(drop,2)),'514436',drop)
 for q in range(pieces):
  dx=w/pieces
  x=(q-(pieces-1)*.5)*dx
  if q!=openleft:
   if not clear:g.cube((x,.004,h/2),(dx-.026,.004,h-.034),glass)
   if cross:
    g.cube((x,0,h*cross),(dx,.033,.036),grey)
  if q:
   g.cube((x-dx/2,0,h/2),(.062,.107,h),wd)
   g.cube((x-dx/2,-.059,h/2),(.009,.012,h),gold)
 g.finish('木と硝子',o,.00324)
 return o


def woodgrain(k='木の机',c='804220',d='c67e45',scale=1.,smooth=.341):
 if k in mats:return k
 mat(k,c,smooth,.169,coat=.482)
 p=pbr(k);nt=mats[k].node_tree
 co=node(nt,'ShaderNodeTexCoord',-1181,151);mul=node(nt,'ShaderNodeVectorMath',-971,192)
 mul.operation='MULTIPLY';mul.inputs[1].default_value=(.816*scale,16*scale,21*scale)
 conn(nt,co,'Object',mul,0)
 n=node(nt,'ShaderNodeTexNoise',-768,88);n.inputs['Scale'].default_value=2.173;n.inputs['Detail'].default_value=5.572;n.inputs['Roughness'].default_value=.539;n.inputs['Distortion'].default_value=.163;conn(nt,mul,0,n,0)
 ramp=node(nt,'ShaderNodeValToRGB',-521,81)
 for e,v0,v1 in zip(ramp.color_ramp.elements,[.264,.783],[c,d]):e.position=v0;e.color=rgba(v1)
 conn(nt,n,0,ramp,0);conn(nt,ramp,0,p,0)
 b=node(nt,'ShaderNodeBump',-131,-171);b.inputs['Strength'].default_value=.172;b.inputs['Distance'].default_value=.000213
 conn(nt,n,0,b,'Height');conn(nt,b,0,p,'Normal')
 return k
def pendant(par,p,sz=.16,col='c74c29',h=.61,lum=1):
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 g=Geo();x,y,z=p
 g.cyl(x,y,z+sz*.645,z+h,.00465,black,8)
 g.cyl(x,y,z+sz*.633,z+sz*.962,sz*.137,gold,14)
 shade=mat('吊り下げランプ '+col,col,.289,.38,.549,col,coat=.48)
 g.lathe(p,[(a*sz,r*sz)for a,r in [(0,1),(.05,1),(.21,.894),(.41,.654),(.62,.441),(.75,.27),(.781,.113)]],shade,28,True)
 g.torus(p,sz,.0041,gold,22,6);g.cyl(x,y,z+.008,z+.013,sz*.964,glow,27)
 g.ball((x,y,z+.017),sz*.294,glow,19,8)
 g.finish('琺瑯ランプ',par)
 light('提げ灯','POINT',(x,y,z-.041),'ffbb68',lum*5.588,sz*.732,par=par)
def album(par,p,az=0,scale=1.):
 # A fictional jacket with Japanese lettering and a nocturnal city silhouette.
 o=empty('自主盤・東京夜想曲',par,p,az,scale)
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 g=Geo()
 navy=mat('夜のジャケット','10304a',.373,.193)
 coral=mat('盤の夕日','e34928',.519,.121)
 pink=mat('桃色の帯','de8268',.351,.148)
 g.cube((0,0,.159),(.316,.008,.316),navy)
 g.rod((-.039,-.004,.169),(-.039,-.005,.169),.089,coral,56)
 for j in range(8):
  g.cube((-.039,-.00561,.133+j*.00746),(.18,.001,.0011+.000273*j),navy)
 for j in range(22):
  x=(j-10.5)*.01421;h=uni(.061,.15)
  g.cube((x,-.0065,h/2+.006),(.01432,.0014,h),black)
  for a in range(4):
   if rand()<.51:g.cube((x,-.00744,h-.0075-a*.0076),(.0055,.00036,.00286),iv if j%2 else pink)
 g.cube((-.132,-.008,.159),(.041,.001,.316),pink)
 g.finish('ジャケットの絵',o)
 label(o,(-.132,-.00856,.231),.034,.141,'東京夜想曲','2b1b1c',None,'heavy',True)
 label(o,(.017,-.00811,.284),.231,.032,'MIDNIGHT IN TOKYO','f1dcc0',None,'roman',sw=.011)
 label(o,(.029,-.00814,.018),.184,.013,'HIBIKI  RECORDS     /    STEREO','fff2cd',None,'narrow',sw=.006)
 o.rotation_euler.x=-.133
 return o
def trainview(frames,train=True):
 from downtown import block
 from electric import commuter
 from neon import board,night_balance
 r=random.Random(88441)
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 g=Geo()
 for i in range(7):
  w=9.336;x=(i-3)*w
  block(None,(x,16.753+r.uniform(.12,1.457),-6.953),0,w-.067,uni(14.63,24.714),i*3+5,True,signs=False,detail=False)
  board(None,(x+2.314,15.942,4.471),-.444 if i%2 else .112,i*7+6,1.249,8.13,True,True,2,2.993)
  board(None,(x-1.613,15.816,.709),.01,i*4+4,5.272,1.442,False,False,1,1.816)
  if i%2==0:
   for h in [2.298,2.423,2.541]:g.cube((x,15.237,h),(8.496,.116,.066),lr)
 if train:
  for j in range(4):
   ob=commuter(True,None,j,j==0,True,'green',detail=j<3)
   for l in [-1,frames+2]:
    t=(l-1)/(frames-1)
    setpose(ob,l,(lerp(28.62,-42.11,t)+20*j,8.36,-1.263))
   linear(ob)
 metal=mat('高架さび色','344449',.442,.543,bump=.006,var=.213)
 for i in [-1,1]:
  g.cube((0,8.36+i*1.731,-1.804),(99,.42,.937),metal)
  g.cube((0,8.36+i*.682,-1.369),(98,.093,.196),ch)
 g.cube((0,8.36,-1.91),(98,4.552,.841),grey)
 for x in np.arange(-24,29,9.6):
  g.cyl(x,5.862,-5.011,5.441,.077,metal,7)
  g.cube((x,8.559,5.032),(.14,5.131,.16),metal)
  g.beam((x,5.855,4.093),(x,7.439,5.022),.127,.134,metal)
 for j in range(5):
  g.path([(x,5.462+1.221*(j%2),3.913+.131*j+.27*cos(x*.659))for x in np.arange(-27,29,.331)],.013 if j%2 else .021,metal,5)
 for j in range(54):
  g.ball((r.uniform(-12,12),r.uniform(8,14),r.uniform(-1.66,3.748)),r.uniform(.019,.061),r.choice([lr,lg,glow]),8,5)
 g.finish('線路と架線')
 night_balance(0,.21,.274,1.048)
 for x in [-7,0,7]:beamlight(None,(x,4.41,3.011),(x,7.219,.649),201.247,'b5d3ff',6.356,1.051)
 panel(None,(-.991,1.327,1.516),.251,.369,1.074,'純喫茶','fe7031','39191c','heavy',True,3.31,'ffbf66',depth=.129,double=True)
 g=Geo()
 for z in [1.027,1.984]:g.beam((-1.001,1.346,z),(-1.212,.397,z),.035,.053,ch)
 g.finish('喫茶店の袖看板')
def coffeehouse(k):
 bar=k=='bar';frames=100 if bar else 135
 env('8392c6',.047,'dusk',148)
 b,ch,black,wd,rubber,gold,iv,red,glow,lr,lg,grey=metals()
 trainview(frames,not bar)
 g=Geo()
 plaster=mat('喫茶店の壁','6a392b',.623,.032,sc=32,bump=.002,var=.148)
 wood=woodgrain('喫茶店・磨いた胡桃','371713','915232',.923,.271)
 for i in range(34):g.cube((0,.313-i*.159,-.065),(6.42,.158,.129),wood)
 for sd in [-1,1]:
  g.cube((sd*2.76,-2.271,1.451),(.081,5.6,3.17),plaster)
  g.cube((sd*2.591,.384,1.58),(.361,.059,3.34),plaster)
 g.cube((0,.374,.339),(5.361,.068,.681),plaster)
 g.cube((0,.376,2.986),(5.34,.079,.933),plaster)
 g.cube((0,-1.635,2.991),(5.68,4.261,.094),wd)
 window(None,(0,.341,.665),4.827,1.899,0,4,drop=.167,cross=.816)
 for sd in [-1,1]:curtain(None,(sd*2.107,.146,2.691),.584,2.051,0,'984e3b',72,14)
 for x in [-1.61,.357,1.587]:pendant(None,(x,-.13,2.121),.154,'983626' if x==.357 else '315242',1.227)
 # The deck, two cups, the ash-coloured glass and a brass shaded light share the same counter.
 g.cube((0,-.037,.808),(4.456,.721,.069),wood)
 g.cube((0,-.401,.808),(4.426,.012,.011),gold)
 g.cube((0,.173,.391),(4.319,.089,.762),wd)
 for x in [-2.061,-.983,.113,1.33,2.059]:
  g.cube((x,-.068,.391),(.061,.536,.781),wd)
 g.finish('木造・カウンターと部屋',None,.0044)
 turntable(None,(0,0,.8425),0,frames,-100 if bar else 135,False)
 receiver(None,(-.537,-.152,.843),0,frames);receiver(None,(-.537,-.152,.989),0,frames)
 speaker(None,(-1.311,-.153,.844),.124,.884);speaker(None,(1.414,-.186,.844),-.294,.847)
 album(None,(-.964,-.174,.844),.236)
 for x in [-2.129,2.196]:
  bookcase(None,(x,-.891,.021),-pi*.5 if x>0 else pi*.5,w=1.161,n=5 if x>0 else 4,scale=.947)
 bookcase(None,(-.54,-.319,.021),w=1.072,n=2,scale=.948)
 lamp(None,(.77,.094,.843),-.346,.948,'green',True,1.373)
 cup(None,(.49,-.171,.843),.041,1.041,bar)
 cup(None,(.944,-.127,.843),1.242,.945,bar,'21414a',False)
 for x in [.561,1.243,-1.559]:retroseat(None,(x,-.722,.0),-.117 if x>.71 else .059,size=.983)
 # a ticket and a message on a slip of paper
 g=Geo();g.cube((.581,-.216,.8449),(.091,.048,.0014),iv,.343)
 faceup(None,(.581,-.216,.8459),.085,.044,'銀座  →  新宿','1c1830','lit',.01,'f1cca0',.015,.343)
 g.cube((.338,-.044,.84621),(.127,.091,.0042),iv,-.274)
 faceup(None,(.338,-.044,.84837),.12,.085,'六時、銀座で。','312126','fude',.0,'edd6b1',.003,-.274)
 g.finish('切符と手紙')
 for x in [-1.231,.0,1.417]:
  beamlight(None,(x,-1.273,2.267),(x,0,.91),9.73,'ffbc8f',.944,.621)
 beamlight(None,(.401,.504,1.713),(.473,-.331,.843),8.278,'6aafff',1.229,.49)
 beamlight(None,(-.381,.252,1.318),(-.084,-.011,.944),.843,'72d7fa',.261,.073)
 beamlight(None,(-1.313,.621,1.441),(-.113,-.417,.825),5.576,'ff4841',.261,.733)
 if bar:
  def path(t):
   u=rub(t,.45);p=(.818-.699*u,-.646-.047*u,1.014+.271*u+.166*sin(pi*t))
   v=ease((t-.16)/.739);q=(.494-.509*v,-.174+.174*v,.893+.097*v-.067*sin(pi*clamp((t-.093)/.731))**3)
   return p,q,66-19*ease(t),.943*sin(t*pi),math.dist(p,q)
  cam(100,path,4.45,.0026)
  s.cycles.volume_bounces=1
 else:
  def path(t):
   a=rub(t,.62);p=(-.237-.565*a,-1.231-.717*ease((t+.015)/.753),1.289+.349*a)
   q=(.031-.208*a,.33+3.175*ease((t-.426)/.625),.96+.529*ease((t-.213)/.682))
   focus=math.dist(p,(0,0,.952))+7.122*ease((t-.239)/.51)
   return p,q,38.146-7.625*sin(pi*a),.07,focus
  cam(135,path,3.214,.01)
 s.cycles.samples=48

