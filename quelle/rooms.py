# From quelle/: blender -b -P rooms.py -- 0  (0..5)
exec(open('model.py').read())
n=int(sys.argv[-1])
setup(4.5,3,10,10,96,'room'+str(n))
sc.cycles.samples=12
sun.rotation_euler=Vector((.45,.31,-1)).to_track_quat('-Z','Y').to_euler()
sky.inputs[1].default_value=1.05
wood='934825';oak='bc6c38';dark='532e2b';gold='f7bc4c';cream='fff1cc'
color=['b83448','32659f','328f80','b35582','b74829','167158'][n]
light=['f59989','7dbede','89dfaf','f9adc8','ffbd61','83dcac'][n]
def lamp(x,y,z):
 for dz,r in [(0,.25),(.44,.22)]:pole(x,y,z+dz,.09,r,dark)
 pole(x,y,z+.09,.35,.184,'!ffcf65')
 pole(x,y,z+.53,.13,.17,gold,.045)
 bpy.ops.object.light_add(type='POINT',location=(x,-y-.18,z+.32));l=bpy.context.object.data;l.color=(1,.5,.15);l.energy=34;l.shadow_soft_size=.43
def plant(x,y,z=0,r=.8):
 pole(x,y,z,.57*r,.31*r,'b9512a',.43*r)
 pole(x,y,z+.5*r,.12*r,.47*r,oak);pole(x,y,z+.62*r,.02,.4*r,dark)
 for i in range(13):
  a=i*2.4;d=U(.12,.48)*r
  ball(x+d*cos(a),y+d*sin(a),z+r*U(.8,1.3),.24*r,.23*r,r*U(.34,.61),C(['3c9945','77b436','2c7d41','84c349']),8,False,cos(a)*.67)
 for i in range(5):ball(x+.34*r*cos(i*2.4),y+.34*r*sin(i*2.4),z+r*U(1.25,1.65),.15*r,.15*r,.13*r,C([cream,'f56273',gold]),8,False)
def bottle(x,y,z,c):
 ball(x,y,z+.18,.155,.155,.19,c,12)
 pole(x,y,z+.29,.17,.069,c);pole(x,y,z+.43,.09,.078,wood)
 pole(x,y,z+.17,.085,.157,cream);ball(x-.06,y+.125,z+.262,.035,.02,.043,'!fffbe4')
def shelf(x,y,w):
 box(x,y,1.2,w,.58,2.4,dark)
 for h in [-1,1]:box(x+h*(w/2-.085),y+.17,1.23,.16,.74,2.41,oak)
 for j in range(4):
  z=.22+j*.71
  box(x,y+.22,z,w+.14,.9,.13,wood)
  box(x,y+.672,z,.14+w,.04,.055,gold)
  if j==3:break
  for i in range(int((w-.25)/.38)):
   xx=x-w/2+.34+i*.38
   c=C(['c94836','25858c','ebb23e','7db045','7a3d8e','447ab0'])
   if n in [0,1] and j!=1:bottle(xx,y+.45,z+.07,c)
   else:
    h=U(.36,.6);box(xx,y+.43,z+.075+h/2,.32,.38,h,c);box(xx,y+.627,z+.215,.32,.03,.04,cream)
def bed(x,y):
 for i in [-1,1]:
  for j in [-1,1]:
   pole(x+i*.84,y+j*1.12,0,.91,.097,wood);ball(x+i*.84,y+j*1.12,.91,.128,.128,.128,gold)
 box(x,y-1.11,.75,1.64,.18,1.12,oak)
 box(x,y,.4,1.76,2.33,.45,wood);box(x,y,.66,1.65,2.21,.28,cream)
 box(x,y+.36,.79,1.74,1.5,.29,color);box(x,y-.265,.946,1.75,.22,.036,light)
 ball(x,y-.738,.862,.713,.348,.175,'fffbe2',18)
 for h in [-1,1]:box(x,y+.845,.943,1.71,.075,.035,light)
def chest(x,y,w=1.48):
 box(x,y,.51,w,.99,.96,wood)
 for z in [.31,.73]:
  box(x,y+.51,z,w-.19,.06,.36,oak)
  for a in [-1,1]:ball(x+a*w*.25,y+.588,z,.076,.068,.071,gold)
 box(x,y,1,w+.14,1.12,.13,oak)
def crest(x,y,z):
 for r,c in [(.82,dark),(.731,gold),(.67,color)]:
  pipe((x,y,z),(x,y+.09,z),r,c,None,24);y+=.075
 if n==0:
  for w,h in [(.87,.285),(.285,.87)]:box(x,y+.02*w,z,w,.16,h,cream)
 elif n==1:
  box(x,y+.06,z,.64,.09,.64,gold,0,pi/4);box(x,y+.12,z,.36,.065,.36,light,0,pi/4)
 else:
  ball(x,y+.1,z-.15,.32,.09,.23,cream,12)
  for a in [-1,0,1]:ball(x+a*.277,y+.094,z+.172+.108*(1-abs(a)),.11,.075,.137,cream,12)
# Framed wood floor, cutaway walls and the front step
box(4.5,4,-.31,9.32,8.29,.49,dark)
for j in range(16):
 x=0
 while x<8.999:
  w=min(9-x,U(1.65,3.54))
  box(x+w/2,j*.5+.25,-.052,w-.014,.483,.1,C(['c78049','d29253','d59862','d69b60','ca8655'] if n!=2 else ['ac6945','b47346','ac6b44']))
  x+=w
box(4.5,-.05,1.61,9.29,.26,3.27,'ffdc99')
for z in [.145,.9,3.12]:box(4.5,.051,z,9.38,.29,.19,wood)
for x in [0,3.06,5.94,9]:
 box(x,.04,1.64,.205,.41,3.37,wood)
 for z in [.61,2.78]:box(x,.047,z,.249,.46,.081,gold)
for x in [1.55,7.45]:
 box(x,.12,1.93,2.19,.13,1.91,dark)
 box(x,.21,1.93,1.92,.1,1.69,'!ffeaa9')
 for s in [-1,1]:
  box(x+.97*s,.36,1.93,.36,.18,1.93,color)
  box(x+.97*s,.36,1.87,.39,.2,.134,gold)
 for z in [1.095,1.91,2.77]:box(x,.31,z,2.16,.11,.086,wood)
 box(x,.31,1.92,.087,.11,1.74,wood)
for x in [0,9]:
 box(x,4,.335,.25,8.21,.73,wood);box(x,4,.703,.29,8.24,.131,oak)
 for y in [2.4,5.4,7.95]:
  box(x,y,.58,.41,.41,1.17,dark);box(x,y,1.18,.44,.44,.127,gold)
for x in [1.62,7.38]:
 box(x,8,.164,3.42,.25,.42,wood);box(x,8,.41,3.51,.3,.086,oak)
for i in range(3):box(4.5,8.03+i*.297,-.093-i*.146,2.28+i*.132,.36,.164,oak)
for w,d,c,z in [(3.53,5.96,dark,.012),(3.43,5.86,color,.024),(3.17,5.58,gold,.036),(3.04,5.45,color,.048)]:
 box(4.5,4.52,z,w,d,.012,c)
for y in [2.02,6.99]:
 for j in range(-3,4):box(4.5+j*.393,y,.058,.168,.168,.012,light,0,0,pi/4)
for r,c,z in [(1.26,gold,.062),(1.19,color,.073),(1.055,light,.084),(.965,color,.095)]:pole(4.5,4.5,z,.01,r,c,None,48)
for j in range(8):
 a=j*pi/4;box(4.5+.62*cos(a),4.5+.62*sin(a),.111,.31,.31,.01,light,0,0,pi/4+a)
pole(4.5,4.5,.113,.01,.294,gold,None,20)
crest(4.5,.16,2.053)
for x in [3.19,5.81]:lamp(x,.51,1.64)
if n==0:
 for x in [1.49,7.51]:bed(x,1.85)
 chest(1.14,4.39);bottle(1,4.39,1.08,'dd4052');bottle(1.49,4.39,1.08,'24b4a4')
 plant(7.98,5.71,0,1.17);plant(.94,6.68)
elif n==1:
 for x in [1.59,7.41]:shelf(x,.74,2.63)
 for x,y in [(1.13,4.08),(7.81,4.56)]:
  chest(x,y);lamp(x-.35,y,1.084);bottle(x+.28,y,1.08,'47cda6')
 for x in [1.06,7.94]:plant(x,6.74,0,.91)
elif n==5:
 for x in [1.59,4.5,7.41]:
  chest(x,1.65,2.18)
  for a in [-1,1]:
   pole(x+a*.934,1.51,1.06,.87,.054,gold)
   ball(x+a*.934,1.51,1.96,.12,.12,.12,'!ffbb55')
  box(x,1.51,2,2.14,.137,.138,wood)
  for a in [-1,1]:pole(x+a*.44,1.75,1.061,.12,.376,color)
 for x in [1.06,7.94]:plant(x,5.87,0,1.19)
else:
 bed(1.47,1.66);shelf(7.44,.72,2.56)
 chest(3.605,.79,1.63);lamp(3.4,.74,1.07)
 box(1.53,4.43,.46,.54,.54,.91,wood)
 pole(1.53,4.43,.89,.16,1.086,oak,None,16)
 plant(1.29,4.24,1.057,.51);bottle(1.96,4.69,1.057,color)
 plant(7.93,6.46,0,.95)
 if n!=4:chest(1.1,6.51)
 if n!=3:
  box(7.95,3.74,.81,1.42,1.35,1.64,'494052')
  box(7.95,4.434,.78,1.08,.076,.91,dark)
  for i in range(5):ball(7.57+i*.19,4.51,.62,.14,.12,U(.2,.41),'!ff7725',8,False)
  pole(7.95,3.74,1.63,1.28,.306,'4f4553')
  for z in [1.61,2.82]:pole(7.95,3.74,z,.14,.48,gold)
 else:plant(7.94,4.01,0,1.05)
render()
