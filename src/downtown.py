"""Hand-built storefronts, period signs, street furniture and boulevards."""
from kino import *
from letter import label,ink,panel,printface
from electric import smoked
ADS=[
 ('東京写真','f5b81c','211714','pop','COLOR FILM'),
 ('アポロ電機','051342','fcf3e3','round','APOLLO ELECTRIC'),
 ('大洋証券','ce3027','fff1d5','heavy','TAIYO SECURITIES'),
 ('オリエント','152659','fff4d6','ad','ORIENT'),
 ('富士カメラ','155637','f9efdf','pop','PHOTO 35'),
 ('銀星百貨店','25436f','f0f4e8','heavy','GINSEI DEPARTMENT STORE'),
 ('東都レコード','b12a2c','fff7d3','ad','TOHTO RECORDS'),
 ('SOUND','fdf4de','163852','narrow','STEREO CASSETTE'),
 ('新日本航空','ece5dd','aa1721','pop','TOKYO  ·  PARIS'),
 ('中央信託銀行','bfbeb5','1b293b','heavy','CHUO BANK'),
 ('カラーテレビ','ad1b22','ffedda','pop','DIGITAL COLOR 21'),
 ('大新百貨店','f3e7cf','23191c','heavy','DAISHIN'),
 ('東亜生命','026276','fdfbf0','ad','TOA LIFE'),
 ('帝都ホテル','262d3b','ffce8e','serif','TEITO HOTEL'),
 ('サンライト','15316b','e8e6db','round','SUNLIGHT'),
 ('JUNCTION','192337','fef3d7','narrow','TAPE DECK'),
 ('新星堂','8d3830','fff3cf','serif','RECORDS & TAPES'),
 ('エコー','194364','fdfaeb','pop','ECHO SOUND'),
 ('つばめ航空','f6f1dc','b62524','heavy','TSUBAME AIR'),
 ('コーヒー','392523','f8aa59','ad','COFFEE ROASTERS'),
 ('京浜急行','2c4d70','f6f4e9','heavy','KEIHIN'),
 ('大黒屋','fff7e1','13121a','fude','TOKYO'),
 ('あかね化粧品','ee9a95','782036','round','AKANE'),
 ('太陽電器','134172','f9e0b2','lit','TAIYO'),
 ('セントラル','e9be32','2c231e','pop','CENTRAL')]
STORES=[
 ('MONT ROSE','492837','ebc591','roman'),('洋菓子の店','f3d29c','441f18','heavy'),
 ('JEWELRY','182430','f6d19e','roman'),('洋服の青山','0b1a4d','fff9ef','heavy'),
 ('珈琲 紅葉','33251e','f9d18a','fude'),('銀座書房','d4d0b6','27251e','serif'),
 ('桃屋薬局','ba2724','fff3e3','lit'),('MODE','1c181d','fef1eb','roman'),
 ('パーラー白鳥','fbe7c5','b1241d','ad'),('銀座時計店','1f2935','deac6f','lit'),
 ('花かご','325738','ffefae','ad'),('JUNIOR','a1292f','ffe9c9','narrow'),
 ('京呉服','28232c','f8d1a6','fude'),('ステレオ館','255385','f9f7e9','pop'),
 ('レコード','d7a72f','331a18','pop'),('トリイ洋装店','973525','fef1da','lit'),
 ('三つ星堂','e2d1b3','192b35','serif'),('百合美容室','60403e','fff2df','round')]
def streetmats(night):
 road=mat('濡れた路面' if night else '中央通り 舗装','46484d' if night else '535155',.293 if night else .595,.18 if night else .09,coat=.128 if night else .031,var=.31,sc=.65,bump=.014)
 p=pbr(road);nt=mats[road].node_tree
 if not p.inputs['Roughness'].is_linked:
  p.inputs['Coat Roughness'].default_value=.187
  tc=node(nt,'ShaderNodeTexCoord',-1240,-521)
  n=node(nt,'ShaderNodeTexNoise',-928,-577);n.inputs['Scale'].default_value=.91;n.inputs['Detail'].default_value=6.5
  conn(nt,tc,'Object',n,0)
  q=node(nt,'ShaderNodeValToRGB',-529,-685)
  for i,u in enumerate([.153,.41]if night else [.34,.715]):
   q.color_ramp.elements[i].color=(u,u,u,1);q.color_ramp.elements[i].position=.271+.465*i
  conn(nt,n,0,q,0);conn(nt,q,0,p,'Roughness')
  noise=node(nt,'ShaderNodeTexNoise',-714,-964);noise.inputs['Scale'].default_value=143;noise.inputs['Detail'].default_value=2.88
  conn(nt,tc,'Object',noise,0)
  bump=node(nt,'ShaderNodeBump',-183,-931);bump.inputs['Strength'].default_value=.263;bump.inputs['Distance'].default_value=.0067
  conn(nt,noise,0,bump,'Height');conn(nt,p.inputs['Normal'].links[0].from_node,'Normal',bump,'Normal');conn(nt,bump,0,p,'Normal')
 line=mat('車道・白い帯','e7e0c8',.438,.059,coat=.09,var=.24,sc=39,bump=.0021)
 kerb=mat('縁石・花崗岩','a29d8a',.612,.054,var=.33,bump=.012,sc=16)
 iron=mat('黒い街灯','302e2d',.35,.64,coat=.32)
 brass=mat('青銅・銘板','a48857',.26,.69,coat=.21)
 paint=mat('横断歩道・黄線','d78c1e',.432,.196)
 milk=mat('街路灯の笠','fdf1d8',.28,.1,8.47 if night else .73,'ffdeb4')
 return road,line,kerb,iron,brass,paint,milk

def brickside(g,loc,sz,top=.167,block=.68):
 x,y=loc;w,h=sz
 paving=[mat('石畳・'+c,c,.441,.137,coat=.118,bump=.003,sc=23,var=.13)for c in ['827169','97887b','8a8077','837367','7e6a5d','ab9e8e']]
 gap=mat('舗石目地','564e4c',.69)
 g.cube((x,y,top-.126),(w,h,.218),gap)
 row=math.ceil(h/block);col=math.ceil(w/block);dx=w/col;dy=h/row
 gen=random.Random(2874+int(x))
 for i in range(row):
  for j in range(col):
   g.cube((x-w/2+(j+.5)*dx,y-h/2+(i+.5)*dy,top-.018),(dx-.011,dy-.012,.036),gen.choice(paving))

def storefront(par,width,height,j,night,curtain=0,bright=1.,detail=True,plate=None):
 # local shop front at y=0, outside on y<0
 r=random.Random(283+j);g=Geo()
 lettering,base,fg,sty=plate or STORES[j%len(STORES)]
 paint=mat('店装・'+base,base,.289,.33,coat=.25)
 dark=mat('店の黒','1c1c21',.28,.533)
 metal=mat('店の金物','756c63',.201,.75,coat=.23)
 brass=mat('店の真鍮','a68447',.246,.709)
 wood=mat('店内・ナラ材','704a32',.414,.07,sc=5,var=.26)
 lightbox=mat('ショーケースの天井','fbebcb',.291,.052,4.87 if night else 1.94,'ffe3af')
 skins=[mat('壁面発光'+str(i),c,.67,.03,((.88 if night else .31)*[1,.5,.3,.8,.59][i])*bright,c)for i,c in enumerate(['f7d899','f7bd89','d7c687','dcedff','fff8f0'])]
 shade=r.choice(skins);width-=.039
 g.cube((0,1.827,height*.474),(width,.24,height*1.023),shade)
 g.cube((0,.77,.252),(width,1.982,.274),paint)
 g.cube((0,.56,height-.788),(width+ .104,2.164,.18),dark)
 g.cube((0,.56,height-.862),(width-.31,2.012,.071),lightbox)
 n=max(3,min(9,round(width/1.612)));w=width/n
 for i in range(n):
  x=(i-(n-1)/2)*w
  g.cube((x-w/2,.829,height*.45),(.084,1.941,height*.92),metal if i%3 else paint)
  g.cube((x-w/2,-.159,height*.45),(.068,.129,height*.91),brass)
  if i==n//2:
   g.cube((x,.02,height*.44),(w,.14,height*.757),dark)
   g.cube((x,-.062,height*.44),(w-.22,.043,height*.69),r.choice(skins))
   g.cube((x,-.171,1.231),(.093,.094,2.2),metal)
   for dx in [-.17,.17]:g.cyl(x+dx,-.224,1.017,1.511,.021,brass,8)
  else:
   g.cube((x,-.063,height*.43),(w-.059,.011,height*.722),smoked('ショーガラス','776b5d',.31))
   g.cube((x,.713,.617),(w-.067,1.917,.641),wood)
   g.cube((x,.682,.924),(w-.089,1.816,.032),r.choice(skins))
   if j%3==1:
    for lev in range(4):
     h=.983+lev*.528;g.cube((x,.855,h),(w*.96,1.36,.064),wood)
     g.cube((x,.137,h-.04),(w*.97,.074,.023),lightbox)
     for xx in np.linspace(x-w*.38,x+w*.38,6):
      b=r.uniform(.18,.414)
      g.cube((xx,.41,h+.035+b/2),(w*.121,.21,b),r.choice([wood,dark,brass,paint,shade]))
      g.cube((xx,.291,h+.11),(w*.089,.014,.062),r.choice(skins))
   elif j%3==2:
    # silk dresses on window mannequins
    from people import band
    tint=r.choice([dark,paint,brass,wood])
    g.cyl(x,.884,.91,1.793,.037,metal)
    g.cyl(x,.884,.96,.995,.234,dark,14)
    band(g,[(x,.87,z,d,wid,pi/2)for z,d,wid in [(1.131,.176,.324),(1.317,.149,.28),(1.91,.107,.126),(2.108,.156,.207),(2.387,.136,.233),(2.483,.091,.082)]],tint,11)
    g.ball((x,.884,2.61),(.079,.096,.14),metal,9,6)
    g.cyl(x,.88,2.29,2.619,.041,brass,10)
    for sg in [-1,1]:
     g.rod((x+sg*.186,.873,2.362),(x+sg*.318,.851,1.906),.057,tint,7,.03)
    g.torus((x,.872,1.946),.159,.02,brass)
   else:
    for dx in (-.31,0,.29):
     hh=r.uniform(.151,.53);x1=x+dx*w
     g.cube((x1,.5,.944+hh*.5),(.243,.41,hh),r.choice([dark,wood,paint]))
     g.cube((x1,.5,.958+hh),(.259,.426,.038),metal)
     g.ball((x1,.5,1.112+hh),(.112,.099,.162),r.choice([brass,dark,paint]),8,4)
   for h in [.414,height-.997]:
    g.cube((x,-.156,h),(w-.022,.118,.089),dark)
   if detail:
    g.cyl(x,height*.08,height-1.22,height-.88,.079,metal,6)
    g.cyl(x,height*.08,height-1.22,height-1.186,.101,lightbox,8)
 g.cube((width/2,.447,height*.45),(.124,1.32,height*.91),paint)
 g.cube((0,-.103,height-.44),(width,.384,.891),paint)
 g.cube((0,-.411,height-.077),(width+.057,.132,.073),brass)
 g.cube((0,-.411,height-.824),(width+.055,.106,.039),lightbox)
 if curtain:
  k=int(max(8,width/.464))
  for i in range(k):
   x=-width/2+(i+.5)*width/k;h=height-.827
   g.cube((x,-.84,h),(width/k+.002,1.337,.058),paint if i%2==0 else shade,rot=M.Rotation(.231,3,'X'))
   g.cube((x,-1.463,h-.268),(width/k+.002,.056,.21),paint if i%2==0 else shade)
 label(par,(0,-.333,height-.427),min(width*.82,7.688),.708,lettering,fg,None,sty,emit=(1.94 if night else .327)*bright,sw=.017 if sty=='roman' else 0)
 if night and detail:
  l=light('店の明かり','AREA',(0,-.453,height*.56),r.choice(['ffc483','fff1ce','ffd094','fad6af']),min(520,76*width)*bright,width*.85,(0,-4,.151),par)
  l.data.shape='RECTANGLE';l.data.size_y=1.83
 g.finish('百貨店の飾り窓',par)

def block(par,p,az,width,h,j,night,depth=11,signs=True,large=False,detail=True,style=None,banners=True,top=-1):
 o=empty('商業ビル・'+str(j),par,p,az);g=Geo()
 r=random.Random(j+135)
 if style==None:style=j%6
 wall=mat('外壁・'+str(j%11),['cdcac1','918377','948c81','445064','beb8a5','393f44','879798','786f61','a7aca8','592e24','856350'][j%11],.484,.143,bump=.007,sc=6,var=.138)
 zinc=mat('アルミ','969493',.296,.673)
 old=mat('窓枠','2b2b2e',.321,.532)
 buff=mat('腰壁','787975',.481,.273)
 pearl=mat('建物の白','dddccf',.344,.192)
 ivory=mat('蛍光灯','fcecd0',.27,.125,3.29 if night else .26,'ffdd99')
 og=mat('室内光の筋','f5e6da',.34,.086,1.51 if night else .15,'fff7e5')
 dark=mat('建物の側面','414043',.52,.31)
 glass=[mat('屋内の窓 '+str(i),c,.231 if i<4 else .316,.476,.0 if i<4 else (.97 if night else .041)*(1.01-.075*(i-4)),c,coat=.192)for i,c in enumerate(['29353f','25252c','48565e','353e44','ffdeaa','ded3b6','eddfcb','d9e2f3','fbbe73','f5c5a7','8f653c','7b717a','6f7b86'])]
 storeh=4.482 if large else 3.947
 floors=max(1,int((h-storeh)/3.513));step=(h-storeh-.74)/floors
 g.cube((0,depth*.5+.31,(h+storeh)*.5),(width,depth,h-storeh),wall)
 g.cube((0,depth*.5+1.264,storeh/2),(width,depth-1.271,storeh),dark)
 g.cube((0,depth*.5,storeh+.062),(width+.336,depth+.629,.216),zinc)
 for sd in [-1,1]:g.cube((sd*(width*.5-.103),.139,storeh*.5),(.303,.752,storeh),buff)
 for xx in (-width*.49,width*.49):g.cube((xx,.163,(h+storeh)*.5),(.366,.56,h-storeh),zinc if style==1 else wall)
 n=max(3,round(width/(2.1 if style in (0,1,2)else 1.54)))
 w=width/n
 for lev in range(floors):
  z=storeh+.38+(lev+.5)*step
  gloss=r.choice(glass[4:]);prob=r.uniform(.24,.79) if night else .19
  unlit=r.choice(glass[:4]);wh=step*[.782,.58,.69,.927,.74,.75][style]
  if style in (0,1,3):g.cube((0,.11,z-wh*.5),(width,.56,.19 if style==0 else .254),zinc if style==0 else buff)
  if style in (2,5):g.cube((0,.133,z),(width,.219,wh+.22),old)
  for col in range(n):
   x=(col-(n-1)*.5)*w
   lit=r.random()<prob
   wd=w*[.904,.77,.957,.94,.668,.839][style]
   g.cube((x,.047,z),(wd,.12,wh),gloss if lit else unlit)
   if style<3 or style==4:
    g.cube((x,.003,z+wh*.235),(wd,.11,.068),old)
    g.cube((x,.0,z),(w*.048,.121,wh),zinc)
   if style in (3,4,5):g.cube((x-w*.5,-.048,z),(.11 if style==3 else .267,.352,step+.09),zinc if style==3 else wall if style==4 else pearl)
   if lit and night:
    g.cube((x,-.033,z+wh*.36),(.77*wd,.044,.068),og)
    if r.random()<.54:
     pct=r.uniform(.19,.63)
     g.cube((x,-.057,z-wh*(.5-pct/2)),(wd*.96,.04,wh*pct),unlit)
    if detail and r.random()<.673:
     for dx in np.linspace(-.42,.42,8):g.cube((x+wd*dx,-.116,z),(.031,.021,wh),buff)
   elif r.random()<.46:g.cube((x,.001,z-wh*.5),(wd+.08,.261,.13),buff)
  if style in [0,3] or j%4==2:g.cube((0,-.111,z+step*.465),(width+.155,.538,.116),zinc)
  if j%5==2 and night:g.cube((0,-.391,z+step*.465),(width+.229,.033,.055),ivory)
  for side in (-1,1):
   if style in [1,2,4]:
    for l in range(max(1,int(depth/2.26))):
     g.cube((side*(width/2+.023),depth-.63-l*2.237,z),(.067,1.245,wh*.937),r.choice(glass[:4]) if r.random()>.282 else gloss)
 # Penthouse, radio antennae, vents & kerbs
 g.cube((0,depth/2,h-.036),(width+.321,depth+.607,.292),buff)
 for q in range(r.randint(1,4)):
  hh=r.uniform(.973,3.71);xx=r.uniform(-width*.28,width*.28)
  g.cube((xx,depth*.517,h+hh*.5),(width*.28,depth*.421,hh),buff)
  if q%2:
   g.cyl(xx,depth*.466,h+hh,h+hh+3.8,.06,old)
   g.cube((xx,depth*.466,h+hh+2.61),(2.2,.036,.067),old)
   for dx in np.arange(-.85,1,.17):g.cube((xx+dx,depth*.466,h+hh+2.64),(.049,.742,.02),zinc)
  else:g.cyl(xx,depth*.488,h+hh,h+hh+.379,.783,old)
 if signs:
  if top<0:top=j%len(ADS)
  text,bg,fg,font,sub=ADS[top]
  ht=width*(.396 if width<17 else .334)
  w1=.954*width
  for x in [-.462*width,0,.462*width]:
   g.cube((x,.96,h+ht*.5),(.158,.163,ht+1.747),old)
   g.beam((x,1.02,h+ht*.815),(x,4.56,h+.13),.121,.124,old)
  panel(o,(0,.52,h+.707+ht*.5),0,w1,ht,text,fg,bg,font,emit=(1.88 if night else .344),under=sub,depth=.51)
  for x in np.arange(-.423*w1,w1*.462,2.22):
   g.cube((x,.0,h+1.078+ht),(.094,1.456,.063),zinc)
   g.cube((x,-.649,h+1.078+ht),(.389,.33,.231),old)
   g.cube((x,-.65,h+.933+ht),(.324,.18,.048),ivory)
  if banners:
   lx=.5*width-r.uniform(.29,1.26);txt,bg1,fg1,sty1,sub=ADS[(j*7+2)%len(ADS)]
   ht=min(h*r.uniform(.334,.736),r.uniform(8.89,16.533))
   pos=(lx,-1.235,h*r.uniform(.451,.706))
   panel(o,pos,pi/2,r.uniform(1.52,2.331),ht,txt,fg1,bg1,sty1,True,r.uniform(1.14,2.9) if night else .22,border=fg1 if j%2 else None,depth=.377,double=True)
   for z0 in [-ht*.456,0,ht*.456]:g.cube((lx,-.469,pos[2]+z0),(.188,1.273,.222),zinc)
   if j%2:
    panel(o,(-.387*width,-.591,h*.57),0,1.513,ht,ADS[(j+16)%len(ADS)][0],fg,bg,'lit',True,1.67 if night else .32,depth=.333)
 if large:
  for x in [-.331*width,0,.331*width]:
   g.cube((x,-.649,(h+storeh)*.5),(.574,.724,h-storeh),pearl)
  for x,txt,bg in [(-.269*width,'春の贈りもの','263767'),(.197*width,'春の大感謝祭','be2128')]:
   label(o,(x,-1.141,h*.612),width*.106,h*.535,txt,'f6eee4',bg,'heavy',vertical=True,emit=.467 if night else .188)
  for x in (-width*.442,-width*.15,width*.15,width*.442):
   light('壁の照明','AREA',(x,-1.278,storeh+1.355),'fff3ce',413 if night else 31,1.63,(x,.026,h*.6),o)
 g.finish('事務所と店舗の外壁',o)
 c=max(1,round(width/7.8))
 for k in range(c):
  shop=empty('店舗',o,((k-(c-1)*.5)*width/c,0,0))
  storefront(shop,width/c,storeh,j*2+k,night,curtain=(j+k)%3==0,detail=detail)
 return o

def lights(par,loc,az=0,night=True,twin=True,kind=0,source=True):
 o=empty('双頭の街灯',par,loc,az)
 road,line,kerb,iron,brass,paint,milk=streetmats(night)
 g=Geo()
 for z,t,r1,r2,k in [(0,.33,.27,.25,iron),(.33,.41,.27,.204,brass),(.41,1.18,.211,.185,iron),(1.18,1.31,.208,.133,iron),(1.3,5.755,.129,.069,iron),(5.755,6.106,.14,.11,iron),(6.04,6.251,.159,.024,brass)]:
  g.cyl(0,0,z,t,r1,k,12,r2)
 for z in [.07,.27,.482,1.194,1.33,5.634,5.761]:g.cyl(0,0,z,z+.039,.269 if z<.34 else .184 if z<1.327 else .134,brass,12)
 for side in ([-1,1]if twin else [1]):
  x=side*1.398
  g.rod((0,0,5.494),(x,0,5.861),.064,iron,9)
  g.rod((0,0,5.653),(x,0,5.861),.086,iron,9)
  g.lathe((x,0,5.831),[(-.081,.016),(.032,.162),(.167,.206),(.224,.152)],iron,8)
  g.lathe((x,0,5.831),[(.214,.158),(.752,.372),(.824,.324)],milk,8)
  for j in range(4):
   a=j*pi/2;g.rod((x+.162*cos(a),.162*sin(a),6.021),(x+.374*cos(a),.374*sin(a),6.579),.019,iron,5)
  g.lathe((x,0,5.831),[(.726,.397),(.801,.421),(.907,.194),(.973,.112),(1.014,.013)],iron,8)
  g.ball((x,0,6.925),.081,brass,8,5)
  if night and source:light('街路灯','POINT',(x,-.12,6.157),'ffdab2',349,.338,par=o)
 g.finish('街路灯・鋳鉄',o)
 return o

def signal(par,loc,az=0,go=True,walk=True,night=True):
 o=empty('信号機',par,loc,az);g=Geo()
 _,_,_,iron,brass,_,_=streetmats(night)
 blue=mat('青信号','008455',.16,.061,9 if night else 4,'0cf590')
 stop=mat('赤信号','d22712',.21,.11,12 if night else 5,'ff1c09')
 dull=mat('信号・消灯','202729',.16,.2,coat=.26)
 old=mat('信号機・白縁','938f86',.3,.41)
 g.cyl(0,0,0,6.35,.118,old,14,.083)
 g.cyl(0,0,.09,.9,.184,iron,14,.152)
 for z in (5.14,5.52):
  g.cube((-1.431,0,z),(2.861,.125,.101),old)
 g.cube((-3.214,-.092,5.354),(1.79,.239,.669),old)
 g.cube((-3.204,-.219,5.352),(1.674,.098,.594),iron)
 for i in range(3):
  x=-3.751+i*.544
  g.rod((x,-.219,5.351),(x,-.387,5.351),.238,iron,12)
  g.rod((x,-.386,5.351),(x,-.404,5.351),.189,(blue if i==0 and go else stop if i==2 and not go else dull),16)
  for t in np.linspace(0,pi,13):
   t2=t+.229
   g.face([(x+.201*cos(a),y,5.351+.201*sin(a))for a,y in [(t,-.356),(t2,-.356),(t2,-.596),(t,-.596)]],iron)
 if walk!=None:
  g.cube((-.261,-.035,2.62),(.493,.28,1.035),iron)
  g.cube((-.261,-.169,2.62),(.431,.093,.977),dull)
  z=2.383 if walk else 2.855;ink=blue if walk else stop
  g.ball((-.246,-.242,z+.143),.046,ink,7,4)
  g.cube((-.253,-.236,z+.016),(.079,.026,.173),ink)
  for sg in [-1,1]:
   g.rod((-.25,-.236,z-.037),(-.25+sg*(.124 if walk else .055),-.236,z-.16),.024,ink)
   g.rod((-.25,-.236,z+.082),(-.25+sg*(.111 if walk else .069),-.236,z-.022),.018,ink)
 g.finish('信号灯と歩行者用表示',o)
 return o

def subway(par,p,az,night):
 o=empty('地下鉄・入口',par,p,az)
 _,line,kerb,k,b,_,lit=streetmats(night)
 wall=mat('地下鉄の壁','42615b',.31,.49)
 g=Geo()
 for sg in (-1,1):
  x=sg*1.421
  g.cube((x,1.621,.617),(.198,3.92,1.141),wall)
  g.cube((x,1.621,1.206),(.219,4.016,.095),b)
  g.cube((x,.0,1.754),(.164,.173,3.465),k)
  for j in range(7):g.cube((x+.112*sg,1.662,.196+j*.143),(.043,3.851,.029),b)
 g.cube((0,3.414,.622),(2.696,.119,1.194),wall)
 g.cube((0,.0,3.254),(3.22,.928,.298),k);g.cube((0,0,3.084),(2.711,.743,.054),lit)
 g.rod((0,.092,4.916),(0,-.093,4.916),.721,k,48)
 g.rod((0,-.09,4.916),(0,-.106,4.916),.702,mat('青い標識','1e4276',.194,.134,1.443 if night else .164,'136ddc'),48)
 g.path([(.423*cos(a),-.146,4.916+.423*sin(a))for a in np.linspace(0,tau,41)],.065,lit,7,True)
 g.cube((0,-.167,4.916),(1.246,.1,.114),lit)
 g.finish('入口・欄干',o)
 panel(o,(0,0,3.854),0,2.719,.872,'地下鉄　銀座駅','192934','f6efd2','heavy',False,1.843 if night else .284,under='SUBWAY  ·  GINZA',depth=.333)
 panel(o,(1.222,-.214,1.958),0,.998,1.383,'銀座|案内図','12462f','f2e9cc','lit',False,1.257 if night else .19,under='A 9',depth=.16)
 if night:light('地下鉄','AREA',(0,-.177,2.983),'bee6fa',118,2.334,(0,-1,.17),o)
 return o

