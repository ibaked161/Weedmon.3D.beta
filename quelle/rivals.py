# Blender models for the arena teams. Each row has eight 240px animation poses.
exec(open('mons.py').read().split('def dragon(')[0])
page=int(sys.argv[-1])
rows=[6,6,7][page]
setup(0,0,24,3*rows,80,'rivals'+str(page))
white='f6f1ff';blue='3679d4';ice='76d9ff';dark='28223c';tan='d59048';pink='ff648e'
def nug(x,y,z,w,c,d=None,h=None):
 ball(x,y,z,w,d or w,h or w,c,10,False)
def tip(p,q,r,c):pipe(p,q,r,c,.009,7,False)
def gem(x,y,z,s,c,lean=0):
 p=(x+s*lean*.51,y,z+s*.57)
 pipe((x,y,z),p,s*.21,c,s*.247,5,False);tip(p,(x+s*lean,y,z+s),s*.247,c)
def eyes(x,y,z,r,c='382136'):
 for h in [-1,1]:eye(x*h,y,z,r,c)
def feet(w,d,z,c,claw=False):
 for h in [-1,1]:
  for a in [-1,1]:
   x,y=w*h,d*a
   b(x,y,z,.192,.192,z+.06,c)
   if claw:
    for k in [-1,0,1]:tip((x+.094*k,y+.113,.116),(x+.103*k,y+.263,.056),.06,ivory)
def core(x,y,z,c):
 for k in range(5):b(x,y,z+k*.076,.179-k*.028,.141-k*.021,.176-k*.021,'!ffbe12' if k<2 else c,k*.18)
def lava(t):
 z=.64+.05*sin(t)
 nug(0,-.05,z,.817,'502e41',.65,.71)
 for j in range(7):
  a=j*.8976;x=.51*cos(a);y=.39*sin(a)
  nug(x,y,z+.23,.32,'683e4b');gem(x,y,z+.29,.38,'!ff590b')
 nug(0,.37,z+.26,.409,'673c46')
 for h in [-1,1]:
  b(h*.283,.553,z+.085,.14,.08,.173,dark)
  b(h*.283,.62,z+.085,.088,.05,.115,'!ff8a15')
  nug(.663*h,.299,.36+.084*sin(t+h),.364,'633445')
  for j in range(3):nug((.50+j*.14)*h,.543,.299+.084*sin(t+h),.123,'975249')
def quartz(t):
 z=.89+.103*sin(t)
 b(0,0,z,.677,.59,.63,'d5c9ff',n=24)
 for j in range(15):
  a=j*2*pi/15+t*.035
  x,y=.49*cos(a),.48*sin(a)
  p=(x*1.53,y*1.45,z+.02)
  pipe((x,y,z),p,.081,'8542cb',.151,6,False);tip(p,(x*2.15,y*2.13,z+.13),.154,'be7eff')
 for j in range(7):
  a=j*2*pi/7;gem(.45*cos(a),.375*sin(a),z+.29,.485+.08*cos(a),'ac63f2',cos(a)*.37)
 eyes(.215,.442,z+.326,.103)
 for h in [-1,1]:b(h*.318,.471,z+.211,.076,.057,.044,pink)
 grin(.555,z+.218)
def guard(t,k):
 moss=k==2;jade=k==5
 c='8e7c68' if moss else '356245' if jade else '737291'
 edge='574d47' if moss else '234233' if jade else '464666'
 jewel=['9be939','9be939','b4f236','ffc156','f794dd','14cf82'][k]
 z=.629+.052*sin(t);feet(.456,.432,.3,c,True)
 nug(0,-.174,z,.71,edge,.742,.547)
 for a in range(3):
  for j in range(3):
   x=(j-1)*.44;y=-.716+.432*a;h=z+.48-.15*abs(j-1)
   nug(x,y,h,.332,c,.357,.227)
   gem(x,y,h+.074,((.614 if j==1 else .371) if moss else (.392 if jade else .56))+.054*sin(t+a),jewel if moss or jade else [jewel,'69c6ff','ffc270'][(a+j)%3],.525*(j-1))
 nug(0,.607,z+.063,.493,c,.512,.377)
 nug(0,.92,z+.002,.363,c,.306,.234)
 for h in [-1,1]:
  b(h*.34,.881,z+.197,.086,.088,.106,dark)
  b(h*.348,.935,z+.212,.046,.048,.057,'!ffc324' if moss else '!5fe8ff')
  nug(.113*h,1.144,z+.089,.037,edge)
  tip((.344*h,.53,z+.26),(.598*h,.44,z+.66),.169,ivory)
 if jade:
  for h in [-1,1]:
   for i in range(3):
    nug(.625*h,.246-i*.45,z+.148,.245,'a5b88a',.279,.19)
    nug(.685*h,.246-i*.45,z+.244,.183,'17a671',.218,.16)
  for i in range(3):gem(0,.39-i*.57,z+.41,.478,'16c986',.36)
 if not moss and not jade:
  for h in [-1,1]:
   gem(.68*h,.29,z+.111,.68,'7eddff',.385*h)
   gem(.70*h,.143,z+.061,.63,'fe91cc',.635*h)
  tip((0,1.076,z+.202),(0,1.286,z+.887),.159,'77e0ff')
 if not jade:tip((0,1.076,z+.176),(0,1.312,z+(.62 if moss else .82)),.136,ivory)
 else:
  b(0,1.184,z-.015,.172,.074,.096,'722933')
  gem(0,.587,z+.387,.323,jewel)
def scorpion(t):
 z=.49+.038*cos(t)
 for i in range(6):b(0,.358-i*.186,z,.312,.164,.236,'d99855')
 for h in [-1,1]:
  for i in range(4):
   y=.26-i*.227;chain([(.192*h,y,z,.07),(.493*h,y-.11,.425,.076),(.64*h,y+.06,.106,.022)],tan)
  x=(.734+.07*sin(t))*h
  pipe((h*.246,.23,z),(x,.559,z),.084,tan)
  b(x,.658,z,.202,.289,.188,'ecad53')
  for j in [-1,1]:tip((x+.109*j,.733,z),(x+.066*j,1.106,z+.081),.105,gold)
 eyes(.137,.464,z+.171,.061)
 points=[(0,-.544,z),(0,-.836,.71),(.087,-.907,.991),(.332,-.824,1.224),(.57,-.664,1.414),(.741,-.418,1.51),(.74,-.133,1.562+.08*sin(t))]
 for x,y,h in points:b(x,y,h,.187,.178,.192,'e4a052')
 tip(points[-1],(.689,.265,1.275),.163,gold)
def bird(t,k):
 owl=k==8;c='8251aa' if owl else '537aa1';z=.835+.085*cos(t)
 b(0,0,z,.448,.502,.503,c)
 b(0,.2,z+.033,.389,.325,.396,ivory)
 for h in [-1,1]:
  for j in range(4):
   d=.531+j*(.132 if owl else .193)
   x=d*h;y=-.263+j*.149
   height=z+.217+.219*sin(t)*d
   b(x,y,height,.179,.487-j*.045,.098,c,h*.41)
   b(x,y-.273,height-.024,.14,.241,.077,'c08aee' if owl else ivory,h*.41)
  b(h*.201,.153,z-.391,.12,.15,.084,gold)
  for j in [-1,0,1]:tip((h*.201+j*.066,.211,z-.41),(h*.201+j*.078,.398,z-.515),.042,tan)
  b(h*.144,-.536,z-.097,.152,.429,.113,c)
 b(0,.431,z+.423,.464,.415,.391,c)
 for h in [-1,1]:
  b(h*.206,.705,z+.57,.236,.153,.211,ivory)
  eye(h*.185,.819,z+.621,.102)
  tip((.219*h,.327,z+.653),(.572*h,.122,z+1.018),.155,c)
 tip((0,.849,z+.535),(0,1.083,z+.447),.113,gold)
 if owl:
  gem(0,.545,z+.724,.258,gold,.34)
  for h in [-1,1]:
   b(.332*h,.741,z+.512,.083,.05,.058,gold)
   b(.309*h,.055,z+.335,.183,.156,.357,c,h*.41)
 else:
  for j in [-1,0,1]:tip((.12*j,.236,z+.665),(.21*j,-.23,z+.855),.105,c)
def sheep(t):
 z=.648+.055*sin(t)
 for i in range(12):
  a=i*pi/6;b(.427*sin(a),.512*cos(a),z,.303,.288,.348,white)
 for i in range(7):b(.335*sin(i),.287*cos(i),z+.32,.318,.302,.288,ivory)
 feet(.334,.34,.241,'663854')
 b(0,.645,z+.088,.422,.298,.36,'643753')
 for h in [-1,1]:
  b(h*.443,.624,z+.071,.207,.142,.115,'4f3658',h*.37)
  b(h*.756,.107,z+.568+.114*cos(t+h),.097,.097,.097,white)
 eyes(.159,.88,z+.19,.08);grin(.932,z+.084)
 for j in [-1,0,1]:b(.195*j,.698,z+.4,.166,.162,.183,white)
def snow(x,y,z):
 for j in range(6):
  a=j*pi/3;p=(x+.218*cos(a),y,z+.218*sin(a))
  pipe((x,y,z),p,.024,white);b(*p,.036,.036,.036,ice)
def seal(t,big):
 z=.515+.048*cos(t)
 b(0,-.132,z,.473,.791,.358,'72ace9')
 for h in [-1,1]:
  b(h*.48,.163,.321+.065*sin(t),.279,.207,.105,'bbdfff',h*.44)
  b(.161*h,-.821,z+.179+.102*sin(t),.154,.279,.129,'9dceff',h*.533)
 b(0,.429,z+.139,.514,.468,.471,'a0d4ff')
 b(0,.657,z+.18,.455,.289,.368,white)
 eyes(.206,.833,z+.375,.082);grin(.941,z+.264)
 if big:
  for i in range(4):gem(0,-.606+i*.344,z+.228,.47+i*.059,'328cf8')
  for h in [-1,1]:gem(h*.265,.347,z+.467,.48,'53bdfa',h*.385)
 else:snow(0,.45,z+.777)
def penguin(t):
 z=.64+.04*cos(t);c='303975'
 b(0,0,z,.482,.398,.533,c)
 b(0,.21,z,.429,.294,.443,white)
 b(0,.115,z+.46,.489,.434,.414,c)
 for h in [-1,1]:
  b(h*.185,.419,z+.468,.221,.162,.241,white)
  eye(.156*h,.517,z+.556,.089)
  b(.492*h,0,z+.155,.16,.133,.385,c,h*(.58+.298*sin(t)))
  b(h*.217,.18,.143,.171,.221,.112,'ffa12a')
 tip((0,.556,z+.424),(0,.793,z+.374),.142,gold)
 for j in range(10):b(.393*cos(j*.628),.1+.344*sin(j*.628),z+.758,.133,.141,.132,white)
 snow(0,.15,z+1.04)
def hedgehog(t,big):
 z=.53+.04*sin(t)
 feet(.302,.411,.151,'d68823')
 b(0,-.13,z,.559,.676,.425,'f9ba37')
 for i in range(19):
  a=i*2.4;x=.471*sin(a);y=.385*cos(a)-.14
  tip((x*.65,y,z+.146),(x*1.641,y-.436,z+.605+.124*cos(a)+.082*(i%3)+.09*sin(t)),.161,['164eab','476bef','f6b326'][i%3])
 b(0,.495,z+.121,.441,.403,.392,'ffc844' if big else 'fff0b5')
 b(0,.802,z+.13,.283,.227,.157,ivory)
 b(0,.991,z+.188,.069,.058,.049,dark)
 eyes(.23,.754,z+.288,.083)
 for h in [-1,1]:
  b(.331*h,.431,z+.393,.14,.142,.159,gold)
  if big:
   tip((.324*h,.111,z+.186),(.806*h,.201,z+.344),.223,gold)
   for j in [0,1]:
    x=h*(.55+j*.25);v=z+.906-.205*j+.071*sin(t)
    for a in [0,pi/2]:b(x,-.168,v,.043,.039,.159,'!ffdc21',a)
def storm(t):
 z=.929+.082*cos(t)
 b(0,0,z,.66,.472,.424,'5b5677')
 for i in range(10):
  a=i*pi*.2;b(.61*cos(a),-.094,z+.344*sin(a),.276,.256,.256,'7e739e')
 for h in [-1,1]:
  b(.212*h,.413,z+.125,.076,.06,.165,'!ffdf31',.39*h)
  chain([(.44*h,0,z-.28,.095),(.56*h,0,z-.419,.084),(.38*h,0,z-.461,.075),(.51*h,0,z-.737,.013)],'!ffba19')
 grin(.45,z+.061)
def ember(t,pig):
 c='f9856c' if pig else 'c64328';z=.547+.056*sin(t)
 b(0,-.097,z,.548,.68,.432,c)
 feet(.352,.375,.182,'773434')
 for j in range(3):core(0,-.628+j*.306,z+.284+.095*sin(t+j),'fb4612')
 b(0,.537,z+.223,.495,.439,.392,c)
 for h in [-1,1]:
  tip((h*.311,.4,z+.441),(h*.483,.427,z+.817),.161,c)
  b(h*.335,.75,z+.168,.061,.061,.047,'ffba7d')
 eyes(.199,.847,z+.378,.073)
 if pig:
  b(0,.935,z+.22,.216,.145,.141,'fd6450')
  for h in [-1,1]:b(.097*h,1.047,z+.249,.043,.037,.053,'641d2f')
 else:
  b(0,.847,z+.176,.255,.229,.14,gold)
  chain([(0,-.42,z,.148),(.589,-.781,z,.116),(.868,-.512,z+.25,.08)],c)
  core(.88,-.487,z+.244,'ff4423')
def frog(t):
 z=.518+.044*sin(t)
 b(0,0,z,.629,.596,.471,'4ca34d')
 b(0,.27,z,.477,.438,.433,'ffe5a0')
 for h in [-1,1]:
  b(.514*h,-.11,.34,.301,.411,.26,'5fba49')
  b(.407*h,.482,.24,.122,.278,.175,'43943a')
  for j in [-1,0,1]:b(.417*h+j*.101,.67,.176,.052,.151,.067,'a4d940')
 b(0,.221,z+.344,.573,.482,.39,'58bc54')
 for h in [-1,1]:
  b(.338*h,.503,z+.536,.184,.174,.172,'e1c137')
  eye(.338*h,.592,z+.621,.121)
 grin(.686,z+.467)
 b(0,.015,z+.744,.72,.584,.081,'739e32')
 for j in range(8):b(.362+.161*sin(j*.785),.206+.158*cos(j*.785),z+.884,.093,.088,.166,'ff83a3',sin(j*.785)*.59)
def beetle(t):
 z=.55+.05*sin(t);c='243c94'
 b(0,-.176,z,.53,.671,.441,'~2642ae')
 for h in [-1,1]:
  for j in range(3):
   y=-.52+.42*j
   chain([(h*.34,y,z,.094),(h*.621,y,.356,.088),(h*.689,y+.124,.122,.066)],c)
   tip((h*.69,y+.125,.121),(h*.711,y+.231,.069),.071,gold)
  b(.14*h,-.217,z+.351,.224,.488,.123,'~3356c7')
 b(0,.484,z+.024,.426,.365,.327,c)
 eyes(.231,.748,z+.173,.101,'a32f26')
 chain([(0,.64,z+.234,.135),(0,.91,z+.464,.124),(0,.922,z+.823,.025)],gold)
 gem(0,-.28,z+.421,.28,'~77dfff')
models=[[lava,quartz,lambda t:guard(t,2),scorpion,lambda t:guard(t,4),lambda t:guard(t,5)],
 [lambda t:bird(t,6),sheep,lambda t:bird(t,8),lambda t:seal(t,False),lambda t:seal(t,True),penguin],
 [lambda t:hedgehog(t,False),lambda t:hedgehog(t,True),storm,lambda t:ember(t,False),lambda t:ember(t,True),frog,beetle]][page]
base=add
def add(v,f,c,s=False):
 # Tip the face toward the orthographic camera.
 base([(x*.943,(y*.921-(z-.69)*.389)*.943,(y*.389+(z-.69)*.921)*.943+.69) for x,y,z in v],f,c,s)
for i,fn in enumerate(models):
 for j in range(8):
  t=j*pi/4
  origin=((j-3.5)*3,((i-(rows-1)/2)*3+.451)/.77,0)
  turn=.41+.088*sin(t)
  fn(t)
render()
