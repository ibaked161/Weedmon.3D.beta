"""The last forms of the first generation. Each has a build of its own; three start from a kit body."""
from modelle_e import *
from modelle_a import RIDE
from baukasten import noise
from scipy.interpolate import CubicSpline
def kurve(pts,rs,n=40):
 u0=np.linspace(0,1,len(pts));u=np.linspace(0,1,n);return CubicSpline(u0,np.array(pts,float))(u),np.interp(u,u0,rs)
def lauf(K):T=np.gradient(K,axis=0);return T/np.linalg.norm(T,axis=1)[:,None]
naechst=lambda p,K:((p[:,None]-K[None])**2).sum(2).argmin(1)
def moos(m,p,n,r,k=16,c=('5c8a10','a8cc2c'),seed=1):
 """Cushion of short leaves on a surface."""
 R=np.random.RandomState(seed);n=unit(n);x=unit(np.cross(n,(.3,.1,1)));y=np.cross(n,x);m.ball(V(p)-n*.02,(r*.85,r*.85,r*.28),c[0],MATTE,14,n)
 for i in range(k):a=i*2.4;q=(i/k)**.5;d=x*cos(a)+y*sin(a);m.leaf(V(p)+d*r*q*.75+n*r*.18*(1-q),d*(.5+q*.5)+n*(.9-.6*q)+V(0,0,-.25*q),r*(.55+.25*R.rand()),r*.24,mix(*c,.35*R.rand()),c[1],n,-.2,.2,.85)
def blaetter(m,p,ds,l,w,c=('4c9410','a8d83c'),n=(0,1,.2)):
 for d in ds:m.leaf(p,d,l,w,*c,n,.12,.22,.72,peak=.5)

def blatt(m,p,d,n_,l,w,c0,c1,curl,dp='b8245c'):
 """Thick rounded petal, notched at its tip and rolled at the end."""
 d=unit(d);N=V(n_);N=unit(N-d*np.dot(N,d));x=np.cross(d,N);n1,n2=18,14;v=[];cc=[]
 for i in range(n1+1):
  u=i/n1;wd=w*(.32+.68*sin(min(1,u*1.35)*pi/2))*(1-max(0,u-.72)/.28*(.62)*max(0,u-.72)/.28)
  for j in range(n2+1):
   e=j/n2*2-1;le=l*u*(1-.07*(abs(e)<.12)*u**6-.10*abs(e)**3*u**3);g=max(.01,abs(curl)*2.0);o_=d*l*sin(g*u)/g*le/(l*u+1e-9)+N*copysign(1,curl)*l*(1-cos(g*u))/g;v.append(V(p)+o_+x*wd*e+N*(-.24*w*(e*e)*(1-.5*u)));cc.append(mix(mix(c0,c1,u**1.1),dp,.30*(abs(sin(e*7))<.22)*(1-u)+.10*abs(e)))
 f=[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)];m.mesh(v,f,np.array(cc),SATIN)
 E=[v[j*(n2+1)] for j in range(n1+1)]+[v[n1*(n2+1)+j] for j in range(1,n2)]+[v[(n1-j)*(n2+1)+n2] for j in range(n1+1)];m.loft(E,[.012]*len(E),mix(c1,'ffffff',.35),6,SATIN)
def rankennatter(t,walk=0):
 m=Model();s=Skin(.03);w=.05*sin(t);g=.10*sin(t) if walk else 0;c='48a018'
 K,R=kurve([(.10+w,-.86,1.10),(.06+w,-.98,.80),(.12,-1.02,.45),(.28,-.86,.19),(.40,-.46,.17),(.22,-.06,.17),(-.18,.02,.17),(-.40,-.30,.18),(-.22,-.62,.22),(.06,-.44,.36),(.06,-.04,.36),(.02,.24,.46),(0,.34,.76),(0,.20,1.08),(0,.16,1.36+.02*sin(t))],[.030,.045,.075,.120,.160,.172,.176,.176,.176,.178,.182,.190,.170,.140,.145],64)
 K[:,0]+=g*np.sin(np.linspace(0,9,64)+t);s.tube(list(K),list(R),c);T=lauf(K);H=K[-1]+V(0,.10,.13);s.blob(H,(.225,.25,.20),c);s.tube([H+V(0,.12,-.05),H+V(0,.40,-.08)],[.155,.115],c)
 def paint(v,n,cc):
  i=naechst(v,K);up=i>41;cc=blend(cc,(noise(v,5,3)-.52)*7*(n[:,2]>-.2),'84c828');F=np.where(up[:,None],V(0,1,-.1),V(0,0,-1));k=np.clip(((n*F).sum(1)-.40)*6,0,1)*(v[:,2]<H[2]-.02);cc=blend(cc,k,'f4e6b0');cc=blend(cc,k*(np.sin((v*T[i]).sum(1)*44)>.6)*.45,'b89a50');return blend(cc,(H[2]-.09-v[:,2])*20*(v[:,1]>H[1]+.05)*(v[:,2]>H[2]-.25),'f4e6b0')
 m.skin(s,paint,h=.021,kind=SATIN);m.neck(H-V(0,.08,.16),(0,.4,1),1.28,.2)
 for h in(-1,1):
  eye(m,s,H,(h*.72,.66,.22),.078,'d81c30',white='e84858',tall=1.05);o,n=s.at(H,(h*.66,.66,.60));m.loft([o+V(h*.05,-.12,.05),o+n*.018,o+V(-h*.05,.11,-.05)],[.014,.036,.014],'2c6c0c',9,SATIN);o,n=s.at(H+V(0,.34,-.05),(h*.45,.9,.35));m.ball(o,(.018,.022,.01),'20301a',0,8,n)
 for d,l,b in(((0,-1,.62),.62,.19),((.75,-.9,.30),.50,.17),((-.75,-.9,.30),.50,.17),((.10,-.62,1.0),.44,.14)):m.leaf(H+V(d[0]*.12,-.02,.14),d,l,b,'4c9410','b0dc3c',(d[0]*.5,.4,1),.10,.22,.70,peak=.48)
 z=H+V(0,.50,-.12);m.loft([z-V(0,.08,0),z+V(0,.10,-.03),z+V(0,.17,-.06)],[.022,.020,.018],'d82c34',8,SATIN);[m.horn(z+V(0,.16,-.055),(h*.5,1,-.2),.14,.018,'d82c34',None,(0,0,.3*sin(t)),SATIN,7) for h in(-1,1)]
 blaetter(m,K[0],[(0,-.15,1),(.0,.65,.95),(0,-.9,.45)],.38,.125);blaetter(m,K[9],[(0,-.9,.55)],.24,.09)
 for i,nn in((22,(.3,0,1)),(29,(-.6,.1,1)),(14,(1,-.1,.7)),(38,(.3,-.2,1))):N=V(nn);N=unit(N-T[i]*np.dot(N,T[i]));o,n=K[i]+N*R[i],N;m.flower(o+n*.03,n,.17,'fffaf0','ffc020',tip='ffffff')
 for i,nn in((26,(0,.0,1)),(34,(-.4,-.4,1)),(45,(0,-1,.2)),(52,(0,-1,.3))):N=V(nn);N=unit(N-T[i]*np.dot(N,T[i]));o,n=K[i]+N*R[i],N;m.leaf(o-n*.02,unit(n-T[i]*.5),.30,.11,'4c9410','a8d83c',T[i],.15,.22,.72)
 m.scale=.98;m.cy=-.06;m.view=(1.05,-.30,PITCH);return m

def felsbrock(t,walk=0):
 m=Model();m.idle=.36;b=.02*sin(t);c='846c5c';O=V(.03*sin(t)*walk,0,b);P=lambda *a:O+V(*a)
 m.rock(P(0,-.05,.78),.62,c,3,MATTE,(1.0,.88,.96),60,.90);m.ball(P(0,.36,.84),(.34,.20,.165),'241c1a',SATIN,24)
 for i,(x,y,z,r,q) in enumerate([(-.20,.36,1.10,.25,(1.15,.8,.62)),(.20,.36,1.13,.27,(1.1,.8,.66)),(0,.12,1.33,.28,(1.3,1,.55)),(-.45,.28,.84,.21,(.72,.9,1.25)),(.45,.28,.84,.21,(.72,.9,1.25)),(-.18,.42,.56,.24,(1.1,.75,.72)),(.20,.42,.55,.25,(1.1,.75,.74))]):m.rock(P(x,y,z),r,mix(c,'ffffff',.05*(i%3)),7+i,MATTE,q,34,.90)
 for h in(-1,1):
  sw=.12*sin(t+(h>0)*pi)*walk;m.rock(P(h*.80,.10+sw,.74+.02*sin(t+h)),.33,mix(c,'a08878',.25),21+h,MATTE,(.92,1,1.22),44,.90);m.rock(P(h*.62,.02,1.00),.17,c,25+h,MATTE,(1,1,1),30,.9)
  dy,dz=step(t,walk,0 if h>0 else pi,.12,.10);m.rock(V(h*.34,.12+dy,.16+dz),.26,mix(c,'a08878',.15),31+h,MATTE,(1.05,1.15,.70),40,.90)
  m.ball(P(h*.135,.535,.85),(.070,.100,.03),'10b0f4',GLOW,18,(0,1,0),Z);m.ball(P(h*.135-.012,.562,.875),(.026,.034,.012),'e8fcff',GLOW,10,(0,1,0),Z)
 for x,y,z,n,r,k in((.28,.22,1.38,(.5,.3,1),.23,22),(-.36,.10,1.34,(-.7,.3,1),.17,16),(.95,.18,1.10,(.5,.4,1),.17,14),(-.22,.62,.52,(-.2,1,.2),.12,10),(-.93,.36,.62,(-.6,.8,.1),.11,8),(.1,-.35,1.32,(.1,-.6,1),.24,18),(-.35,-.52,1.0,(-.4,-1,.4),.18,14)):moos(m,P(x,y,z),n,r,k,seed=k)
 q=L01(8);K=[P(.06+.05*sin(u*3+t*.5),.0,1.46+.27*u) for u in q];m.loft(K,[.038*(1-u*.25) for u in q],'8cc024',9,SATIN)
 for h in(-1,1):m.leaf(K[-1]-V(0,0,.02),(h*1,.15,.35+.06*sin(t)),.29,.115,'6cac14','b8e040',(0,.25,1),-.12,.25,.72,peak=.58)
 m.scale=.96;return m

def kaktling(t,walk=0):
 m=Model();m.idle=.30;h_=.10*max(0,sin(t*2)) if walk else 0;O=V(0,0,h_);ne=.05*sin(t);P=lambda x,y,z:O+V(x+ne*max(0,z-.55),y,z);s=Skin(.05);c='58a81c';H=P(0,0,1.02);s.blob(H,(.44,.41,.50),c);s.blob(P(0,0,.72),(.38,.36,.24),c)
 arm=[];
 for h in(-1,1):A=[P(h*.36,.02,.90),P(h*.62,.04,.84+.03*sin(t+h)),P(h*.74,.04,1.02+.03*sin(t+h)),P(h*.74,.04,1.20+.03*sin(t+h))];arm.append(A);s.tube(A,[.13,.165,.165,.125],c)
 def paint(v,n,cc):
  x=v-H;a=np.arctan2(x[:,0],x[:,1]);arm_=np.abs(x[:,0])>.47;g=np.where(arm_,np.arctan2(np.abs(x[:,0])-.74,x[:,1])*1.0,a);k=np.abs(np.sin(g*np.where(arm_,4,7)));cc=blend(cc,(.24-k)*3.2,'2f7808');cc=blend(cc,(k-.72)*1.8,'8ed038');return cc
 m.skin(s,paint,h=.021,kind=SATIN)
 for i in range(38):
  z=-.62+1.45*((i*.618)%1);a=(int(i*2.7)%14+.5)*pi/7
  if cos(a)>.25 and z<.55:continue
  o,n=s.at(H,(sin(a)*cos(z),cos(a)*cos(z),sin(z)))
  if o[2]<.62+h_:continue
  for e in(-1,0,1):m.horn(o,unit(n+V(e*.6,0,.3*(e==0))),.075,.011,'fff0b0',None,(0,0,0),SATIN,5,4)
 for h in(-1,1):eye(m,s,H,(h*.40,.90,.10),.076,'2c3418',tall=1.4);o,n=s.at(H,(h*.62,.80,-.10));m.decal(s,o,n,Z,oval(.066,.038),'f48898')
 grin(m,s,H+V(0,.1,-.05),(0,1,-.12),.085,.120,smile=.35)
 def bl(p,n,r,k=6):m.flower(p,n,r,'e02c6c','ffb814',k,.30,tip='ff80ac')
 bl(P(.13,.10,1.50),(.18,.50,1),.36);m.ball(P(.16,.19,1.60),(.10,.10,.06),'ffc428',MATTE,14,(.18,.5,1))
 for h,A in zip((-1,1),arm):p=A[-1]+V(0,0,.11);[m.leaf(p-V(0,0,.03),(sin(a),cos(a),1.1),.15,.066,'e84880','ffa0c0',(sin(a),cos(a),-.2),-.25,.2,.95,peak=.6) for a in np.arange(6)*1.047]
 p=P(-.27,.02,1.46);[m.leaf(p,(sin(a)-.4,cos(a),1.2),.13,.058,'e84880','ffa0c0',(sin(a),cos(a),-.2),-.25,.2,.95,peak=.6) for a in np.arange(6)*1.047]
 z=lambda r,h,k:(r,h,rgb(k));T='c4622c';D='a04a1c';revolve(m,O,(0,0,1),[z(.02,.02,D),z(.27,.02,D),z(.29,.05,T),z(.29,.09,D),z(.30,.10,T),z(.37,.32,T),z(.385,.33,'6a2468'),z(.395,.36,'7c2c7c'),z(.410,.46,'7c2c7c'),z(.405,.49,'6a2468'),z(.455,.50,D),z(.47,.52,T),z(.47,.60,'d87840'),z(.44,.62,T),z(.40,.60,'5a3418'),z(.02,.60,'5a3418')],None,40,SATIN)
 for i in range(18):a=i*pi/9;K=[O+V(sin(a+e*pi/18)*(.345+.016),cos(a+e*pi/18)*(.345+.016),.215+.035*(1 if e else -1)) for e in(-1,0,1)];m.loft(K,[.011]*3,'f0a068',6,SATIN)
 m.crystal(O+V(0,.40,.41),(0,1,-.05),.10,.105,'f0a818','ffe898',4,GEM,.5);m.ball(O+V(0,.40,.41),(.09,.09,.02),'d8901c',METAL,4,(0,1,-.05),Z)
 for h in(-1,1):
  for k_,(a0,l) in enumerate([(1.15,.44),(1.75,.34),(2.6,.4)]):
   q=L01(9);K=[O+V(h*sin(a0)*(.44+.12*sin(u*2.6)),cos(a0)*(.44+.12*sin(u*2.6)),.62+.06*sin(u*3)-l*u*u) for u in q];m.loft(K,[.022*(1-u*.4) for u in q],'3c7c10',7,SATIN)
   for i in range(2,9):e=1 if i%2 else -1;m.leaf(K[i],unit(V(h*sin(a0)*.6+e*.6*cos(a0),cos(a0)*.6-e*.6*h*sin(a0),-.45)),.18,.072,'4c9410','a8d83c',(h*sin(a0),cos(a0),.5),.1,.22,.75)
 m.scale=.98;return m

def sandskorp(t,walk=0):
 m=Model();s=Skin(.022);b=.012*sin(t);c,dk,hi='d88408','8a4a04','f8b428';ZB=V(0,0,b);H=V(0,.44,.54+b);s.blob(H,(.31,.27,.255),c);s.blob(V(0,.06,.48)+ZB,(.37,.30,.25),c);s.blob(V(0,-.24,.48)+ZB,(.33,.24,.225),c);s.blob(V(0,-.46,.48)+ZB,(.27,.20,.20),c)
 w=.06*sin(t);A=[(0,-.66,.52),(w*.3,-.86,.66),(w*.6,-.98,.90),(w,-.97,1.17),(w,-.80,1.38),(w,-.55,1.46)];r=[.190,.182,.174,.166,.156,.150]
 for a,q in zip(A,r):s.blob(V(a)+ZB,(q*.98,q*1.02,q),c)
 AA=np.array(A)
 def paint(v,n,cc):
  cc=blend(cc,np.clip(n[:,2]-.1,0,1)*.55,hi);d=v-V(0,-.02,0);x=np.hypot(d[:,0],d[:,1]);k=(x*9-(np.arctan2(d[:,1],d[:,0])+pi)/(2*pi))%1;cc=blend(cc,(.16-np.abs(k-.5))*9*(x<.22)*(n[:,2]>.35),dk);cc=blend(cc,(-n[:,2]-.1)*2.0,dk);return blend(cc,(.115-np.linalg.norm(v-(AA[5]+ZB),axis=1)+.03)*40,'7a3c10')
 m.skin(s,paint,h=.018,kind=SATIN,soft=.015);m.neck(H-V(0,.14,0),(0,1,.1),1.12)
 e=V(A[5])+ZB;q=L01(12);m.loft([e+V(0,.02+.40*sin(u*1.7),.05+.03*sin(u*3)-.42*u**2.2) for u in q],[.145*(1-u)**.65+.004 for u in q],[mix(c,'ffe08a',u) for u in q],13,SATIN)
 for h in(-1,1):
  eye(m,s,H,(h*.52,.82,.12),.082,'5a3408',white='ffd840',tall=1.0);o,n=s.at(H,(h*.50,.78,.56));m.loft([o+V(h*.10,-.04,.055),o+n*.018,o+V(-h*.08,.04,-.045)],[.016,.036,.016],dk,9,SATIN)
  sg=.04*sin(t+h);q0=V(h*.24,.30,.42)+ZB;k=V(h*.56,.44,.36+sg);g=V(h*.52,.68,.25+sg);m.loft([q0,k],[.085,.095],c,12,SATIN);m.ball(k,.115,c,SATIN,16);m.loft([k,g],[.095,.10],c,12,SATIN)
  C=Skin(.03);C.blob(g+V(0,.10,.0),(.22,.23,.18),c);m.skin(C,lambda v,n,cc:blend(blend(cc,np.clip(n[:,2]-.1,0,1)*.6,hi),(-n[:,2]-.2)*2,dk),h=.021,kind=SATIN)
  for e_,l,rr in((1,.44,.105),(-1,.38,.085)):
   u=L01(12);B=g+V(h*e_*.11,.24,.0);m.loft([B+V(h*e_*(.15*sin(x*2.6)-.13*x),l*x,-.02*x) for x in u],[rr*(1-x)**.6+.004 for x in u],[mix(c,'ffe08a',x) for x in u],12,SATIN)
 beine(m,t,walk,c,'b06c10',(.16,-.06,-.28,-.48),.40,.24,.62,.078,hoch=.40)
 for i,(y,z,x) in enumerate([(.22,.675,.26),(-.10,.690,.29),(-.36,.660,.25)]):m.loft([V(x*sin(a),y-.03*cos(a),z-.20+.20*cos(a))+ZB for a in np.linspace(-1.5,1.5,13)],[.014]*13,dk,6,SATIN)
 grin(m,s,H+V(0,.06,-.07),(0,1,-.30),.055,.020,smile=.4,tongue=None);m.scale=.88;m.cy=-.06;m.sy=.90;m.view=(.95,-.34,PITCH);return m

def pelz(m,s,paint,flow,face,l=.085,w=.038,n=6200,h=.022):
 m.skin(s,paint,h=h);q=m.parts[-1];coat(m,n,l,w,.20,flow,.14,face,part=q,base=.90,dark=.10,jitter=.28);return q
def eichhorni(t,walk=0):
 m=Model();m.idle=.50;c,cr='d8661c','fff0d8';b=.014*sin(t);s=Skin(.05);s.blob((0,-.10,.46+b),(.30,.29,.38),c);s.limb((0,-.06,.62+b),(0,.02,.86+b),.23,.19,c);H=V(0,.07,1.13+b);s.blob(H,(.335,.30,.295),c);s.blob(H+V(0,.20,-.09),(.19,.14,.125),cr)
 for h in(-1,1):s.blob(H+V(h*.17,.12,-.10),(.14,.14,.12),cr)
 ar=.03*sin(t);E=V(0,.41,.58+b+ar)
 for h in(-1,1):
  dy,dz=step(t,walk,0 if h>0 else pi,.12,.10);s.blob((h*.23,.0+dy*.4,.27+dz*.5),(.17,.24,.24),c);s.limb((h*.23,.02+dy,.09+dz),(h*.25,.26+dy,.075+dz),.085,.080,c);s.tube([(h*.24,.02,.74+b),(h*.31,.20,.62+b),E+V(h*.15,-.02,-.02)],[.095,.085,.070],c)
  [m.ball((h*.25+e*.045,.335+dy-.012*abs(e),.055+dz),(.032,.045,.035),'e8803c',MATTE,10) for e in(-1,0,1)]
 def paint(v,n,cc):
  cc=blend(cc,(n[:,1]-.45)*5*(v[:,2]<.86)*(np.abs(v[:,0])<.21)*(v[:,2]>.14)*(v[:,1]<.30),cr);return blend(cc,(.05-np.abs(v[:,0]))*18*(v[:,2]>H[2]+.12)*(n[:,1]>.1),'f0a060')
 pelz(m,s,paint,(0,-.8,-.8),lambda p,n:((p[:,1]>H[1]+.10)&(p[:,2]>H[2]-.24))|(p[:,2]<.06));m.neck(H-V(0,.02,.24),(0,.1,1),1.12)
 for h in(-1,1):
  p=H+V(h*.19,-.03,.20);d=V(h*.38,-.10+.03*sin(t),1);m.leaf(p,d,.50,.155,c,'b04c10',(h*.25,1,.1),.05,.5,1,peak=.34);m.leaf(p+V(0,.035,.03),d,.37,.095,'ffe4d8','fff4ea',(h*.25,1,.1),.05,.45,.95,peak=.34);m.leaf(p+unit(d)*.42,d,.17,.035,'b04c10','8a3408',(h*.25,1,.1),.1,.2,1)
  eye(m,s,H,(h*.52,.84,.10),.080,'4c7c1c',tall=1.18);o,n=s.at(H,(h*.86,.52,-.22));m.decal(s,o,n,Z,oval(.055,.036),'f08a70')
 m.ball(H+V(0,.340,-.045),(.036,.026,.026),'4a2418',SATIN,12,(0,1,.3));grin(m,s,H+V(0,.16,-.13),(0,1,-.30),.070,.095,smile=.45)
 # acorn
 z=lambda r,h,k:(r,h,rgb(k));revolve(m,E-V(0,0,.20),(0,.05,1),[z(.005,0,'6a3c10'),z(.05,.03,'a8682c'),z(.13,.10,'c08038'),z(.165,.20,'c08038'),z(.16,.26,'a8682c')],None,24,SATIN)
 T=Skin(.02);T.blob(E+V(0,.01,.10),(.205,.205,.115),'7a4a1c');m.skin(T,lambda v,n,cc:blend(cc,(np.sin(v[:,0]*52)*np.sin(v[:,2]*60+v[:,1]*30)-.1)*2,'a87030'),h=.018);m.horn(E+V(0,0,.20),(.1,0,1),.12,.03,'6a3c10',None,(.4,0,0),MATTE,8)
 # tail
 sw=.07*sin(t);K,R=kurve([(0,-.32,.16),(sw*.2,-.66,.28),(sw*.5,-.78,.66),(sw,-.72,1.08),(sw,-.80,1.44),(sw*1.2,-1.04,1.50),(sw*1.3,-1.16,1.28)],[.09,.20,.235,.255,.255,.20,.07],22);Q=Skin(.05);Q.tube(list(K),list(R),c);G=lauf(K);fl=lambda p,n:G[naechst(p,K)]
 m.skin(Q,lambda v,n,cc:blend(cc,np.clip((n[:,1]+.5)*.9,0,.9),'e87018'),h=.028);q_=m.parts[-1];coat(m,2600,.17,.055,.24,fl,.22,part=q_,seed=3,jitter=.25);coat(m,1300,.11,.045,.16,fl,.35,part=q_,seed=4,jitter=.25)
 for i in range(9):a=i*.7;m.leaf(K[-2],unit(G[-1]+V(.35*sin(a),.35*cos(a),0)),.24,.075,'e8883c','fff0d8',(sin(a),cos(a),.2),.1,.2,1)
 m.scale=1.0;m.cy=-.10;m.view=(.80,-.30,PITCH);return m

def rindenbaer(t,walk=0):
 m=Model();m.idle=.52;c,cr='7a4a20','e4b478';b=.014*sin(t);ro=.05*sin(t)*walk;s=Skin(.06);s.blob((ro,-.08,.58+b),(.56,.48,.50),c);s.blob((ro,-.02,.86+b),(.45,.36,.26),c);H=V(ro*1.3,.14,1.22+b);s.blob(H,(.40,.34,.32),c);s.blob(H+V(0,.31,-.09),(.185,.19,.14),cr)
 for h in(-1,1):
  s.blob(H+V(h*.30,-.05,.25),(.135,.085,.125),c);sw=.12*sin(t+(h>0)*pi)*walk;s.tube([(h*.46+ro,.02,.88+b),(h*.61,.12+sw*.5,.66+b),(h*.52,.33+sw,.50+b)],[.165,.155,.135],c);dy,dz=step(t,walk,0 if h>0 else pi,.13,.10);s.blob((h*.31,.0+dy*.5,.24+dz*.5),(.23,.25,.23),c);s.blob((h*.33,.26+dy,.12+dz),(.165,.21,.125),c);feet(m,s,[V(h*.33,.24+dy,.035+dz)],.115,'f4e4c4','6a3e1a')
  for e in(-1,0,1):m.horn(V(h*.51+e*.062,.425+sw,.45+b),(0,.6,-1),.085,.022,'f4e4c4',None,(0,-.2,0),SATIN,7,5)
 def paint(v,n,cc):
  cc=blend(cc,(1-np.hypot(v[:,0]/.36,(v[:,2]-.58-b)/.36))*9*(v[:,1]>.12)*(v[:,2]<1.02),cr);cc=blend(cc,(.055-np.abs(v[:,0]-H[0])-.10*(v[:,2]-H[2]))*16*(v[:,1]>H[1]+.1)*(v[:,2]>H[2]-.05)*(v[:,2]<H[2]+.20),cr)
  for h in(-1,1):cc=blend(cc,(.078-np.linalg.norm((v-(H+V(h*.30,.03,.25)))*V(1,.6,1),axis=1))*40*(n[:,1]>.2),'c08850')
  return cc
 pelz(m,s,paint,(0,-.5,-1),lambda p,n:((p[:,1]>H[1]+.16)&(p[:,2]>H[2]-.28))|(p[:,2]<.06),.066,.032,7600);m.neck(H-V(0,.02,.26),(0,.1,1),1.08)
 for h in(-1,1):eye(m,s,H,(h*.50,.84,.14),.080,'c87c10',white=None,tall=1.1)
 m.ball(H+V(0,.485,-.020),(.070,.045,.048),'2c1810',SATIN,14,(0,1,.35));grin(m,s,H+V(0,.31,-.09),(0,1,-.42),.115,.125,smile=.55)
 # moss, mushrooms and the little tree
 for i,(x,y,z,r) in enumerate([(.75,.1,.75,.20),(-.75,.1,.75,.20),(1,-.1,.1,.17),(0,-1,.55,.24),(.45,-.8,.7,.22),(-.45,-.8,.7,.22),(0,-1,.10,.23),(.55,-.8,.25,.21),(-.55,-.8,.25,.21),(.25,-.9,-.25,.20),(-.25,-.9,-.25,.20),(.62,-.25,.80,.18),(-.62,-.25,.80,.18),(.95,-.35,.40,.17),(-.95,-.35,.40,.17),(0,-.6,.95,.22)]):o,n=s.at((ro,-.06,.74+b),(x,y,z));moos(m,o,n,r,17,seed=i)
 for h in(1,-1):
  for i,(z,y,r) in enumerate([(.86,-.02,.165),(.71,-.12,.150),(.58,-.02,.125)]):o,n=s.at((ro,-.06,z+b),(h,y,.05));q=o+n*.07;m.ball(q,(r,r,.050),'d8804c',SATIN,20,(h*.25,-.1,1));m.ball(q-V(0,0,.022),(r*.96,r*.96,.035),'fff0d0',SATIN,20,(h*.25,-.1,1));[m.ball(q+V(r*.5*sin(e*2.1),r*.5*cos(e*2.1),.043),(.020,.020,.008),'fff0d8',SATIN,8) for e in range(3)]
 B=V(ro+.02,-.30,1.12+b);sw=.03*sin(t);A=[B,B+V(.03,-.03,.22),B+V(-.01+sw*.5,-.05,.42),B+V(.02+sw,-.05,.60)];m.loft(A,[.070,.055,.042,.026],'6a4018',10);Z_=[(A[1],(.8,.0,.75),.32),(A[1],(-.8,.1,.7),.26),(A[2],(-.7,.1,.8),.22),(A[2],(.6,-.2,.8),.20)]
 for p,d,l in Z_:e=p+unit(d)*l;m.loft([p,e],[.034,.018],'6a4018',8);blaetter(m,e,[V(d)*.6+V(0,.15,.5),V(d)+V(.1,.5,-.1),V(d)+V(-.1,-.5,.0)],.24,.095,('4c9410','a4d43c'),(0,.6,.6))
 blaetter(m,A[3],[(0,.1,1),(.8,.2,.55),(-.8,.2,.55),(.1,-.8,.5)],.26,.10,('4c9410','a4d43c'),(0,.7,.5));m.scale=.98;m.cy=.0;m.view=(.72,-.34,PITCH);return m

def felsbock(t,walk=0):
 S=dict(c='f2e8dc',belly='fbf4ea',muzzle='fdf6ee',p2='5a463c',paint=lambda v,n,c,H,r:blend(c,np.maximum.reduce([(q-np.hypot(v[:,1]-y,(v[:,2]-z)*1.1)+.018*np.sin(v[:,1]*60)*np.cos(v[:,2]*50))*40*(np.abs(n[:,0])>.15) for y,z,q in((-.30,.72,.085),(-.08,.66,.070),(.10,.76,.060),(-.18,.52,.050),(-.42,.56,.055))]),'a89c90'),claw='4a3a36',toe='hoof',leg=.40,fat=.235,long=.36,neck=.30,head=.27,snout=.12,nose=.44,lw=.095,ears='side',ek=.95,ec='f2e8dc',ei='e89890',eye='f0b01c',tail=None,ruff=('f6eee0','ffffff',.30),nosec='4a3430',fang=.0,coat='samt')
 m=quad(S)(t,walk);hr=.27;b=.012*sin(t);H=V(0,.36+.10+.30*.35,.40+.235*.85+.04+.06+.30+hr*.35+b)
 for h in(-1,1):
  q=L01(34);p=H+V(h*.10,.0,.19);e=.56 if RIDE[0] else 1;K=[p+V(h*(.08*u+.26*u*u)*(2-e),-.36*e*(1-cos(4.1*u))*(1-.10*u),.42*e*sin(4.1*u)*(1-.12*u)+.16*e*sin(min(1,u*1.6)*pi/2)) for u in q];m.loft(K,[(.118 if e==1 else .088)*(1-u*.74)*(1+.10*(i%3==0)) for i,u in enumerate(q)],[mix('5e4a3c','907860',.5+.5*sin(i*2.09)) if i<30 else mix('5a463a','3a2c26',(i-29)/4) for i,u in enumerate(q)],14,SATIN)
 T=Skin(.03);T.blob((.03*sin(t),-.66,.76),(.18,.19,.20),'f2e8dc');m.skin(T,h=.026,kind=SATIN);coat(m,1100,.11,.06,.12,(0,-.25,1),.25,base=.94,dark=.05)
 m.scale=.98;m.cy=-.08;m.view=(1.02,-.30,PITCH);return m

def maulwurz(t,walk=0):
 m=Model();m.idle=.50;b=.02*sin(t);c='4e3a5c';s=Skin(.06);s.blob((0,-.06,.42+b),(.48,.47,.46),c);H=V(0,.08,.72+b);s.blob(H,(.40,.36,.34),c);s.limb(H+V(0,.22,-.05),H+V(0,.42,-.06),.20,.15,c);sw=[.10*sin(t+e*pi)*walk for e in(0,1)]
 for i,h in enumerate((-1,1)):s.limb((h*.34,.14,.42+b),(h*.46,.44+sw[i],.27),.17,.14,c)
 pelz(m,s,lambda v,n,cc:blend(cc,np.clip(n[:,2]-.2,0,1)*.35,'7a6088'),(0,-.7,-.8),lambda p,n:(p[:,1]>H[1]+.40)|(p[:,2]<.10),.060,.030,5200);m.neck(H-V(0,.05,.26),(0,.2,1),1.08)
 N=H+V(0,.56,-.05);m.ball(N,(.155,.115,.135),'f08c88',SATIN,24,(0,1,.1));[m.ball(N+V(h*.055,.108,.02),(.022,.034,.012),'a84448',SATIN,10,(h*.2,1,.2)) for h in(-1,1)]
 for i,h in enumerate((-1,1)):
  eye(m,s,H,(h*.60,.80,.10),.066,'1c1620',tall=1.15);P0=V(h*.47,.52+sw[i],.23);m.ball(P0,(.155,.13,.085),'f09a94',SATIN,18,(0,.3,1))
  for e in(-1.5,-.5,.5,1.5):p=P0+V(e*.072,.095-.015*abs(e),.0);m.ball(p,(.042,.065,.042),'f4a49c',SATIN,12);m.horn(p+V(0,.04,.0),(e*.12,1,-.35),.17,.036,'fffaf0','e8dcd0',(0,0,-.35),SATIN,9,7)
 grin(m,s,H+V(0,.30,-.13),(0,1,-.6),.065,.03,smile=.5,tongue=None)
 # helmet and lamp
 z=lambda r,h,k:(r,h,rgb(k));A=unit((0,-.36,1));C=H+V(0,-.10,.19);G,D,I='f4b41c','b8780c','ffd860';revolve(m,C,A,[z(.52,-.02,D),z(.54,.0,G),z(.52,.03,I),z(.42,.045,D),z(.415,.07,G),z(.40,.16,G),z(.33,.27,G),z(.20,.345,I),z(.01,.37,I)],None,44,SATIN,0)
 for x in(-.13,0,.13):m.loft([C+A*(.05+.335*sin(a)*(1-abs(x)*.5))+V(x,0,0)+unit(np.cross((1,0,0),A))*(.415*cos(a)) for a in np.linspace(.15,pi-.15,17)],[.026]*17,D if x else I,8,SATIN)
 L=C+V(0,.34,.22);d=unit((0,1,.12));revolve(m,L,d,[z(.02,-.12,D),z(.13,-.10,D),z(.15,.0,G),z(.175,.08,G),z(.18,.11,I),z(.145,.12,D),z(.135,.10,'fff8d8'),z(.01,.115,'ffffff')],None,30,SATIN);m.ball(L+d*.115,(.130,.130,.03),'fff6cc',GLOW,22,d);m.ball(L+d*.14+V(-.04,0,.04),(.035,.035,.01),'ffffff',GLOW,10,d)
 # the mound travels with it
 R=np.random.RandomState(4)
 for i in range(34):
  a=i*2*pi/17+(i//17)*.18;r=(.66 if i<17 else .52)+.04*R.rand();z_=(.09 if i<17 else .20)+.02*R.rand();p=V(sin(a)*r,cos(a)*r*.95-.02,z_+(.015*sin(t*2+i*2) if walk else 0));m.rock(p,.125+.045*R.rand(),mix('5a3818','8a5c30',R.rand()),40+i,MATTE,(1.15,1.05,.85),26,.9)
 for x,y,z_,r in((-.40,-.56,.32,.12),(.50,-.42,.32,.11)):m.rock(V(x,y,z_),r,'f0b428',int(90+x*10),GEM,(1,1,1),22,.9)
 m.scale=1.08;m.cy=.0;return m

def magmolch(t,walk=0):
 S=dict(c='4a3c48',belly='b08a78',muzzle='4a3c48',p='3c303c',toe='4a3c48',claw='c8b4a8',leg=.20,fat=.24,long=.42,neck=.02,head=.28,snout=.12,nose=.62,lean=1.6,lw=.105,eye='f08c10',es=1.08,ed=(.66,.70,.26),lach=0,nosec=None,tail='lizard',ts=.92,jaw=0,coat=None,kind=SATIN,
  paint=lambda v,n,c,H,r:blend(blend(blend(c,np.maximum.reduce([(q-np.hypot(v[:,1]-y,v[:,2]-z))*50*(np.abs(n[:,0])>.2) for y,z,q in((.24,.54,.075),(.06,.44,.060),(-.10,.56,.070),(-.25,.44,.056),(-.40,.53,.060),(-.62,.40,.044),(-.80,.33,.034))]),'ff8414'),np.maximum.reduce([(q-np.hypot(v[:,1]-y,v[:,2]-z))*50*(np.abs(n[:,0])>.2) for y,z,q in((.24,.54,.040),(.06,.44,.032),(-.10,.56,.038),(-.25,.44,.030),(-.40,.53,.032))]),'ffc83c'),(H[2]-r*.42-v[:,2])*18*(v[:,1]>H[1]-.1),'c89a84'))
 m=quad(S)(t,walk);z0=.20+.24*.85
 for i,(y,l,r) in enumerate([(.24,.30,.075),(.02,.58,.125),(-.24,.42,.095),(-.50,.28,.065),(-.68,.20,.045)]):
  g=1+.03*sin(t+i);z=z0+.20-.13*max(0,-y-.3)*2;m.crystal((0,y,z),(0,-.16,1),l*g,r,'ff4a08','ffc83c',6,GLOW,.55,i)
  for h in(-1,1):m.crystal((h*r*.9,y-.02,z-.02),(h*.55,-.2,1),l*.42,r*.52,'ff4a08','ffc83c',6,GLOW,.5,i+2)
 m.scale=1.10;m.cy=-.12;m.view=(1.05,-.40,PITCH);return m

def florelle(t,walk=0):
 m=Model();m.idle=.26;b=.045*sin(t);O=V(0,0,.10+b);P=lambda *a:O+V(*a);fc='ffc88c';s=Skin(.04);H=P(0,.06,1.10);s.blob(H,(.30,.27,.27),fc);s.limb(P(0,.0,.88),P(0,0,.66),.09,.13,fc);m.skin(s,h=.02,kind=SATIN)
 pk,lt,dp='e03c78','ff98c0','b8245c'
 for h in(-1,1):eye(m,s,H,(h*.40,.90,-.04),.070,'2c9044',tall=1.35);o,n=s.at(H,(h*.66,.76,-.30));m.decal(s,o,n,Z,oval(.050,.032),'f89090')
 grin(m,s,H+V(0,.08,-.09),(0,1,-.18),.050,.060,smile=.4)
 top=H+V(0,-.02,.20);sw=.05*sin(t)
 for a,e,l,w,cu in((2.05,.35,.72,.30,-.85),(-2.05,.35,.72,.30,-.85),(1.45,.55,.80,.34,-.92),(-1.45,.55,.80,.34,-.92),(2.80,.35,.70,.32,-1.1),(-2.80,.35,.70,.32,-1.1),(1.75,.95,.70,.33,-1.05),(-1.75,.95,.70,.33,-1.05),(1.05,.90,.56,.27,-1.25),(-1.05,.90,.56,.27,-1.25)):blatt(m,top+V(sin(a)*.12,cos(a)*.10-.02,-.02),(sin(a),cos(a)*.8,e+sw*copysign(1,a)),(0,0,1),l,w,pk,lt,cu)
 for a,e,l,w,cu in((.85,.95,.46,.22,-.40),(-.85,.95,.46,.22,-.40),(0,1.5,.44,.23,-.25),(2.2,1.2,.42,.22,-.3),(-2.2,1.2,.42,.22,-.3)):blatt(m,top+V(sin(a)*.05,cos(a)*.04,.05),(sin(a),cos(a)*.35-.15,e),(sin(a)*.4,.9,.5),l,w,pk,lt,cu)
 for x in(-.13,0,.13):blatt(m,H+V(x*.6,.12,.27),(x*3.2,.85,-.55+.5*abs(x)),(0,.6,1),.23,.10,pk,lt,-.30)
 m.flower(H+V(.02,.25,.36),(.05,.85,.60),.17,'ffd838','f0a010',5,.25,tip='fff08a')
 for d in((1,.35,.1),(-1,.35,-.05),(.75,.2,.85)):m.leaf(H+V(d[0]*.13,.20,.36+.10*d[2]),d,.21,.085,'4c9414','a0d440',(0,1,.4),.05,.22,.75)
 # collar, arms and the dress
 for a in np.arange(8)*pi/4+.39:m.leaf(P(sin(a)*.09,cos(a)*.09,.88),(sin(a),cos(a),-.30),.30,.105,'4c9414','98d03c',(0,0,1),-.18,.22,.75)
 for h in(-1,1):m.loft([P(h*.12,.05,.80),P(h*.24,.16,.72+.02*sin(t+h)),P(h*.10,.28,.70+.02*sin(t+h))],[.045,.042,.040],fc,10,SATIN);m.ball(P(h*.08,.29,.70+.02*sin(t+h)),.050,fc,SATIN,12)
 for r,(k,z,l,w,e,o) in enumerate([(9,.60,.52,.20,-.72,.10),(9,.70,.50,.20,-.80,.07),(8,.78,.36,.15,-.95,.05)]):
  for i in range(k):a=2*pi*(i+.5*(r%2))/k;f=.05*sin(t+i*1.4);blatt(m,P(sin(a)*o,cos(a)*o,z),(sin(a),cos(a),e+f),(sin(a)*.8,cos(a)*.8,.8),l,w,mix(pk,dp,.25*(2-r)),lt if r else pk,.22)
 for h in(-1,1):m.loft([P(h*.09,.02,.42),P(h*.10,.03+.05*sin(t+h),.12)],[.050,.036],fc,9,SATIN);m.ball(P(h*.10,.06+.05*sin(t+h),.10),(.05,.075,.045),dp,SATIN,12)
 m.scale=1.08;m.cy=.02;return m

def schattenflaum(t,walk=0):
 S=dict(owl=1,fly=0,c='7038a8',belly='e8cfc8',face='f4dcd0',wing=('6420a4','b46cf0','8840cc'),wl=1.55,eye='ffb418',train=1.0,foot='d8b0a8',beak=('f09090','c85c68'),lid='4c1880')
 m=birdy(deep(S))(t,walk);H=V(0,.05,1.18)
 for h in(-1,1):
  for i,(x,y,z,l,d,bd,r) in enumerate([(.13,.12,.20,.74,(.55,-.25,1),0,.150),(.26,.02,.12,.66,(1.0,-.35,.62),0,.130),(.06,-.08,.26,.52,(.25,-.75,1),0,.120)]):
   q=L01(16);D_=unit((h*d[0],d[1],d[2]+.03*sin(t+i)));m.loft([H+V(h*x,y,z)+D_*l*u+V(h*.16*sin(u*pi)*(1 if i<2 else .3)-h*.20*u**3,-.16*sin(u*pi),.10*u*u) for u in q],[(r*(.62+.38*sin(min(1,u*2.6)*pi/2))*(1-max(0,u-.30)/.70)**.70+.004,r*.50*(1-u)**.55+.003) for u in q],[mix('6420a4','bc7cf8',u**.8) for u in q],14,SATIN)
  for i in range(5):m.leaf(H+V(h*(.05+.062*i),.33-.028*i,.045+.055*i),(h*.75,.15,.75+.1*i),.27,.060,'f8e4d8','ffffff',(0,1,.2),.05,.2,.95)
  for r in range(3):
   for i in range(5):q=i/4;m.leaf(V(h*(.34+.03*r),.10-.42*q,1.04-.22*r),unit((h*(.75-.1*r),-.35-.5*q,-.75)),.40+.10*r,.115,['8840cc','7630b8','6420a4'][r],'bc78f4',(h,.2,.4),.10,.20,.80,peak=.55)
 for r,z in enumerate((.98,.88,.76)):
  for i in range(7-r%2):a=(i-(6-r%2)/2)*.24;m.leaf(V(sin(a)*.36,cos(a)*.34+.02,z),(sin(a)*.5,.35,-1),.19,.085,'f4dcd0' if r<2 else 'd8b4c0','fff4ec',(sin(a),cos(a),.3),-.05,.2,.92,peak=.55)
 m.scale=1.0;m.cy=-.02;m.idle=.50;return m
F={f.__name__:f for f in(rankennatter,felsbrock,kaktling,sandskorp,eichhorni,rindenbaer,felsbock,maulwurz,magmolch,florelle,schattenflaum)}
KIT.update(F);D={**D,**F};ALL={**ALL,**F}
