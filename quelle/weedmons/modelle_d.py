"""First generation, second group."""
from modelle_c import *
from modelle_b import noise
PITCH=-radians(23)
class Flat:
 """Stands in for a skin where a face sits on a flat facet."""
 def __init__(s,p,n):s.p,s.n=V(p),unit(n)
 def at(s,c,d):d=unit(d);c=V(c);return c+d*(np.dot(s.p-c,s.n)/max(.05,np.dot(d,s.n))),s.n
 def march(s,q,d,far=2.):q=np.array(q,float).reshape(-1,3);return q-((q-s.p)@s.n)[:,None]*s.n
 def normal(s,q):return np.broadcast_to(s.n,np.asarray(q).reshape(-1,3).shape).copy()
def fan(m,o,A,B,a0,a1,l,c,tip,ribs=6,notch=.13,cup=.0,kind=SATIN,inner=0,line=.72,hart=0):
 """Webbed fin or wing membrane: spread from a0 to a1 in the plane of A and B."""
 A,B=unit(A),V(B);B=unit(B-A*np.dot(A,B));N=np.cross(A,B);k=ribs*6+1;R=8;v=[];cc=[];L_=l if callable(l) else (lambda q:l)
 for j in range(R+1):
  s=inner+(1-inner)*j/R
  for i in range(k):
   q=i/(k-1);a=a0+(a1-a0)*q;w=abs(cos(pi*ribs*q));r=L_(q)*s*(1-notch*(1-w)*s**3)
   v.append(V(o)+(A*cos(a)+B*sin(a))*r+N*cup*(r*r+.10*(1-w)*r));cc.append(mix(c,tip,s**1.4 if not hart else min(1,max(0,(s-.52-.20*(1-w))*9)))*(line+(1-line)*min(1,(1-w)*3.2)))
 m.mesh(v,[(j*k+i,j*k+i+1,j*k+k+i+1,j*k+k+i) for j in range(R) for i in range(k-1)],np.array(cc),kind)
def pane(m,o,X,Y,pts,colour,dome=.05):
 """Rounded butterfly wing. pts is the outline, colour gets (x,y,edge 0..1)."""
 X,Y=unit(X),unit(Y);N=np.cross(X,Y);P=np.array(pts,float);k=len(P)*8;t=np.linspace(0,len(P),k,endpoint=False);i=t.astype(int);f=(t-i)[:,None];n=len(P)
 a,b,c,d=P[(i-1)%n],P[i],P[(i+1)%n],P[(i+2)%n];E=.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3);ce=E.mean(0);v=[];cc=[];R=26
 for r in range(R+1):
  s=r/R
  for q in ce+(E-ce)*s:v.append(V(o)+X*q[0]+Y*q[1]+N*dome*(1-s*s));cc.append(rgb(colour(q[0],q[1],s)))
 m.mesh(v,[(r*k+j,r*k+(j+1)%k,r*k+k+(j+1)%k,r*k+k+j) for r in range(R) for j in range(k)],np.array(cc),SATIN)
def orbs(m,t,spec,c,hi='ffffff'):
 for i,(x,y,z,r) in enumerate(spec):
  p=V(x,y,z+.05*sin(t+i*1.9));m.ball(p,r,c,GEM,16);m.ball(p+V(-r*.3,r*.62,r*.42),r*.24,hi,GLOW,8)
def blend(c,k,d):k=np.clip(k,0,1)[:,None];return c*(1-k)+rgb(d)*k

def emperor(t,walk=0):
 m=Model();s=Skin(.045);nv,wh,cp='18203c','f3f4ff','1f2f6e';b=.012*sin(t);m.idle=.55;ro=.07*sin(t) if walk else 0
 s.blob((0,.02,.56),(.49,.44,.50),nv);H=V(ro*.6,.06,1.24+b);s.blob((0,.02,.98),(.27,.27,.26),nv);s.blob(H,(.29,.29,.27),nv)
 def paint(v,n,c):
  z=v[:,2];c=blend(c,np.clip((n[:,1]-.05)*5,0,1)*np.clip((.40-np.abs(v[:,0]))*30,0,1)*np.clip((1.02-z)*30,0,1),wh)
  c=blend(c,np.clip((z-.66-np.abs(v[:,0])*1.1)*22,0,1)*(n[:,1]>.2)*np.clip((1.05-z)*30,0,1),'ffc93a')
  for h in(-1,1):c=blend(c,np.clip((.115-np.hypot(v[:,0]-ro*.6-h*.125,(z-H[2]-.02)*.85))*50,0,1)*(v[:,1]>.1),wh)
  return c
 m.skin(s,paint,h=.021,kind=SATIN);m.neck((0,.02,1.02),(0,0,1),1.18,.12)
 q=Skin(.04);q.blob((0,-.17,.62),(.61,.45,.52),cp);q.blob((0,-.10,.98),(.36,.28,.17),cp);m.skin(q,h=.025,kind=SATIN)
 f=Skin(.028);g=[]
 for i in range(21):a=-2.15+4.3*i/20;g.append((sin(a)*.57,-.16-cos(a)*.42,.27+.02*sin(i*2.1)))
 for h in(-1,1):
  for i in range(8):z=.27+.09*i;w=sqrt(max(.05,1-((z-.62)/.54)**2));g.append((h*(.55*w+.03),.10+.05*sin(z*3),z))
 for i in range(15):a=2*pi*i/15;g.append((sin(a)*.34,-.03+cos(a)*.28,.99-.05*cos(a)))
 for i,p in enumerate(g):f.blob(p,.074+.012*sin(i*2.7),wh)
 m.skin(f,lambda v,n,c:c*(1-.14*np.clip(-n[:,2:3]*2,0,1)),h=.026)
 m.loft([(sin(a)*.30,.0+cos(a)*.33,.95-.09*cos(a)) for a in np.linspace(-1.2,1.2,13)],[.030]*13,'f2b830',9,METAL)
 p=V(0,.37,.83);m.ball(p,(.105,.12,.05),'f7bf34',METAL,18,(0,1,.12),Z);m.crystal(p+V(0,.0,0),(0,1,.1),.10,.075,'2b86e8','9fe0ff',6,GEM,.4)
 for h in(-1,1):
  dy,dz=step(t,walk,0 if h>0 else pi,.11,.08);m.ball((h*.20,.20+dy,.055+dz),(.15,.21,.06),'f2a01c',SATIN,18,Z)
  for x in(-.085,0,.085):m.ball((h*.20+x,.38+dy-abs(x)*.5,.055+dz),(.055,.065,.05),'f7b02c',SATIN,10,Z)
  eye(m,s,H,(h*.44,.90,.06),.062,'3566bf',tall=1.2)
  for d in((h*.95,.25,-.02),(h*.75,-.62,.0)):o,n=q.at((0,-.17,.62),d);snowflake(m,o+n*.01,np.cross(Z,n),Z-n*n[2],.125,'eaf4ff')
 o,n=s.at(H,(0,1,-.08));m.horn(o-n*.03,(0,1,.12),.25,.085,'ffbb2e','f39a1c',(0,0,-.30),SATIN,14);m.horn(o-n*.03+V(0,0,-.075),(0,1,-.35),.17,.06,'e88c1a',None,(0,0,-.1),SATIN,12);m.ball(o+V(0,.055,-.045),(.04,.07,.02),'d8433a',SATIN,10,Z)
 C=H+V(0,-.02,.17);m.loft([C+V(sin(a)*.265,cos(a)*.25,0) for a in np.linspace(0,2*pi,25)],[(.03,.055)]*25,'b9cdf6',10,SATIN)
 for i in range(9):a=2*pi*i/9;w=(1.0 if i%2==0 else .72)*(1.15 if i==0 else 1);m.crystal(C+V(sin(a)*.25,cos(a)*.235,.0),(sin(a)*.38,cos(a)*.38,1),.36*w,.098,'1f78dc','bfe8ff',6,GEM,.55,i)
 m.scale=1.16;return m

def boar(t,walk=0):
 m=Model();s=Skin(.055);rd,dk,sn,hf='96230f','5e130b','dc7a62','35160f';b=.012*sin(t)
 s.tube([(0,-.50,.60),(0,-.08,.72+b),(0,.24,.76+b)],[.32,.39,.38],[rd,rd,rd]);H=V(0,.56,.70+b);s.blob(H,(.30,.30,.28),rd);s.limb(H+V(0,.05,-.03),H+V(0,.36,-.12),.21,.155,rd);m.neck((0,.32,.72),(0,1,.1),1.24)
 legs(s,t,walk,[((h*.22,y,.45),(h*.24,y,.27),(h*.25,y+.01,0),(.18,.125,.105),ph,rd) for h,y,ph in[(-1,.24,0),(1,.24,pi),(-1,-.50,pi),(1,-.50,0)]],rd)
 def paint(v,n,c):
  u=np.clip(noise(v,4,2)-.2,0,.6);c=blend(c,u*.6,'d4492a');c=blend(c,(-n[:,2]-.25)*3*(v[:,2]>.2),'d98a68');c=blend(c,(v[:,1]-.80)*9*(v[:,2]<H[2]+.02),sn);return blend(c,(.125-v[:,2])*40,hf)
 m.skin(s,paint,h=.023,kind=SATIN)
 p,n=s.at(H+V(0,.2,-.10),(0,1,-.02));m.ball(p,(.165,.13,.055),'f0a18a',SATIN,22,n,Z)
 for h in(-1,1):
  m.ball(p+n*.045+V(h*.058,0,.0),(.03,.044,.018),'5e1f1c',MATTE,12,n,Z)
  eye(m,s,H,(h*.60,.72,.24),.072,'f2a11c',white='ffd24d',tall=1.0,lid=dk);o,nn=s.at(H,(h*.52,.66,.52));m.loft([o+V(h*.13,-.03,.06),o+V(h*.02,.05,.0),o+V(-h*.07,.07,-.06)],[.03,.045,.02],dk,8,SATIN)
  k=np.linspace(0,1,9);B=H+V(h*.17,.27,-.19);m.loft([B+V(h*(.17*sin(q*2.2)),.13*q,.36*q*q-.03*sin(q*pi)) for q in k],[.058*(1-q)**.6+.003 for q in k],'fff0cf',10,SATIN)
  N=V(h*.3,1,.15);E=H+V(h*.20,-.06,.20);d=(h*.72,-.12+.05*sin(t),.62);m.leaf(E,d,.34,.14,rd,dk,N,.12,.45,1,peak=.36);m.leaf(E+V(0,.03,.02),d,.25,.09,'e07a5c','c04a36',N,.12,.42,1,peak=.36)
  for i in range(3):m.leaf(H+V(h*.26,-.02-.05*i,.06-.14*i),(h*.7,-.55,-.35-.2*i),.26,.075,rd,'d8562c',(h,.2,.5),.05,.25,.85)
 grin(m,s,H+V(0,.16,-.17),(0,1,-.55),.085,.03,smile=.3,tongue=None)
 # burning mane: overlapping flame tongues, brightest at the root
 for r,(x,n_,l0) in enumerate([(0,6,.62),(.13,5,.50),(-.13,5,.50),(.25,5,.34),(-.25,5,.34)]):
  for i in range(n_):
   q=(i+(.5 if r in(1,2) else 0))/(n_-.5);y=.44-1.08*q;z=.98+b+.10*sin(q*2.6)-.20*q*q-abs(x)*.62;l=l0*(.70+.55*sin(pi*min(1,q*1.05+.15)))*(1+.08*sin(t+i*1.7+r));w=.05*sin(t+i+r*2)
   for g,(k,c0,c1) in enumerate([(1,'ff9a12','e23208'),(.66,'ffe552','ffa018')]):m.horn((x*(.9+.12*g*(x!=0)),y+.02*g,z-.03),(x*1.3+w,-.62-.30*q,1),l*k,.185*k,c0,c1,(w,-.42,.05),GLOW,14,10,.34 if not g else .46,(1,0,0),.62)
 m.horn((0,-.80,.70),(0,-1,.35),.30,.06,rd,'ffb02a',(0,0,.4),SATIN)
 m.scale=1.24;m.sy=.86;m.cy=-.02;return m

def grub(t,walk=0):
 m=Model();s=Skin(.022);g,lg='74a516','b4cc3a';w=.05 if walk else .012
 B=[V(0,.16-.27*i,.36+w*sin(t-i*1.1)+(.0 if i<4 else -.05*(i-3))) for i in range(5)];R=[.275,.29,.275,.235,.17]
 for p,r in zip(B,R):s.blob(p,(r*1.03,r*.72,r),g)
 s.limb(B[4]+V(0,-.10,.02),B[4]+V(0,-.27,.12),.10,.045,g);H=V(0,.56,.66+.012*sin(t));s.blob(H,(.345,.33,.335),g);s.limb(H,B[0],.20,.22,g);m.neck((0,.32,.5),(0,1,.35),1.08)
 for i,p in enumerate(B[:5]):
  for h in(-1,1):f=p+V(h*(.18-.01*i),.02,-p[2]+.10+.05*max(0,sin(t-i*1.1+(h>0)*.6))*walk);s.limb(p+V(h*.13,0,-.12),f,.085,.075,'84ae28')
 def paint(v,n,c):
  c=blend(c,np.clip(-n[:,2]*1.6-.1,0,.9)*(v[:,1]<.3),'eedd97')
  for p in B:
   for h in(-1,1):c=blend(c,(.075-np.hypot(v[:,1]-p[1],v[:,2]-p[2]-.06))*40*(v[:,0]*h>.1)*.95,'ffd83e')
  return blend(c,np.clip(n[:,2]-.6,0,1)*.6,lg)
 m.skin(s,paint,h=.021,kind=SATIN)
 for h in(-1,1):
  eye(m,s,H,(h*.44,.88,.10),.088,'3558c0',tall=1.25);o,n=s.at(H,(h*.74,.66,-.20));m.decal(s,o,n,Z,oval(.07,.05),'f6a487')
  a=H+V(h*.13,-.02,.27);e=a+V(h*(.13+.03*sin(t)),.04,.36);m.loft([a,a+V(h*.03,0,.18),e],[.052,.042,.04],g,10,SATIN);m.ball(e+V(0,0,.08),.128,'f59408',SATIN,20);m.ball(e+V(-.03,.085,.13),.035,'fff6cf',GLOW,8)
 grin(m,s,H+V(0,.1,-.10),(0,1,-.16),.105,.105,smile=.45)
 m.scale=1.32;m.sy=.95;m.cy=-.10;return m

def moth(t,walk=0):
 m=Model();m.idle=.38;s=Skin(.04);cr,br='f0cd9a','4a2818';b=.05*sin(t);O=V(0,0,.42+b);P=lambda *a:O+V(*a)
 s.blob(P(0,.0,.42),(.17,.16,.22),cr);s.limb(P(0,-.02,.28),P(0,-.05,.0),.13,.035,'d9a468');H=P(0,.06,.86);s.blob(H,(.245,.23,.235),cr);m.skin(s,h=.02)
 f=.32+.42*sin(t*2 if walk else t)
 for h in(-1,1):
  X=V(h*cos(f),-sin(f),0);Y=V(0,-.10,1)
  def up(x,y,e):
   c=mix('f7a806','d96a02',min(1,abs(x)*.55+max(0,y)*.15));d=hypot((x-.66)*1.05,y-.52);d2=hypot(x-.98,y-.16);d3=hypot(x-.56,y+.02)
   c=mix(c,'ffe173',max(0,1-d*2.8)*.8)
   if .085<d<.165:c=rgb('2a3f9c')
   elif d<=.085:c=rgb('ffd34a')
   if d2<.055 or d3<.045:c=rgb('2a3f9c')
   return rgb('6a2f06') if e>.95 else c*(.72+.28*min(1,abs(sin(atan2(y+.1,x+.02)*7))*4))
  def low(x,y,e):
   c=mix('f7a806','d96a02',min(1,abs(x)*.8));d=hypot(x-.40,y+.40)
   if d<.085:c=rgb('2a3f9c')
   elif d<.13:c=rgb('ffe173')
   return rgb('6a2f06') if e>.94 else c*(.72+.28*min(1,abs(sin(atan2(y,x+.02)*6))*4))
  pane(m,P(h*.09,-.07,.44),X,Y,[(0,0),(.12,.42),(.52,.86),(.98,.92),(1.16,.56),(1.02,.10),(.62,-.10),(.2,-.10)],up);pane(m,P(h*.08,-.10,.36),X,Y,[(0,0),(.36,-.04),(.68,-.22),(.70,-.55),(.42,-.72),(.16,-.42)],low)
  eye(m,s,H,(h*.42,.90,.02),.068,'3a4a7c',tall=1.25);o,n=s.at(H,(h*.72,.68,-.24));m.decal(s,o,n,Z,oval(.045,.032),'ffb39a')
  a=H+V(h*.08,.0,.20);e=a+V(h*(.17+.02*sin(t)),.05,.30);m.loft([a,a+V(h*.03,0,.17),e],[.034,.03,.028],br,9,SATIN);m.ball(e+V(0,0,.05),.095,'f59408',SATIN,18);m.ball(e+V(-.02,.07,.09),.026,'fff6cf',GLOW,8)
  m.horn(P(h*.10,.10,.24),(h*.3,.6,-1),.14,.03,'d9a468',None,(0,0,0),SATIN,8)
 fur(m,s,[(P(0,.02,.50),(sin(a),cos(a),.15)) for a in np.linspace(-1.5,1.5,9)],.17,.07,'fffaf0','ffe9c4',.7);fur(m,s,[(P(0,.02,.42),(sin(a),cos(a),.05)) for a in np.linspace(-1.3,1.3,7)],.16,.065,'fffaf0','ffe9c4',.7,rnd=2)
 grin(m,s,H+V(0,.08,-.07),(0,1,-.14),.065,.07,smile=.5);m.neck(P(0,0,.66),(0,0,1),1.2,.12);m.scale=1.0;return m

def fish(t,walk=0):
 m=Model();s=Skin(.05);bl,cr='1f74cc','f6e2b4';b=.05*sin(t);O=V(0,0,.30+b);P=lambda *a:O+V(*a);sw=.22*sin(t)*(1.4 if walk else .8)
 s.blob(P(0,.16,.50),(.33,.50,.40),bl);s.limb(P(0,-.10,.52),P(sw*.35,-.58,.58),.27,.10,bl);s.blob(P(0,.44,.45),(.25,.26,.25),bl);m.neck(P(0,.1,.5),(0,1,0),1.05)
 def paint(v,n,c):
  z=v[:,2]-O[2];c=blend(c,(.40+.05*np.sin(v[:,1]*6)-z)*14,cr);R=np.random.RandomState(4)
  c=blend(c,np.clip(n[:,2]-.3,0,1)*.45,'58aef0')
  for i in range(13):
   y,q=-.36+.09*(i%6),.50+.085*(i//5)+.035*(i%2);c=blend(c,(.032-np.hypot(v[:,1]-y,z-q))*60*(n[:,0]**2>.2),'a6e4ff')
  return c
 m.skin(s,paint,h=.022,kind=SATIN);H=P(0,.30,.50)
 T=P(sw*.35,-.56,.58);A=V(-sw*.9,-1,0);fan(m,T,A,(0,0,1),-1.05,1.05,lambda q:.62*(.70+.42*abs(2*q-1)),'2f86d8','a4e2ff',7,.12,.12)
 fan(m,P(0,.20,.80),(0,-.45,1),(0,-1,-.3),-.35,.75,lambda q:.52*(1.05-.45*q),'2f86d8','8fd8ff',5,.14)
 for h in(-1,1):
  fl=.35*sin(t+.5);fan(m,P(h*.26,.22,.36),(h*(.75+.2*fl),-.55,-.35+fl*.5),(0,-.4,-1),-.45,.75,.40,'2f86d8','9adcff',4,.14);fan(m,P(h*.12,-.12,.20),(h*.35,-.5,-1),(0,-1,0),-.3,.6,.24,'2f86d8','9adcff',3,.14)
  eye(m,s,H,(h*.86,.62,.14),.105,'26406e',white='ffffff',tall=1.15,look=(-h*.0,0));o,n=s.at(H,(h*.86,.56,-.16));m.decal(s,o,n,Z,oval(.055,.038),'ffa9a0')
 grin(m,s,H+V(0,.20,-.05),(0,1,-.14),.115,.10,smile=.45)
 orbs(m,t,[(.10,.95,1.12,.085),(-.06,.80,1.36,.11),(.12,.98,.88,.05),(.02,.66,1.62,.07)],'7fd0ff')
 m.scale=1.16;m.cy=-.02;m.sy=.92;m.view=(1.05,-.10,PITCH);return m

def shark(t,walk=0):
 m=Model();s=Skin(.05);bl,wh='1f4580','e6e4f6';b=.045*sin(t);O=V(0,0,.30+b);P=lambda *a:O+V(*a);sw=.20*sin(t)*(1.4 if walk else .8)
 s.tube([P(sw*.4,-.86,.66),P(sw*.12,-.48,.58),P(0,-.02,.54),P(0,.38,.56),P(0,.74,.58)],[.075,.21,.335,.33,.19],bl);s.blob(P(0,.52,.44),(.27,.32,.20),bl);m.neck(P(0,.15,.5),(0,1,0),1.06)
 def paint(v,n,c):
  z=v[:,2]-O[2];y=v[:,1];c=blend(c,(.475+.05*np.clip(y-.3,0,1)-z)*22,wh);c=blend(c,np.clip(n[:,2]-.35,0,1)*.4,'3f74b4')
  for i in range(3):c=blend(c,(.016-np.abs(y-.17+.075*i+.05*((z-.56)/.13)**2))*110*(np.abs(z-.58)<.13)*(np.abs(n[:,0])>.4),'16284a')
  return c
 m.skin(s,paint,h=.022,kind=SATIN);H=P(0,.46,.56)
 dk='16305e'
 def fin(o,d,l,w,bend,N,c=bl):m.horn(o,d,l,w,c,dk,bend,SATIN,16,12,.22,N,.62)
 fin(P(0,.06,.78),(0,-.30,1),.62,.26,(0,-.42,-.05),(1,0,0));T=P(sw*.4,-.84,.66);fin(T,(-sw*.6,-.55,.95),.66,.15,(-sw*.5,-.35,0),(1,0,0));fin(T,(-sw*.6,-.55,-.8),.46,.13,(-sw*.5,-.35,0),(1,0,0));fin(P(0,-.44,.74),(0,-.5,1),.16,.08,(0,-.4,0),(1,0,0))
 for h in(-1,1):
  f=.18*sin(t+.5);fin(P(h*.24,.16,.40),(h*1,-.45,-.48+f),.60,.19,(0,-.40,0),(0,.25,1));fin(P(h*.12,-.40,.40),(h*.8,-.6,-.6),.22,.08,(0,-.3,0),(0,.25,1))
  eye(m,s,H,(h*.80,.62,.26),.072,'c8281e',white='ffe9e0',tall=.95,lid=dk)
  o,n=s.at(P(0,.70,.58),(h*.35,1,.30));m.ball(o,(.02,.028,.012),'16284a',MATTE,8,n,Z)
 # wide grin around the snout with two rows of teeth
 C=P(0,.40,.50);n_=30;top=[];low=[]
 for i in range(n_+1):
  a=-1.18+2.36*i/n_;q=abs(a)/1.18;top.append(s.at(C,(sin(a),cos(a),.10*q*q-.02))[0]);low.append(s.at(C,(sin(a),cos(a),-.44+.52*q**2.2))[0])
 top=np.array(top);low=np.array(low);g=[]
 for k in range(5):
  z=np.array([a+(b_-a)*k/4 for a,b_ in zip(top,low)])
  for _ in range(4):nn=s.normal(z);z=z-nn*s.d(z)[:,None]
  g.append(z+nn*.010)
 g=np.concatenate(g);w=n_+1;m.mesh(g,[(k*w+i,k*w+i+1,k*w+w+i+1,k*w+w+i) for k in range(4) for i in range(n_)],'6e1722',SATIN)
 for row,sg in((top,1),(low,-1)):
  for i in range(2,n_-1,2):
   o=(row[i-1]+row[i+1])/2;n=s.normal(o)[0];x=(row[i+1]-row[i-1])*.50;h_=np.linalg.norm(top[i]-low[i])*.55;d=V(0,0,-sg)*h_;q=o+n*.016;m.mesh([q-x,q+x,q+d+n*.012],[(0,1,2)],'ffffff',SATIN,False)
 m.scale=1.10;m.cy=-.04;m.sy=.92;m.view=(1.02,-.10,PITCH);return m

def ghost(t,walk=0):
 m=Model();s=Skin(.06);pu,lt,dk='431583','7a34c4','2c0c5c';b=.035*sin(t);O=V(0,0,.10+b);P=lambda *a:O+V(*a);m.idle=.42
 s.blob(P(0,0,1.02),(.47,.42,.44),pu);s.tube([P(0,0,.86),P(0,0,.55),P(0,0,.36)],[.38,.35,.37],pu)
 for i in range(8):
  a=2*pi*i/8+.35;w=.06*sin(t+i*1.4);d=V(sin(a),cos(a)*.9,0);s.tube([P(0,0,.42)+d*.20,P(0,0,.20)+d*(.42+w),P(0,0,.05)+d*(.60+w)],[.17,.125,.07],pu)
 for h in(-1,1):f=.12*sin(t+h);s.tube([P(h*.34,.04,.66),P(h*.60,.12,.60+f*.5),P(h*.78,.16,.50+f)],[.13,.12,.10],pu)
 def paint(v,n,c):
  z=v[:,2]-O[2];c=blend(c,np.clip(n[:,2]*.8,0,.55),lt);c=blend(c,np.clip(.35-z,0,.3)*1.6,lt);r=np.hypot(v[:,0]-.0,z-.52);a=np.arctan2(z-.52,v[:,0]);k=(r*9.0-(a+pi)/(2*pi))%1
  return blend(c,(.16-np.abs(k-.5))*12*(r<.19)*(v[:,1]>.1)*.75,'9a52e0')
 m.skin(s,paint,h=.024,kind=SATIN);H=P(0,.0,1.00)
 for h in(-1,1):eye(m,s,H,(h*.45,.90,.0),.125,'3a1c54',white='ffd63c',tall=1.35,look=(0,0))
 grin(m,s,H+V(0,.1,-.12),(0,1,-.16),.10,.12,smile=.4);o,n=s.at(H,(-.35,.45,.85));m.decal(s,o,n,Z,oval(.12,.055,rot=.3),'d9a8ff')
 orbs(m,t,[(-.72,.05,1.42,.115),(.70,.10,1.20,.10),(-.76,.1,.98,.075),(.72,.25,.88,.055)],'8a3ce0');m.scale=1.12;return m

def bat(t,walk=0):
 m=Model();m.idle=.36;s=Skin(.045);lp,pu,dk='8465bf','512c7a','2c1645';b=.06*sin(t);O=V(0,0,.40+b);P=lambda *a:O+V(*a)
 s.blob(P(0,-.02,.36),(.20,.19,.25),pu);H=P(0,.06,.78);s.blob(H,(.31,.28,.27),lp)
 for h in(-1,1):s.tube([P(h*.10,.0,.20),P(h*.13,.05,.02)],[.085,.055],pu)
 m.skin(s,h=.02,kind=SATIN);fl=.10+.42*sin(t)
 for h in(-1,1):
  N=V(h*.15,1,.1);E=H+V(h*.17,-.02,.17);d=(h*.42,-.05,1);m.leaf(E,d,.46,.145,pu,'5a3880',N,.02,.5,1,peak=.42);m.leaf(E+V(0,.03,.03),d,.36,.092,'f08a80','c65a72',N,.02,.45,1,peak=.42)
  eye(m,s,H,(h*.44,.90,.04),.088,'f7a60c',tall=1.2)
  D=lambda a:unit((h*cos(a),-.22,sin(a)));S=P(h*.15,-.08,.52);W=S+D(fl+.62)*.55;m.loft([S,W],[.05,.036],pu,9,SATIN);m.horn(W,D(fl+1.7),.12,.03,'e9ddf6',None,(0,0,0),SATIN,7)
  tips=[W+D(fl+a)*l for a,l in((.42,.78),(-.10,.80),(-.68,.70),(-1.25,.56))]
  for q in tips:m.loft([W,(W+q)/2+V(0,-.03,.03),q],[.032,.024,.010],pu,8,SATIN)
  edge=tips+[P(h*.12,-.10,.16)]
  for i in range(len(edge)-1):
   A,B=edge[i],edge[i+1];v=[];c=[];r=9
   for a in range(r+1):
    for j in range(r+1):
     u=j/r;e=A*(1-u)+B*u;root=W if i<3 else W*(1-u)+S*u;e=e+(root-e)*.26*sin(pi*u);k=a/r;v.append(root*(1-k)+e*k+V(0,-.05*sin(pi*u)*k,0));c.append(mix(dk,'6f42a0',.25+.55*sin(pi*u)*k))
   m.mesh(v,[(a*(r+1)+j,a*(r+1)+j+1,(a+1)*(r+1)+j+1,(a+1)*(r+1)+j) for a in range(r) for j in range(r)],np.array(c),SATIN)
  for x in(-.03,.03):m.horn(P(h*.13+x,.07,.02),(x*4,.8,-.6),.08,.02,'efe6f8',None,(0,0,-.3),SATIN,6)
 for r_,(z,l) in enumerate([(.56,.17),(.48,.16)]):fur(m,s,[(P(0,.0,z),(sin(a),cos(a),.05)) for a in np.linspace(-1.35,1.35,8-r_)],l,.07,'fbf2ff','e6d3f4',.65,rnd=r_)
 for i,x in enumerate((-.05,.04,.0)):m.leaf(H+V(x,.08,.24),(x*5,.25,.8),.14,.045,lp,'c7b2ee',(0,1,.3),.2,.3,.9)
 o,n=s.at(H,(0,1,-.12));m.ball(o,(.03,.022,.02),'5a3050',SATIN,10,n);grin(m,s,H+V(0,.08,-.08),(0,1,-.16),.068,.07,smile=.5)
 for h in(-1,1):o,n=s.at(H+V(0,.08,-.05),(h*.13,1,-.10));m.horn(o+n*.01,(0,.1,-1),.05,.014,'ffffff',None,(0,0,0),SATIN,6)
 M=P(0,-.02,1.52+.03*sin(t));m.ball(M,.185,'f6c650',SATIN,28)
 for x,z,r_ in((-.05,.05,.045),(.06,-.03,.035),(-.01,-.09,.03)):m.ball(M+V(x,sqrt(.175**2-x*x-z*z)-.004,z),(r_,r_,.008),'d99a2e',MATTE,12,V(x,.16,z),Z)
 m.scale=1.10;return m

def cat(t,walk=0):
 m=Model();s=Skin(.045);g,cr,lt='726b7a','edcfae','8f8896';b=.012*sin(t)
 s.tube([(0,-.46,.66),(0,-.10,.66+b),(0,.22,.70+b)],[.215,.215,.225],g);s.tube([(0,.24,.74),(0,.34,.98+b)],[.19,.16],g);H=V(0,.42,1.22+b);s.blob(H,(.33,.285,.285),g);s.blob(H+V(0,.21,-.10),(.15,.11,.10),g);m.neck((0,.30,.95),(0,.4,1),1.30);s.blob((0,.33,.72+b),(.155,.13,.22),cr,pitch=.3)
 legs(s,t,walk,[((h*.14,y,.55),(h*.155,y+q,.32),(h*.16,y+q+.02,0),(r,.095,.082),ph,g) for h,y,q,r,ph in[(-1,.22,.02,.13,0),(1,.22,.02,.13,pi),(-1,-.46,-.05,.165,pi),(1,-.46,-.05,.165,0)]],cr)
 def paint(v,n,c):
  u=np.clip(noise(v,5,1)*.5,0,.35);c=blend(c,u,lt);return c
 m.skin(s,paint,h=.021)
 for h in(-1,1):
  eye(m,s,H,(h*.50,.86,.05),.092,'f29a08',tall=1.15);N=V(h*.2,1,.15);E=H+V(h*.19,-.02,.17);d=(h*.40,-.08+.03*sin(t),1);m.leaf(E,d,.44,.16,g,'6a6471',N,.03,.5,1,peak=.30);m.leaf(E+V(0,.035,.02),d,.33,.10,'f3998a','d87468',N,.03,.45,1,peak=.30)
  for i in range(2):o,n=s.at(H,(h*.80,.62,-.16-.13*i));m.loft([o,o+V(h*.13,.03,.02-.05*i),o+V(h*.25,-.0,.0-.08*i)],[.009,.007,.003],'f7f2f0',5,SATIN)
  m.leaf(H+V(h*.27,.03,-.13),(h,-.2,-.45),.17,.06,g,lt,(h*.2,1,.4),0,.2,.9)
 for i,x in enumerate((-.07,.05,0)):m.leaf(H+V(x,.16,.25),(x*3,.55,.35),.17,.07,lt,'c4bec8',(0,.5,1),-.2,.25,.95)
 o,n=s.at(H+V(0,.12,-.05),(0,1,.04));m.ball(o,(.036,.026,.024),'5a3b42',SATIN,12,n);grin(m,s,H+V(0,.12,-.11),(0,1,-.12),.068,.07,smile=.55)
 # pebble armour and moss
 for i,(x,y,z,r,c) in enumerate([(.0,.0,.90,.15,'b88a5c'),(.17,-.12,.82,.15,'a59da6'),(-.17,-.10,.82,.15,'a59da6'),(0,-.24,.90,.16,'9b939d'),(.18,-.34,.80,.14,'b88a5c'),(-.18,-.34,.80,.14,'c29a6a'),(0,-.47,.86,.14,'a59da6'),(.22,-.02,.66,.11,'8f8791'),(-.22,-.02,.66,.11,'8f8791'),(.24,-.24,.64,.12,'aaa2ab'),(-.24,-.24,.64,.12,'aaa2ab')]):m.ball((x,y,z+b),(r,r*1.08,r*.72),c,SATIN,20,(x*2,0,.8))
 for i in range(46):
  a=i*2.4;q=[(.21,.20,.80),(-.21,.20,.80),(.08,-.34,1.0),(-.22,-.46,.74),(.22,-.46,.74)][i%5];m.leaf(V(*q)+V(.05*sin(a),.06*cos(a),b),(sin(a)+q[0]*2,cos(a)*.8,.15),.19,.072,'4d7c12','93bf26',(q[0],0,1),-.2,.25,.8)
 K=[V(.05*sin(t)*q*q,-.60-.42*sin(q*1.9),.66+.92*q+.0*q) for q in np.linspace(0,1,8)]
 K=[V(.10*sin(t)*q*q,-.62-.36*sin(q*2.5),.62+.80*sin(q*1.65)) for q in np.linspace(0,1,8)]
 for i,p in enumerate(K):m.ball(p,.108+.010*i,['8b848f','a29ba5'][i%2],SATIN,18)
 m.scale=1.02;m.sy=.88;m.cy=-.10;return m

def frostfox(t,walk=0):
 m=Model();s=Skin(.05);bl,wh,dk='85a8e6','f1f0ff','5476bc';b=.012*sin(t);sw=.12*sin(t)
 s.tube([(0,-.46,.76),(0,-.10,.75+b),(0,.22,.80+b)],[.185,.18,.21],bl);s.tube([(0,.24,.86),(0,.36,1.12+b)],[.18,.15],bl);H=V(0,.44,1.32+b);s.blob(H,(.255,.25,.225),bl);s.tube([H+V(0,.12,-.05),H+V(0,.40,-.10)],[.135,.055],[bl,wh]);s.tube([H+V(0,.10,-.11),H+V(0,.33,-.155)],[.105,.045],wh);m.neck((0,.32,1.06),(0,.4,1),1.46)
 legs(s,t,walk,[((h*.125,y,.68),(h*.135,y+q,.36),(h*.14,y+q*.4,0),(r,.072,.062),ph,bl) for h,y,q,r,ph in[(-1,.22,.02,.12,0),(1,.22,.02,.12,pi),(-1,-.46,-.09,.155,pi),(1,-.46,-.09,.155,0)]],wh)
 def paint(v,n,c):c=blend(c,np.clip(noise(v,4,3)-.25,0,.5),'dfe9ff');return blend(c,(.24-v[:,2])*9,wh)
 m.skin(s,paint,h=.021)
 for h in(-1,1):
  eye(m,s,H,(h*.62,.70,.08),.078,'1f8fe0',tall=1.2);N=V(h*.25,1,.2);E=H+V(h*.15,-.05,.14);d=(h*.42,-.12+.03*sin(t),1);m.leaf(E,d,.52,.155,bl,'8fb0ea',N,.03,.5,1,peak=.34);m.leaf(E+V(0,.035,.03),d,.40,.095,'c9b6dc','e9ddf4',N,.03,.45,1,peak=.34)
  for i in range(4):m.leaf(H+V(h*.19,-.02,.0-.075*i),(h*(1-.12*i),-.25,-.15-.32*i),.27,.075,bl if i%2 else 'c8daff',wh,(h*.3,.9,.5),.02,.25,.92)
  for i in range(3):m.leaf(H+V(h*.10,.06,.22),(h*(.2+.2*i),-.5,.7),.15,.045,wh,bl,(0,1,.3),.1,.25,1)
 o,n=s.at(H+V(0,.32,-.09),(0,1,.25));m.ball(o,(.042,.032,.03),'1c2440',SATIN,14,n)
 for h in(-1,1):grin(m,s,H+V(0,.20,-.115),(h*.85,.55,.0),.06,.02,smile=.7,tongue=None)
 for r,(z,k,l) in enumerate([(1.10,9,.25),(1.00,9,.27),(.88,8,.26),(.78,7,.20)]):fur(m,s,[((0,.26,z),(sin(a),cos(a),.1)) for a in np.linspace(-1.7,1.7,k)],l,.095,wh,'dbe6ff',.62,rnd=r)
 # bushy tail: rows of long tufts around a curved core
 q_=np.linspace(0,1,10);C=[V(sw*q*q,-.54-.60*sin(q*2.1),.70+.62*q**1.4) for q in q_];T=Skin(.07);T.tube(C,[.07+.21*sin(pi*min(1,q*.86+.03))**.8 for q in q_],[bl if q<.55 else wh for q in q_])
 def fluff(v,n,c):return c*(.86+.14*np.clip(np.sin(np.arctan2(v[:,0]-sw*.4,v[:,1]+v[:,2]*.7)*9+v[:,2]*7),-1,1))[:,None]
 m.skin(T,fluff,h=.026,soft=.16)
 for i in range(7,10):
  D_=unit(C[min(9,i+1)]-C[max(0,i-1)])
  for j in range(7):
   a=2*pi*j/7+i*.55;a0=unit(np.cross(D_,(1,0,0)));d=a0*cos(a)+np.cross(D_,a0)*sin(a);o,n=T.at(C[i],d);m.leaf(o-n*.05,unit(D_+n*.28),.34,.135,bl if i<5 and j%2 else 'd5e0ff',wh,n,.02,.12,.97,peak=.42)
 for a in range(5):m.leaf(C[-1]-V(0,0,.05),unit(C[-1]-C[-2]+V(.05*sin(a*1.26),.05*cos(a*1.26),.02)),.30,.12,'dfe8ff',wh,(sin(a*1.26),cos(a*1.26),.2),.1,.15,1)
 m.scale=.95;m.sy=.88;m.cy=-.16;return m

def prism(t,walk=0):
 m=Model();m.idle=.32;b=.012*sin(t);hop=.05*abs(sin(t)) if walk else 0;R=np.random.RandomState(5);n=6
 # one flat facet points forward and carries the face
 rows=[(.44,.02),(.64,.26),(.62,.86),(.40,1.32),(.0,1.88)];v=[];off=pi/2-pi/n
 for r,z in rows:
  for j in range(n):a=off+2*pi*j/n;v.append(V(cos(a)*r*1.02,sin(a)*r*.92,z*(1+b)+hop))
 v=np.array(v)
 for i in range(n,5*n-n):
  if i not in(n,n+1,2*n,2*n+1):v[i]+=R.uniform(-.055,.055,3)
 for i in range(4):
  for j in range(n):
   q=[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j];k=.25+.75*R.rand();c=mix('1c5fc0','a9d4fa',k)
   if j==0 and i in(1,2):c=rgb('7fbdf2')
   if i==3 and j in(0,3):c=rgb('f3dfc0')
   m.mesh(v[q],[(0,1,2,3)],c,GEM if not(j==0 and i in(1,)) else SATIN,False)
 f=v[[n+0,n+1,2*n+1,2*n+0]];N=unit(np.cross(f[1]-f[0],f[3]-f[0]));N=N if N[1]>0 else -N;s=Flat(f.mean(0)+N*.002,N);C=V(0,.0,.56+hop)
 for h in(-1,1):
  eye(m,s,C,(h*.27,1,.07),.105,'234a8c',tall=1.35);o,_=s.at(C,(h*.43,1,-.13));m.decal(s,o,N,Z,oval(.07,.045),'f08f98')
 grin(m,s,C,(0,1,-.10),.095,.12,smile=.35)
 for i,(x,y,d,l,r) in enumerate([(-.55,-.02,(-.38,0,1),.95,.20),(.56,-.10,(.42,0,1),.98,.21),(.62,.28,(.50,.35,1),.60,.17),(-.62,.26,(-.45,.35,1),.44,.15),(.32,.52,(.25,.6,1),.34,.15),(-.34,.52,(-.2,.6,1),.30,.14),(-.25,-.50,(-.3,-.5,1),.80,.20),(.30,-.50,(.35,-.5,1),.70,.19)]):m.crystal((x,y,.0),d,l,r,'1f62c4','a8d6fb',6,GEM,.55,i+2)
 m.scale=1.10;return m

def wisp(t,walk=0):
 m=Model();m.idle=.36;s=Skin(.06);b=.05*sin(t);O=V(0,0,.20+b);P=lambda *a:O+V(*a);w=.05*sin(t)
 s.blob(P(0,0,.50),(.50,.44,.43),'0f78dc');s.limb(P(.05,0,.72),P(.22+w,-.04,1.02),.31,.17,'0f78dc')
 k=[P(.22+w,-.04,1.02),P(.33+w,-.05,1.26),P(.33+w*1.5,-.05,1.46),P(.22+w*2,-.04,1.58),P(.10+w*2,-.03,1.55)];s.tube(k,[.17,.125,.10,.075,.03],'0f78dc');s.tube([P(-.16,0,.86),P(-.24,.0,1.05),P(-.20,.0,1.16)],[.09,.05,.02],'0f78dc');s.tube([P(.18,-.02,.16),P(.36,-.05,.07),P(.50,-.05,.12)],[.13,.09,.03],'0f78dc')
 def paint(v,n,c):
  z=v[:,2]-O[2];d=np.sqrt((v[:,0]+.06)**2+((z-.52)*1.1)**2);c=blend(c,1.25-d*2.4,'a4e8ff');return blend(c,(np.sin(v[:,0]*5+z*8)-.55)*1.2*(z>.5),'62c4fa')
 m.skin(s,paint,h=.023,kind=SATIN);H=P(0,0,.50)
 for h in(-1,1):eye(m,s,H,(h*.36,.95,.08),.085,'174a86',tall=1.35);o,n=s.at(H,(h*.60,.82,-.12));m.decal(s,o,n,Z,oval(.065,.036),'f6a9d0')
 grin(m,s,H+V(0,.1,-.06),(0,1,-.10),.085,.115,smile=.3)
 orbs(m,t,[(-.52,.05,1.10,.10),(.66,.08,1.06,.09),(-.72,.05,.66,.075),(.76,.10,.50,.10),(-.62,.1,.18,.06),(.60,.30,.16,.06)],'1f8ce8');m.scale=1.10;return m
D={'kaiserpingeis':emperor,'glutkeiler':boar,'glimmraupe':grub,'funkenfalter':moth,'flossling':fish,'wellenhai':shark,'schattling':ghost,'mondflatter':bat,'kieselkatz':cat,'raureiffuchs':frostfox,'kristallis':prism,'irrlicht':wisp}
ALL={**ALL,**D}
