"""Second construction kit: sea creatures and insects. See baukasten.py."""
from baukasten import *
from baukasten import noise
L01=lambda n:np.linspace(0,1,n)
def maul(m,s,C,w,top,low,n=26,teeth=(.16,.030),inner='6e1722',tongue=None,cols=('fffaf0','fffaf0')):
 """Wide mouth around a snout. top and low give the height for a position 0..1 from the middle."""
 A=np.linspace(-w,w,n+1);T=np.array([s.at(C,(sin(a),cos(a),top(abs(a)/w)))[0] for a in A]);B=np.array([s.at(C,(sin(a),cos(a),low(abs(a)/w)))[0] for a in A]);g=[]
 for k in range(6):
  z=T+(B-T)*k/5
  for _ in range(4):z=z-s.normal(z)*s.d(z)[:,None]
  g.append(z+s.normal(z)*.010)
 g=np.concatenate(g);W=n+1;m.mesh(g,[(k*W+i,k*W+i+1,k*W+W+i+1,k*W+W+i) for k in range(5) for i in range(n)],inner,SATIN)
 if tongue:o,q=s.at(C,(0,1,(top(0)*.25+low(0)*.75)));m.ball(o,(w*.20,w*.09,.03),tongue,SATIN,16,q,Z)
 if teeth:
  for row,sg in((T,1),(B,-1)):
   for i in range(1,n,2):
    o=row[i];q=s.normal(o)[0];h=min(teeth[0]*(.75+.5*((i*7)%5)/4),np.linalg.norm(T[i]-B[i])*.72);m.horn(o+q*.004,(q[0]*.25,q[1]*.25,-sg),h,teeth[1]*(1-.4*abs(i/n*2-1)),cols[0],cols[1],(0,0,0),SATIN,7,5)
def fisch(S):
 def make(t,walk=0):
  m=Model();s=Skin(.05);c=S['c'];f=S.get('fat',.36);L=S.get('lang',.0);b=.045*sin(t);O=V(0,0,S.get('hoch',.30)+b);P=lambda *a:O+V(*a);sw=.20*sin(t)*(1.4 if walk else .8);wal=S.get('wal')
  s.blob(P(0,.16,.50),(f*.94,f*1.35,f*1.08),c);E=P(sw*.35,-.58-L,.58+(.26 if wal else 0));s.tube([P(0,-.08,.52),P(sw*.12,-.36-L*.5,.53),E],[f*.82,f*.52,.10],c);s.blob(P(0,.44,.46),(f*.76,f*.74,f*.76),c);H=P(0,.34,.50);m.neck(P(0,.1,.5),(0,1,0),1.05)
  def paint(v,n,cc):
   z=v[:,2]-O[2]
   if S.get('belly'):cc=blend(cc,(S.get('bz',.40)+.05*np.sin(v[:,1]*6)+(.35*np.clip(-v[:,1]-.2,0,1) if wal else 0)-z)*14,S['belly'])
   cc=blend(cc,np.clip(n[:,2]-.3,0,1)*.40,S.get('hell',mix(c,'ffffff',.3)))
   if S.get('kopf'):cc=blend(cc,(v[:,1]-.22+.05*np.sin(z*22))*20,S['kopf'])
   if S.get('tupf'):
    R=np.random.RandomState(4)
    for i in range(S.get('tn',26)):y,q,r=R.uniform(-.40,.34),R.uniform(.52,.86),R.uniform(.018,.036);cc=blend(cc,(r-np.hypot(v[:,1]-y,z-q))*70*(np.abs(n[:,0])>.15),S['tupf'])
   if S.get('zick'):
    w=np.abs(((v[:,1]*3.2)%1)-.5)*.34;cc=blend(cc,(.035-np.abs(z-.44-w))*50*(np.abs(v[:,1]+.08)<.30)*(np.abs(n[:,0])>.3),S['zick'])
   if S.get('ornament'):cc=blend(cc,(.13-np.abs(np.sin(v[:,1]*9+np.sin(z*11)*1.4)*np.cos(z*10)))*8*(v[:,1]<.25)*(z>.42)*(np.abs(n[:,0])>.25),S['ornament'])
   return cc
  m.skin(s,paint,h=.022,kind=SATIN)
  if S.get('schuppen'):coat(m,1500,.085,.085,.10,(0,-1,-.05),.12,lambda p,n:p[:,1]>.30,kind=SATIN,base=.70,jitter=.06,dark=.16)
  f0,f1=S['flosse'];z=S.get('fz',1.);k_=dict(line=S.get('line',.72),hart=S.get('hart',0));A=V(-sw*.9,-1,.0)
  if wal:
   for h in(-1,1):fan(m,E,(h*.75,-.80,.30+.35*sin(t)),(h*.5,.9,0),-.62,.55,lambda q:.46*z*(1.05-.5*abs(q-.45)),f0,f1,3,.05,.08,**k_)
  else:fan(m,E+V(0,.04,0),A,(0,0,1),-1.05,1.05,lambda q:.62*z*(.62+.55*abs(2*q-1)),f0,f1,7,S.get('zack',.14),.10,**k_)
  if S.get('rueck',1):fan(m,P(0,.24,.50+f*.88),(0,-.55,1),(0,-1,-.4),-.45,.85,lambda q:.54*z*S.get('rueck',1)*(1.05-.45*q),f0,f1,6,S.get('zack',.14),**k_)
  for h in(-1,1):
   fl=.35*sin(t+.5);fan(m,P(h*f*.74,.16,.36),(h*(.80+.2*fl),-.62,-.35+fl*.5),(0,-.4,-1),-.45,.80,.44*z*S.get('seite',1.),f0,f1,5,S.get('zack',.14),**k_);fan(m,P(h*.12,-.12,.24),(h*.35,-.5,-1),(0,-1,0),-.3,.6,.26*z,f0,f1,3,.14,**k_)
   eye(m,s,H,(h*.86,.62,S.get('ey',.16)),S.get('er',.10),S.get('eye','26406e'),white=S.get('weiss','ffffff'),tall=1.12)
   if S.get('lid'):o,n=s.at(H,(h*.84,.62,.50));m.loft([o+V(h*.02,-.12,.06),o,o+V(-h*.03,.12,-.06)],[.03,.05,.025],S['lid'],8,SATIN)
   if S.get('blush'):o,n=s.at(H,(h*.86,.60,-.16));m.decal(s,o,n,Z,oval(.055,.038),S['blush'])
   if S.get('faden'):
    for i in range(S.get('fn',3)):lock(m,P(0,.44,.42)+V(h*f*.42,f*.55,-.02*i),(h*(.75+.25*i),.55-.3*i,-.35+.2*i),S.get('fl',.42)*(1-.15*i),.024,*S['faden'],.26,t+i*1.7,-.5+.2*i,SATIN,1.,16)
   if S.get('schleier'):
    for i in range(3):fan(m,P(h*.12,.10-.42*i-L*.3*i,.50+f*(.75-.15*i)),(h*(.35+.25*sin(t+i)),-1,.75),(0,-.5,-1),-.35,.55,lambda q:.52*z*(1.1-.5*abs(q-.4)),f0,f1,4,.24,.18,**k_);fan(m,P(h*.12,-.02-.40*i-L*.3*i,.50-f*(.65-.1*i)),(h*(.55+.25*sin(t+i)),-1,-.55),(0,-.5,-1),-.55,.45,lambda q:.48*z*(1.1-.5*abs(q-.4)),f0,f1,4,.24,.18,**k_)
    for i in range(0):q=i/6;lock(m,P(h*.10,.18-.75*q-L*.4*q,.42+f*(.75-1.35*(i%2))*(1-.3*q)),(h*(.45+.3*(i%3)),-1,.55-1.0*(i%2)),.62*S['schleier'],.085,f0,f1,.20,t+i*1.2,.15*(1-2*(i%2)),SATIN,.35,14)
  if S.get('schleier'):
   for i in range(8):a=i*.785;0
  k=S.get('maul')
  if k:maul(m,s,P(0,.36,.46),k[0],lambda q:k[1]*q*q+.02,lambda q:-k[2]+(k[2]+k[1])*q**2.4,teeth=k[3])
  else:grin(m,s,H+V(0,.20,-.05),(0,1,-.18),S.get('gw',.11),S.get('gh',.10),smile=.45)
  if S.get('lampe'):
   k0,k1=S['lampe'];q=L01(12);B=P(0,.34,.50+f*.80);K=[B+V(.02*sin(t+u*2),.62*u**1.4,.52*sin(u*2.35)) for u in q];m.loft(K,[.045*(1-u*.45) for u in q],mix(c,'000000',.2),10,SATIN);o=K[-1]+V(0,.02,-.10);m.ball(o,.135,k0,GLOW,20);m.ball(o+V(-.03,.10,.05),.045,'fffbe0',GLOW,10)
   if k1:
    for i in range(6):a=i*1.047;m.leaf(o+V(0,0,.12),(sin(a),cos(a),-.9),.24,.075,k1,'ffd040',(sin(a),cos(a),.4),-.25,.2,.9)
  if S.get('horn'):
   q=L01(26);B=P(0,.44,.46)+V(0,f*.46,f*.52);D=unit((0,.80,.62));l=S['horn'];m.loft([B+D*l*u for u in q],[.085*(1-u)**.85*(1+.10*sin(u*52))+.004 for u in q],[mix('d8b078','fff4dc',.5+.5*sin(u*52)) for u in q],12,SATIN)
  if S.get('bart'):
   for i in range(9):a=(i-4)*.30;o,n=s.at(P(0,.36,.46),(sin(a),cos(a)*.8,-.85));m.horn(o-n*.02,(sin(a)*.4,-.25,-1),.24,.055,c,f1,(0,-.4,0),SATIN,9,8,.4)
  if S.get('orbs'):orbs(m,t,[(.42,.70,1.02,.055),(-.40,.62,1.18,.07),(.30,.55,1.30,.045)],S['orbs'])
  m.scale=S.get('scale',1.);m.cy=S.get('cy',-.02);m.sy=.92;m.view=(1.02,-.12,PITCH);return m
 return make

def qualle(S):
 """Jellyfish, or an octopus when 'arme' is given."""
 def make(t,walk=0):
  m=Model();m.idle=.36;s=Skin(.05);c=S['c'];kr=S.get('arme');b=.05*sin(t);O=V(0,0,(.04 if kr else .16)+b*(.4 if kr else 1));P=lambda *a:O+V(*a);pu=1+.05*sin(t)
  if kr:
   s.blob(P(0,-.04,1.30),(.46,.44,.47),c);s.limb(P(0,0,1.02),P(0,.02,.55),.35,.28,c);H=P(0,.02,.94);hr=.34
   for h in(-1,1):s.blob(P(h*.185,.27,.94),.150,S['auge'])
  else:
   s.blob(P(0,0,1.02),(.52*pu,.50*pu,.42),c);H=P(0,.0,.98);hr=.44
   for i in range(16):a=2*pi*i/16;s.blob(P(sin(a)*.52*pu,cos(a)*.50*pu,.84+.03*(i%2)),(.125,.125,.10),S.get('saum',c))
  def paint(v,n,cc):
   z=v[:,2]-O[2];cc=blend(cc,np.clip(n[:,2]*.7,0,.55),S.get('hell',mix(c,'ffffff',.4)))
   if S.get('rune'):
    a=np.arctan2(v[:,0],v[:,1]+.04)*.43;q=z-1.30;gl=np.zeros(len(v));f=S.get('rn',1.)
    for i,(x,y) in enumerate([(0,.20),(.24,.05),(-.24,.05),(.13,.30),(-.13,.30),(.45,.18),(-.45,.18),(.66,.0),(-.66,.0),(.90,.2),(-.90,.2),(1.2,.05),(-1.2,.05)]):
     dx,dy=(a-x)*f,(q-y)*f;gl=np.maximum(gl,[.022-np.abs(np.hypot(dx,dy)-.070),.022-np.abs(np.abs(dx)+np.abs(dy)-.095),.022-np.minimum(np.abs(dx),np.abs(dy))-10*np.maximum(0,np.hypot(dx,dy)-.10)][i%3]*90)
    cc=blend(cc,gl*(z>1.12),S['rune'])
   if S.get('streif'):cc=blend(cc,(np.abs(np.sin(np.arctan2(v[:,0],v[:,1])*7))-.80)*4*(z<1.25),S['streif'])
   return cc
  m.skin(s,paint,h=.023,kind=SATIN)
  if kr:
   a0,a1=kr;n_=8
   for i in range(n_):
    a=2*pi*(i+.5)/n_;d=V(sin(a),cos(a)*.92,0);w=.05*sin(t+i*1.4)*(1.6 if walk else 1);q=L01(18);up=S.get('hebt',0) if i in(2,5) else 0
    K=[]
    for u in q:
     r=.16+.86*sin(u*1.62)*S.get('al',1.);zz=.50*(1-u)**1.5+.12+w*u+.09*sin(u*6)
     if u>.62:e=(u-.62)/.38;r-=.30*(1-cos(e*3.6))*.5;zz+=.26*sin(e*3.0)+up*e
     K.append(P(0,0,0)+d*r+V(0,0,zz))
    R=[.150*(1-u*.70) for u in q];m.loft(K,R,[mix(a0,mix(a0,'ffffff',.30),u*.8) for u in q],14,SATIN)
    for j in range(2,16,2):T=unit(K[j+1]-K[j-1]);x=unit(np.cross(T,Z));N=np.cross(x,T);N=N if N[2]>0 else -N;m.ball(K[j]+N*R[j]*.86+x*R[j]*.35*(1 if j%4 else -1),(R[j]*.34,R[j]*.42,R[j]*.16),a1,SATIN,10,N)
  else:
   t0,t1=S['faeden'];n_=S.get('tn',8);l=S.get('tl',.62)
   for i in range(n_):
    a=2*pi*i/n_+.2;d=V(sin(a),cos(a),0);q=L01(14);K=[P(0,0,.80)+d*(.30+.16*u+.10*sin(u*5+t+i))+V(0,0,-l*u) for u in q];R=[S.get('td',.060)*(1-.35*u)+(.035*max(0,u-.70)/.30 if S.get('knospe',1) else 0) for u in q];m.loft(K,R,[mix(t0,t1,min(1,u*1.3)) for u in q],10,SATIN);S.get('knospe',1) and m.ball(K[-1],(.098,.098,.088),t1,SATIN,14)
   for i in range(S.get('innen',6)):a=i*1.05;lock(m,P(sin(a)*.14,cos(a)*.14,.82),(sin(a)*.35,cos(a)*.35,-1),l*1.05,.085,S.get('hell',c),t0,.16,t+i,0,SATIN,.4)
   if S.get('ruesche'):
    for i in range(12):a=i*.5236;lock(m,P(sin(a)*.36,cos(a)*.36,.80),(sin(a)*.75,cos(a)*.75,-1),l*1.25,.075,t0,t1,.30,t+i*1.1,.42,SATIN,.35,18)
  if S.get('krone'):
   for r,(kn,l_,e) in enumerate([(9,.36,.45),(6,.34,1.3),(3,.30,3)]):
    for i in range(kn):a=2*pi*i/kn+r*.3;m.leaf(P(0,-.03,1.38+.02*r),(sin(a),cos(a),e),l_,.115,*S['krone'],(0,0,1),.22,.2,.9,peak=.5)
  for h in(-1,1):
   if kr:sk=Skin();sk.blob(P(h*.185,.27,.94),.152,c);eye(m,sk,P(h*.185,.27,.94),(h*.30,1,.12),.092,S.get('eye','3a2412'),tall=1.05)
   else:eye(m,s,H,(h*.36,.94,.0),.075,S.get('eye','3a3050'),tall=1.3)
   if S.get('blush'):o,n=s.at(H,(h*.58,.84,-.16));m.decal(s,o,n,Z,oval(.06,.036),S['blush'])
   if S.get('braue'):o=P(h*.17,.41,1.08);m.loft([o+V(h*.17,-.10,.10),o+V(h*.02,.02,.02),o+V(-h*.12,.04,-.05)],[.02,.045,.025],S['braue'],9,METAL)
  if not kr or S.get('lach'):grin(m,s,H+V(0,.08,-.07 if not kr else -.06),(0,1,-.14),.075,.095 if not kr else .03,smile=.35)
  if S.get('stern'):
   for i in range(5):a=(i-2)*.42;m.horn(P(sin(a)*.20,.34-.10*abs(sin(a)),1.16),(sin(a)*.9,.25,1),.26-.05*abs(i-2),.035,S['stern'],'fff0a8',(0,-.2,0),METAL,8)
  if S.get('orbs'):orbs(m,t,[(-.66,.10,1.42,.095),(-.80,.12,1.05,.07),(.72,.10,1.30,.085),(.80,.16,.80,.075),(-.74,.18,.66,.085),(.60,.35,.48,.055)],S['orbs'])
  m.scale=S.get('scale',1.);return m
 return make

def rochen(S):
 def make(t,walk=0):
  m=Model();s=Skin(.05);c=S['c'];be=S['belly'];O=V(0,0,.62+.05*sin(t));P=lambda *a:O+V(*a);s.tube([P(0,-.50,.0),P(0,-.1,.04),P(0,.30,.03),P(0,.52,.02)],[.06,.17,.19,.13],c);H=P(0,.36,.03);sp=S.get('weit',1.)
  m.skin(s,lambda v,n,cc:blend(blend(cc,np.clip(n[:,2]-.2,0,1)*.5,S['hell']),(-n[:,2]-.05)*5,be),h=.021,kind=SATIN)
  fl=sin(t);n1,n2=16,18
  def shape(u,w):  # u: root to tip, w: front to back
   y0=.40-.18*u-.42*u**3;y1=-.46+.30*u-.05*u*u;y=y0+(y1-y0)*w;x=.05+.98*sp*u*(1-.10*w*u);z=.02+(.34*fl+.10)*u**1.7+.05*sin(u*4+w*4-t)*u;return x,y,z
  for h in(-1,1):
   for layer in(1,-1):
    v=[];cc=[]
    for i in range(n1+1):
     for j in range(n2+1):
      u,w=i/n1,j/n2;x,y,z=shape(u,w);v.append(P(h*x,y,z+layer*.055*(1-u)**.6*sin(pi*min(1,w*1.0+.02))**.6))
      if layer<0:q=rgb(be)
      else:
       q=mix(c,S['tief'],min(1,abs(w-.35)*1.1+u*.35));q=q*(1-.35*(1-u))+rgb(S['hell'])*.35*(1-u)
       for a,b,r in S['wirbel']:
        d=hypot((u-a)*1.05,(w-b)*.85);g=atan2(w-b,(u-a)*h);k=(d*S.get('wf',9)-(g+pi)/(2*pi))%1
        if d<r and abs(k-.5)<.17:q=rgb(S['schaum'])
       if (w>.90 or u>.94) and S.get('rand',1):q=rgb(S['schaum'])
      cc.append(q)
    m.mesh(v,[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)],np.array(cc),SATIN)
   eye(m,s,H,(h*.80,.60,.34),.060,S.get('eye','1c2a30'),tall=1.1);m.horn(P(h*.10,.58,.0),(h*.45,1,-.15),.22,.070,c,c,(-h*.35,0,-.3),SATIN,10,8,.6)
   if S.get('welle'):
    for i in range(7):
     u=.26+.10*i;x,y,z=shape(u,.86);B=P(h*x,y,z);a=L01(12);K=[B+V(h*.05*sin(g*4),-.10*sin(g*3.2),.20*S['welle']*(1.2-u*.3)*sin(g*2.1)) for g in a];m.loft(K,[(.075*(1-g*.55),.03) for g in a],[mix(S['tief'],'ffffff',g**.7) for g in a],8,SATIN,.5);[m.ball(K[-1-(e%2)]+V(.10*sin(e*2.1+i),.07*cos(e*3.1+i),.05*sin(e*1.3+i*2)),.030+.040*abs(sin(e*1.7+i*2.3)),'ffffff',SATIN,10) for e in range(6)]
  for i in range(S.get('finnen',1)):m.horn(P(0,-.02-.24*i,.17-.03*i),(0,-.55,1),.34-.09*i,.12-.02*i,c,S['tief'],(0,-.35,0),SATIN,14,9,.25,(1,0,0),.62)
  q=L01(22);K=[P(.16*sin(t*1+u*4)*u,-.46-.78*sin(u*1.75),.02+.95*S.get('peitsche',1.)*u**1.9) for u in q];m.loft(K,[.055*(1-u*.75) for u in q],[mix(c,S['tief'],u) for u in q],9,SATIN)
  if S.get('orbs'):m.leaf(K[-1],(0,.8,-.2),.18,.05,'ffffff',S['orbs'],Z);orbs(m,t,[(.10,-.88,1.62,.065),(-.12,-.72,1.72,.045)],S['orbs'])
  grin(m,s,H+V(0,.08,-.02),(0,1,-.16),.085,.075,smile=.5);m.scale=S.get('scale',1.);m.cy=S.get('cy',-.10);m.view=(.80,-.30,-radians(30));return m
 return make

def beine(m,t,walk,c,tip,ys,z=.40,x=.27,out=.58,w=.075,joint=None,claw=None,hoch=.44):
 for h in(-1,1):
  for i,y in enumerate(ys):
   e=i-(len(ys)-1)/2;dy,dz=step(t,walk,pi*(i%2)+(pi if h>0 else 0),.12,.10);q=V(h*x,y,z);k=V(h*(x+(out-x)*.72),y-e*.10+dy*.5,hoch+dz);f=V(h*out,y-e*.17+dy,.02+dz);m.loft([q,k],[w*1.1,w],c,10,SATIN);m.ball(k,w*1.12,joint or c,SATIN,12);m.horn(k,f-k,np.linalg.norm(f-k),w*1.02,c,tip,(h*.10,0,-.02),SATIN,10,8,power=.6)
   if claw:m.loft([k+(f-k)*.30,k+(f-k)*.44],[w*1.02,w*.96],claw,10,METAL)
def fuehler(m,H,t,c,ball,l=.40,r=.10,x=.12,kind=SATIN,vor=.10):
 for h in(-1,1):
  a=H;q=L01(8);K=[a+V(h*(x+.22*u*u),vor*u+.03*sin(t+u),l*u) for u in q];m.loft(K,[.036]*8,c,9,SATIN)
  if ball:m.ball(K[-1]+V(0,0,r*.6),r,ball,kind,18);m.ball(K[-1]+V(-r*.3,r*.72,r*1.05),r*.26,'fffbe8',GLOW,8)
def kaefer(S):
 def make(t,walk=0):
  m=Model();s=Skin(.035);c=S['c'];b=.012*sin(t);ZB=V(0,0,b);am=S.get('ameise');H=V(0,S.get('hy',.50),S.get('hz',.46)+b);hr=S.get('head',.25)
  if am:s.blob(V(0,-.52,.62)+ZB,(.31,.40,.32),c);s.blob(V(0,-.02,.50)+ZB,(.17,.24,.17),c);s.limb(V(0,-.14,.50)+ZB,V(0,-.30,.52)+ZB,.09,.09,c);s.limb(V(0,.14,.52)+ZB,H,.10,.12,c)
  else:s.blob(V(0,-.10,.36)+ZB,(.36,.52,.20),S.get('bauch',c));s.limb(V(0,.2,.40)+ZB,H,.22,.20,S.get('bauch',c))
  s.blob(H,(hr*1.05,hr*.95,hr),S.get('kopf',c))
  def paint(v,n,cc):
   if S.get('gold') and am:
    d=np.hypot((v[:,1]+.60)*.9,v[:,2]-.66-b);k=(d*6.5-(np.arctan2(v[:,2]-.66-b,v[:,1]+.60)+pi)/(2*pi))%1;cc=blend(cc,(.10-np.abs(k-.5))*16*(d<.23)*(np.abs(n[:,0])>.35),S['gold']);cc=blend(cc,(.022-np.abs(v[:,1]+.34+.10*np.sin(v[:,2]*9)))*60*(v[:,1]<-.2),S['gold'])
   return cc
  m.skin(s,paint,h=.020,kind=SATIN);m.neck(H-V(0,.12,0),(0,1,.1),S.get('hs',1.12))
  if not am:
   k0,k1=S['panzer'];T=Skin(.02);T.blob(V(0,-.20,.50)+ZB,(.47,.60,S.get('ph',.46)),k0)
   def shell(v,n,cc):
    z=v[:,2]-b
    if S.get('bernstein'):q=np.clip((z-.45)/.50,0,1);cc=np.outer(1-q,rgb('8a3602'))+np.outer(q,rgb('f08a04'));cc=blend(cc,np.clip(noise(v,4,3)-.35,0,.5),'ffc83a');cc=blend(cc,cracks(v,2.4,.018,3)*.35,'7a3202')
    if S.get('punkte'):
     for x,y,w,r in((.0,.0,.96,.0),(.27,.12,.80,.12),(.40,-.22,.68,.115),(.20,-.30,.92,.125),(.30,-.56,.72,.10),(.10,.26,.80,.075),(.45,.12,.56,.07),(.12,-.62,.76,.07)):
      for h in(-1,1):cc=blend(cc,(r-np.linalg.norm(v-V(h*x,y,w+b),axis=1)*.80+.012)*40,S['punkte'])
    if S.get('kern'):
     d=np.hypot(v[:,0]/.30,(v[:,1]+.20)/.40);cc=blend(cc,(1-d)*14*(n[:,2]>0),S['kern'][0]);cc=blend(cc,(1-d)*14*(n[:,2]>0)*np.clip(cracks(v,5,.05,2)*(1 if S.get('gold') else .0)+np.clip(noise(v,7,3),0,1)*.8,0,1),S['kern'][1]);cc=blend(cc,(.10-np.abs(d-1.06))*20*(n[:,2]>0),S.get('gold') or k1)
    cc=blend(cc,(.012-np.abs(v[:,0]))*90*(not S.get('kern'))*(n[:,2]>.05)*(not S.get('bernstein') or bool(S.get('gold'))),S.get('gold') or mix(k0,'000000',.75))
    return blend(cc,(.445+.05*np.cos(v[:,1]*4)-z)*22,S.get('gold') or k1)
   T.blob(V(0,.16,.45)+ZB,(.36,.25,.30),S.get('schild',k0));m.skin(T,shell,h=.019,kind=SATIN,soft=.012)
   if S.get('kern'):m.ball(V(0,-.20,.72)+ZB,(.31,.41,.31),S['kern'][0],GLOW if 0 else SATIN,30);m.ball(V(-.10,-.02,.93)+ZB,(.05,.07,.03),'f4ffd0',GLOW,12)
   for x,y,w in((-.13,.02,.93),(.10,-.02,.945)):0 if S.get('kern') else m.ball(V(x,y,w+b-.46+S.get('ph',.46)),(.055,.08,.018),'fff4d8',SATIN if not S.get('bernstein') else GLOW,12,(x*.5,.3,1))
   if S.get('nieten'):
    for i in range(14):a=2*pi*i/14;o,n=T.at(V(0,-.20,.50)+ZB,(sin(a),cos(a)*1.2,.10));m.ball(o,(.035,.035,.02),S['nieten'],METAL,10,n)
   if S.get('zacken'):
    for h in(-1,1):
     for i in range(6):q=i/5;o,n=T.at(V(0,-.20,.50)+ZB,(h,.75-1.7*q,.02));m.horn(o-n*.03,unit(n+V(0,-.8,.10)),.26,.085,k0,S.get('gold') or k1,(0,-.2,.1),SATIN,10,8,.45)
    for i in range(3):m.horn(V(0,-.15-.26*i,.94-.05*i)+ZB,(0,-1,.55),.26,.08,k0,S.get('gold') or k1,(0,-.2,.1),SATIN,10,8,.5)
  else:
   for h in(-1,1):
    if S.get('kiefer'):q=L01(9);B=H+V(h*hr*.45,hr*.78,-hr*.45);z=S.get('kz',1.);m.loft([B+V(h*.10*sin(u*3),.24*u,-.10*u)*z for u in q],[(.062*(1-u)**.6+.004)*z for u in q],[mix(S['kiefer'],'ffe08a',u) for u in q],10,SATIN)
    q=L01(12);B=H+V(h*hr*.40,hr*.35,hr*.75);m.loft([B+V(h*(.10*u+.12*sin(u*2)),.10*u+.42*max(0,u-.35),.42*sin(min(1,u*1.7)*1.5)-.62*max(0,u-.45)) for u in q],[(.036+.012*(u>.5))*(1 if u<.9 else .8) for u in q],c,9,SATIN);m.ball(B+V(h*(.10+.12*sin(2)),.10+.42*.65,.42*sin(1.5)-.62*.55),.040,c,SATIN,12)
   if S.get('gold'):
    for i,(y,z_,l) in enumerate([(.10,.64,.18),(-.08,.65,.20),(-.40,.92,.22),(-.60,.93,.24),(-.78,.84,.20)]):m.horn(V(0,y,z_-.02)+ZB,(0,-.25,1),l,.085,S['gold'],'ffe27a',(0,-.15,0),SATIN,10)
    for h in(-1,1):o,n=s.at(V(0,-.02,.50)+ZB,(h,.2,.5));m.ball(o,(.11,.13,.035),S['gold'],METAL,16,n)
  ys=(.30,.02,-.26,-.52) if S.get('acht') else (.26,-.06,-.40);l=S.get('lang',1.)
  beine(m,t,walk,S.get('bein',c),S.get('fuss',c),(.12,-.02,-.16) if am else ys,.46 if am else .34,.12 if am else .28,(.62 if am else .60)*l,S.get('bw',.075),claw=S.get('gold') if S.get('ringe') else None,hoch=.60 if am else .40*l)
  for h in(-1,1):
   if S.get('scheibe'):o,n=s.at(H,(h*.62,.74,.10));m.ball(o,(hr*.42,hr*.46,hr*.18),S['scheibe'],GLOW if S.get('leucht') else SATIN,20,n,Z);m.ball(o+n*hr*.13,(hr*.17,hr*.28,hr*.10),S.get('pupille','1c1420'),SATIN,14,n,Z);m.ball(o+n*hr*.20+V(-.02,0,.04),(.018,.018,.01),'ffffff',GLOW,8)
   else:eye(m,s,H,(h*.56,.80,.12),S.get('er',.068),S.get('eye','2a1c18'),white=S.get('weiss'),tall=1.15)
   if S.get('lid'):o,n=s.at(H,(h*.60,.74,.52));m.loft([o+V(h*.10,-.04,.05),o+n*.02,o+V(-h*.08,.05,-.03)],[.02,.042,.02],S['lid'],8,SATIN)
  if S.get('fuehler'):fuehler(m,H+V(0,.02,hr*.70),t,S.get('fc',c),S['fuehler'],S.get('fl',.34),S.get('fr',.10),.09,GLOW if S.get('leucht') else SATIN)
  if S.get('zange'):
   for h in(-1,1):
    q=L01(16);z=S['zange'];B=H+V(h*hr*.62,hr*.45,hr*.35);K=[B+V(h*(.42*sin(u*2.7)),.30*u,.78*u)*z for u in q];m.loft(K,[.085*z*(1-u*.80) for u in q],[mix(c,'ffcf5a',u) for u in q],12,SATIN)
    for i in(5,9,12):m.horn(K[i],(-h*.9,.1,.5),.16*z,.045*z,c,'ffcf5a',(0,0,.3),SATIN,8)
  if S.get('krone'):
   for i in range(5):a=(i-2)*.5;m.horn(H+V(sin(a)*hr*.72,hr*.42,hr*.72),(sin(a)*.8,.2,1),.24-.05*abs(i-2),.040,S['krone'],'ffe27a',(0,-.25,0),METAL,8)
  if S.get('kragen'):fur(m,s,[(H-V(0,.17,.05),(sin(a),.35,cos(a))) for a in np.linspace(-2.6,2.6,15)],.17,.075,S['kragen'],'ffffff',.35)
  if S.get('mund',1):grin(m,s,H+V(0,.06,-.08),(0,1,-.30),.050,.022,smile=.5,tongue=None)
  m.scale=S.get('scale',1.);m.sy=.90;m.cy=S.get('cy',-.06);return m
 return make

def libelle(S):
 def make(t,walk=0):
  m=Model();s=Skin(.03);c,o2=S['c'],S['akzent'];O=V(0,0,.40+.05*sin(t));P=lambda *a:O+V(*a);s.blob(P(0,.10,.52),(.17,.25,.19),c);H=P(0,.44,.56);s.blob(H,(.19,.16,.17),c);s.limb(P(0,.2,.52),H,.10,.10,c);q=L01(10);K=[P(.10*sin(t+u*2)*u,-.08-1.12*u,.50-.10*u+.02*sin(u*9)) for u in q]
  for i in range(9):s.limb(K[i],K[i+1],.108-.006*i,.100-.006*i,c)
  A=np.array(K)
  def paint(v,n,cc):
   y=-(v[:,1]+.08)/1.12*9;cc=blend(cc,(.26-np.abs((y%1)-.5))*9*(v[:,1]<-.12)*(n[:,2]>.1),o2);cc=blend(cc,(.05-np.minimum(y%1,1-y%1))*26*(v[:,1]<-.12),mix(c,'000000',.7));return blend(cc,(n[:,2]-.55)*5*(np.abs(v[:,1]-.10)<.16)*(np.abs(v[:,0])>.03),o2)
  m.skin(s,paint,h=.019,kind=SATIN,soft=.012);m.neck(P(0,.28,.52),(0,1,0),1.18);m.horn(K[-1],(0,-1,-.1),.16,.05,o2,S.get('spitze','d8401c'),(0,0,.1),SATIN)
  f=.62+.34*sin(t*2 if walk else t);pc=S['fluegel']
  def irid(x,y,e):
   k=.5+.5*sin(x*7+y*9);j=.5+.5*sin(x*5-y*12+1.7);q=mix(mix(pc[0],pc[1],k),pc[2],j*.55);g=min(1,abs(sin(atan2(y,x+.05)*11))*3.4)*min(1,abs(sin(x*13+y*4))*5);return rgb(S.get('rand','3a3a58')) if e>.965 else q*(.80+.20*g)
  for h in(-1,1):
   for y,sw,l,df in((.14,.10,1.22*S.get('fz',1.),0),(-.04,-.40,1.05*S.get('fz',1.),-.42)):
    a=f+df;X=unit(V(h*cos(a),sw,sin(a)));Y=unit(np.cross(X,V(0,-sin(a)*0-.0,1)*h+V(0,.0,0)));Y=unit(V(0,.80,.60)-X*np.dot(X,V(0,.80,.60)));pane(m,P(h*.09,y,.68),X,Y,[(0,0),(.18*l,.08),(.55*l,.23),(.88*l,.24),(1.0*l,.04),(.86*l,-.18),(.45*l,-.17),(.12*l,-.06)],irid,.02)
   o,n=s.at(H,(h*.78,.52,.22));m.ball(o-n*.02,(.125,.135,.10),S['auge'],GEM,22,n,Z);m.ball(o+n*.075+V(-h*.01,.01,.05),(.028,.03,.012),'ffffff',GLOW,10);m.ball(o+n*.080,(.040,.055,.015),mix(S['auge'],'000000',.65),SATIN,12,n,Z)
   for i,y in enumerate((.24,.10,-.02)):sg=.05*sin(t+i);m.loft([P(h*.10,y,.40),P(h*.30,y+.05-.08*i,.30+sg),P(h*.30,y+.08-.14*i,.06+sg)],[.036,.030,.016],mix(c,'000000',.45),8,SATIN);S.get('gold') and m.horn(P(h*.30,y+.08-.14*i,.10+sg),(0,.1,-1),.14,.028,S['gold'],None,(0,0,0),METAL,7)
   if not S.get('gold'):q2=L01(8);m.loft([H+V(h*.06,.02,.15)+V(h*.16*u,-.10+.30*u*0-.16*u,.10*sin(u*3)) for u in q2],[.022]*8,o2,7,SATIN)
  if S.get('gold'):
   for h in(-1,1):
    for i,(l,e) in enumerate([(.36,.9),(.26,.4)]):m.horn(H+V(h*.10,-.02,.12-.05*i),(h*(.45+.4*i),-.55,e),l,.055,S['gold'],'ffe27a',(0,-.15,.1),METAL,9,8,.5)
    o,n=s.at(P(0,.10,.52),(h*.8,.2,.6));m.ball(o,(.10,.15,.03),S['gold'],METAL,18,n);m.crystal(o,n,.06,.045,S['auge'],'d4fbff',6,GEM,.4)
   m.horn(H+V(0,.10,.13),(0,.1,1),.26,.05,S['gold'],'ffe27a',(0,-.3,0),METAL)
  grin(m,s,H+V(0,.05,-.06),(0,1,-.45),.045,.02,smile=.5,tongue=None);m.scale=S.get('scale',1.);m.cy=S.get('cy',-.28);m.sy=.90;m.view=(.92,-.30,-radians(27));return m
 return make

def krabbe(S):
 def make(t,walk=0):
  m=Model();m.idle=.34;s=Skin(.04);c=S['c'];b=.015*sin(t);H=V(0,.02,.50+b);s.blob(H,(.50,.36,.27),c);s.blob(H+V(0,.12,-.08),(.38,.30,.19),S['belly'])
  for i in range(7 if S.get('stachel') else 2):x=(i-3)*.13 if S.get('stachel') else (i-.5)*.22;s.blob(H+V(x,.02,.235-abs(x)*.22),.060,c)
  m.skin(s,lambda v,n,cc:blend(cc,np.clip(n[:,2]-.3,0,1)*.4,mix(c,'ffffff',.25)),h=.021,kind=SATIN,soft=.02);hot=S.get('gold')
  if S.get('stachel'):
   for i in range(7):x=(i-3)*.13;m.horn(H+V(x,.0,.25-abs(x)*.24),(x*1.2,-.1,1),.15,.055,c,hot,(0,-.15,0),SATIN,8)
  for h in(-1,1):
   eye(m,s,H,(h*.42,.86,.20),.082,S.get('eye','f0a01c'),white='ffd23c',tall=1.05);o,n=s.at(H,(h*.42,.80,.56));m.loft([o+V(h*.13,-.02,.07),o+n*.02,o+V(-h*.10,.05,-.03)],[.022,.05,.022],mix(c,'000000',.35),8,SATIN)
   for i,(a,y) in enumerate([(.55,.16),(.10,.04),(-.35,-.10)]):
    dy,dz=step(t,walk,(i%2)*pi+(h>0)*pi,.10,.09);q=H+V(h*.40,y,-.06);k=V(h*(.70+.05*(i==1)),y+.18*a+dy*.5,.42+dz);f=V(h*(.86+.05*(i==1)),y+.40*a+dy,.0+dz);m.loft([q,k],[.085,.092],c,11,SATIN);m.ball(k,.095,c,SATIN,14);hot and m.loft([k+(f-k)*.16,k+(f-k)*.30],[.092,.086],hot,11,METAL);m.horn(k,f-k,np.linalg.norm(f-k)*1.02,.092,c if 0 else S['blau'],mix(S['blau'],'000000',.35),(h*.08,0,-.05),SATIN,11,8,power=.55)
   # arm and horseshoe magnet
   E=H+V(h*.60,.16,.06);A=H+V(h*.74,.14,.36+.02*sin(t+h));m.loft([H+V(h*.42,.12,.04),E,A],[.10,.11,.115],c,12,SATIN);hot and m.ball(E+V(0,.08,.12),(.10,.10,.06),hot,METAL,16,(0,1,.2)) 
   if hot:m.ball(E+V(0,.13,.12),(.055,.055,.03),S['blau'],GEM,14,(0,1,.2))
   q=L01(22);z=S.get('mz',1.);col=S['rot'] if h<0 else S['blau2'];ot=S['blau2'] if h<0 else S['rot'];K=[];c_=A+V(0,0,.34*z)
   for u in q:g=-pi/2+(-h)*0+h*(.05-4.0*u*1.0)*-1;K.append(c_+V(h*0+cos(-pi/2+h*u*4.05)*.33*z,.04,sin(-pi/2+h*u*4.05)*.33*z))
   K=[V(*k_) for k_ in K];n0=5;m.loft(K[:n0+1],[(.160*z,.135*z)]*(n0+1),ot if S.get('zwei') else c,12,SATIN);m.loft(K[n0:18],[(.165*z,.140*z)]*(18-n0),col,14,SATIN);m.loft(K[17:],[(.172*z,.146*z)]*5,'c8c8d4',4,METAL,smooth=False)
   m.loft(K[n0:n0+2],[(.172*z,.146*z)]*2,hot or 'f0e8e0',14,METAL)
   S.setdefault('_t',{})[h]=K[-1]
  if S.get('bogen'):
   a,b_=S['_t'][-1],S['_t'][1];n=9;R=np.random.RandomState(int(t*3)%7);K=[a+(b_-a)*i/n+V(0,.0,(.09*(1 if i%2 else -1)+.03*R.randn()) if 0<i<n else 0) for i in range(n+1)];m.loft(K,[.030]*(n+1),'5ac8ff',7,GLOW,smooth=False);m.loft(K,[.014]*(n+1),'f0fdff',6,GLOW)
  o,n=s.at(H,(0,1,-.12));m.loft([o+V(x,.02-abs(x)*.12,-.02*cos(x*14)) for x in np.linspace(-.13,.13,9)],[.013]*9,'4a1a14',6,SATIN)
  m.scale=S.get('scale',1.);return m
 return make

def schnecke(S):
 def make(t,walk=0):
  m=Model();s=Skin(.05);c,be=S['c'],S['belly'];w=.03*sin(t);q=.05*sin(t) if walk else 0;s.tube([(0,-.98+q,.07),(0,-.55,.13),(0,0,.17),(0,.36,.20)],[.05,.16,.22,.23],c);H=V(0,.50,.98+w);s.tube([(0,.36,.22),(0,.44,.55),H],[.24,.20,.20],c);s.blob(H,(.235,.215,.225),c)
  def paint(v,n,cc):
   cc=blend(cc,(n[:,1]-.35)*5*(v[:,2]<H[2]-.18),be)
   for y,z in((-.62,.17),(-.30,.24),(.02,.26),(.22,.40),(-.80,.10)):cc=blend(cc,(.050-np.hypot(v[:,1]-y,v[:,2]-z))*50*(np.abs(n[:,0])>.3),be)
   return cc
  m.skin(s,paint,h=.022,kind=SATIN);m.neck(H-V(0,0,.20),(0,.2,1),1.12)
  T=Skin(.03);C=V(0,-.24,.70+w*.5);T.blob(C,(.34,.50,.50),S['haus'][0]);T.limb(C+V(0,.30,-.28),C+V(0,.46,-.42),.16,.10,S['haus'][0])
  def spiral(v,n,cc):
   d=np.hypot(v[:,1]-C[1],v[:,2]-C[2])/.50;a=np.arctan2(v[:,2]-C[2],v[:,1]-C[1])/(2*pi);k=(np.log(d+.08)*1.55+a)%1
   if S.get('kristall'):cc=cc*(.62+.75*cracks(v,5.2,.02,4,True))[:,None];cc=blend(cc,cracks(v,5.2,.016,4)*.55,'f0c8ff')
   else:cc=blend(cc,np.clip(.55-np.abs(k-.62)*1.6,0,.6),S['haus'][1])
   return blend(cc,(.085-np.minimum(k,1-k))*16*(np.abs(n[:,0])>.12),S.get('gold') or S['haus'][2])
  m.skin(T,spiral,h=.020,kind=GEM if S.get('kristall') else SATIN)
  if S.get('kristall'):
   for i,(y,z,l) in enumerate([(-.20,1,.42),(-.02,1,.30),(-.40,1,.32),(.12,.8,.20),(-.58,.7,.26)]):o,n=T.at(C,(.12*(-1)**i,(y+.22)*1.5,z));m.crystal(o-n*.06,n,l,.10,'8a28d8','f0c0ff',6,GEM,.5,i)
   for i in range(14):a=i/13*2-1;[m.leaf((h*.20,-.75+.85*(a+1)/2,.17),(h,-.25*a,-.42+.12*sin(i*1.9+t)),.27,.115,'a8a0f0','f0dcff',(h*.4,0,1),-.18,.12,.9) for h in(-1,1)]
   for h in(-1,1):
    for i in range(5):m.leaf((h*.17,.40,.62-.09*i),(h,.25,-.5),.24,.085,'b0a4f4','f0dcff',(0,.6,.6),-.1,.15,.9)
   m.ball((0,.66,.60),(.07,.08,.03),S['gold'],METAL,16,(0,1,.1));m.crystal((0,.67,.60),(0,1,.1),.07,.05,'2f9cf0','d4f4ff',6,GEM,.4)
  o,n=T.at(C,(.45,-.35,.9))
  for sg in(1,-1):
   o,n=T.at(C,(.50*sg,-.30,.80));m.flower(o+n*.05,n,.15,'ffffff','ffc83a',tip='ffeef4')
   for i in range(6):a=i*1.05;x=unit(np.cross(n,(0,1,.2)));y=np.cross(n,x);m.leaf(o,x*cos(a)+y*sin(a)+n*.35,.25,.08,'4c8a18','9ccc34',n,.1,.22,.75)
  for h in(-1,1):
   e=H+V(h*(.17+.02*sin(t+h)),.03,.50);m.loft([H+V(h*.09,.02,.17),H+V(h*.13,.02,.34),e],[.050,.042,.042],c,10,SATIN);m.ball(e+V(0,0,.05),.092,c,SATIN,18);m.ball(e+V(0,.075,.06),(.048,.052,.025),'24304a',SATIN,14,(0,1,.1));m.ball(e+V(-.015,.098,.08),.014,'ffffff',GLOW,8)
   eye(m,s,H,(h*.50,.86,.05),.062,'2a3450',tall=1.25);o,n=s.at(H,(h*.76,.64,-.18));m.decal(s,o,n,Z,oval(.05,.036),'f49ab4')
  grin(m,s,H+V(0,.06,-.07),(0,1,-.14),.070,.075,smile=.45);m.scale=S.get('scale',1.);m.sy=.90;m.cy=S.get('cy',-.20);return m
 return make
PLAN.update({'fisch':fisch,'qualle':qualle,'rochen':rochen,'kaefer':kaefer,'libelle':libelle,'krabbe':krabbe,'schnecke':schnecke})
K2={
 'laternfisch':('fisch',dict(c='2c3a78',belly='5a6a9c',bz=.26,fat=.40,hell='4a5ca8',flosse=('2a3c86','6a8ae0'),zack=.20,tupf='6ab0ff',tn=9,eye='ffa01c',weiss='ffe07a',er=.13,ey=.42,maul=(1.02,.16,.44,(.17,.050)),lampe=('ffd23c',None),scale=1.06)),
 'abgrundlaterne':('fisch',dict(c='26307a',belly='8a94c8',bz=.24,fat=.47,hell='3a50b0',flosse=('24328c','5ab0ff'),fz=1.25,zack=.26,tupf='6ad0ff',tn=30,bart=1,eye='ff8a1c',weiss='ffd24a',er=.115,ey=.50,lid='1c2260',maul=(1.15,.22,.56,(.30,.055)),lampe=('ffd23c','f0a01c'),schleier=.95,rueck=1.2,scale=.92)),
 'funkenkoi':('fisch',dict(c='2450c8',kopf='ffd01c',belly='fff0c0',bz=.32,fat=.33,flosse=('2450c8','ffd428'),line=.86,hart=1,zack=.18,fz=1.12,zick='ffd428',schuppen=1,eye='1c2a50',er=.085,gh=.12,faden=('ffd428','f0a01c'),fn=2,fl=.34,scale=.98)),
 'blitzkarpfen':('fisch',dict(c='e8b41c',kopf='ffd23c',belly='fff4cc',bz=.30,fat=.29,lang=.30,flosse=('2048c0','ffd83c'),line=.86,hart=1,zack=.24,fz=1.30,schuppen=1,schleier=1.05,eye='2a70e0',er=.075,lid='c88a10',gh=.13,faden=('ffd83c','f8c020'),fn=4,fl=.58,cy=-.26,scale=.80)),
 'mw362':('fisch',dict(c='2f78d8',belly='f4f8ff',bz=.44,wal=1,fat=.40,hell='4a94ee',flosse=('5a9cf0','bfe0ff'),zack=.03,rueck=0,tupf='e4f4ff',tn=20,eye='1c2844',weiss=None,er=.085,ey=.05,gw=.075,gh=.02,blush='f48ab0',horn=.78,scale=.98)),
 'narwalkoenig':('fisch',dict(c='2044b4',belly='eaf2ff',bz=.42,wal=1,fat=.38,lang=.12,hell='3a6ae0',flosse=('3a7ae8','e0f0ff'),zack=.10,fz=1.25,rueck=.75,tupf='ffffff',tn=22,ornament='f0c860',eye='1c2844',weiss=None,er=.070,ey=.10,lid='182c80',gw=.07,gh=.02,horn=1.10,cy=.12,scale=.82)),
 'seifenqualle':('qualle',dict(c='a8c0f8',hell='f0f4ff',saum='b8c8fc',faeden=('a4b4f4','f8b4e0'),orbs='f4b0e0',blush='f8a8cc',eye='2a2c50',scale=1.02)),
 'perlenschimmer':('qualle',dict(c='c4b0f6',hell='f8eeff',saum='e4c8fa',streif='f4dcff',faeden=('b8a8f4','f4b4e8'),tn=10,tl=.82,td=.045,knospe=0,ruesche=1,krone=('f09ce0','fff0fc'),orbs='eeb0f0',blush='f8a8cc',eye='2a2c50',scale=.88)),
 'mw377':('qualle',dict(c='2a7ae0',hell='5aa4f4',arme=('2a7ae0','ffcc20'),rune='ffc400',auge='ffb814',eye='2a1c14',scale=.98)),
 'runenoktopus':('qualle',dict(c='2440c0',hell='4a6ae4',arme=('2440c0','f4c43c'),al=1.18,hebt=.34,rune='f0ac10',rn=.92,auge='e89c14',eye='c8501c',braue='f0b838',stern='f0b838',scale=.90)),
 'schaumrochen':('rochen',dict(c='2c9c8c',hell='7ae0c4',tief='14585c',belly='e8f8e4',schaum='dff8ec',wirbel=[(.62,.60,.26),(.34,.72,.18)],rand=0,scale=1.02)),
 'brandungsmanta':('rochen',dict(c='1c8c88',hell='70dcc8',tief='0c4a54',belly='f4fbf0',schaum='ffffff',wirbel=[(.66,.50,.24),(.40,.68,.18),(.84,.62,.13)],weit=1.10,welle=1.0,finnen=2,peitsche=1.15,orbs='8adcf8',scale=.88)),
 'schleimschneck':('schnecke',dict(c='6f9cf0',belly='f6e4d0',haus=('a848d0','e08af4','5a1c88'),scale=1.02)),
 'kristallschneck':('schnecke',dict(c='7ca0f4',belly='fbeee0',haus=('9a34d8','e08af4','5a1c88'),kristall=1,gold='e0a83a',scale=.94)),
 'magnetkrabb':('krabbe',dict(c='d8342c',belly='f0c8a0',blau='2c58c0',rot='e03428',blau2='2c62d0',scale=.98)),
 'polkrabbe':('krabbe',dict(c='c02428',belly='e8b890',blau='1c44b0',rot='d02828',blau2='2050c4',gold='e8b43a',stachel=1,mz=1.06,bogen=1,scale=.88)),
 'bernsteinlaus':('kaefer',dict(c='b86a2c',kopf='e8a85c',bauch='8a4a1c',bein='a85a20',fuss='7a3c10',panzer=('e88a10','8a4408'),bernstein=1,kragen='f4e0c4',fuehler='ffb41c',fc='a85a20',eye='2a1810',scale=1.10)),
 'bernsteinkoenig':('kaefer',dict(c='b86a14',kopf='c8801c',bauch='7a4410',bein='c07818',fuss='6a3408',panzer=('f09a14','8a4408'),bernstein=1,gold='e8a424',ringe=1,kragen='f4e0c4',fuehler='ffb41c',fr=.08,fl=.26,fc='a85a20',zange=.92,head=.23,eye='ffb01c',weiss='ffe08a',er=.055,lid='7a4410',lang=1.10,bw=.085,scale=1.0)),
 'mw156':('kaefer',dict(c='2a2850',panzer=('ee3c34','2a2850'),punkte='221f40',bw=.085,lang=.86,head=.29,hy=.52,scheibe='ffee9a',pupille='1c1a34',fuehler='34325c',fc='e0483c',fr=.095,scale=1.10)),
 'punktgigant':('kaefer',dict(c='342c5c',panzer=('e83c28','2a2248'),punkte='221a3a',gold='f0b83a',ringe=1,zacken=1,head=.26,eye='e0401c',weiss='ffd84a',er=.072,lid='f0b83a',krone='f0b83a',fuehler='3a3260',fc='d84030',fr=.090,fl=.40,lang=1.08,bw=.085,scale=.98)),
 'akkuwicht':('kaefer',dict(c='a688d0',bauch='3a3048',panzer=('a688d0','4a3a64'),schild='b498dc',kern=('86e01c','d8ff6a'),scheibe='a4f03c',leucht=1,pupille='e8ffb0',fuehler='9cf02c',fc='5a4678',bein='7a58a4',fuss='3c2c54',mund=0,scale=1.08)),
 'reaktorkaefer':('kaefer',dict(c='6e48a0',bauch='2e2640',panzer=('6e48a0','3a2a54'),schild='7c54b0',kern=('74d814','f0ff9a'),gold='d8a83a',ringe=1,nieten='f0c04a',scheibe='a4f03c',leucht=1,pupille='e8ffb0',lid='4a3070',fuehler='9cf02c',fc='5a4678',bein='7a54ac',fuss='2c1e44',acht=1,lang=1.12,bw=.088,mund=0,scale=.99)),
 'lackameise':('kaefer',dict(c='c02a2c',ameise=1,head=.27,hy=.42,hz=.60,kiefer='f0a81c',eye='2a1416',bein='a82224',fuss='781418',bw=.052,lang=1.05,mund=0,scale=1.12)),
 'panzerameise':('kaefer',dict(c='b82228',ameise=1,head=.27,hy=.42,hz=.60,gold='f4b82c',kiefer='f4a81c',kz=1.3,eye='2a1416',lid='7a1418',bein='b02428',fuss='f4b82c',bw=.075,lang=1.12,mund=0,scale=1.08)),
 'glanzlibelle':('libelle',dict(c='1f8c84',akzent='f0882a',auge='2cc8c0',fluegel=('b8d8ff','f0c0fa','a8f4f0'),scale=.90)),
 'prismenlibelle':('libelle',dict(c='2a88a0',akzent='f0a02c',auge='28d4d8',fluegel=('a8ccff','f4b4f4','a0f4ec'),gold='e89a24',fz=1.12,rand='5a3a18',scale=.82)),
 # quadrupeds with new parts
 'sumpflurch':('quad',dict(c='fba8bc',belly='fdeede',muzzle='fcb0c4',p='fba8bc',toe='fba8bc',claw=None,leg=.22,fat=.225,long=.38,neck=.12,head=.33,snout=-.08,nose=.46,es=1.05,ed=(.62,.74,.10),kiemen=('e0507c','f884a4'),kn=3,eye='2a1a24',nosec=None,tail='lizard',ts=.78,blush='f46a84',coat=None,kind=SATIN,scale=1.18)),
 'korallenaxol':('quad',dict(c='fba4c0',belly='fdf0ea',muzzle='fcb0c8',p='fba4c0',toe='fba4c0',claw='fff0f0',leg=.34,fat=.23,long=.42,neck=.28,head=.29,snout=-.02,nose=.46,kiemen=('dc4478','fa8cac'),kn=4,kl=1.35,eye='c87a1c',nosec=None,tail='lizard',ts=1.0,saum=('e8507c','ffc0cc'),coat=None,kind=SATIN,cy=-.14,scale=.98)),
 'voltmaus':('quad',dict(c='98d020',belly='f8ecd0',muzzle='f8ecd0',mark='rueck',mc='2c3050',p2='f8ecd0',toe='f8ecd0',claw='c8b8a0',leg=.28,fat=.26,long=.32,neck=.20,head=.33,snout=.05,ears=None,dosen=1.0,backe='f8c81c',tail='blitz',tc=('2c3050','ffd01c'),fl=.8,scale=1.14)),
 'voltknall':('quad',dict(c='90c81c',belly='f4e4c8',muzzle='f4e4c8',mark='rueck',mc='262a48',claw='ffffff',leg=.34,fat=.30,long=.40,neck=.26,head=.29,snout=.10,nose=.42,backe='f8c81c',ears='point',ek=.7,ec='90c81c',ei='262a48',dosen=.72,dseite=1,back='fur',bc=('20243e','40486e'),bs=1.4,bn=7,tail='blitz',ts=1.1,zwei=1,tc=('262a48','ffd01c'),eye='1c2030',fang=.10,cy=-.08,scale=.98)),
 'stromhase':('quad',dict(c='8a60c0',belly='fbeed8',muzzle='fff6ea',p2='fff6ea',toe='fff6ea',claw=None,leg=.26,fat=.25,long=.26,neck=.26,head=.32,snout=.04,ears='long',ek=.92,ei='ffcc1c',eye='2a78d8',mark='blitz',mc='ffd01c',backe='ffcc1c',ruff=('fbeed8','ffffff',.20),tail='puff',ts=1.5,tc=('fbeed8','ffffff'),fl=.8,scale=1.0)),
 'blitzlaeufer':('quad',dict(c='7c50b4',belly='f4e4cc',muzzle='fbf0e0',p2='ffcc1c',toe='fbf0e0',claw='fff8e8',leg=.56,fat=.21,long=.42,neck=.34,head=.255,snout=.13,nose=.40,lw=.088,ears='long',ek=1.05,ei='ffcc1c',eye='f0a01c',lid='4a2c78',mark='blitz',mc='ffd01c',ruff=('f8ead4','ffffff',.28),tail='puff',ts=1.5,tc=('f8ead4','ffffff'),fl=.8,cy=-.06,scale=.86)),
}
KIT.update({i:PLAN[p](deep(S)) for i,(p,S) in K2.items()})
D={**D,**{i:KIT[i] for i in K2}};ALL={**ALL,**D}
