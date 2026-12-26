# Render the outdoor kit using the same camera, materials and models as Sonnenruh.
exec(open('model.py').read())
town=open('town.py').read()
exec(town[town.index("wood="):town.index("box(124,127,-.48")])
setup(26,16.25/.77,52,32.5,48,'landscape')
sc.cycles.samples=10
def fir(snow):
 pole(0,0,0,2.7,.17,wood)
 for j in range(4):
  z=.5+.65*j;r=1.21-.19*j
  pole(0,0,z,1.67,r,C(pine),.025,10)
  if snow:pole(0,0,z+.31,1.43,r*.91,'e2f6ff',.02,10)
def crag(colors,r):
 for j in range(6):
  a=j*2.4
  ball(.33*sin(a),.34*cos(a),r*(.32 if j else .5),.44,.45,r*U(.41,.69),C(colors),8,False,0,.22)
def gem(x,y,h):
 pole(x,y,0,h,.18,'~5abfdd',.135,5)
 pole(x,y,h,.22,.14,'!97f5ff',.01,5)
for i in range(40):
 origin=((i%8+.5)*6.5,(i//8*6.5+5.42)/.77,0)
 if i<4:tree(0,0,1,i==2)
 elif i<6:fir(i==5)
 elif i==6:
  pole(0,0,0,2.25,.25,'459f63',.22)
  ball(0,0,2.25,.22,.22,.24,'85c555')
  for a in [-1,1]:
   z=1.13+a*.26;pipe((0,0,z),(a*.58,0,z+.13),.14,'388255')
   pole(.58*a,0,z+.1,.64,.15,'55b56b',.13)
   ball(.58*a,0,z+.78,.15,.15,.14,'8cc753')
  for j in range(6):ball(.11*sin(j),.11*cos(j),2.52,.083,.08,.094,'ff546f')
 elif i in [7,8]:
  pole(0,0,0,2.55,.29,'523f4a',.11)
  for j in range(6):
   a=j*2.4;x,y=cos(a),sin(a);z=1+j*.21
   pipe((0,0,z),(x,y,z+.45),.138,wood,.074)
   pipe((x,y,z+.45),(1.2*x,y,z+1.12),.074,wood,.018)
   if i==8:
    bush(x,y,z+.85,.91,['20694f','318c62','639641'])
    for k in range(5):pole(x+U(-.45,.45),y+.51,U(.28,1.3),1.45,.04,'527c3e')
 elif i in [9,10,11,12]:crag([rocks,['809192','596071','958c86'],['4e3947','76616b','63465a'],['aec9e1','d3ebf8','f5feff']][i-9],.64 if i==9 else 1.5)
 elif i<16:
  if i==15:bush(0,0,.21,.53)
  else:flowers(0,0,.38)
 elif i==16:
  for j in range(18):
   x=U(-.35,.35);y=U(-.35,.35);z=U(.3,.98)
   pipe((x,y,0),(x*1.35,y,z),.025,'81a942',.008)
   if j%3==0:pole(x*1.35,y,z-.24,.26,.056,'9a5533')
 elif i==17:
  for j in range(6):gem(U(-.42,.42),U(-.35,.35),U(.31,1.31))
 elif i==18:
  pole(0,0,0,.17,1.08,'7a6a64',None,16)
  for j in range(14):
   a=2*pi*j/14;box(.8*sin(a),.8*cos(a),.41,.349,.27,.54,C(rocks),0,0,-a)
  pole(0,0,.35,.15,.69,'~38c1d9',None,20)
  for a in [-1,1]:
   pole(a*.76,0,.55,1.26,.092,wood)
   box(0,.39*a,1.98,2.29,1,.14,'ac5335',-.64*a)
  pipe((-1.15,0,2.28),(1.15,0,2.28),.09,wood)
 elif i==19:
  ball(0,-.21,.06,1.37,.66,1.81,'211b32',12)
  for j in range(11):
   a=j*pi/10;ball(1.37*cos(a),.21,1.67*sin(a),.45,.38,.43,C(rocks),8,False,0,.18)
  for a in [-1,1]:gem(a*1.09,.85,.52)
 elif i==20:
  box(0,0,.37,1.13,.77,.71,'a35124')
  for z in [.12,.59,.78]:box(0,0,z,1.21,.83,.09,gold)
  for x in [-.48,.48]:box(x,0,.41,.09,.86,.81,edge)
  box(0,.41,.57,.23,.11,.26,'!ffca56')
 elif i==21:lamp(0,0)
 elif i==22:
  for j in range(5):box(0,.58-j*.3,j*.16,1.64,.35,.24,'989296')
  for a in [-1,1]:gem(.87*a,-.6,1)
 elif i==23:
  for j in range(3):
   a=j*.8;pipe((-.4*cos(a),-.4*sin(a),.08),(.4*cos(a),.4*sin(a),.08),.068,'faf1cd')
   for k in [-1,1]:ball(.4*k*cos(a),.4*k*sin(a),.09,.12,.1,.11,'faf1cd')
 elif i<28:
  house(dict(x=-2.5,y=-4,w=5,h=4,kind=['heal','shop','collector',''][i-24]))
 elif i==28:
  house(dict(x=-2.5,y=-4,w=5,h=4))
  for k in [-1,1]:
   pole(1.72*k,-1,2.75,1.67,.04,gold)
   box(1.72*k+.32,-1,4.14,.64,.05,.51,'ffbe36')
  ball(0,.56,2.59,.32,.11,.32,gold)
 elif i==29:
  for k in range(8):ball(U(-.35,.35),U(-.32,.32),.059,.14,.12,.096,C(rocks),6,False)
 elif i==30:
  for j in range(18):
   x=U(-.4,.4);y=U(-.38,.38);h=U(.09,.32)
   add([(x-.068,y,0),(x+.054,y,0),(x+.09,y-.05,h),(x,y-.07,0),(x,y+.07,0),(x-.04,y,h*.8)],[(0,1,2),(3,4,5)],C(leaf))
 elif i>=32:
  cols=[['677781','848f98','9d938f'],['5c3a49','8f5861','4b4054'],['aec9e1','d3ebf8','f5feff']][(i-32)%3]
  for a in range(5):
   x=U(-.46,.46);y=U(-.35,.35);h=U(.45,1.25) if i<35 else U(.81,1.85)
   ball(x,y,h*.38,U(.39,.64),.52,h*.71,C(cols),8,False,U(-.31,.31),.21)
 else:
  pole(0,0,0,.85,.11,wood);pole(0,0,.8,.1,.13,gold)
  box(0,0,.62,1,.1,.11,wood)
render()
