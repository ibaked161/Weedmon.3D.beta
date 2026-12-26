# Render at the same camera angle as landscape.py. Ground anchors are at (96,120).
exec(open('model.py').read())
setup(8,4/.77,16,8,96,'treasure')
sc.cycles.samples=18
sky.inputs[1].default_value=1.12
gold='ffaf21';brass='bf641b';dark='51282d';wood='ab4120'
def pos(i):
 global origin
 origin=(1+2*(i%8),(2*(i//8)+1.25)/.77,0)
def gem(x,y,z,c):
 pole(x,y,z,.1,.041,c,.113,6)
 pole(x,y,z+.1,.098,.113,c,.046,6)
def bush(v):
 for j in range(7):
  a=j*pi/3;x=.31*cos(a);y=.30*sin(a)
  if j==6:x=y=0
  z=.22+U(0,.14)
  pole(x*.72,y*.72,0,z,.038,'713b26')
  ball(x,y,z,.27,.25,.246,C(['23632c','338333','5d9c26']),10,False,0,.066)
  for k in range(4):
   u=k*pi/2
   ball(x+.11*cos(u),y+.11*sin(u),z+.17,.11,.14,.216,C(['95c526','d4e641','80be32','48a12b']),8,False,cos(u)*.93)
  if j%2==v%2:
   for dx in [-.05,.05]:ball(x+dx,y+.17,z+.23,.073,.073,.083,'f44327',10)
def rock(v):
 for x,y,z,w in [(-.29,.17,.22,.314),(.33,.077,.19,.276),(0,-.071,.367,.508)]:
  ball(x,y,z,w,w*.88,w*.928,C(['79728e','685e78','77667a']),8,False,.14,.123)
 for j in range(3):
  a=j*2.15+.46*v
  for i in range(4):
   x=(.064+.102*i)*cos(a);y=(.064+.102*i)*sin(a)
   pipe((x,y,.84-.038*i*i),(x+.128*cos(a+.54*(-1)**i),y+.139*sin(a),.84-.038*(i+1)**2),.031,'!ffae40',.016,6)
 for j in range(5):ball(.468*cos(j*1.35),.432*sin(j*1.35),.076,.12,.118,.123,'ae97a1',7,False)
def thorns(v):
 for j in range(4):
  a=j*pi/2+v*.54
  last=(.24*cos(a),.24*sin(a),.02)
  for k in range(9):
   u=k/8;r=.31+.16*sin(pi*u);b=a+u*2.7
   p=(r*cos(b),r*sin(b),.105+.636*u)
   pipe(last,p,.093-.044*u,'6d2242' if j%2 else '4e2346',.087-.04*u,8)
   ball(*p,.083-.03*u,.084-.03*u,.085-.03*u,'a12846',8,False)
   if k%2==1:pipe(p,(p[0]+.152*cos(b),p[1]+.147*sin(b),p[2]+.172),.074,'fa6241',.002,6)
   last=p
  pipe(last,(p[0]*.63,p[1]*.63,.93),.056,'ff9c25',.003,6)
for i,fn in enumerate([bush,rock,thorns]):
 for j in range(4):pos(i*8+j);fn(j)
def chest(opened):
 for k in range(3):
  box(0,.02,.1+k*.115,1.08,.72,.11,wood)
 box(0,0,.39,1.14,.77,.081,gold)
 box(0,0,.06,1.12,.76,.092,brass)
 for x in [-.443,.443]:
  box(x,0,.231,.094,.788,.386,gold)
  for h in [.146,.318]:ball(x,.409,h,.033,.02,.033,brass)
 box(0,.413,.321,.241,.077,.193,brass)
 ball(0,.465,.355,.055,.034,.051,dark)
 if opened:
  box(0,0,.433,1,.62,.01,'281327')
  box(0,-.34,.687,1.117,.12,.516,wood,-.21)
  box(0,-.28,.678,.917,.053,.364,dark,-.21)
  for x in [-.465,.465]:box(x,-.34,.686,.075,.148,.526,gold,-.21)
  box(0,-.388,.935,1.143,.165,.062,gold,-.21)
 else:
  for i in range(9):
   a=pi*i/8
   box(0,.33*cos(a),.431+.326*sin(a),1.046,.139,.108,wood if i%2 else '82331d',-a)
  for x in [-.444,.444]:
   for i in range(11):
    a=pi*i/10
    box(x,.372*cos(a),.426+.356*sin(a),.119,.09,.133,gold,-a)
   ball(x,0,.415,.088,.32,.318,wood)
  box(0,.346,.486,.219,.15,.123,gold)
  gem(0,0,.755,'~16d6bd')
for j in range(2):pos(4+j);chest(j)
for j in range(7):
 pos(24+j)
 if j<2:
  for i in range(3):
   pole(0,0,.04+i*.11,.101,.48,'ec8c1a',None,24)
   pole(0,0,.108+i*.11,.05,.488,'ffdd42',None,24)
  pole(0,0,.393,.04,.389,gold,None,24)
  pole(0,0,.431,.046,.091,'fff48a',None,24)
  for i in range(5):box(.125*sin(i*pi*.4),.125*cos(i*pi*.4),.433,.154,.289,.067,'fff48a',0,0,-i*pi*.4)
 elif j in [2,3]:
  ball(0,0,.48,.433,.413,.428,'~2b95ea' if j==2 else '~9355ec',16,False)
  for k in range(6):
   a=k*pi/3
   ball(.251*cos(a),.251*sin(a),.795,.104,.104,.066,'fff4ae' if j==2 else 'ffb133')
  gem(0,0,.816,'!92ebff')
 elif j==4:
  ball(0,0,.4,.394,.387,.374,'~f32461',18)
  pole(0,0,.578,.389,.166,'77ebbd')
  pole(0,0,.817,.085,.244,gold);pole(0,0,.915,.137,.148,'a16339')
  for angle in [0,pi/2]:box(0,.393,.484,.107,.079,.397,'fff0cd',0,angle)
 elif j==5:
  for h in [-1,1]:
   pipe((0,0,.56),(0,0,.56+h*.46),.38,'~10e98c',.015,5)
  for a in range(4):ball(.376*sin(a*pi/2),.376*cos(a*pi/2),.56,.067,.067,.077,gold)
 else:
  for i in range(5):
   a=i*pi*.4;pipe((0,0,.44),(.58*sin(a),.58*cos(a),.44),.239,'ffb323',.038,10)
  ball(0,0,.469,.246,.246,.222,'ffdc40',16)
  gem(0,0,.617,'!fffbe4')
pos(31)
pole(0,0,.21,.211,.49,'ba5a24',None,22)
pole(0,0,.316,.145,.487,'f4b545',None,22)
for i in range(7):ball(.378*sin(i*.898),.378*cos(i*.898),.46,.052,.052,.036,'732e26')
for h in [-1,1]:
 ball(.089*h,-.071,.481,.132,.134,.061,'ef4370',16)
 pipe((.059*h,-.044,.48),(0,.184,.48),.131,'ef4370',.037,12)
render()
