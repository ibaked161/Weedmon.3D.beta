exec(open('model.py').read())
data=json.load(open('scene.json'))
setup(124,127,62,28,64,'town')
cells={(m['x'],m['y']):m for m in data['cells']}
def terrain(x,y):return cells.get((x,y),{}).get('t',0)
wood='78402b';edge='482938';pine=['20694f','25794d','21704b','368752','318858'];leaf=['87b939','7dab37','579935','53a342','83be44','9cc947','52973c'];pink=['e6547c','f0899a','f46a88','ffb1a1'];rocks=['93928c','96978b','677778','81877e'];gold='fbc257'
def bush(x,y,z,r,p=leaf):
 ball(x,y,z,r,r*.9,r*.89,C(p),8,False,0,.15)
 for i in range(5):
  a=i*2.4;ball(x+r*.68*cos(a),y+r*.6*sin(a),z+r*U(.12,.53),r*.5,r*.5,r*.52,C(p),6,False,0,.17)
def tree(x,y,r,cherry=False):
 pole(x,y,0,2.4*r,.25*r,wood,.11*r)
 for i in range(5):
  a=i*2.41;pipe((x,y,r),(x+cos(a)*r*.76,y+sin(a)*r*.76,2.3*r),.11*r,wood,.05*r)
  bush(x+cos(a)*r*.69,y+sin(a)*r*.69,2.28*r+U(-.2,.2),r*.85,pink if cherry else leaf[:5])
 bush(x,y,r*3.1,r*.97,pink if cherry else leaf)
def flowers(x,y,r=.48):
 c=C(['fc699b','fff1c4','ffb222','f65d3b','b388ff'])
 for i in range(10):
  a,b=x+U(-r,r),y+U(-r,r);h=U(.12,.34)
  pole(a,b,0,h,.016,'438534',None,4);ball(a,b,h,.079,.079,.058,c,6,False)
  if i%2==0:ball(a,b,h+.04,.04,.04,.03,'ffd537',6)
def lamp(x,y):
 pole(x,y,0,.23,.19,edge,.16);pole(x,y,.23,1.58,.081,wood,.058)
 for z in [.26,1.57,1.78]:pole(x,y,z,.075,.115,gold)
 pole(x,y,1.8,.14,.12,edge,.28,6);pole(x,y,1.94,.39,.2,'!ffbf54',.24,6);pole(x,y,2.33,.23,.35,'234b4d',.045,6);ball(x,y,2.58,.075,.075,.09,gold)
 for i in range(6):pole(x+.2*cos(i*pi/3),y+.2*sin(i*pi/3),1.91,.43,.024,edge)
def house(m):
 x,y,w,d=m['x'],m['y'],m['w'],m['h'];mid=x+w/2;cy=y+d/2;front=y+d-.15;W=w-.32;D=d-.3
 k=m.get('kind','');roofs={'heal':['be3933','cf4234','dc583d','dc492e'],'shop':['315a87','356ca9','427db4','386797'],'collector':['127662','259375','1d816c','319675']}
 roof=roofs.get(k,['b74722','c95829','e4772f','d36330']);plaster='ffe0a2';timber='693928'
 box(mid,cy,.24,W+.1,D+.13,.45,'8d7965');box(mid,cy,1.27,W,D,1.95,plaster)
 for a in [-1,1]:
  for b in [-1,1]:box(mid+a*(W/2-.055),cy+b*(D/2-.05),1.22,.19,.21,2.18,timber)
 for z in [.42,1.91,2.16]:box(mid,cy,z,W+.08,D+.1,.12,timber)
 for a in [-1,1]:
  xx=mid+a*W*.294
  box(xx,front+.05,1.24,.96,.15,1.13,edge);box(xx,front+.143,1.24,.79,.04,.89,'!ffb543')
  for j in [-1,1]:box(xx+j*.52,front+.11,1.24,.16,.12,1.08,roof[0])
  for z in [1.24,1.73,.77]:box(xx,front+.175,z,.93,.079,.073,wood)
  box(xx,front+.175,1.24,.065,.09,1,wood)
  box(xx,front+.19,.68,1.18,.36,.19,wood)
  for j in range(10):ball(xx+U(-.53,.53),front+.24,.86+U(0,.1),.115,.11,.11,C(['fc4070','fff2e1','599130','7bb540']),6)
 for i in range(3):box(mid,front+.44-i*.136,.06+i*.095,1.55-i*.12,.72-i*.12,.113,'c4a17d')
 box(mid,front+.055,1.04,1.1,.16,1.65,edge)
 for i in range(6):box(mid+(i-2.5)*.148,front+.155,1,.142,.08,1.43,C(['87432b','944f31','a35b36']))
 for z in [.49,1.49]:box(mid,front+.21,z,.91,.08,.08,'553028')
 ball(mid+.28,front+.25,.98,.08,.067,.08,gold)
 # ridged tiled roof
 span=D/2+.39;slope=.77;ang=atan(slope);ridge=2.19+span*slope
 for a in [-1,1]:
  box(mid,cy+a*span/2,ridge-span*slope/2,W+.88,span/cos(ang),.23,edge,-a*ang)
  rows=9
  for i in range(rows):
   f=(i+.5)/rows
   for j in range(14):
    xx=mid+(j-6.5)*(W+.76)/14
    box(xx,cy+a*f*span,ridge-span*slope*f+.161,(W+.76)/14-.008,span/rows/cos(ang)+.034,.105,C(roof),-a*(ang-.095))
  for b in [-1,1]:box(mid+b*(W/2+.38),cy+a*span/2,ridge-span*slope/2+.12,.14,span/cos(ang)+.23,.26,wood,-a*ang)
 for j in range(15):pipe((mid+(j-7.5)*(W+.96)/15,cy,ridge+.16),(mid+(j-6.5)*(W+.96)/15,cy,ridge+.16),.154,roof[0],.17,10)
 for a in [-1,1]:
  xx=mid+a*(W/2-.01)
  add([(xx,cy-D/2,2.16),(xx,cy+D/2,2.16),(xx,cy,ridge)],[(0,1,2)],timber)
 xx=mid+W*.31;box(xx,cy-.46,ridge-.13,.56,.59,1.85,'a6644e')
 for z in [ridge+.53,ridge+.75]:box(xx,cy-.46,z,.72,.72,.15,'e2c29f')
 box(xx,cy-.46,ridge+.84,.44,.44,.04,edge)
 # dormer with round sign
 yy=front+.39
 add([(mid-.97,yy,2.09),(mid+.97,yy,2.09),(mid,yy,3.35)],[(0,1,2)],plaster)
 for a in [-1,1]:
  box(mid+a*.53,yy-.59,2.69,1.68,1.56,.14,roof[1],0,a*.87)
  pipe((mid,yy+.24,3.39),(mid+a*1.11,yy+.24,2.06),.092,timber)
 pipe((mid,yy,2.57),(mid,yy+.14,2.57),.47,edge,None,24);pipe((mid,yy+.14,2.57),(mid,yy+.17,2.57),.393,'fff2c9' if k=='heal' else '185665',None,24)
 if k=='heal':
  for a in [0,1]:box(mid,yy+.2,2.57,.18+a*.39,.05,.57-a*.39,'e33235')
 else:
  box(mid,yy+.2,2.57,.355,.05,.355,gold,0,pi/4)
 for a in [-1,1]:
  for j in range(3):bush(mid+a*(W/2-.16+j*.25),front+.32,.19,U(.29,.42))
  flowers(mid+a*W*.34,front+.42,.29)
 lamp(mid-W*.5-.16,front+.82)
box(124,127,-.48,69,46,.7,'6aa63d')
for (x,y),m in cells.items():
 if not(91<=x<=157 and 106<=y<=149):continue
 t=m['t'];a=x+.5;b=y+.5
 if t in [2,4]:
  box(a,b,-.206,1,1,.08,'~168b9c')
  if t==4:
   for j in range(3):box(x+(j+.5)/3,b,.033,.32,.998,.12,C(['b87038','925129','bc7748','c68750']))
   if terrain(x,y-1)!=4 or terrain(x,y+1)!=4:
    line=y+.08 if terrain(x,y-1)!=4 else y+.92
    pole(a,line,.06,.75,.11,wood);pole(a,line,.79,.1,.13,gold);box(a,line,.62,1,.1,.11,wood)
  continue
 if t==1 or t==3:
  box(a,b,-.07,1,1,.14,'e5b981' if t==1 else 'eec889')
  if t==1:
   for i in range(3):
    for j in range(3):
     xx=x+(i+.5)/3+U(-.018,.018);yy=y+(j+.5)/3+U(-.02,.02)
     box(xx,yy,.003,U(.287,.341),U(.278,.34),U(.015,.033),C(['d9aa76','e7c495','ebbf8c','dab180','edc590','efc999']),0,0,U(-.073,.073))
  else:
   for i in range(6):ball(x+R(),y+R(),.025,.16,.115,.09,C(rocks),6,False)
 else:
  box(a,b,-.077,1,1,.16,C(['78ab3b','7bad3e','7bae3f','7eaf41']))
  for j in range(18):
   xx=x+R();yy=y+R();h=U(.05,.21)
   add([(xx-.06,yy,0),(xx+.03,yy,0),(xx+.09,yy-.05,h),(xx,yy-.07,0),(xx,yy+.07,0),(xx-.04,yy,h*.8)],[(0,1,2),(3,4,5)],C(leaf))
  if m['object']=='flower':flowers(a,b)
  if m['object']=='rock':ball(a,b,.19,.56,.5,.5,C(rocks),8,False,0,.23)
  if m['object'] in ['tree','pine']:
   if m['object']=='pine':
    pole(a,b,0,2.7,.17,wood)
    for i in range(4):pole(a,b,.52+.65*i,1.67,1.21-.19*i,C(pine),.025,10)
   else:tree(a,b,U(.84,1.25),R()<.09)
  if any(terrain(x+i,y+j)==1 for i,j in [(0,1),(0,-1),(1,0),(-1,0)]):
   if R()<.67:flowers(a,b)
   elif R()<.6:bush(a,b,.16,.39)
for m in data['houses']:house(m)
for x,y,s in [(103.9,122.4,1.2),(119.65,123.3,1.02),(116.95,129.36,.98),(105,134.25,1.14),(115.38,137.67,1.16),(102,117,1.25),(118.97,115,1.12),(108.44,115.57,1.2),(101.5,124.4,1.19),(125.7,125,1.1),(106.06,138.9,1.14),(124,131,1.12)]:
 tree(x,y,s,x in [103.9,116.95,115.38,118.97,125.7]);bush(x,y,.31,.71)
for x,y in [(106.35,125.4),(115.68,125.41),(115.69,129.52),(106.4,129.42),(136.4,126),(136.4,129.3),(110.4,135.3)]:lamp(x,y)
for r,z,c in [(2.75,.026,'a77853'),(2.64,.034,'ede0b2'),(2.5,.04,'539491'),(2.24,.047,'f2d199'),(2.12,.05,'d79e63'),(2.04,.057,'ffe1ad'),(.89,.079,'b3733f'),(.78,.087,'ffc04d')]:pole(111.5,127.5,z,.01,r,c,None,64)
for i in range(16):
 a=i*pi/8
 def pp(r,j=0):return(111.5+r*cos(a+j),127.5+r*sin(a+j),.076)
 add([pp(.92),pp(1.29,-.124),pp(1.97 if i%2==0 else 1.65),pp(1.29,.124)],[(0,1,2,3)],'ad6b3f' if i%2==0 else 'df9747')
 box(*pp(2.37),.14,.14,.027,'ffe8b5',0,0,a+pi/4)
for x,y,n in [(99,125.65,6),(117,125.68,4),(123,125.66,5),(121,129.32,4),(102,136.72,6),(113,137.31,2),(124,120,4),(96,129.38,4)]:
 for i in range(n+1):
  box(x+i,y,.36,.134,.15,.8,wood);pole(x+i,y,.76,.14,.118,'ddb575',0,4)
  if i<n:
   for z in [.25,.56]:box(x+i+.5,y,z,1,.078,.115,'b37a42')
   flowers(x+i+.45,y+.23,.285)
render()
