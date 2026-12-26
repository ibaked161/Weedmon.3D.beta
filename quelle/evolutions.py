# Render from quelle/ with blender -b -P evolutions.py
# Eight poses per form, then three directional walk cycles for the starter.
exec(open('model.py').read())
setup(0,0,24,21,80,'evolutions')
sc.cycles.samples=16
sun.rotation_euler=Vector((.65,.5,-1)).to_track_quat('-Z','Y').to_euler()
sky.inputs[1].default_value=1.18
black='22152a';ivory='fff1c8';gold='f9aa1c';brown='612d25';lime='acdb31';green='4b981f';pine='245e36'
def b(x,y,z,w,d,h,c,r=0,n=16):ball(x,y,z,w,d,h,c,n,True,r)
def bead(x,y,z,r,c):b(x,y,z,r,r,r,c,n=12)
def eye(x,y,z,r,iris):
 b(x,y,z,r*1.14,r*.68,r*1.23,'29162c')
 b(x,y+.028,z+.008,r,r*.79,r*1.05,'~'+iris)
 b(x-.009,y+.058,z+.023,r*.64,r*.68,r*.84,black)
 bead(x-.028,y+.094,z+.085,r*.31,'!fffbe7')
def chain(points,c):
 for (x,y,z,r),(a,d,e,s) in zip(points,points[1:]):
  pipe((x,y,z),(a,d,e),r,c,s,12)
  bead(x,y,z,r,c)
def bloom(x,y,z,r):
 for j in range(5):
  a=j*pi*.4;b(x+cos(a)*r*.58,y+.37*r*sin(a),z+sin(a)*.5*r,r*.43,r*.39,r*.43,'fff5db',a,10)
 bead(x,y+.39*r,z+.24*r,r*.414,'ff9200')
def leaf(x,y,z,w,l,a,c):
 # Ridged leaves with a tapered tip, stem and a raised midrib
 u=Vector((sin(a),0,cos(a)));v=Vector((cos(a),0,-sin(a)))
 o=Vector((x,y,z));pts=[o,o+u*l*.4+v*w,o+u*l*.72+v*w*.76,o+u*l,o+u*l*.72-v*w*.76,o+u*l*.4-v*w,o+u*l*.44+Vector((0,w*.66,.02))]
 add(pts,[(i,(i+1)%6,6) for i in range(6)],c)
 pipe(o,pts[6],w*.08,lime,w*.055,6);pipe(pts[6],pts[3],w*.055,lime,.002,6)
def head(fn,cy,cz,theta):
 # Lift the muzzle towards the elevated camera; eyes and trim pivot together.
 global add
 old=add
 def rotate(v,f,c,s=False):
  old([(x,cy+(y-cy)*cos(theta)-(z-cz)*sin(theta),cz+(y-cy)*sin(theta)+(z-cz)*cos(theta)) for x,y,z in v],f,c,s)
 add=rotate
 fn()
 add=old
def crown(x,y,z,r,jewel):
 pole(x,y,z,.135,r,gold,r*1.1,18)
 pole(x,y,z+.016,.041,r*1.075,'ffdb46',None,18)
 for j in range(6):
  a=j*pi/3;dx,dy=sin(a)*r,cos(a)*r
  p=(x+dx,y+dy,z+.09);q=(x+1.29*dx,y+1.29*dy,z+.29+.052*(j%3==0))
  pipe(p,q,r*.54,gold,.021,6,False);bead(*q,r*.177,'ffdb3a')
  bead(x+dx*1.17,y+dy*1.17,z+.162,r*.258,'~'+jewel)
 bead(x,y+r*1.37,z+.18,r*.293,'~'+jewel)
def hain(t,walk=False):
 a=sin(t);f=.046*(abs(a) if walk else a)
 # White boots, articulated ankles and shoulders
 for h in [-1,1]:
  for side in [-1,1]:
   phase=t+(pi if h*side<0 else 0)
   stride=.21*sin(phase) if walk else 0
   lift=.13*max(0,cos(phase)) if walk else 0
   x=.259*h;y=.31*side
   b(x,y,.467+f,.161,.188,.225,'c06826' if side<0 else 'df7823')
   pipe((x,y,.46+f),(x,y+stride,.149+lift),.127,'8d421c',.098)
   b(x,y+stride+.06,.117+lift,.12,.17,.117,ivory)
 b(0,-.08,.647+f,.39,.61,.364,'b46322')
 # Splayed fan of leaves at the tip of a sweeping tail
 bend=.249*sin(t)
 for j in range(6):
  v=j/5;bendx=bend*v;r=.155+.115*sin(v*pi)
  b(bendx,-.449-.455*v,.55+.56*v+f,r,r*.9,r*.96,'b35a23' if j<3 else green)
 for j in range(7):
  u=(j-3)*.335+.102*a
  leaf(bend,-.875+.045*j,.932+f,.231,.98-.062*abs(j-3),u,[pine,green,lime,'82c729',lime,green,pine][j])
 for h in [-1,1]:
  for i in range(4):
   leaf(.29*h,.22-i*.17,.73+f,.135,.49-i*.03,h*(1.85-.24*i),green if i%2 else lime)
  bloom(.404*h,.213,.836+f,.135)
  bloom(.349*h,-.313,.881+f,.102)
 for i in range(7):
  u=i*pi/3.5;b(.3*cos(u),.375+.201*sin(u),.782+f,.135,.191,.295,ivory,.52*cos(u))
 z=1.154+f
 def face():
  b(0,.381,z,.507,.439,.452,'e97b22',n=24)
  for h in [-1,1]:
   for width,dy,c in [(.188,0,'6f341e'),(.126,.082,'ffc78d'),(.072,.129,'fc9382')]:
    b(h*.491,.272+dy,z+.264,width,width*.69,.378 if dy==0 else .293,c,h*.78)
   eye(.23*h,.735,z+.077,.113,'4dae48')
   b(.246*h,.706,z+.223,.148,.065,.037,ivory,-h*.19)
   b(.174*h,.729,z-.095,.232,.194,.16,ivory)
   # Forked flowering antlers
   chain([(.206*h,.373,z+.32,.063),(.322*h,.308,z+.617,.051),(.5*h,.24,z+.803,.028),(.569*h,.194,z+.926,.006)],brown)
   pipe((.342*h,.308,z+.61),(.703*h,.344,z+.743),.038,brown,.014)
   leaf(.456*h,.27,z+.734,.096,.274,h*.98,green)
   leaf(.566*h,.209,z+.883,.088,.173,h*.36,lime)
   bloom(.548*h,.426,z+.739,.174)
   bloom(.279*h,.423,z+.547,.106)
  b(0,.907,z-.012,.116,.079,.065,black)
  b(0,.845,z-.185,.104,.052,.044,'8f3636')
  crown(0,.444,z+.363,.235,'30b15d')
 head(face,.38,z,0.205)
def bubble(x,y,z,r):
 b(x,y,z,r,r,r,'~49ccfc',n=22)
 bead(x-.35*r,y+.4*r,z+.78*r,.235*r,'!d3ffff')
 bead(x+.44*r,y+.79*r,z+.395*r,.093*r,'!efffff')
def water(t):
 a=sin(t);z=1.018+.056*a;blue='2258bc';ice='bceaff'
 chain([(0,-.286,.406,.286),(.46,-.6,.429,.229),(.83,-.59,.66,.17),(.985,-.43,1.04+.082*a,.107),(.935,-.38,1.39+.082*a,.059)],blue)
 for x,y,h,r in [(.946,-.376,1.607+.08*a,.277),(.585,-.39,1.81-.074*a,.093),(1.212,-.114,1.181+.13*a,.105)]:
  bubble(x,y,h,r)
 b(0,-.059,.534,.462,.814,.473,blue)
 b(0,.283,.61,.37,.474,.423,ivory)
 for h in [-1,1]:
  for j in [-1,1]:
   x=h*(.368 if j==1 else .432);y=.374*j
   b(x,y,.227,.197,.306,.224,'2950ab',-.29*h)
   for i in [-1,0,1]:pipe((x+.094*i,y+.203,.161),(x+.11*i,y+.363,.05),.058,ivory,.011)
  for i in range(5):bead(h*.431,.12-i*.148,.684+.07*sin(i),.046+.015*(i%2),ice)
  for j in range(5):
   u=h*(.815+j*.337+a*.095);r=.503+.142*sin(j*.8)
   o=Vector((.36*h,.294,z+.083))
   v=Vector((sin(u),-.17,cos(u)))
   b(*(o+v*r*.55),.123,.103,r*.72,'599ada',u)
   pipe(o+Vector((0,.085,0)),o+v*r*1.285,.094,ice,.005)
 for j in range(5):b((j-2)*.123,.662,.691+.03*abs(j-2),.12,.119,.242,ivory,(j-2)*.265)
 def face():
  b(0,.449,z,.537,.475,.47,blue,n=24)
  b(0,.759,z-.039,.395,.268,.302,ivory)
  for h in [-1,1]:
   eye(.24*h,.806,z+.174,.111,'119eb5')
   b(h*.231,.789,z+.321,.161,.065,.047,'77dfff',-.21*h)
  b(0,.988,z+.014,.16,.09,.121,'622441')
  b(0,1.055,z-.014,.086,.038,.045,'fb7787')
  b(0,1.037,z+.178,.105,.061,.061,black)
  crown(0,.424,z+.385,.317,'0058d9')
 head(face,.45,z,0.27)
def queen(t):
 a=sin(t);z=.94+.085*cos(t)
 for i in range(6):
  r=.201+.045*i
  b(0,-.82+.189*i,z-.178,r,.225,r,brown if i%2==0 else gold)
 pipe((0,-.899,z-.144),(0,-1.23,z-.184),.119,'ffd92d',.01)
 for h in [-1,1]:
  for i in range(3):b(.304*h,-.47+i*.332,z-.52,.107,.104,.21,brown,-h*.28)
  for j in range(2):
   u=h*(1.14+.31*a-.457*j)
   o=Vector((.238*h,-.08-.231*j,z+.12));v=Vector((sin(u),-.402,cos(u)))
   for y,r,c in [(0,.224,'f0a544'),(.048,.194,'~ffe9b7'),(.089,.146,'~fff9e2')]:
    b(*(o+v*.576+Vector((0,y,0))),r,.139,.55-.041*j,c,u)
   pipe(o+Vector((0,.15,0)),o+v*.99+Vector((0,.151,0)),.019,'f7c275',.007)
  for j in range(6):
   y=.401-.144*j;v=z-.159+.473*sin(j*.368)
   b(.441*h,y,v,.156,.168,.126,ivory)
   b(.392*h,y,v+.085,.178,.169,.132,'ad2435')
  bloom(.436*h,-.162,z+.474,.126)
 for i in range(12):
  u=i*pi/6;b(.476*cos(u),.205,z+.458*sin(u),.154,.189,.178,ivory)
 def face():
  b(0,.418,z+.072,.506,.469,.476,'ffc21b',n=24)
  for h in [-1,1]:
   chain([(.214*h,.446,z+.396,.049),(.394*h,.436,z+.648,.034),(.524*h,.514,z+.733+.051*a,.017)],brown)
   bead(.524*h,.514,z+.733+.051*a,.111,gold)
   eye(h*.247,.809,z+.215,.113,'a14225')
   b(h*.351,.747,z+.118,.075,.059,.046,'ff8381')
  b(0,.879,z+.122,.115,.086,.095,'602038')
  b(0,.945,z+.11,.071,.036,.046,'ff7575')
  crown(0,.242,z+.501,.271,'e73120')
  bead(0,.54,z-.39,.14,gold);bead(0,.64,z-.37,.094,'~ea252a')
 head(face,.42,z,0.31)
def mushroom(t):
 a=sin(t);z=.871+.043*cos(t)
 for h in [-1,1]:
  b(.21*h,.11,.15,.167,.208,.151,'9c572c')
 b(0,.02,.437,.384,.36,.33,'ffdd98')
 for i in range(11):
  u=i*pi*2/11;h=cos(u)
  b(.411*h,.336*sin(u),.46,.154,.172,.31,'69411c',-h*.592)
  leaf(.22*h,.22*sin(u)+.095,.733,.185,.592,h*(1.899+.104*a) if abs(h)>.5 else pi-.5*h,lime if i%2 else green)
 b(0,.187,z,.49,.43,.404,ivory,n=24)
 for h in [-1,1]:
  eye(.216*h,.552,z+.107,.091,'642850')
  b(.339*h,.486,z-.015,.07,.055,.049,'ff8392')
  b(.489*h,.203,.531,.128,.139,.23,'b4733d',-.47*h)
 b(0,.612,z+.027,.11,.069,.081,'542139')
 b(0,.682,z+.008,.057,.024,.029,'fe7678')
 bloom(-.498,.398,.596,.137)
 # Hazel staff carrying a luminous spore
 pipe((.662,.445,.09),(.879,.59,1.144+.055*a),.046,'784529',.052)
 leaf(.81,.568,.838,.095,.269,1.17,lime)
 bead(.879,.592,1.157+.055*a,.148,'!edbd46')
 b(.879,.592,1.284+.055*a,.214,.19,.102,'982bbb')
 global add
 old=add
 def tilt(v,f,c,s=False):
  p=.79
  old([(x,y*cos(p)-h*sin(p)+.02,y*sin(p)+h*cos(p)+z+.283) for x,y,h in v],f,c,s)
 add=tilt
 b(0,0,.026,1.009,.901,.191,'ffbe78',n=32)
 for i in range(23):
  u=2*pi*i/23
  b(.796*cos(u),.731*sin(u),-.026,.123,.123,.114,'ffe196')
 b(0,0,.141,1.068,.959,.342,'7221a6',n=32)
 b(-.09,-.02,.37,.819,.72,.467,'a13bd6',-.205,32)
 for j in range(10):
  u=j*.628;b(.855*cos(u),.775*sin(u),.341,.158,.146,.094,'ffca3f')
 for i in range(5):
  u=2*pi*i/5;b(-.09+.553*cos(u),.468*sin(u),.718+.108*cos(u),.141,.135,.079,'ffea69')
 b(-.172,0,.815,.18,.18,.054,'ffd458')
 for j in [0,1]:
  x=.709+j*.163;y=-.19;v=.49-j*.25
  b(x,y,v,.24,.222,.132,'742080');b(x,y,v+.055,.244,.225,.119,'c658e0')
  b(x,y,v+.156,.09,.07,.044,'ffda6d')
 add=old
for i,fn in enumerate([hain,water,queen,mushroom,hain,hain,hain]):
 for j in range(8):
  t=j*pi/4
  origin=((j-3.5)*3,((i-3)*3+[.67,.435,.80,.62,.56,.63,.58][i])/.77,0)
  turn=[.55,.49,.46,.24,0,-pi/2,pi][i]+(.048*sin(t) if i<4 else 0)
  if i>=4:fn(t,True)
  else:fn(t)
render()
