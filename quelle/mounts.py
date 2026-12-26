# Render a complete moving rider and partner in the same pass for correct occlusion.
# blender -b -P mounts.py -- 0  (0..6)
exec(open('model.py').read())
kind=int(sys.argv[-1])
actors=open('actors.py').read()
exec(actors[actors.index('def pos('):actors.index('def fox(')])
styles=[None]
for hair,shirt,trim,hat in [('a54829','078779','ffb62e',None),('32243a','324196','58e8da','263177'),('432749','4243a5','75f3e5',None)]:
 styles.append(dict(hair=hair,shirt=shirt,trim=trim,pants='322c49',skin='f6b985',hat=hat,ponytail=not hat))
# Use separate namespaces so each model keeps its own face, eye and fur helpers.
modelCode=open('mons.py').read()
evoCode=open('evolutions.py').read()
rivalCode=open('rivals.py').read()
mon=dict(globals(),add=base_add)
exec(modelCode[modelCode.index("black="):modelCode.index("def blubbi")],mon)
exec(rivalCode[rivalCode.index("white="):rivalCode.index('models=')],mon)
evo=dict(globals(),add=base_add)
exec(evoCode[evoCode.index('black='):evoCode.index('def queen(')],evo)
setup(0,0,40,60,36,'mount'+str(kind))
cam.data.ortho_scale=60
sc.cycles.samples=10
sun.rotation_euler=Vector((.65,.5,-1)).to_track_quat('-Z','Y').to_euler()
sky.inputs[1].default_value=1.2
rider_add=add
def rider_mesh(v,f,c,s=False):
 # Translate the seated pelvis to the saddle after applying actor proportions.
 raw([(x*.92,seatY+y*.92+.066*max(0,z-.9),seatZ+(z-.65)*.91) for x,y,z in v],f,c,s)
base_add=rider_mesh
raw=mon['add']
def body(v,f,c,s=False):
 out=[]
 for x,y,z in v:
  if kind in (1,2) and z<.55 and abs(x)>.18:
   # Diagonal pairs in a trot with a planted stance phase.
   stride=t+(pi if x*y<0 else 0)
   w=max(0,1-z/.55)
   y+=.235*w*sin(stride);z+=w*.146*max(0,cos(stride))
  if kind in (3,4) and y<0:
   x-=.147*sin(t-y*2)*y
  if kind==5:
   x*=1.23;z+=.29*sin(t)*max(0,abs(x)-.54)
  if kind==6 and abs(x)>.5 and z<.7:
   z+=.19*sin(t)*(.7-z)
  out.append((x*scale,y*scale,z*scale+baseZ))
 raw(out,f,c,s)
mon['add']=evo['add']=body
geometry=open('model.py').read()
for ns in (mon,evo):exec(geometry[geometry.index('def box('):geometry.index('def render(')],ns)
def seat(v,f,c,s=False):
 if pose and pose[0] is None:
  pts=[]
  for x,y,z in v:
   # Knees forward, feet splayed around the flank. Keep the torso upright.
   if leg and z<.68:
    q=min(1,max(0,(.67-z)/.41))
    x+=(.35 if x>0 else -.35)*q
    y+=.22*q;z+=.086*q
   pts.append((x,y,z))
  v=pts
 rider_add(v,f,c,s)
add=seat
# Delimit the leg meshes in the shared character function.
source=actors[actors.index('def character('):actors.index('def fox(')]
source=source.replace('global pose','global pose,leg\n leg=True').replace(' z=.83+bob',' leg=False\n z=.83+bob')
source=source.replace('palm=(h*.447,.049+k*.306,z-.219+abs(k)*.1)','palm=(h*.35,.363,z-.156)')
exec(source)
def render_pair():
 global leg
 if kind==0:evo['hain'](t,True)
 elif kind==1:mon['dragon'](t)
 elif kind==2:mon['guard'](t,4)
 elif kind==3:evo['water'](t)
 elif kind==4:mon['seal'](t,True)
 elif kind==5:mon['bird'](t,6)
 else:
  mon['dragon'](t)
  # Extended flame wings with articulated leading edges.
  for h in [-1,1]:
   for i in range(6):
    x=.58+.18*i
    mon['b'](h*x,-.23+.065*i,1.02+.36*sin(t)*x,.182,.584-.049*i,.112,'eb5220',h*.31)
    mon['b'](h*x,-.631+.109*i,1.00+.36*sin(t)*x,.148,.237,.091,'ffb226',h*.31)
   mon['pipe']((.38*h,.19,1),(h*1.52,.411,1.093+.54*sin(t)),.117,'aa2c26',.048)
 mon['b'](0,-.214,baseSeat,.45,.32,.14,'652d28')
 mon['b'](0,-.224,baseSeat+.058,.395,.292,.112,'ed9d39')
 character(.27*sin(t),styles[look])
for i in range(12):
 look=i//3;turn=[0,-pi/2,pi][i%3]
 for j in range(8):
  t=j*pi/4
  scale=[1.33,1.36,1.19,1.25,1.41,1.26,1.26][kind]
  baseZ=[0,.092*abs(sin(t)),.087*abs(sin(t)),-.196,-.18,-.226,.07][kind]
  baseSeat=[.96+.046*abs(sin(t)),.99,.99+.052*sin(t),.928,.822+.048*cos(t),1.277+.085*cos(t),1.018][kind]
  seatZ=baseZ+scale*(baseSeat+.055)
  seatY=-.214*scale
  origin=((j-3.5)*5,((i-5.5)*5+.96)/.77,0)
  mon.update(origin=origin,turn=turn);evo.update(origin=origin,turn=turn)
  render_pair()
render()
