# Render the arena or the eight leaders with the original projection.
import sys
if '--leaders' in sys.argv:
 exec(open('model.py').read())
 actors=open('actors.py').read()
 exec(actors[actors.index('def pos('):actors.index('def fox(')])
 setup(0,0,24,3,80,'leaders')
 sc.cycles.samples=16
 sky.inputs[1].default_value=1.28
 for j in range(8):
  origin=((j-3.5)*3,.69/.77,0)
  style=dict(skin=['e7ab73','bf8256','e6a988','d49362','ad683a','ecb589','f3bd9e','c38967'][j],hair=['683c27','e19755','462e68','2f2536','241d29','893f27','e4e6f4','40342c'][j],shirt=['308459','b62e26','5273b0','794229','b05e26','328b9d','257b93','583985'][j],pants='171931',trim='ffc145',ponytail=j%2==0,beard=j in [3,7])
  if j==1 or j==5:style['hat']=style['shirt']
  character(0,style)
  for a in [-1,1]:
   ball(a*.332,.076,1.31,.168,.184,.076,'ffbe48',12)
   if j%2==0:ball(a*.33,.164,1.691,.043,.039,.063,'ffcd64')
  if j%2==0:
   for a in [-1,0,1]:
    box(.107*a,.279,2.053-.039*abs(a),.143,.051,.143,'ffc140',0,.785)
   ball(0,.325,2.063,.059,.046,.069,'~13c5bf')
 render()
else:
 exec(open('model.py').read())
 setup(4.5,3,10,10,96,'room6')
 sc.cycles.samples=18
 sun.rotation_euler=Vector((.4,.46,-1)).to_track_quat('-Z','Y').to_euler()
 sun.data.energy=3.35
 sky.inputs[1].default_value=.82
 slate='26374b';deep='17253a';gold='f4ae35';pale='ffe492';pool='157378';ivory='fff1c8'
 def disc(x,y,z,r,c):pole(x,y,z,.014,r,c,None,64)
 def lamp(x,y,z):
  pole(x,y,z,.23,.25,gold,.42,12);pole(x,y,z+.23,.091,.45,slate,None,12)
  for k in range(5):
   a=k*1.257;ball(x+.16*cos(a),y+.16*sin(a),z+.53,.135,.134,.31,'!ff8217',8,False,cos(a)*.35)
  ball(x,y,z+.62,.172,.181,.424,'!ffef65',10,False)
  bpy.ops.object.light_add(type='POINT',location=(x,-y,z+.77))
  lt=bpy.context.object.data;lt.color=(1,.38,.089);lt.energy=67;lt.shadow_soft_size=.51
 box(4.5,4,-.314,9.33,8.29,.49,slate)
 for x in range(9):
  for y in range(8):box(x+.5,y+.5,-.05,.986,.984,.1,C(['465373','4c5a77','455870','385268']))
 for x in [0,9]:
  box(x,4,.265,.27,8.28,.61,deep);box(x,4,.594,.295,8.28,.09,gold)
 for x in [1.62,7.38]:
  box(x,8,.164,3.43,.25,.42,deep);box(x,8,.411,3.52,.3,.087,gold)
 for j in range(3):box(4.5,8.03+j*.297,-.093-j*.146,2.28+j*.132,.36,.164,'c18851')
 box(4.5,0,1.59,9.34,.38,3.28,deep)
 for z in [.26,2.94,3.22]:box(4.5,.17,z,9.38,.26,.115,gold)
 for x in [.12,2.93,6.07,8.88]:
  pole(x,.162,0,3.46,.32,slate,.271,8)
  for z in [.45,2.83,3.16]:pole(x,.16,z,.167,.351,gold,None,8)
 for x,c in [(1.51,'c23b49'),(7.49,'168ba3')]:
  box(x,.34,1.996,1.615,.127,2.24,c)
  box(x,.322,1.169,1.123,.191,1.123,c,0,pi/4)
  for s in [-1,1]:box(x+.693*s,.425,2.023,.073,.06,2.19,gold)
  for d,w,col in [(0,1.02,gold),(.04,.794,c),(.08,.427,ivory)]:box(x,.45+d,1.97,w,.053,w,col,0,pi/4)
 for r,c,y in [(1.12,gold,.252),(.989,slate,.307),(.883,pool,.372)]:
  pipe((4.5,y,1.82),(4.5,y+.121,1.82),r,c,None,48)
 for h in [-1,1]:
  for j in range(3):box(4.5+h*(.421+j*.054),.59,1.63+j*.179,.55-j*.084,.092,.121,gold,0,-.415*h)
 for w,y,c in [(.586,.662,pale),(.38,.738,'!31d7c6')]:box(4.5,y,1.82,w,.09,w,c,0,.785)
 for x in [.658,8.342]:
  for y in [1.37,4.132,7.19]:
   pole(x,y,0,.94,.376,deep,.297,8)
   for z in [.16,.839]:pole(x,y,z,.118,.41,gold,None,8)
   lamp(x,y,.93)
 for x in [3.19,5.81]:lamp(x,.773,1.12)
 for w,c,z in [(2.264,gold,.012),(2.14,'a73144',.031)]:box(4.5,4.628,z,w,6.71,.016,c)
 for j,(r,c) in enumerate([(3.167,deep),(3.081,gold),(3.02,slate),(2.827,pale),(2.749,pool),(2.421,'105f6b'),(2.372,'23737c'),(1.05,gold),(.941,slate),(.79,pool)]):
  disc(4.5,4.371,.053+.016*j,r,c)
 for j in range(32):
  a=j*pi/16
  box(4.5+2.931*cos(a),4.371+2.931*sin(a),.151,.119,.119,.031,pale,0,0,a+.785)
  if j%4==0:
   box(4.5+1.79*cos(a),4.371+1.79*sin(a),.162,.891,.061,.02,'55a4a1',0,0,a)
 for w,c,z in [(.88,gold,.232),(.696,deep,.249),(.463,'!4de2c7',.271)]:box(4.5,4.371,z,w,w,.022,c,0,0,pi/4)
 render()
