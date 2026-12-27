exec(open('model.py').read())
wardrobe='--wardrobe' in sys.argv
if not wardrobe:data=json.load(open('scene.json'))
setup(0,0,24,21,80,'actors')
sc.cycles.samples=16
sun.rotation_euler=Vector((.65,.5,-1)).to_track_quat('-Z','Y').to_euler()
sky.inputs[1].default_value=1.18
exec(open('people.py').read())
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
 cam.data.ortho_scale=30
 for v,style in enumerate(looks[1:]):
  for d,a in enumerate([0,-pi/2,pi]):
   for j in range(8):
    pos(j,v*3+d-1.5,a);character(j*pi/4,style)
 for j,style in enumerate(['bodo','theo','worker','villager','healer','shop']):
  pos(j,7.5,0);character(0,style)
else:
 for row,a in enumerate([0,-pi/2,pi]):
  for j in range(8):
   pos(j,row,a);character(j*pi/4)
   pos(j,row+3,a);fox(j*pi/4)
 for i,n in enumerate(data['npcs']):
  pos(i,6,0 if i not in (3,5) else .55 if i==3 else -.47);character(0,n['id'])
render()
