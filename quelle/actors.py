exec(open('model.py').read())
wardrobe='--wardrobe' in sys.argv
if not wardrobe:data=json.load(open('scene.json'))
setup(0,0,24,21,80,'actors')
sc.cycles.samples=10
sun.rotation_euler=Vector((.65,.5,-1)).to_track_quat('-Z','Y').to_euler()
sky.inputs[1].default_value=1.18
def pos(i,j,a):
 global origin,turn
 origin=((i-3.5)*3,((j-3)*3+.69)/.77,0);turn=a
# Proportions are changed in model space before the top-down projection.
base_add=add
pose=None
def add(v,f,c,s=False):
 if pose:
  pivot,bob=pose
  if pivot is None:
   v=[(x*.94,y*.94,z*1.29) for x,y,z in v]
  else:
   # Scale cap, hair, beard and face together, with the neck anchored to the collar.
   v=[(.62*x,.62*(.99*y-.139*(z-pivot)),1.706+1.29*bob+.62*(.139*y+.99*(z-pivot))) for x,y,z in v]
 base_add(v,f,c,s)
def character(step,style=None):
 global pose
 skin,hair,shirt,pants,trim=('f6b985','462539','078779','25304a','ffaf26') if not style else [style[k] for k in ['skin','hair','shirt','pants','trim']]
 boot='492431';dark='221932';gold='ffc148'
 stride=sin(step);bob=.06*abs(stride);pose=(None,bob)
 for h in [-1,1]:
  k=h*stride;lift=max(0,h*cos(step))*.16 if abs(stride)>.01 else 0
  p=(.162*h,0,.62+bob);knee=(h*.167,k*.18+.054,.38+lift);foot=(h*.18,k*.34,.13+lift)
  pipe(p,knee,.138,pants,.12,12);pipe(knee,foot,.12,pants,.09,12)
  ball(*knee,.126,.13,.13,pants,10);ball(foot[0],foot[1]+.067,foot[2],.163,.223,.142,boot,14)
  pole(foot[0],foot[1],foot[2],.152,.142,'7f4132',.149,14)
  pole(foot[0],foot[1],foot[2]+.115,.044,.154,'cd8048',None,14)

 z=.83+bob
 ball(0,0,z,.388,.297,.44,shirt,18)
 pole(0,0,z-.28,.12,.366,shirt,.33,18)
 ball(0,0,z-.135,.374,.307,.106,boot,16)
 box(0,.307,z-.13,.15,.068,.11,gold)
 box(0,-.331,z,.61,.27,.68,'73382b');ball(0,-.43,z+.19,.355,.17,.19,'ad5830',14)
 for h in [-1,1]:
  k=-h*stride;elbow=(.41*h,k*.157,z-.015);palm=(h*.447,.049+k*.306,z-.219+abs(k)*.1)
  pipe((h*.278,0,z+.19),elbow,.144,shirt,.15,14);ball(*elbow,.15,.15,.15,shirt,12)
  pipe(elbow,palm,.141,shirt,.11,14);pipe(Vector(palm).lerp(Vector(elbow),.31),palm,.138,trim,.117,14)
  ball(*palm,.115,.129,.125,skin,14)
  ball(h*.235,.256,z+.125,.054,.03,.048,gold,10)
  pipe((h*.223,.21,z+.273),(h*.211,.246,z-.05),.047,'73382b')
 ball(0,0,z+.276,.435,.387,.148,trim,18)
 for h in [-1,1]:
  pipe((0,-.34,z+.28),(h*.35,-.65-abs(stride)*.3,z+.155+h*.11),.135,trim,.045)
 pole(0,0,z+.296,.14,.133,skin)
 z+=.773;pose=(z,bob)
 ball(0,.012,z,.532,.475,.509,skin,24)
 ball(0,-.132,z+.087,.593,.503,.542,hair,24)
 for h in [-1,1]:
  ball(.494*h,.05,z-.035,.113,.1,.152,skin,12)
  ball(.448*h,.228,z+.097,.095,.134,.218,hair,14,True,h*.19)
  ball(.202*h,.45,z+.023,.077,.055,.12,dark,16)
  ball(.202*h-.017,.495,z+.073,.027,.02,.036,'!fffbe6',10)
  ball(.331*h,.358,z-.073,.07,.029,.035,'f39471',10)
  ball(h*.18,.424,z+.187,.103,.038,.034,hair,12,True,-h*.19)
 ball(0,.482,z-.097,.046,.039,.037,'d37e53',10)
 for j in range(10):
  a=j*pi/5;ball(.418*cos(a),.34*sin(a)-.079,z+.346,.211,.204,.285,hair,12,True,cos(a)*.56)
 for j in range(5):ball(.173*(j-2),.315,z+.35+abs(j-2)*.021,.151,.146,.249,hair,14,True,.52)
 if not style or style.get('hat'):
  c=style.get('hat') if style else '126957'
  ball(0,-.08,z+.459,.603,.579,.312,c,22)
  ball(0,.374,z+.392,.591,.326,.065,c,20)
  ball(0,.474,z+.431,.555,.178,.038,'158e72' if not style else c,20)
  ball(0,-.074,z+.77,.085,.085,.047,trim,12)
  box(0,.479,z+.569,.177,.054,.172,trim,0,.785)
 if style and style.get('ponytail'):
  # Tied hair and loose side locks, attached to the moving head.
  for h in [-1,1]:
   ball(h*.507,.044,z-.114,.121,.189,.35,hair,16,True,h*.12)
   ball(h*.523,.169,z-.193,.065,.067,.067,gold,12)
  ball(0,-.52,z+.376,.276,.23,.22,trim,16)
  for j in range(5):
   ball(.11*sin(step)*j/4,-.702-j*.041,z+.355-j*.168,.32-j*.032,.26-j*.018,.245,hair,16)
  for side in (-1,1):
   ball(side*.119,-.645,z+.447,.185,.092,.135,trim,14,True,-side*.5)
  ball(.395,.343,z+.363,.106,.08,.105,gold,12)
 if style and style.get('beard'):ball(0,.287,z-.251,.392,.216,.32,hair,18)
 pose=None
def fox(step):
 stride=sin(step);bob=abs(stride)*.109
 for h in [-1,1]:
  for j in [-1,1]:
   a=h*j*stride;lift=max(0,h*j*cos(step))*.111 if abs(stride)>.01 else 0
   ball(h*.188,j*.266+a*.153,.201+lift,.117,.127,.211,'ae5e29',12)
   ball(h*.188,j*.266+a*.153+.05,.097+lift,.122,.15,.098,'462536',12)
 ball(0,0,.443+bob,.361,.531,.31,'de7131',18)
 for j in range(5):
  k=j/4;ball(sin(step+j*.35)*.27,-.361-.71*k,.43+k*.6+bob,.21+.098*sin(k*pi),.265,.23,['874527','d65c1a','ff962d','90c626','b9e842'][j],12,True,-.33)
 z=.842+bob
 for h in [-1,1]:
  ball(.24*h,.26,z-.31,.195,.205,.28,'fff0bf',14,True,h*.74)
  pipe((h*.28,.298,z+.187),(h*.516,.18,z+.807),.202,'833b22',.021,12)
  pipe((h*.293,.393,z+.26),(h*.509,.21,z+.766),.128,'ffd473',.012,10)
  ball(h*.42,.29,z+.302,.115,.128,.288,'67b029',12,True,h*.84)
 ball(0,.335,z,.515,.406,.432,'f18d23',20)
 for h in [-1,1]:
  ball(.238*h,.599,z-.073,.218,.153,.163,'fff0be',16,True,h*-.2)
  ball(.228*h,.692,z+.101,.077,.061,.123,'291b2e',16)
  ball(.236*h,.741,z+.142,.035,.02,.031,'!ffffff',10)
  ball(.127*h,.367,z+.41,.119,.162,.241,'7cbe17',12,True,h*.73)
 ball(0,.703,z-.063,.209,.154,.147,'fff4d3',16)
 ball(0,.844,z+.004,.082,.071,.06,'371d2b',12)
 ball(0,.63,z+.305,.081,.087,.162,'f4e691',12)
if wardrobe:
 setup(0,0,24,30,80,'wardrobe')
 # Blender's orthographic scale follows the longer dimension.
 cam.data.ortho_scale=30
 for v,(hair,shirt,trim,hat) in enumerate([('a54829','078779','ffb62e',None),('32243a','324196','58e8da','263177'),('432749','4243a5','75f3e5',None)]):
  style=dict(hair=hair,shirt=shirt,trim=trim,pants='322c49',skin='f6b985',hat=hat,ponytail=not hat)
  for d,a in enumerate([0,-pi/2,pi]):
   for j in range(8):
    pos(j,v*3+d-1.5,a);character(j*pi/4,style)
 for j,style in enumerate([
  dict(skin='cd894e',hair='562b22',shirt='2b7156',pants='4a3441',trim='e8b347',beard=True,hat='713d33'),
  dict(skin='f4b280',hair='7b3821',shirt='9e5e86',pants='35354e',trim='ffe38a')]):
  pos(j,7.5,0);character(0,style)
else:
 for row,a in enumerate([0,-pi/2,pi]):
  for j in range(8):
   pos(j,row,a);character(j*pi/4)
   pos(j,row+3,a);fox(j*pi/4)
 for i,n in enumerate(data['npcs']):
  pos(i,6,0 if i not in (3,5) else .71 if i==3 else -.68);character(0,n['pal'])
render()
