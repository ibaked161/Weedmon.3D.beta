# Render from quelle/ with blender -b -P mons.py. Each row is an eight-pose loop.
exec(open('model.py').read())
setup(0,0,24,18,80,'mons')
sc.cycles.samples=14
sun.rotation_euler=Vector((.65,.5,-1)).to_track_quat('-Z','Y').to_euler()
sky.inputs[1].default_value=1.18
black='1f142c';ivory='fff1cc';gold='ffb924';red='bd2b1f';mint='94db96'
def b(x,y,z,w,d,h,c,r=0,n=16):
 ball(x,y,z,w,d,h,c,n,True,r)
def eye(x,y,z,r,c='382136'):
 b(x,y,z,r,r*.79,r*1.16,'~'+c)
 b(x-r*.2,y+r*.49,z+r*.88,r*.34,r*.3,r*.31,'!fffbe7',n=10)
def chain(points,c):
 for (x,y,z,r),(a,d,e,s) in zip(points,points[1:]):
  pipe((x,y,z),(a,d,e),r,c,s,12)
  b(x,y,z,r,r,r,c,n=12)
def grin(y,z):
 b(0,y,z,.117,.077,.098,'4b1831')
 b(0,y+.045,z-.016,.077,.043,.039,'ff8392')
def sprout(x,y,z,s=1):
 for h in [-1,1]:
  b(x+s*h*.13,y,z+.13*s,.105*s,.073*s,.24*s,'72ac24' if h<0 else 'bee342',h*.92)
def dragon(t):
 a=sin(t);f=.06*a
 chain([(0,-.24,.46,.255),(.44,-.58,.44,.183),(.78,-.52,.59,.133),(.89,-.34,.93+f,.093),(.82,-.26,1.28+f,.045)],red)
 for dx in [-1,0,1]:
  b(.84+dx*.117,-.28,1.34+f,.135,.13,.36+dx*f,'!ff5415',dx*.38+.18*cos(t))
 b(.85,-.16,1.34+f,.143,.137,.24,'!ffb312',.25*cos(t))
 b(.82,-.08,1.32+f,.088,.1,.152,'!fff664')
 b(0,-.06,.59,.431,.68,.432,red)
 b(0,.27,.54,.35,.406,.35,'ffc561')
 for i in range(4):
  y=-.59+i*.235;z=.85+i*.09
  pipe((0,y,z),(0,y-.25,z+.38+f),.135,'!ff8e14',.005)
 for h in [-1,1]:
  for side in [-1,1]:
   x=h*(.375 if side==1 else .432);y=side*.37
   b(x,y,.345,.19,.238,.314,'a12c27',-.25*h)
   b(x,y+.086,.161,.194,.23,.145,'5c2530')
   for k in [-1,0,1]:
    pipe((x+.094*k,y+.22,.15),(x+.11*k,y+.36,.062),.056,ivory,.009)
  for k in range(3):
   pipe((.31*h,.37-k*.16,.89),((.64+.052*k)*h,.18-k*.21,1.23+f),.145,'f76b21',.004)
 z=1.04+f
 b(0,.43,z,.495,.414,.436,'e33718',n=24)
 for h in [-1,1]:
  chain([(.32*h,.32,z+.227,.13),(.449*h,.1,z+.41,.086),(.54*h,-.09,z+.68,.004)],gold)
  b(.25*h,.747,z+.157,.132,.093,.149,black)
  eye(.25*h,.784,z+.186,.086,'ff9205')
  b(.246*h,.733,z+.313,.236,.123,.078,'b0261b',-.41*h)
 b(0,.85,z-.055,.304,.26,.14,'ffb74c')
 b(0,.86,z+.057,.29,.26,.126,'e74a1c')
 for h in [-1,1]:
  b(.125*h,1.04,z+.14,.04,.05,.034,'59252c')
  pole(.214*h,.997,z-.125,.155,.006,ivory,.052)
 pipe((0,.47,z+.35),(0,.1,z+.777+f),.156,'!ff8617',.008)
def blubbi(t):
 a=.09*sin(t);z=.94+a*.46;ice='8ae8ff';blue='277ce5'
 chain([(0,-.28,.38,.26),(.45,-.58,.44,.182),(.72,-.53,.61,.138),(.85,-.38,.938+a,.079)],blue)
 for x,y,h,r in [(.85,-.38,1.14+a,.27),(.51,-.47,1.48-a,.098),(.97,-.15,1.72+a,.084)]:
  b(x,y,h,r,r,r,'~52cbff',n=20)
  b(x-.34*r,y+.45*r,h+.8*r,.275*r,.24*r,.24*r,'!d7ffff')
 b(0,-.076,.465,.472,.654,.42,blue)
 b(0,.291,.5,.38,.39,.39,ivory)
 for h in [-1,1]:
  for j in [-1,1]:
   b(.345*h,.354*j,.174,.164,.272,.158,blue,-h*.23)
  for k in range(3):
   b(h*.42,-.22+.16*k,.57,.047,.061,.084,ice)
  for i in range(3):
   b(h*.55,.255,z+.07+i*.095,.098,.108,.352,ice if i==1 else '239dd4',h*(1.85-.47*i+a))
 b(0,.41,z,.525,.46,.461,blue,n=24)
 b(0,.718,z-.012,.39,.259,.289,ivory)
 for h in [-1,1]:
  eye(.238*h,.78,z+.17,.101)
  b(h*.37,.744,z+.097,.075,.042,.044,'ff938d')
 grin(.951,z+.054)
 b(0,.93,z+.181,.084,.057,.058,black)
def bee(t):
 a=sin(t);z=1.01+.095*cos(t);brown='51212a'
 for k in range(5):
  b(0,-.64+.18*k,z-.14,.314+.044*k,.265,.334+.046*k,brown if k%2==0 else gold)
 for h in [-1,1]:
  for i in range(3):
   b(h*.275,-.43+i*.31,z-.502,.091,.109,.183,brown,h*.44)
  for k in range(2):
   r=1.24+.38*a-.44*k
   x=h*(.24+.403*sin(r));y=-.12-.29*k;v=z+.23+.41*cos(r)
   b(x,y,v,.206,.166,.569,'~91daef',h*r)
   b(x,y+.043,v+.053,.17,.149,.518,'~f8feff',h*r)
 for i in range(12):
  u=i*pi/6;b(.461*cos(u),.23,z+.45*sin(u),.15,.202,.169,'ffe597')
 b(0,.437,z+.03,.493,.478,.47,gold,n=24)
 for h in [-1,1]:
  chain([(.2*h,.435,z+.4,.047),(.334*h,.465,z+.706,.04),(.492*h,.59,z+.801+.05*a,.034)],brown)
  b(.492*h,.59,z+.801+.05*a,.123,.132,.132,'ffa40d')
  eye(.241*h,.813,z+.217,.099)
  b(h*.329,.78,z+.1,.071,.045,.047,'ff7b37')
 grin(.897,z+.14)
def shroom(t):
 a=sin(t);z=.88+.046*cos(t)
 for h in [-1,1]:
  b(h*.18,.026,.188,.18,.234,.192,'d38d5e')
  for i in range(3):
   b(h*(.5+.044*i),.21-.194*i,.537+.035*h*a,.144,.123,.324,'73a42e' if i!=1 else 'adce33',h*(.86+.25*a))
 b(0,0,.444,.357,.283,.317,'ffe2a1')
 for i in range(8):
  b(.32*cos(i*pi/4),.266*sin(i*pi/4),.679,.144,.123,.146,'619727')
 b(0,.16,z,.478,.417,.401,ivory,n=24)
 for h in [-1,1]:
  eye(h*.215,.517,z+.047,.087)
  b(h*.32,.456,z-.021,.076,.059,.048,'fa8567')
 grin(.547,z-.03)
 # Tilt the entire cap away from the face, including its spots.
 global origin
 old=origin;origin=(old[0],old[1],old[2]+z+.333)
 global add
 original=add
 def tilt(v,f,c,s=False):
  p=.58
  original([(x,y*cos(p)-h*sin(p),y*sin(p)+h*cos(p)) for x,y,h in v],f,c,s)
 add=tilt
 b(0,0,0,.844,.77,.191,'edaf75',.103*a,28)
 b(0,0,.158,.895,.807,.454,'e3365d',.103*a,32)
 for i in range(7):
  u=2*pi*i/7;x=.65*cos(u);y=.58*sin(u)
  b(x,y,.456-.06*x*a,.145,.145,.08,'ffe1a3')
 b(0,0,.595,.212,.211,.05,ivory)
 add=original;origin=old
def rock(t):
 a=.045*sin(t);stone='605670';moss='6e9a29'
 for h in [-1,1]:
  for j in [-1,1]:
   x=h*.522;y=j*.38
   ball(x,y,.278,.244,.261,.31,stone,10,False)
   for k in [-1,0,1]:
    pole(x+k*.113,y+.21,.06,.154,.073,ivory,.025)
 ball(0,-.09,.629+a,.812,.755,.66,'827788',14,False)
 for i in range(10):
  x=cos(i*pi/5);y=sin(i*pi/5)
  ball(.615*x,.57*y-.09,.89+a,.236,.225,.245,moss if i%2 else '99bd3b',10,False)
  if i%2==0:ball(.47*x,.46*y-.09,1.09+a,.225,.216,.188,'a49997',9,False)
 b(0,-.1,1.169+a,.422,.434,.212,moss)
 sprout(.025,-.09,1.35+a,1.26)
 ball(0,.591,.615+a,.487,.427,.407,stone,14,False)
 ball(0,.829,.56+a,.347,.236,.184,'91828b',12,False)
 for h in [-1,1]:
  eye(h*.243,.903,.765+a,.102,'ffac15')
  ball(h*.235,.806,.899+a,.244,.145,.089,'827482',10,False,-h*.37)
 pipe((0,.808,.871+a),(0,1.035,1.214+a),.123,ivory,.012,7,False)
def rabbit(t):
 a=sin(t);z=.895+.05*a
 for k in range(5):b(.388+.112*cos(k*1.257),-.586,.622+.129*sin(k*1.257)+.053*a,.167,.172,.181,ivory)
 b(0,-.103,.484,.413,.591,.41,mint)
 for h in [-1,1]:
  b(h*.349,-.25,.344,.189,.27,.276,mint)
  b(h*.291,-.158,.148,.169,.294,.13,ivory)
  b(h*.196,.316,.242,.116,.184,.221,ivory)
  for k in range(3):
   b(h*.386,.036-.12*k,.579,.108,.094,.249,'87bd52' if k!=1 else 'ddf789',h*(1.59-.36*k))
  r=h*(.544+.154*a)
  x=h*.221+.512*sin(r)
  b(x,.181,z+.727,.174,.133,.646,ivory,r,22)
  b(x,.265,z+.749,.114,.091,.558,'ff89a7',r,22)
 for i in range(8):b(.333*cos(i*pi/4),.318+.291*sin(i*pi/4),.627,.133,.163,.159,ivory)
 b(0,.369,z,.464,.42,.41,mint,n=24)
 b(0,.676,z-.023,.341,.192,.218,ivory)
 for h in [-1,1]:
  eye(.218*h,.73,z+.149,.089,'772954')
  b(.319*h,.668,z+.076,.066,.047,.042,'ff99a4')
 grin(.85,z+.016)
 b(0,.846,z+.122,.052,.04,.036,'8c4744')
 sprout(0,.483,z+.372,.707)
for i,fn in enumerate([dragon,blubbi,bee,shroom,rock,rabbit]):
 for j in range(8):
  t=j*pi/4
  origin=((j-3.5)*3,((i-2.5)*3+.69)/.77,0)
  turn=[.54,.48,.41,.19,.42,.39][i]+sin(t)*.077
  fn(t)
render()
