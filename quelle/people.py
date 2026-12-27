# Blender modelling helpers in the same local coordinates as model.py.
# +Y faces the viewer, Z is height. Keep the 240px foot anchor at y=175.
base_add=add
eye_detail=False
head_pose=None
def add(v,f,c,s=False):
 if head_pose:
  z0,y0,scale,tilt=head_pose
  if eye_detail:
   v=[(x,.375+(y-.375)*.59-.44*(x*x-.035),z) for x,y,z in v]
  a,b=cos(tilt),sin(tilt)
  v=[(x*scale,y0+scale*(a*y-b*z),z0+scale*(b*y+a*z)) for x,y,z in v]
 base_add(v,f,c,s)

def pos(i,j,a):
 global origin,turn
 origin=((i-3.5)*3,((j-3)*3+.69)/.77,0);turn=a
def loft(rows,c,n=20,power=.82):
 # Smooth superelliptical cross sections, from the sole up.
 verts=[];faces=[]
 def q(x):return copysign(abs(x)**power,x)
 for i,(z,x,y,w,d) in enumerate(rows):
  for j in range(n):
   a=2*pi*j/n
   verts.append((x+w*q(cos(a)),y+d*q(sin(a)),z))
   k=i*n+j;l=i*n+(j+1)%n
   if i:faces.append((k-n,l-n,l,k))
 faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
 add(verts,faces,c,True)
def cord(pts,r,c):
 for a,b in zip(pts,pts[1:]):pipe(a,b,r,c,n=8)
 for p in pts[1:-1]:ball(*p,r,r,r,c,8)
def strand(a,b,d,width,depth,c,normal=(0,1,0)):
 # Swept locks taper to separate, slightly curved points.
 a,b,d=map(Vector,(a,b,d));N=Vector(normal).normalized()
 verts=[];faces=[];n=10
 for i,(t,r) in enumerate([(0,.5),(.17,.91),(.36,1),(.62,.83),(.81,.53),(.95,.21),(1,.012)]):
  center=a*(1-t)**2+2*t*(1-t)*b+d*t*t
  tangent=((1-t)*(b-a)+t*(d-b)).normalized()
  u=tangent.cross(N).normalized()
  v=tangent.cross(u)
  for j in range(n):
   ang=j*2*pi/n
   verts.append(center+u*(width*r*cos(ang))+v*(depth*r*sin(ang)))
   k=i*n+j;l=i*n+(j+1)%n
   if i:faces.append((k-n,l-n,l,k))
 faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
 add(verts,faces,c,True)

def palette(color,f):
 rgb=[min(255,round(int(color[k:k+2],16)*f)) for k in (0,2,4)]
 return '%02x%02x%02x'%tuple(rgb)
gold='~eea038';brass='~ffcb66';ink='171421';sole='251b26';white='fffbef';leather='79391f';honey='ba6331'
def head(who,hair,skin,accent):
 global eye_detail
 boy=who in ('tom','scout','boy','worker','theo','kai')
 elder=who in ('ruben','bodo','jost','ferro','rune')
 lady=who in ('girl','lina','mira','elli','wilma','juna','kaja','smilla','villager')
 child=who=='tom';light=palette(hair,1.22);deep=palette(hair,.66)
 # Tapered jaw, rounded cheeks and a wider forehead.
 loft([(-.412,0,.103,.08,.105),(-.38,0,.086,.211,.204),(-.308,0,.05,.334,.296),
       (-.19,0,.037,.416,.358),(-.037,0,.013,.444,.395),(.14,0,-.013,.443,.39),
       (.33,0,-.048,.36,.33),(.445,0,-.06,.185,.21),(.49,0,-.05,.03,.05)],skin,32,.92)
 for h in [-1,1]:
  ball(.42*h,.031,-.127,.086,.078,.115,skin,16)
  ball(.454*h,.08,-.13,.044,.031,.067,palette(skin,.77),10)
  if lady and who!='girl':ball(.453*h,.101,-.216,.036,.035,.045,brass,12)
  eye_detail=True
  x=h*.192;z=-.079 if not child else -.1
  iris='854428' if lady or elder or child else '356856'
  # Curved almond eyes, dark upper lids and two tiny glints.
  r=.76 if elder else 1.01 if lady or child else .9
  ball(x,.372,z,.092,.043,.125*r,white,20)
  ball(x-.004*h,.406,z+.012,.071,.032,.115*r,'231821',20)
  ball(x-.004*h,.429,z-.012,.053,.019,.082*r,iris,16)
  ball(x-.004*h,.44,z+.015,.045,.013,.074*r,'110e19',16)
  ball(x-.023,.458,z+.054,.023,.012,.026,'!ffffff',12)
  ball(x+.023,.451,z-.043,.011,.009,.012,'!fff5bc',10)
  strand((x-.093*h,.405,z+.073*r),(x,.445,z+.166*r),(x+.139*h,.392,z+.108*r),.026 if lady else .02,.019,ink)
  strand((x-.105*h,.419,.132 if elder or lady else .085),(x+.008*h,.419,.19),(x+.127*h,.395,.126),.043 if elder else .026,.017,deep)
  eye_detail=False
  ball(.289*h,.336,-.197,.064,.023,.026,'e99072',14)
  if elder:
   ball(.18*h,.24,-.302,.237,.172,.158,hair,20)
   strand((.025*h,.417,-.213),(.135*h,.513,-.25),(.325*h,.39,-.291),.071,.058,light)
 if elder:
  ball(0,.248,-.373,.298,.183,.148,hair,20)
  for i in [-1,0,1]:
   strand((i*.109,.33,-.36),(i*.146,.37,-.47),(i*.16,.31,-.59+abs(i)*.09),.091,.054,light)
  ball(0,.451,-.211,.077,.068,.057,palette(skin,.88),14)
 else:
  ball(0,.403,-.175,.028,.021,.022,palette(skin,.89),12)
  cord([(-.061,.37,-.255),(0,.372,-.267),(.061,.37,-.25)],.012,'934535')
 if who=='bodo':
  for h in [-1,1]:
   pts=[(h*.191+.139*cos(pi*j/10),.469,-.09+.137*sin(pi*j/10)) for j in range(21)]
   cord(pts,.014,'~8e4c23')
  pipe((-.06,.47,-.073),(.06,.47,-.073),.017,brass)
 # Hair cap, crown and hairline.
 ball(0,-.126,.096,.511,.439,.501,deep,28)
 ball(0,-.109,.256,.525,.455,.379,hair,28)
 for h in [-1,1]:
  ball(h*.405,.014,.134,.125,.246,.309,hair,18)
  strand((h*.35,.206,.32),(h*.434,.28,.082),(h*.39,.195,-.17),.09,.092,deep)
 if who in ('mira','juna','smilla','villager'):
  for h in [-1,1]:
   ball(.426*h,-.048,.002,.148,.35,.422,hair,20,True,-h*.19)
   strand((h*.376,.167,.355),(h*.563,.302,-.161),(h*.458,.19,-.384),.119,.09,light)
   strand((h*.42,.019,.27),(h*.578,.12,-.262),(h*.649,.02,-.278),.088,.131,hair)
  ball(0,-.319,-.093,.486,.282,.374,hair,22)
 if boy or elder and who!='jost':
  # Strong side sweep, star-shaped silhouette like the original trainer.
  for h in [-1,1]:
   for i in range(3):
    v=.13+i*.156
    strand((h*.293,-.055,v),(h*.445,-.022,v-.047),(h*(.601-.04*i),.005,v+.043),.119,.175,hair if i!=1 else light)
  for h in [-1,1]:
   for i in [0,1,2]:
    strand((h*(.25-i*.07),-.36,.4-i*.106),(h*.376,-.545,.214-i*.092),(h*(.525-i*.125),-.392,-.006-i*.121),.152,.084,hair if i!=1 else light,(0,-1,0))
  if not elder:
   for j in range(3):
    strand((.255-j*.14,-.024,.412),(.223-j*.165,.006,.617),(-.037-j*.18,.069,.706-.056*j),.131,.186,light if j==0 else hair)
   strand((.2,.19,.39),(-.18,.394,.69),(-.705,.275,.466),.179,.154,light)
 if who in ('girl','lina','elli','wilma','kaja'):
  length=.99 if who in ('girl','elli') else .74
  ball(.348,-.264,.456,.202,.169,.154,accent,20)
  ball(.443,-.402,.46,.206,.23,.21,hair,18)
  strand((.398,-.407,.474),(.874,-.477,.237),(.586,-.399,.462-length),.207,.182,hair)
  strand((.468,-.414,.464),(.901,-.488,.021),(.734,-.435,-.289),.129,.098,light)
 # Side part with distinct temple locks, not a row of spherical curls.
 if who=='jost':
  for h in [-1,1]:strand((h*.291,.21,.25),(h*.412,.369,.211),(h*.478,.165,-.093),.104,.092,light)
 elif who!='bodo':
  strand((.184,.216,.417),(.398,.388,.352),(.45,.235,-.046),.131,.108,hair)
  strand((.142,.253,.447),(-.272,.461,.395),(-.56,.23,.032),.159,.117,hair)
  strand((.137,.317,.41),(-.243,.543,.279),(-.336,.335,-.027),.137,.082,light)
  strand((.109,.345,.382),(-.042,.496,.192),(-.064,.43,-.048 if not elder else .069),.104,.064,hair)
  if boy:strand((.04,.346,.339),(.088,.488,.221),(.046,.415,.046),.061,.052,light)
 else:
  for h in [-1,1]:
   strand((h*.132,.236,.469),(h*.352,.349,.288),(h*.475,.233,.046),.142,.121,hair)
  strand((.14,.33,.396),(-.178,.437,.502),(-.261,.361,.107),.109,.071,light)
 if who=='lina':
  cord([(.441*cos(j*pi/12),.081,.167+.408*sin(j*pi/12)) for j in range(13)],.064,white)
  ball(0,.034,.56,.241,.205,.117,'fff9f3',18)
  box(0,.234,.579,.117,.032,.039,'cc2042');box(0,.236,.579,.039,.033,.117,'cc2042')
 if who=='jost':
  ball(0,-.026,.344,.703,.614,.069,'e8ac62',32)
  loft([(.354,0,-.04,.522,.474),(.461,0,-.049,.493,.438),(.721,0,-.055,.401,.349),(.745,0,-.052,.32,.282)],'dfa559',32,1)
  loft([(.385,0,-.04,.529,.48),(.47,0,-.049,.507,.448)],leather,32,1)
  ball(.327,.302,.459,.06,.059,.069,brass,14)
 if who in ('wilma','juna','kaja','smilla'):
  for i in [-1,0,1]:
   box(.152*i,.456,.34+.057*(1-abs(i)),.162,.057,.162,gold,0,.785)
  ball(0,.501,.408,.063,.041,.067,accent,14)
# coat, lining, hair, skin, trousers, inner layer
cast={
 'scout':('172532','!33dc94','512a1c','ffc799','243044','304354'),
 'girl':('172532','!33dc94','61301e','ffca9e','243044','304354'),
 'ruben':('623683',brass,'d6d2cf','eab684','423451','392339'),
 'lina':('f6f5ee','21489f','a04226','ffbf91','563b47','244589'),
 'mira':('255991',brass,'481f1c','dd9765','453143','fff8eb'),
 'tom':('d7521c','fcdb83','c68232','ffca96','2e4464','fef4bd'),
 'elli':('9f395d','ffce61','432239','efbf95','313854','fff0c4'),
 'jost':('387149','e7be68','887b72','e7a974','34303a','f6e5bb'),
 'bodo':('a56323','e3b659','775443','eab889','3b3631','ffe5bb'),
 'theo':('266c98','9ac5ca','653420','f2bd8e','363045','d5e0dc'),
 'worker':('786238','ecb949','412923','b16b43','394546','f3e7c2'),
 'villager':('863652','eead77','934829','e4a77d','3f3739','fceccb'),
 'healer':('fff6e8','357aaa','453537','d19970','343347','376081'),
 'shop':('255544','e7b848','25192b','e9b179','3c3338','fbebcc')
}
leaders=['wilma','bosse','juna','ferro','kaja','lasse','smilla','rune']
for j,k in enumerate(leaders):
 cast[k]=(['296045','b02828','393c99','6d3823','af4e1b','207895','28788e','593080'][j],
          ['!53d959','!ff8617','!74cbff','!ff922b','!ffed6f','!4adffc','!bcf5ff','!c368ff'][j],
          ['693c26','e49041','492855','2f2536','241d29','8d3720','e8ddeb','40342c'][j],
          ['e7ab73','bf8256','e6a988','d49362','ad683a','ecb589','f3bd9e','c38967'][j],'232139','392542')
looks=['scout','girl','scout-blue','girl-blue']
def character(step,style='scout',riding=False,part=None):
 global head_pose
 who=style.split('-')[0]
 jacket,trim,hair,skin,pants,tee=cast[who]
 if style.endswith('-blue'):jacket,trim,tee='1c2550','!55dfff','32416c'
 hero=who in ('scout','girl')
 child=who=='tom';elder=who in ('ruben','jost','bodo','ferro','rune')
 royal=who in leaders or who=='ruben'
 apron=who in ('mira','villager','shop')
 medic=who in ('lina','healer')
 vest=who in ('jost','bodo','worker')
 belt=who in ('mira','bodo','elli','jost','shop','ruben','worker')
 sleeve=tee if apron or vest else jacket
 boots='182336' if hero else '622b1e'
 soleC='e2ebe4' if hero else sole
 stride=sin(step);bob=(.044*stride**2 if not riding else .012*stride)
 z=.78+bob
 w=.346 if who=='bodo' else .309 if elder else .249 if who in ('girl','lina','mira','elli') else .272
 # Separate shoes with a heel, toe cap, outsole and cuff.
 for h in [-1,1]:
  k=h*stride;lift=.195*max(0,h*cos(step))*(abs(stride)**.6)
  x=.153*h;y=k*.343
  if riding:x=.494*h;y=.25;lift=.135
  hip=(h*.135,0,z);knee=(h*(.413 if riding else .154),.329 if riding else k*.176+.056,.45+lift*.71)
  ankle=(x,y,.153+lift)
  pipe(hip,knee,.141,pants,.122,14);ball(*knee,.126,.126,.128,pants,16)
  pipe(knee,ankle,.119,skin if child else pants,.085,14)
  if child:pipe(hip,knee,.151,pants,.134,14)
  soleZ=.018+lift
  def shoe(rows,c):
   loft([(soleZ+a,x,y+b,cx,cy) for a,b,cx,cy in rows],c,14)
  shoe([(0,.046,.128,.179),(.032,.059,.151,.218),(.075,.056,.152,.215)],soleC)
  shoe([(.068,.056,.15,.213),(.134,.049,.147,.207),(.189,.006,.132,.138),(.249,0,.115,.118)],boots)
  if hero:
   shoe([(.174,.013,.141,.15),(.206,.012,.137,.146)],'388373')
   box(x,y+.164,.186+lift,.105,.018,.02,trim)
   for i in [-1,1]:box(x,y+.151+i*.025,.174+lift-i*.013,.12,.028,.016,'849593')
  else:
   shoe([(.188,0,.133,.137),(.308,0,.146,.149)],boots)
   shoe([(.26,0,.154,.152),(.305,0,.154,.152)],honey)
 if part:part('Beine und Schuhe')
 # Shaped jacket with separate front panels, hem and collar.
 def torso(rows,c):loft([(z+a,0,0,b,d) for a,b,d in rows],c)
 torso([(-.106,w+.016,.202),(.033,w+.013,.222),(.343,w-.01,.201),(.563,w+.036,.229),(.665,w-.041,.173)],jacket)
 if royal or apron or medic:
  e=-.28 if royal else -.174
  torso([(e,w+.084,.28),(.176,w+.014,.239)],jacket)
  torso([(e-.014,w+.087,.281),(e+.039,w+.078,.277)],brass if royal else trim)
 if not apron:
  front=.267 if royal or medic else .223
  box(0,front-.016,z+.24,.198 if vest or royal else .13,.046,.64,tee)
  for h in [-1,1]:
   cord([(h*.095,front,z-.07),(h*.073,.226,z+.266),(h*.115,.224,z+.551)],.017,trim if hero or royal else palette(jacket,.64))
   if hero or child:
    pipe((h*.175,.199,z+.157),(h*.246,.159,z+.029),.025,trim,n=10)
    pipe((h*.16,.222,z+.486),(h*.164,.212,z+.32),.016,trim)
   if vest:
    for zz in ([.103,.309] if who=='jost' else [.104]):
     box(h*.212,.198,z+zz,.179,.062,.157,palette(jacket,.82))
     box(h*.212,.235,z+zz+.058,.18,.027,.059,jacket)
     ball(h*.212,.25,z+zz+.048,.018,.016,.018,brass)
  if royal:
   for h in [-1,1]:
    pipe((h*.108,.233,z+.422),(h*.322,.109,z+.664),.04,brass)
    ball(h*.295,.02,z+.599,.143,.206,.068,gold,16)
    cord([(h*.163,.261,z-.161),(h*.279,.233,z-.09),(h*.261,.21,z-.037)],.022,brass)
   ball(0,.271,z+.347,.093,.047,.125,gold,18)
   ball(0,.307,z+.367,.057,.036,.08,trim,16)
 if belt:
  torso([(.041,w+.052,.266),(.136,w+.04,.258)],'4b241e')
  box(0,.266,z+.092,.135,.041,.09,brass)
  box(0,.294,z+.092,.077,.022,.045,'573322')
 if apron:
  for h in [-1,1]:
   pipe((h*.151,.15,z+.588),(h*.162,.201,z+.209),.03,trim)
  box(0,.212,z+.358,.348,.039,.27,jacket)
  box(0,.238,z+.45,.345,.015,.029,trim)
  box(0,.241,z+.555,.314,.03,.105,white)
 if hero or child or who=='elli':
  ball(0,-.093,z+.623,.364,.326,.164,jacket,22)
  if hero:cord([(-.208,.201,z+.604),(0,.224,z+.527),(.208,.201,z+.604)],.018,trim)
  for h in [-1,1]:
   pipe((h*.242,.126,z+.521),(h*.282,.149,z+.724),.074,jacket,n=14)
   pipe((h*.229,.193,z+.559),(h*.311,.137,z+.666),.031,trim,n=14)
   if child:pipe((h*.092,.212,z+.545),(h*.111,.241,z+.289),.014,'fff4cf')
 if medic:
  for h in [-1,1]:pipe((h*.206,.174,z+.61),(0,.255,z+.337),.038,trim)
  box(.191,.214,z+.338,.126,.024,.044,'d71c44')
  box(.191,.219,z+.338,.047,.023,.131,'d71c44')
  cord([(-.243,.125,z+.604),(-.287,.214,z+.4),(-.134,.256,z+.151)],.022,'2c3047')
  ball(-.134,.267,z+.138,.053,.025,.059,'~abc3ce',14)
 if who=='bodo':pipe((-.152,.226,z+.62),(.093,.254,z+.316),.044,'2f7051')
 # Backpack and crossbody bags.
 if hero:
  loft([(z-.058,0,-.323,.231,.111),(z+.027,0,-.326,.297,.147),(z+.547,0,-.326,.291,.153),(z+.653,0,-.322,.204,.097)],'534537',20,.48)
  for h in [-1,1]:
   cord([(h*.26,-.357,z+.367),(h*.26,-.083,z+.638),(h*.222,.186,z+.535),(h*.242,.189,z+.241)],.041,'7c6751')
   box(h*.222,.232,z+.417,.084,.016,.061,'ceb888')
   box(h*.22,-.512,z+.073,.053,.045,.112,trim)
  box(0,-.461,z+.151,.46,.115,.227,'685340')
  box(0,-.536,z+.19,.425,.033,.043,'af9477')
  box(0,-.477,z+.438,.412,.031,.072,'b3b39e')
  box(-.161,.243,z+.313,.096,.03,.051,trim)
 if apron or who in ('elli','jost','worker'):
  cord([(-.26,.14,z+.593),(0,.267,z+.295),(.322,.247,z+.076)],.034,leather)
  if who=='elli':
   box(0,.34,z+.24,.438,.194,.269,ink)
   box(0,.348,z+.355,.417,.212,.048,'~a7adbc')
   box(-.102,.354,z+.405,.132,.11,.053,ink)
   for j,(r,c) in enumerate([(.115,'~828595'),(.092,'202237'),(.071,'~316280')]):
    pipe((0,.44+.03*j,z+.222),(0,.477+.03*j,z+.222),r,c,n=22)
   ball(-.02,.547,z+.237,.02,.012,.02,white)
  else:
   box(.321,.207,z+.02,.251,.169,.259,leather)
   box(.321,.262,z+.087,.272,.092,.122,honey)
   box(.321,.313,z+.048,.064,.03,.067,brass)
 if part:part('Kleidung und Zubehör')
 # Shoulders, elbows and wrists follow the opposite leg.
 for h in [-1,1]:
  k=-h*stride;reach=who=='ruben' and h==-1
  elbow=(h*(w+.121),k*.168,z+.274)
  hand=(h*(w+.12),.065+k*.328,z+.036+abs(k)*.107)
  if not riding and who in ('elli','mira','lina','bodo','wilma','kaja','tom','bosse') and h==(-1 if who in ('mira','lina','tom') else 1):
   elbow=(h*(w+.197),.11,z+.253);hand=(h*(w-.021),.292,z+(.134 if who!='elli' else .242))
  if not riding and who=='jost' and h==-1:hand=(-.167,.276,z+.178)
  if riding:hand=(.33*h,.417,z+.093)
  if reach:hand=(-.49,.332,z+.29)
  shoulder=(h*(w+.012),0,z+.495)
  upper=Vector(shoulder);lower=Vector(elbow);tip=Vector(hand)
  ball(*shoulder,.151,.158,.147,sleeve,16)
  pipe(shoulder,elbow,.151,sleeve,.128,16)
  ball(*elbow,.133,.136,.14,sleeve,14)
  if hero or child:pipe(upper.lerp(lower,.31),upper.lerp(lower,.437),.155,trim,.151,14)
  pipe(elbow,hand,.137,skin if vest else sleeve,.096,14)
  pipe(lower.lerp(tip,.51),lower.lerp(tip,.79),.137,tee if vest else (trim if not hero else '15232b'),.123,16)
  if hero or royal:pipe(lower.lerp(tip,.65),lower.lerp(tip,.763),.138,trim,.131,14)
  ball(*hand,.096,.114,.116,skin,16)
  ball(hand[0]-h*.063,hand[1]+.067,hand[2]+.026,.046,.057,.069,skin,12)
 if who=='ruben':
  pole(-.492,.339,.022,1.321,.035,leather,n=14)
  ball(-.492,.339,1.338,.09,.087,.09,gold,18)
  ball(-.492,.339,1.406,.066,.062,.097,'~34baad',18)
 if part:part('Arme')
 pole(0,0,z+.609,.33,.138,skin,n=16)
 scale=1.025 if child else .94 if elder else .96
 tilt=.495 if who in ('scout','tom','theo','lina','girl') else .548
 if part:part('Hals')
 head_pose=(z+1.249-(.054 if elder else .03 if child else 0),-.043 if not riding else -.028,scale,tilt)
 head(who,hair,skin,'39de8d' if hero else trim)
 head_pose=None
 if part:part('Kopf und Haare')
