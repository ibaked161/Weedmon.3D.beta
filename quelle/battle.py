# From quelle: blender -b -P battle.py -- meadow
# magick /tmp/battle-meadow.png -quality 87 ../battle-meadow.webp
exec(open('model.py').read())
kind=sys.argv[-1]
snow=kind=='snow'
shore=kind=='shore'
sand=kind=='dunes'
cave=kind=='crystal'
gym=kind=='stadium'
angle=acos(.405)
cam.rotation_euler=(angle,0,0)
setup(0,0,12,10,80,'battle-'+kind)
sc.cycles.samples=12
grass='bfe7ff' if snow else 'f0b462' if sand else '91c54a'
rock='5b7499' if snow else 'a35e45' if sand else '777f75'
leaves=['43ab63','659e31','9ec72d','298655']
def column(x,y,z,r,profile,n=48):
 for dz,dr,c in profile:
  pipe((x,y,z),(x,y,z+dz),r,c,dr,n,False)
  z+=dz;r=dr

def fir(x,y,z,h):
 pole(x,y,z,h*.78,h*.07,'573535')
 for j in range(3):
  b=z+h*(.18+j*.21);r=(.31-j*.056)*h
  pole(x,y,b,h*.45,r,['16605c','188167','46a367'][j],.01,9)
  if snow:pole(x,y,b+h*.05,h*.43,r*.97,'edfaff',.01,9)
def tuft(x,y,z):
 for j in range(5):
  a=j*2.4;h=U(.12,.32)
  pipe((x,y,z),(x+cos(a)*.16,y+sin(a)*.13,z+h),.05,C(leaves),.002,4)
def crystal(x,y,h):
 for j in range(5):
  a=2.4*j;dx=cos(a)*.45;dy=sin(a)*.45;l=h*(1 if not j else U(.23,.77))
  p=(x+dx,y+dy,-.4);q=(x+dx*1.6,y+dy*1.6,l*.76)
  pipe(p,q,l*.16,C(['633dda','a047dd','365dd1']),l*.14,5,False)
  pipe(q,(x+dx*1.75,y+dy*1.75,l),l*.14,'!ad7bff',0,5,False)
 bpy.ops.object.light_add(type='POINT',location=(x,-y-1,h*.52))
 l=bpy.context.object.data;l.color=(.28,.11,1);l.energy=110;l.shadow_soft_size=.9
if cave or gym:
 sun.data.energy=1.9 if cave else 2.8
 sky.inputs[0].default_value=(.24,.27,.54,1)
 base='293456' if cave else '526287'
 box(0,-8,2,19,1,16,'16233f')
 for i in range(-6,7):
  for j in range(-6,10):
   box(1.45*i,1.45*j,-.5,1.44,1.44,.5,C([base,base,'313d5d']))
 if gym:
  for i in range(-3,4):
   x=i*2.36
   for j in range(5):box(x,-4-j*.57,.21*j-.21,2.35,.61,.55,'5d78a3')
   column(x,-5.7,0,.62,[(.9,.62,'9badbd'),(.16,.42,'efb15d'),(5,.36,'ddeafa')],12)
   for z in [1.32,3.8]:pole(x,-5.7,z,.12,.43,'ffc95c')
   x+=1.18
   box(x,-5.55,2.9,1.48,.06,3.1,'ac2440')
   box(x,-5.5,1.75,.54,.07,.54,'!ffbe50',ry=pi/4)
   for k in [-1,1]:box(x+k*.66,-5.49,2.9,.07,.05,3.1,'ffb740')
  for i in range(-6,7):
   for j in range(2):
    box(i*1.45,3.8+j*.27,-.247,1.45,.055,.01,'e8a947')
   box(i*1.45,3.94,-.235,.16,.16,.02,'!ffdd7d',rz=pi/4)
 else:
  for i in range(35):
   x=U(-7,7);y=U(-7,-3)
   pole(x,y,-1,U(2,7),U(.6,1.4),C(['2e2955','283765','17193a']),.5,6)
  for x,y,h in [(-4,-2,3.1),(-1,-3,2.2),(1,-4,2.8),(5,-1,2.6),(-5.9,4,1.9),(5.8,7,2.2)]:crystal(x,y,h)
else:
 # Transparent horizon, lit separately at dusk.
 for j in range(19):
  x=U(-8,8);y=U(-8,-6.8)
  ball(x,y,-.92,2.6,1.8,U(1.2,2.05),'63abaf' if not sand else 'db8051',10,jit=.13)
 box(0,4 if shore else -1,-.77,27,25 if shore else 15,.8,'~36b8cd' if not sand else grass)
 if not sand:
  for j in range(140):
   box(U(-6,6),U(-6,5),-.36,U(.09,.65),.034,.01,C(['86f9ef','70ddec','!c8ffff']))
 for x in range(-7,8,2):
  ball(x,-5,-.69,2,1.5,.9,grass,14)
  if not sand:fir(x,-5,0,U(1.2,2.35))
 if not shore:box(0,7,-.66,22,18,.84,grass)
 for side in [-1,1]:
  for j in range(18):
   x=side*U(4.95,6.6);y=U(-3,13);r=U(.22,.96)
   ball(x,y,-.26,r,r,r,rock,8,False,jit=.23)
   if snow:ball(x,y,r*.54-.26,r*.85,r*.9,r*.55,grass,10)
   elif not sand and (not shore or y<2):ball(x,y,.14,r,r,r,C(leaves),10,jit=.14)
  if sand:
   for j in range(6):
    x=side*U(4.6,6.6);y=U(-3,2)
    column(x,y,-.4,.74,[(U(1.2,2.7),.55,rock),(.22,.61,'e29753'),(.21,.57,rock)],7)
  else:
   fir(5.85*side,-.66,-.3,4.7)
   fir(4.58*side,-2,-.26,3.25)
   fir(6.39*side,7,0,3.23)
 for j in range(350):
  x,y=U(-6,6),U(-1.95,13)
  if hypot(x-2.64,y+.25)<2.57 or hypot(x+2.88,y-8.4)<2.92:continue
  if shore:continue
  if snow or sand or j%3:
   ball(x,y,-.242,U(.04,.18),.08,.015,'fffaff' if snow else 'ffcd75' if sand else 'c8df51',6)
  else:
   tuft(x,y,-.25)
   if j%2:ball(x,y,.015,.1,.1,.09,C(['fff9dd','ffb027','ff5583']),8)
# Ground anchors at 72%/49% and 26%/84% of the battle view.
for x,y,r in [(2.64,-.25,2.56),(-2.88,8.4,2.9)]:
 edge='!6cdcff' if gym else '!c390ff' if cave else 'ffdf95' if sand else 'efffcc' if not snow else 'ffffff'
 rim='dc993a' if gym else '49326f' if cave else 'af7234' if sand else '6684a9' if snow else '5d8838'
 top='8394ad' if gym else '676494' if cave else 'f8cf87' if sand else 'dfedff' if snow else 'b2db66'
 column(x,y,-.53,r-.13,[(.29,r,'424858' if gym or cave else rock),(.12,r,rim),(.09,r-.085,top),(.024,r-.23,top),(.012,r-.29,edge),(.014,r-.33,top)])
 for j in range(32):
  a=j*pi/16
  if gym or cave:
   box(x+(r-.5)*cos(a),y+(r-.5)*sin(a),.024,.12,.12,.012,edge if j%4==0 else rim,rz=a+pi/4)
  else:
   xx=x+(r+.07)*cos(a);yy=y+(r+.07)*sin(a)
   if not shore and not snow and not sand and j%2:tuft(xx,yy,-.24)
   if j%3==0:ball(xx,yy,-.23,.23,.17,.14,rock,8,False,jit=.17)
render()
