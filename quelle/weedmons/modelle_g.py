"""Evolutions of the first generation, sculpted one by one."""
from modelle_f import *
from modelle_f import noise
GO,GH,GD='e0a024','ffe48a','8a5410'
def spirale(m,p,n,r,c,w=.014,turns=2.2,kind=METAL,flip=1):
 """Ornament lying on a surface."""
 n=unit(n);x=unit(np.cross((0,0,1) if abs(n[2])<.9 else (0,1,0),n))*flip;y=np.cross(n,x)*flip;q=L01(26);m.loft([V(p)+n*.012+(x*cos(turns*2*pi*u)+y*sin(turns*2*pi*u))*r*(.10+.90*u) for u in q],[w*(.6+.5*u) for u in q],c,7,kind)
def pilz(m,p,n,r):
 p=V(p);n=unit(n);q=p+n*r*.45;m.ball(q,(r,r,r*.34),'c86c34',SATIN,22,(n[0]*.35,n[1]*.35,1));m.ball(q-V(0,0,r*.14),(r*.96,r*.96,r*.22),'fff0d0',SATIN,20,(n[0]*.35,n[1]*.35,1));m.loft([q+V(cos(a)*r*.62,sin(a)*r*.62,r*.24) for a in np.linspace(0,2*pi,18)],[r*.055]*18,'eca464',6,SATIN)
def baum(m,B,h,t,k=5,bl=None,seed=0):
 """Gnarled little tree with layered crowns."""
 B=V(B);R=np.random.RandomState(seed);sw=.02*sin(t+seed);K=[B,B+V(.05*h,-.03,.35)*h,B+V(-.06*h,-.02,.70)*h,B+V(sw,0,1)*h];m.loft(K,[.11*h,.085*h,.065*h,.045*h],'5a3816',10)
 for i in range(k):
  a=i*2*pi/k+seed;e=K[1+i%2]+V(sin(a)*.62,cos(a)*.42,.42+.16*(i%2))*h;m.loft([K[1],(K[1]+e)/2+V(0,0,-.04*h),e],[.055*h,.040*h,.026*h],'5a3816',8);krone(m,e,.34*h,seed+i,bl if bl and i%3==0 else None)
 krone(m,K[-1]+V(0,0,.05*h),.40*h,seed+9)
def krone(m,p,r,seed,bl=None):
 R=np.random.RandomState(int(seed*7)+1);m.ball(p,(r*.72,r*.62,r*.36),bl[0] if bl else '3c7a0c',MATTE,14)
 for i in range(20):a=i*2.4;e=.1+.9*R.rand();d=V(sin(a),cos(a)*.85,e);m.leaf(V(p)+unit(d)*r*V(.60,.52,.28),d+V(0,0,-.3),r*.52,r*.21,*(bl or ('4c9010','a8d434')),(0,.2,1),-.1,.22,.8)
def eichenblatt(m,p,d,n,l,w,c=('4c8c10','a4d83c'),curl=-.15):
 """Lobed oak leaf."""
 d=unit(d);N=V(n);N=unit(N-d*np.dot(N,d));x=np.cross(d,N);n1,n2=30,8;v=[];cc=[]
 for i in range(n1+1):
  u=i/n1;b=w*sin(min(1,u*1.25+.02)*pi/2)**.7*max(0,1-max(0,u-.70)/.30)**.6*(.62+.38*abs(sin(u*pi*4.5)))
  for j in range(n2+1):e=j/n2*2-1;v.append(V(p)+d*l*u+x*b*e+N*(curl*l*u*u-.25*b*e*e));cc.append(mix(*c,min(1,u*.7+.3*abs(e)))*(.70 if j==n2//2 else 1))
 m.mesh(v,[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)],np.array(cc),SATIN)

def metall(m,arten,stufen=('6a3404','c07408','8c4a04','e09410','eaa012','ffd45c')):
 """Polished gold: paints the reflection of a dark horizon and a bright sky by the slope of the surface."""
 S=np.array([rgb(x) for x in stufen]);X=np.array([-1.,-.42,-.06,.22,.78,.985])
 for i,q in enumerate(m.parts):
  q=list(q)
  if int(q[3][0]) not in arten:continue
  c=np.array(q[2],float);g=(c[...,0]>.20)&(c[...,0]>c[...,2]*4)&(c[...,0]>c[...,1]*1.15);z=np.array(q[1])[...,2]+.05*np.sin(np.array(q[0])[...,1]*17+np.array(q[0])[...,0]*11);k=np.stack([np.interp(z,X,S[:,j]) for j in range(3)],-1);c[g]=(c*.18+k*.82)[g];q[2]=c
  if g.mean()>.5:q[3]=np.full(len(q[3]),METAL)
  m.parts[i]=type(m.parts[i])(q)
def risse(v):
 """Lava cracks of uneven size: thick veins, fine side cracks and stretches without any. Returns mask and heat."""
 w=v+.10*np.stack([np.sin(v[:,1]*9+v[:,2]*5),np.sin(v[:,2]*8+v[:,0]*7+1),np.sin(v[:,1]*7-v[:,0]*6+2)],1)+.022*np.stack([np.sin(v[:,2]*41+v[:,1]*13),np.sin(v[:,0]*37+v[:,2]*19),np.sin(v[:,1]*43+v[:,0]*17)],1)
 a=noise(v,2.6,4);a=np.clip((a-np.percentile(a,22))/(np.percentile(a,88)-np.percentile(a,22)+1e-6),0,1)*.62+.38;b=noise(v,4.2,9);b=b>np.percentile(b,55)
 return cracks(w,3.0,.052)*np.clip(a*1.5,0,1),cracks(w,3.0,.024)*np.clip(a*2.1-.35,0,1),cracks(w,6.4,.015,3)*b*np.clip(a*2-.5,0,1)
def lava(v,cc):
 d,k,f=risse(v);cc=cc*(.80+.36*cracks(v,7.,.03,5,True))[:,None];cc=blend(cc,d*.75,'a81c04');cc=blend(cc,f,'e84808');return blend(blend(cc,k,'ff7a08'),np.clip(k*2-1.1,0,1),'ffd040')
def rankenkaiser(t,walk=0):
 m=Model();s=Skin(.03);w=.05*sin(t);g=.10*sin(t) if walk else 0;c='1c7414';be='f4ecc8'
 K,R=kurve([(.10+w,-.96,1.20),(.06+w,-1.10,.86),(.14,-1.12,.46),(.34,-.92,.21),(.50,-.44,.20),(.26,.02,.20),(-.24,.10,.20),(-.50,-.28,.21),(-.26,-.70,.25),(.08,-.46,.42),(.08,-.02,.42),(.02,.28,.54),(0,.36,.88),(0,.20,1.22),(0,.18,1.52+.02*sin(t))],[.034,.052,.090,.145,.195,.205,.205,.205,.205,.205,.208,.215,.185,.150,.150],64)
 K[:,0]+=g*np.sin(np.linspace(0,9,64)+t);s.tube(list(K),list(R),c);T=lauf(K);H=K[-1]+V(0,.10,.13);s.blob(H,(.215,.25,.19),c);s.tube([H+V(0,.12,-.05),H+V(0,.42,-.09)],[.145,.100],c)
 def paint(v,n,cc):
  i=naechst(v,K);up=i>41;cc=blend(cc,(noise(v,5,3)-.50)*7*(n[:,2]>-.2),'2c981c');F=np.where(up[:,None],V(0,1,-.1),V(0,0,-1));k=np.clip(((n*F).sum(1)-np.where(up,.25,.10))*6,0,1)*(v[:,2]<H[2]-.02);cc=blend(cc,k,be);cc=blend(cc,k*(np.sin((v*T[i]).sum(1)*34)>.80)*.6,'a89868');return blend(cc,(H[2]-.07-v[:,2])*20*(v[:,1]>H[1]+.03)*(v[:,2]>H[2]-.25),be)
 m.skin(s,paint,h=.021,kind=SATIN);m.neck(H-V(0,.08,.16),(0,.4,1),1.22,.2)
 for h in(-1,1):
  eye(m,s,H,(h*.72,.66,.22),.070,'c81c6c',white='e868a0',tall=.95);o,n=s.at(H,(h*.66,.66,.58));m.loft([o+V(h*.08,-.16,.10),o+n*.02,o+V(-h*.05,.14,-.05)],[.012,.040,.016],GO,9,METAL);o,n=s.at(H+V(0,.36,-.05),(h*.45,.9,.35));m.ball(o,(.016,.020,.01),'20301a',0,8,n)
  for i in range(7):  # leaf mane in two rows
   a=.15+.36*i;d=V(h*sin(a),-.85,cos(a)*.95+.12);m.leaf(H+V(h*sin(a)*.15,-.06,cos(a)*.14),d,.68-.045*i,.155,'3c8c0c','c4e03c',(h*.4,.6,.5),.12,.22,.70,peak=.5)
   if i<6:m.leaf(H+V(h*sin(a+.18)*.17,.03,cos(a+.18)*.15),d+V(h*.2,.12,.1),.46-.03*i,.12,'5ca414','d8ec58',(h*.4,.7,.5),.12,.22,.75,peak=.5)
  m.loft([H+V(h*.16,.08,.17),H+V(h*.08,.16,.20),H+V(0,.20,.17)],[.018,.026,.022],GO,8,METAL)
 m.crystal(H+V(0,.17,.13),(0,.25,1),.30,.085,'12a838','c8ffc8',4,GEM,.5);m.loft([H+V(.09*sin(a),.155+.03*cos(a),.27+.15*cos(a)) for a in np.linspace(0,2*pi,17)],[.016]*17,GO,7,METAL)
 z=H+V(0,.52,-.13);m.loft([z-V(0,.08,0),z+V(0,.12,-.03),z+V(0,.22,-.08)],[.024,.022,.018],'e84870',8,SATIN);[m.horn(z+V(0,.21,-.075),(h*.5,1,-.2),.16,.018,'e84870',None,(0,0,.3*sin(t)),SATIN,7) for h in(-1,1)]
 for d,l in(((0,-.15,1),.56),((0,.75,.8),.50),((0,-.95,.55),.46),((.5,.2,.5),.34),((-.5,.2,.5),.34)):m.leaf(K[0],d,l,.19,'4c9c10','c4e444',(1,.1,.2),.10,.22,.70,peak=.5)
 sf=lambda i,nn:(lambda N:(K[i]+unit(N-T[i]*np.dot(N,T[i]))*R[i],unit(N-T[i]*np.dot(N,T[i]))))(V(nn))
 for i,nn in((19,(1,0,.6)),(29,(-1,.1,.7)),(24,(.2,1,.7)),(38,(.5,-.2,1))):
  o,n=sf(i,nn)
  for a in range(7):x=unit(np.cross(n,(.2,.1,1)));y=np.cross(n,x);d=x*cos(a*.9)+y*sin(a*.9);m.leaf(o,d+n*.35,.32,.11,'3c8c0c','a8d434',n,-.1,.22,.75)
  m.flower(o+n*.09,n,.22,'fff4e8','f0a818',tip='ffffff')
 # golden tendrils on the coil
 for a0,a1,nn in((15,24,(1,.1,.55)),(26,34,(-1,.1,.55)),(43,54,(1,0,.1)),(43,54,(-1,0,.1))):
  L_=[sf(i,V(nn)+V(0,0,.55*sin((i-a0)*1.1)))[0]+sf(i,nn)[1]*.012 for i in range(a0,a1)];m.loft(L_,[.022]*len(L_),GO,8,METAL)
  for i in(a0+2,a1-2):o,n=sf(i,nn);spirale(m,o,n,.10,GO,.016,1.6,flip=1 if i%2 else -1)
 m.scale=.84;m.cy=-.08;m.view=(1.02,-.26,PITCH);return m

def felsgigant(t,walk=0):
 m=Model();m.idle=.34;b=.02*sin(t);c='7c6456';li='a08a78';ro=.04*sin(t)*walk;O=V(ro,0,b);P=lambda *a:O+V(*a)
 m.rock(P(0,.0,1.12),.44,c,3,MATTE,(1.12,.80,.86),50,.90);m.rock(P(0,.20,1.06),.32,li,5,MATTE,(.95,.72,1.05),40,.90);m.rock(P(0,-.02,.78),.24,c,8,MATTE,(1.1,.9,.8),34,.9);H=P(0,.14,1.58)
 m.rock(H+V(0,-.05,.05),.29,li,11,MATTE,(1,.95,1.0),44,.9);m.ball(H+V(0,.16,-.02),(.215,.12,.105),'1c1614',SATIN,22);m.rock(H+V(0,.17,.155),.20,li,13,MATTE,(1.25,.75,.45),30,.9);m.rock(H+V(0,.17,-.15),.17,li,14,MATTE,(1.1,.75,.42),30,.9)
 for h in(-1,1):
  m.rock(H+V(h*.22,.12,-.02),.10,c,15+h,MATTE,(.7,1,1.3),26,.9);m.ball(H+V(h*.085,.262,-.01),(.052,.042,.02),'18b8f8',GLOW,16,(0,1,0),Z);m.ball(H+V(h*.085,.275,.0),(.022,.020,.01),'e8fcff',GLOW,8,(0,1,0),Z);m.horn(H+V(h*.15,.265,.07),(-h*1,.05,-.45),.14,.030,'3a2c26',None,(0,0,0),MATTE,8)
  sw=.16*sin(t+(h>0)*pi)*walk;m.rock(P(h*.56,.0,1.38),.27,li,21+h,MATTE,(1.05,1,.85),40,.9);m.rock(P(h*.76,.08+sw*.4,1.08),.17,c,24+h,MATTE,(1,1,1.2),30,.9)
  F=P(h*.84,.24+sw,.66+.02*sin(t+h));m.rock(F,.36,li,27+h,MATTE,(.95,1.0,1.05),50,.9)
  for i in range(4):
   for j in range(2):m.rock(F+V(h*(.20-.135*i)*.95,.26+.05*(j==0),.12-.27*j+.02*(i%2)),.135,mix(c,li,.5+.4*((i+j)%2)),30+i*3+j+h,MATTE,(.72,.75,1.15),26,.92)
  dy,dz=step(t,walk,0 if h>0 else pi,.14,.10);m.rock(P(h*.26,.02+dy*.5,.58),.18,c,40+h,MATTE,(1,1,1.1),30,.9);m.rock(V(h*.34,.05+dy*.8,.36+dz),.17,li,43+h,MATTE,(1,1,1.15),30,.9);m.rock(V(h*.38,.12+dy,.14+dz),.25,li,46+h,MATTE,(1.1,1.2,.62),40,.9);[m.rock(V(h*.38+(i-1)*.16,.36+dy,.09+dz),.10,c,50+i+h*3,MATTE,(.9,1,.85),24,.92) for i in range(3)]
  moos(m,P(h*.56,.02,1.60),(h*.35,.25,1),.26,24,seed=3);moos(m,P(h*.72,.16,1.46),(h*1,.6,.4),.17,16,seed=5);moos(m,F+V(h*.18,.02,.34),(h*.5,.1,1),.20,18,seed=7);moos(m,V(h*.40,.12+dy,.29+dz),(h*.3,.3,1),.14,12,seed=9)
  for i in range(3):o=P(h*(.44+.13*i),.20-.05*i,1.64-.02*i);m.flower(o,(h*.3,.5,1),.085,'fffaf0','ffc020',tip='ffffff')
  for x,y in((.62,-.10),(.44,-.14)):q=P(h*x,y,1.64);m.loft([q,q+V(h*.02,0,.16)],[.014,.011],'7cb01c',6,SATIN);[m.leaf(q+V(h*.02,0,.15),(e,.1,.45),.12,.05,'6cac14','b8e040',(0,.3,1),-.1,.2,.8) for e in(-1,1)]
 spirale(m,P(0,.415,1.10),(0,1,.05),.105,'4a382e',.013,2.0,MATTE)
 moos(m,H+V(0,-.02,.33),(0,.1,1),.20,20,seed=2);moos(m,P(-.16,.40,.94),(-.3,1,.1),.09,9,seed=4);moos(m,P(0,-.36,1.30),(0,-1,.5),.30,24,seed=6)
 K=[H+V(.03*sin(u*3+t*.5),0,.32+.26*u) for u in L01(8)];m.loft(K,[.036]*8,'8cc024',9,SATIN)
 for h in(-1,1):m.leaf(K[-1]-V(0,0,.02),(h*1,.15,.40+.06*sin(t)),.36,.13,'6cac14','b8e040',(0,.25,1),-.14,.25,.72,peak=.55)
 m.scale=.80;m.cy=.02;return m

def dornenkoloss(t,walk=0):
 m=Model();m.idle=.28;h_=.09*max(0,sin(t*2)) if walk else 0;O=V(0,0,h_);ne=.04*sin(t);P=lambda x,y,z:O+V(x+ne*max(0,z-.55),y,z);c='4c9c14';H=P(0,.06,1.46);LB=[(P(0,0,.86),(.36,.33,.30)),(P(0,.0,1.12),(.40,.35,.22)),(P(-.22,.03,1.18),(.25,.27,.21)),(P(.22,.03,1.18),(.25,.27,.21)),(H,(.285,.27,.31))]
 for h in(-1,1):w=.03*sin(t+h);LB+=[(P(h*.50,.05,1.08+w),(.19,.19,.17)),(P(h*.74,.07,1.00+w),(.255,.25,.245)),(P(h*.80,.07,1.24+w),(.215,.21,.20)),(P(h*.82,.07,1.43+w),(.165,.165,.16))]
 full=Skin(.02)
 for i,(p,r) in enumerate(LB):
  full.blob(p,r,c);s=Skin(.01);s.blob(p,r,c)
  def paint(v,n,cc,p=p):x=v-p;k=np.abs(np.sin(np.arctan2(x[:,0],x[:,1])*5));cc=blend(cc,(.24-k)*3.2,'286c08');cc=blend(cc,(k-.72)*1.6,'84c834');return blend(cc,np.clip(-n[:,2]-.35,0,.6),'286c08')
  m.skin(s,paint,h=.022,kind=SATIN)
  if i==4:sk=s
  for j in range(9):
   z=-.35+1.2*((j*.618+i*.3)%1);a=(j*2.4+i)*1.0
   if (i==4 and cos(a)>.35) :continue
   d=V(sin(a)*cos(z),cos(a)*cos(z),sin(z));o=p+d*V(r);n=unit(d/V(r))
   if full.d(o+n*.02)[0]>.004:m.horn(o-n*.02,n,.15,.036,'d8941c','ffeeb0',(0,0,0),SATIN,6,5,power=1)
 for h in(-1,1):eye(m,sk,H,(h*.42,.90,.0),.058,'1c2c50',tall=1.3);o,n=sk.at(H,(h*.66,.76,-.20));m.decal(sk,o,n,Z,oval(.045,.028),'f48898')
 grin(m,sk,H+V(0,.1,-.05),(0,1,-.20),.065,.095,smile=.35)
 B=('e02c6c','ffb814');bl=lambda p,n,r,k=5:m.flower(p,n,r,*B,k,.30,tip='ff8cb4');q=P(.08,.12,1.80);bl(q,(.10,.55,1),.36,6);[m.ball(q+unit((.10,.55,1))*.085+V(.045*sin(a),.045*cos(a)*.8,.02),.022,'ffd840',SATIN,8) for a in np.arange(7)*.9]
 for a in np.arange(9)*.7:m.leaf(H+V(sin(a)*.18,cos(a)*.16,.22),(sin(a),cos(a),.15),.22,.09,'4c9410','a8d83c',Z,-.2,.22,.75)
 for x,y,z,n,r in((-.24,.17,1.70,(-.6,.7,.6),.13),(.33,.16,1.62,(.8,.7,.3),.13),(.36,.26,1.28,(.4,1,.3),.16),(-.34,.24,1.30,(-.3,1,.3),.13),(-.44,.36,.72,(-.4,1,.5),.13),(.40,.40,.73,(.3,1,.5),.14)):bl(P(x,y,z),n,r)
 def kelch(p,z):[m.leaf(p,(sin(a),cos(a),1.0),.20*z,.085*z,'e02c6c','ff98bc',(sin(a),cos(a),-.2),-.25,.2,.95,peak=.6) for a in np.arange(7)*.9]
 kelch(P(.82,.07,1.57),1.15);kelch(P(-.82,.07,1.57),.75);kelch(P(-.15,-.02,1.80),.8)
 z=lambda r,h,k:(r,h,rgb(k));T,D='b8542c','8a3c18';revolve(m,O,(0,0,1),[z(.02,.02,D),z(.33,.02,D),z(.35,.06,T),z(.34,.09,D),z(.36,.10,T),z(.38,.14,T),z(.37,.16,D),z(.46,.40,T),z(.455,.42,D),z(.475,.43,'8a2458'),z(.485,.54,'8a2458'),z(.52,.55,D),z(.545,.57,T),z(.545,.67,'d87840'),z(.51,.69,T),z(.46,.66,'4a2c14'),z(.02,.66,'4a2c14')],None,44,SATIN)
 rr=lambda h:.37+.09*(h-.16)/.24
 for i in range(16):a=i*pi/8;K=[O+V(sin(a+e*pi/16)*(rr(.28+.05*(1-2*abs(e)))+.014),cos(a+e*pi/16)*(rr(.28+.05*(1-2*abs(e)))+.014),.28+.05*(1-2*abs(e))) for e in(-1,0,1)];m.loft(K,[.018]*3,'f0a068',6,SATIN)
 m.crystal(O+V(0,.49,.42),(0,.12,1),.26,.12,'f0a818','ffe898',4,GEM,.5,.785)
 for h in(-1,1):
  for a0,l in((.75,.42),(1.25,.62),(1.8,.50),(2.5,.55)):
   q=L01(9);K=[O+V(h*sin(a0)*(.50+.16*sin(u*2.6)),cos(a0)*(.50+.16*sin(u*2.6)),.70+.08*sin(u*3)-l*u*u) for u in q];m.loft(K,[.024*(1-u*.4) for u in q],'3c7c10',7,SATIN)
   for i in range(1,9):e=1 if i%2 else -1;m.leaf(K[i],unit(V(h*sin(a0)*.6+e*.7*cos(a0),cos(a0)*.6-e*.7*h*sin(a0),-.45)),.24,.095,'4c9410','a8d83c',(h*sin(a0),cos(a0),.5),.1,.22,.75)
 m.scale=.86;m.cy=.02;return m

def goldskorpion(t,walk=0):
 m=Model();s=Skin(.018);b=.012*sin(t);c,dk,hi='c07004','3c1c06','f0a41c';ZB=V(0,0,b);H=V(0,.50,.60+b);s.blob(H,(.30,.28,.235),c);s.blob(H+V(0,.20,-.07),(.17,.16,.13),c);w=.06*sin(t)
 for y,x,z,q in((.10,.42,.58,.30),(-.16,.42,.58,.27),(-.40,.36,.56,.24),(-.62,.28,.56,.21)):s.blob(V(0,y,z)+ZB,(x,.19,q),c)
 A=[(0,-.86,.62),(w*.3,-1.08,.80),(w*.6,-1.18,1.08),(w,-1.12,1.38),(w,-.90,1.60),(w,-.62,1.66)];r=[.215,.205,.200,.190,.175,.160];AA=np.array(A)+ZB
 for a,q in zip(A,r):s.blob(V(a)+ZB,(q,q*.98,q),c)
 J=Skin(.02);J.tube([V(0,.4,.56)+ZB,V(0,-.6,.54)+ZB]+[V(a)+ZB for a in A],[.17,.16]+[q*.80 for q in r],dk);m.skin(J,h=.028,kind=SATIN)
 def paint(v,n,cc):
  cc=blend(cc,np.clip(n[:,2]-.1,0,1)*.65,hi);cc=blend(cc,(-n[:,2]-.1)*2.0,'7a4008');return blend(cc,(.055-np.abs(v[:,0]))*14*(v[:,2]>.5)*(v[:,1]<.30)*.6,'fff0a0')
 m.skin(s,paint,h=.018,kind=SATIN,soft=.015);m.neck(H-V(0,.16,0),(0,1,.1),1.08)
 for i,(y,z) in enumerate([(.16,.86),(-.10,.84),(-.36,.79),(-.58,.76)]):
  for h in(-1,0,1):m.horn(V(h*.20,y,z-.05*abs(h))+ZB,(h*.5,-1,.55),.24,.070,c,'ffc030',(0,-.1,.15),SATIN,9,8,.5)
 for h in(-1,1):spirale(m,*s.at(V(0,-.05,.58)+ZB,(h,-.1,.75)),.095,dk,.012,2,SATIN,h);spirale(m,*s.at(AA[1],(h,0,.4)),.075,dk,.011,1.8,SATIN,h)
 e=AA[5];q=L01(14);m.ball(e+V(0,.10,.0),(.12,.10,.12),dk,SATIN,16);m.loft([e+V(0,.08+.50*sin(u*1.75),.03+.05*sin(u*3)-.58*u**2.1) for u in q],[.185*(sin(min(1,u*4+.45)*pi/2))*(1-u)**.60+.004 for u in q],[mix(c,'ffc030',u**1.5) for u in q],14,SATIN);[spirale(m,e+V(h*.165,.26,-.0),(h,.1,.1),.075,dk,.011,1.7,SATIN,h) for h in(-1,1)]
 for h in(-1,1):
  eye(m,s,H,(h*.50,.84,.10),.066,'4a2808',white='ffd840',tall=.85);o,n=s.at(H,(h*.50,.80,.42));m.loft([o+V(h*.18,-.12,.13),o+V(h*.06,-.01,.04)+n*.02,o+V(-h*.10,.06,-.05)],[(.012,.03),(.034,.05),(.02,.03)],c,9,SATIN)
  for i,(x,y,z,l) in enumerate([(.10,.06,.20,.30),(.20,-.02,.15,.32),(.27,-.06,.04,.30)]):m.horn(H+V(h*x,y,z),(h*(.25+.35*i),-.85,.75-.25*i),l,.060,c,'ffc030',(0,-.1,.2),SATIN,9,8,.5)
  for y,l in((.22,.16),(.16,.12)):m.horn(H+V(h*.07,.32,-.14),(h*.2,.5,-1),.13,.028,dk,c,(-h*.3,0,0),SATIN,7)
  sg=.04*sin(t+h);q0=V(h*.30,.32,.50)+ZB;k=V(h*.72,.44,.62+sg);g=V(h*.70,.74,.40+sg);m.loft([q0,k],[.090,.10],dk,11,SATIN);m.ball((q0+k)/2,(.13,.12,.12),c,SATIN,16);m.ball(k,.135,c,SATIN,16);m.loft([k,g],[.095,.10],dk,11,SATIN)
  C=Skin(.02);cc_=g+V(0,.12,-.03);C.blob(cc_,(.30,.32,.215),c);m.skin(C,lambda v,n,x:blend(blend(x,np.clip(n[:,2]-.1,0,1)*.65,hi),(-n[:,2]-.2)*2,'7a4008'),h=.021,kind=SATIN);spirale(m,*C.at(cc_,(h*.25,.05,1)),.115,dk,.014,2,SATIN,h)
  for i in range(3):m.horn(cc_+V(h*.24,-.12+.13*i,.05),(h,-.5,.3),.15,.045,c,'ffc030',(0,0,.2),SATIN,8,6,.5)
  for e_,l,rr in((1,.62,.175),(-1,.50,.140)):
   u=L01(14);B=cc_+V(h*e_*.15,.20,.0);m.loft([B+V(h*e_*(.18*sin(x*2.7)-.17*x),l*x,-.04*x) for x in u],[rr*(1-x)**.55+.004 for x in u],[mix(c,'ffc030',x**1.4) for x in u],13,SATIN);[m.horn(B+V(h*e_*(.18*sin(x*2.7)-.17*x-.09),l*x,-.02),(-h*e_,.3,0),.09,.028,dk,None,(0,0,0),SATIN,6) for x in(.25,.42,.58)]
 for h in(-1,1):
  for i,y in enumerate((.14,-.10,-.34,-.56)):
   e=i-1.5;dy,dz=step(t,walk,pi*(i%2)+(pi if h>0 else 0),.12,.10);q=V(h*.26,y,.46);k=V(h*.62,y-e*.12+dy*.5,.66+dz);k2=V(h*.80,y-e*.20+dy*.8,.34+dz);f=V(h*.84,y-e*.26+dy,.02+dz);m.loft([q,k],[.075,.08],c,10,SATIN);m.ball(k,.088,dk,SATIN,12);m.loft([k,k2],[.085,.070],c,10,SATIN);m.ball(k2,.070,dk,SATIN,10);m.horn(k2,f-k2,np.linalg.norm(f-k2),.070,c,'ffc030',(h*.08,0,0),SATIN,9,7,.6)
 metall(m,(SATIN,METAL));m.scale=.76;m.cy=-.02;m.sy=.90;m.view=(.95,-.32,PITCH);return m

def eichelwacht(t,walk=0):
 m=Model();m.idle=.46;c,cr='cc5c18','fff0dc';b=.014*sin(t);br,bd='8a5420','5a3210';s=Skin(.05);s.blob((0,-.04,.62+b),(.27,.24,.24),c);s.limb((0,-.03,.72+b),(0,.0,1.06+b),.22,.19,c);H=V(0,.08,1.38+b);s.blob(H,(.29,.27,.26),c);s.tube([H+V(0,.12,-.07),H+V(0,.31,-.10)],[.17,.095],cr)
 ar=.02*sin(t);E=V(0,.39,.88+b+ar)
 for h in(-1,1):
  s.blob(H+V(h*.17,.10,-.10),(.13,.13,.11),cr);dy,dz=step(t,walk,0 if h>0 else pi,.14,.12);s.tube([(h*.17,-.02,.55+b),(h*.29,.08+dy*.5,.38+dz*.5),(h*.27,-.02+dy,.16+dz)],[.19,.145,.085],c);s.limb((h*.27,.0+dy,.08+dz),(h*.30,.27+dy,.065+dz),.085,.080,c);feet(m,s,[V(h*.30,.22+dy,.02+dz)],.085,'fff4e0',c);s.tube([(h*.20,.0,1.02+b),(h*.34,.16,.84+b),E+V(h*.15,-.03,-.03)],[.09,.080,.070],c)
 def paint(v,n,cc):
  cc=blend(cc,(n[:,1]-.40)*5*(v[:,2]<1.16)*(np.abs(v[:,0])<.17+.05*np.sin(v[:,2]*20))*(v[:,2]>.36)*(v[:,1]<.30),cr);return blend(cc,(.05-np.abs(v[:,0]))*18*(v[:,2]>H[2]+.10)*(n[:,1]>.1),'f0a060')
 pelz(m,s,paint,(0,-.8,-.8),lambda p,n:((p[:,1]>H[1]+.10)&(p[:,2]>H[2]-.24))|(p[:,2]<.06),.060,.030);m.neck(H-V(0,.02,.22),(0,.1,1),1.14)
 for h in(-1,1):
  p=H+V(h*.16,-.03,.18);d=V(h*.34,-.22+.03*sin(t),1);m.leaf(p,d,.60,.140,c,'a84810',(h*.25,1,.1),.05,.5,1,peak=.34);m.leaf(p+V(0,.035,.03),d,.44,.085,'ffe4d8','fff4ea',(h*.25,1,.1),.05,.45,.95,peak=.34);e=p+unit(d)*.50
  for a in(-.5,0,.5):eichenblatt(m,e,unit(d)+V(a,.1,0),(0,1,.1),.27-.05*abs(a)*2,.075,('c87818','f0c050'),.1)
  eye(m,s,H,(h*.54,.82,.14),.070,'2c8c3c',tall=1.15);o,n=s.at(H,(h*.52,.76,.52));m.loft([o+V(h*.08,-.03,.05),o+n*.014,o+V(-h*.05,.04,-.02)],[.010,.026,.012],'8a3c0c',8,SATIN)
  for i in range(4):m.leaf(H+V(h*.24,.02,-.08-.05*i),(h*1,-.25,-.35-.25*i),.22,.06,cr,'ffffff',(h*.2,1,.2),.1,.2,.95)
  # pauldron, sleeve of leaves and hip plate
  S_=V(h*.33,.05,1.07+b);[eichenblatt(m,S_+V(h*.02,-.03,-.03),(h*(1.0-.25*i),.50-.55*i,-.35-.20*i),(h*.3,.3,1),.50,.17) for i in range(1,4)]
  for i in range(3):  # three overlapping shoulder plates
   A=unit((h*(1.05-.38*i),.42,.35+.42*i));q=S_+V(h*(.055-.055*i),.03,-.045+.075*i);rr=.225-.018*i;X=unit(np.cross(A,(0,1,0)));Y=np.cross(A,X);m.ball(q,(rr,rr,rr*.52),'8e5418' if i%2==0 else 'b4742a',SATIN,24,A);m.loft([q+(X*cos(a)+Y*sin(a))*rr*.97+A*rr*.10 for a in np.linspace(0,2*pi,25)],[.021]*25,GO,8,METAL)
   if i==0:spirale(m,q+A*rr*.50,A,.085,GO,.016,1.5,flip=h);[m.ball(q+(X*cos(a)+Y*sin(a))*rr*.72+A*rr*.36,.018,GH,METAL,8) for a in np.arange(6)*1.047]
  A=unit((h*.80,.62,.12));q=V(h*.33,.17,.54+b);X=unit(np.cross(A,(0,0,1)));Y=np.cross(X,A);m.ball(q,(.165,.205,.060),'8e5418',SATIN,24,A,Y);m.loft([q+X*.165*cos(a)+Y*.205*sin(a)+A*.012 for a in np.linspace(0,2*pi,25)],[.020]*25,GO,8,METAL);spirale(m,q+A*.058,A,.085,GO,.015,1.6,flip=h)
  for x,y,d in((.10,.24,(h*.12,.45,-1)),(.42,.0,(h*.8,-.5,-1))):eichenblatt(m,V(h*x,y,.60+b),d,(h*.5,1,.3),.30,.095)
 m.loft([V(.295*sin(a),-.03+.265*cos(a),.66+b-.03*cos(a)) for a in np.linspace(0,2*pi,29)],[(.022,.045)]*29,bd,8,SATIN);m.crystal(V(0,.27,.55+b),(0,.05,1),.18,.085,GO,GH,6,METAL,.5);m.ball(V(0,.285,.635+b),(.10,.065,.035),br,SATIN,18,(0,1,0))
 for i in range(7):a=(i-3)*.34;m.leaf(V(sin(a)*.17,.06+cos(a)*.15,1.17+b),(sin(a)*.6,.45,-1),.22,.085,cr,'ffffff',(sin(a),cos(a),.3),-.05,.2,.95)
 m.ball(H+V(0,.400,-.065),(.038,.028,.028),'4a2418',SATIN,12,(0,1,.3));grin(m,s,H+V(0,.20,-.12),(0,1,-.45),.060,.070,smile=.45)
 z=lambda r,h,k:(r,h,rgb(k));revolve(m,E-V(0,0,.21),(0,.05,1),[z(.005,0,'6a3c10'),z(.05,.03,'a8682c'),z(.135,.10,'c88838'),z(.175,.21,'c88838'),z(.17,.27,'a8682c')],None,24,SATIN);T=Skin(.02);T.blob(E+V(0,.01,.10),(.215,.215,.115),'8a5418');m.skin(T,lambda v,n,cc:blend(cc,(np.sin(v[:,0]*52)*np.sin(v[:,2]*60+v[:,1]*30)-.1)*2,'d89838'),h=.018);m.horn(E+V(0,0,.20),(.1,0,1),.10,.03,'6a3c10',None,(.4,0,0),MATTE,8)
 sw=.07*sin(t);K,R=kurve([(0,-.22,.52),(sw*.2,-.56,.34),(sw*.5,-.86,.52),(sw,-.88,.98),(sw,-.80,1.42),(sw*1.1,-.98,1.74),(sw*1.2,-1.24,1.66),(sw*1.3,-1.30,1.38)],[.09,.21,.28,.27,.26,.25,.19,.06],24);Q=Skin(.05);Q.tube(list(K),list(R),c);G=lauf(K);fl=lambda p,n:G[naechst(p,K)]
 m.skin(Q,lambda v,n,cc:blend(blend(cc,np.clip((n[:,1]+.5)*.9,0,.7),'e87018'),(np.abs(v[:,0])*3.2-.42+.22*np.sin(v[:,2]*9)-.5*n[:,1])*5,cr),h=.030);q_=m.parts[-1];coat(m,2800,.19,.060,.20,fl,.22,part=q_,seed=3,jitter=.25,dark=.08,base=.9);coat(m,1300,.12,.045,.14,fl,.30,part=q_,seed=4,jitter=.25,base=.92,dark=.06)
 for i in range(9):a=i*.7;m.leaf(K[-2],unit(G[-1]+V(.35*sin(a),.35*cos(a),0)),.28,.08,cr,'ffffff',(sin(a),cos(a),.2),.1,.2,1)
 metall(m,(METAL,));m.scale=.82;m.cy=-.08;m.view=(.72,-.24,PITCH);return m

def waldurbaer(t,walk=0):
 S=dict(c='74380f',belly='8a4c1c',muzzle='e4bc84',p='5e2c0c',claw='fff4e0',leg=.42,fat=.40,long=.46,neck=.20,head=.285,snout=.17,nose=.42,lw=.180,lean=.9,ears='round',ek=.80,ei='b07848',eye='a0c81c',es=.72,jaw=.85,fang=.13,fl=1.15)
 m=quad(S)(t,walk);z0=.42+.40*.85;b=.012*sin(t);s=Skin(.05);s.tube([(0,-.48,z0),(0,0,z0+b),(0,.38,z0+.04+b)],[.39,.385,.435],'000000');H=V(0,.56+.20*.9,z0+.04+.06+.20+.285*.35+b)
 K_=Skin();K_.blob(H,(.285,.262,.262),'000000')
 for h in(-1,1):Q=[K_.at(H,d)[0] for d in((h*.98,.42,.52),(h*.62,.78,.40),(h*.22,.98,.16))];m.loft(Q,[(.030,.030),(.050,.045),(.034,.034)],'3c1a06',10,SATIN)
 for r_ in range(5):  # chest fur in short layers
  for i in range(8-r_):a=(i-(7-r_)/2)*.21;o,n=s.at((0,.36,z0+.02+b),(sin(a),cos(a)*.9,.34-.24*r_));m.leaf(o-n*.01,unit(n*.42+V(sin(a)*.35+.22*sin(i*2.3+r_),0,-1)),.22+.05*((i*7+r_*3)%4),.095,mix('c89458','e8c48c',.3*((i+r_)%4)),'f8e0b4',n,-.10+.05*((i*5+r_)%3),.2,.92,peak=.42)
 for i,(y,a,r) in enumerate([(y,a,.25-.03*abs(a)) for y in(.22,-.02,-.26,-.48) for a in(-1.05,-.5,0,.5,1.05)]):o,n=s.at((0,y,z0),(sin(a),0,cos(a)));moos(m,o+n*.02,n,r,16,('4c7c0c','a8c828'),i)
 o=V(0,-.12,z0+.40+b);baum(m,o,.52,t,6,None,1);baum(m,V(.16,-.50,z0+.30+b),.38,t,4,('d85c98','ffb8d4'),2)
 for h in(-1,1):
  for i,(y,z,r) in enumerate([(.34,z0+.16,.165),(.20,z0+.04,.185),(.40,z0-.06,.140),(-.02,z0+.12,.130)]):o,n=s.at((0,y,z0),(h,0,(z-z0)*2.2));pilz(m,o,n,r)
  # bark bracers
  dy,dz=step(t,walk,0 if h<0 else pi);x=h*(.40*.62+.03);y=.46-.12+.03+dy*.7
  for i in range(9):a=i*2*pi/9;d=V(sin(a),cos(a),0);m.leaf(V(x,y,.10+dz*.8)+d*.205,d*.34+V(0,0,1),.36+.06*(i%3),.090,'5a3c20','a88454',d,.05,.25,.7,peak=.55)
  m.loft([V(x+.22*sin(a),y+.22*cos(a),.24+dz*.8) for a in np.linspace(0,2*pi,17)],[.022]*17,'4c7c0c',7,MATTE);moos(m,V(x+h*.12,y+.12,.38+dz*.8),(h*.6,.6,.6),.12,10,seed=3);pilz(m,V(x+h*.17,y+.06,.26+dz*.8),(h,.4,0),.085)
 m.scale=.86;m.cy=-.04;m.view=(.92,-.30,PITCH);return m

def gipfelbock(t,walk=0):
 S=dict(c='f0e4d4',belly='fbf2e6',muzzle='fdf6ee',p2='5a463c',claw='4a3a36',toe='hoof',leg=.50,fat=.27,long=.44,neck=.38,head=.255,snout=.15,nose=.42,lw=.105,ears='side',ek=1.0,ec='f0e4d4',ei='e89890',eye='d8a018',ruff=('f0e4d0','ffffff',.33),nosec='c87870',tail=None,jaw=.25,fang=.0,coat='fur',fl=1.0)
 m=quad(S)(t,walk);hr=.255;z0=.50+.27*.85;b=.012*sin(t);H=V(0,.44+.10+.38*.35,z0+.04+.06+.38+hr*.35+b);c0,c1='5a4636','a08a70'
 for h in(-1,1):
  q=L01(46);p=H+V(h*.10,.0,.17);e=.52 if RIDE[0] else 1;K=[p+V(h*(.10*u+.34*u*u)*(2-e),-e*(.44-.12*u)*(1-cos(5.6*u))*(1-.18*u),e*(.46-.20*u)*sin(5.6*u)+e*.20*sin(min(1,u*1.6)*pi/2)) for u in q];m.loft(K,[(.145 if e==1 else .095)*(1-u*.76)*(1+.13*(i%4==0)-.05*(i%4==2)) for i,u in enumerate(q)],[mix(c0,c1,.5+.5*cos(i*1.571)) for i,u in enumerate(q)],14,SATIN)
  for f,dyn in((.44-.12,0 if h<0 else pi),(-.44-.02,pi if h<0 else 0)):
   dy,dz=step(t,walk,dyn);x=h*(.27*.62+.025)
   for r_ in range(2):
    for i in range(8):a=i*pi/4+r_*.4;d=V(sin(a),cos(a),0);m.leaf(V(x,f+dy*.7,.40-.12*r_+dz*.7)+d*.09,d*.55+V(0,0,-1),.24,.080,'f0e4d4','ffffff',d,-.10,.2,.94)
 R=np.random.RandomState(5)
 for i in range(26):
  y=.26-.72*R.rand();a=R.uniform(-1.35,1.35);rr=.13+.06*R.rand();d=V(sin(a)*.28,0,cos(a)*.27);m.rock(V(0,y,z0+.02+b)+d,rr,mix('6a5c54','a89a90',R.rand()),60+i,MATTE,(1,1,.9),28,.9)
 for i,(y,a) in enumerate([(.16,.4),(-.05,-.5),(-.22,.7),(-.36,-.2),(.02,1.1),(-.18,-1.1)]):moos(m,V(sin(a)*.36,y,z0+.02+cos(a)*.38+b),(sin(a),0,cos(a)),.11,10,seed=i)
 for i in range(18):a=i*2.4;q=(i%6)/6;lock(m,V(0,-.70,z0+.06),(.45*sin(a),-.8+.2*cos(a),.35-.55*q+.15*sin(t)),.42,.085,'f0e4d4','ffffff',.12,i,.1,0,.5,10)
 for i in range(9):a=(i-4)*.28;lock(m,H+V(sin(a)*.10,.10,-.20),(sin(a)*.5,.25,-1),.36,.055,'f0e4d4','ffffff',.10,i,0,0,.5,9)
 m.scale=.82;m.cy=-.06;m.view=(1.0,-.28,PITCH);return m

def minenmaul(t,walk=0):
 m=Model();m.idle=.44;b=.02*sin(t);c='442c54';s=Skin(.06);s.blob((0,-.08,.48+b),(.58,.52,.52),c);H=V(0,.12,.98+b);s.blob(H,(.38,.36,.33),c);s.limb(H+V(0,.22,-.04),H+V(0,.42,-.03),.19,.14,c);sw=[.12*sin(t+e*pi)*walk for e in(0,1)];HA=[]
 for i,h in enumerate((-1,1)):s.limb((h*.48,.10,.66+b),(h*.62,.38+sw[i],.46+.03*sin(t+h)),.24,.225,c);HA.append(V(h*.62,.38+sw[i],.46+.03*sin(t+h)))
 pelz(m,s,lambda v,n,cc:blend(cc,np.clip(n[:,2]-.2,0,1)*.40,'7a5890'),(0,-.7,-.8),lambda p,n:(p[:,1]>H[1]+.40)|(p[:,2]<.10),.075,.036,6200);m.neck(H-V(0,.05,.26),(0,.2,1),1.10)
 N=H+V(0,.55,-.02);m.ball(N,(.150,.115,.125),'f08c88',SATIN,24,(0,1,.1));[m.ball(N+V(h*.052,.108,.02),(.022,.034,.012),'a84448',SATIN,10,(h*.2,1,.2)) for h in(-1,1)]
 st=['c8a880','7a6048']
 for h,A in zip((-1,1),HA):
  eye(m,s,H,(h*.62,.78,.12),.062,'f0a818',white='4a2c10',tall=.95);o,n=s.at(H,(h*.60,.74,.42));m.loft([o+V(h*.09,-.06,.05),o+n*.02,o+V(-h*.05,.08,-.05)],[.015,.040,.018],'2c1a38',9,SATIN)
  # drill with claws around its collar
  d=unit((h*.10,.72,-.62));P0=A+d*.17;q=L01(34);ph=t*2 if walk else t;rad=[.215*(1-u)**.85+.006 for u in q];m.loft([P0+d*.62*u for u in q],[x*(1.10 if int(i+ph*2)%5<2 else .92) for i,x in enumerate(rad)],[mix('b89468','f0e0c8',.5+.5*u) if int(i+ph*2)%5<2 else rgb('6a5444') for i,u in enumerate(q)],20,SATIN);x=unit(np.cross(d,(0,0,1)));y=np.cross(x,d)
  for i in range(7):a=i*2*pi/7+.2;e=x*cos(a)+y*sin(a);m.ball(P0+e*.185,(.060,.060,.085),'f08c88',SATIN,12,d);m.horn(P0+e*.205+d*.03,d+e*.25,.21,.045,'fff4e4','e8c8a0',(-e*.25),SATIN,8,6)
 z=lambda r,h,k:(r,h,rgb(k));A=unit((0,-.40,1));C=H+V(0,-.10,.16);G,D,I='c8881c','6a3c14','f0b840';revolve(m,C,A,[z(.50,-.03,D),z(.52,.0,G),z(.50,.035,I),z(.405,.05,D),z(.41,.07,G),z(.405,.10,D),z(.40,.18,D),z(.395,.185,G),z(.32,.29,G),z(.19,.36,I),z(.01,.385,I)],None,44,SATIN)
 for i in range(14):a=i*2*pi/14;x=V(1,0,0);y=unit(np.cross(A,x));m.ball(C+A*.14+(x*cos(a)+y*sin(a))*.41,.022,GH,METAL,8)
 m.loft([C+A*(.05+.35*sin(a))+unit(np.cross((1,0,0),A))*(.415*cos(a)) for a in np.linspace(.15,pi-.15,17)],[(.05,.03)]*17,G,9,SATIN)
 L=C+V(0,.36,.21);d=unit((0,1,.10));revolve(m,L,d,[z(.02,-.14,D),z(.15,-.12,D),z(.17,.0,G),z(.200,.08,I),z(.205,.12,G),z(.165,.13,D),z(.155,.11,'ffd050'),z(.01,.12,'ffd050')],None,30,SATIN);m.ball(L+d*.12,(.150,.150,.035),'ffc428',GLOW,22,d);m.ball(L+d*.15,(.085,.085,.02),'fff4b0',GLOW,16,d)
 for h in(-1,1):m.ball(C+V(h*.40,.02,.12),(.10,.10,.05),G,METAL,18,(h,0,.2));m.ball(C+V(h*.445,.02,.128),(.045,.045,.02),D,SATIN,12,(h,0,.2))
 # harness, ore on the shoulders and the mound
 Y=Skin(.06);Y.blob((0,-.04,.56+b),(.56,.52,.52),c);Y.blob(H,(.38,.36,.33),c);Q=[Y.at((0,.05,.84+b),(sin(a),cos(a),-.15-.35*cos(a)))[0] for a in np.linspace(-1.9,1.9,25)];m.loft(Q,[(.030,.060)]*25,D,9,SATIN);[m.ball(p,.028,GH,METAL,8) for p in Q[2:-2:4]];o,n=Y.at((0,.05,.78+b),(0,1,-.40));m.ball(o,(.13,.10,.04),G,METAL,20,n,Z);m.crystal(o+n*.03-V(0,0,.05),(0,.3,1),.13,.05,'ff9a10','ffe48a',6,GLOW,.5)
 R=np.random.RandomState(3)
 for h in(-1,1):
  for i in range(8):a=i*.8;m.rock(V(h*(.46+.10*sin(a)),-.12+.18*cos(a),.98+.10*(i%3)*.8+b),.14+.04*R.rand(),mix('50464a','86787a',R.rand()),20+i+h*30,MATTE,(1,1,.9),28,.9)
  for i,(x,y,l) in enumerate([(.50,.0,.30),(.42,.08,.20),(.60,-.06,.22)]):m.crystal(V(h*x,y,1.04+b),(h*(.3+.5*(i-1)),.45,1),l,l*.32,'ff8a0c','ffe070',6,GLOW,.5,i)
 for i in range(38):
  a=i*2*pi/19+(i//19)*.16;r=(.82 if i<19 else .66)+.05*R.rand();p=V(sin(a)*r,cos(a)*r*.80-.12,(.09 if i<19 else .22)+.03*R.rand());m.rock(p,.13+.05*R.rand(),mix('4a4044','8a7c7c',R.rand()),140+i,MATTE,(1.1,1.05,.88),26,.9)
 m.scale=.88;m.cy=.02;m.view=(.62,-.12,PITCH);return m

def lavadrakon(t,walk=0):
 S=dict(c='2c1e2a',belly='c08850',muzzle='4a3844',p='342630',claw='fff0d8',leg=.32,fat=.31,long=.50,neck=.06,head=.255,snout=.26,nose=.44,lean=2.6,lw=.150,eye='ffb01c',nosec=None,tail=None,jaw=0,lach=0,coat=None,kind=SATIN,
  paint=lambda v,n,c,H,r:blend(lava(v,c),(H[2]-r*.34-v[:,2])*18*(v[:,1]>.30)*(v[:,2]>.26)*(np.abs(v[:,0])<.26),'d89c5c'))
 m=quad(S)(t,walk);z0=.32+.31*.85;sw=.08*sin(t);b=.012*sin(t)
 K,R=kurve([(0,-.46,z0-.02),(sw*.2,-.86,z0-.10),(sw*.5,-1.20,z0+.10),(sw,-1.34,z0+.52),(sw,-1.18,z0+.92),(sw,-.88,z0+.98),(sw,-.76,z0+.78)],[.28,.25,.205,.155,.115,.075,.022],28);T=Skin(.04);T.tube(list(K),list(R),'2c1e2a')
 def paint(v,n,cc):return lava(v,cc)
 m.skin(T,paint,h=.023,kind=SATIN);G=lauf(K)
 for i,(y,l,r) in enumerate([(.34,.34,.090),(.12,.56,.140),(-.12,.44,.115),(-.34,.38,.095),(-.54,.32,.080)]):
  z=z0+.24;g=1+.03*sin(t+i);m.crystal((0,y,z),(0,-.14,1),l*g,r,'ff3c04','ffa81c',6,GLOW,.55,i);[m.crystal((h*r*1.1,y-.05,z-.04),(h*.6,-.2,1),l*.48,r*.55,'f03404','ff9a18',6,GLOW,.5,i+h) for h in(-1,1)]
 for i in range(4,24,3):N=unit(np.cross(G[i],(1,0,0)));N=N if np.dot(N,K[i]-V(0,-.75,z0+.5))>0 else -N;m.crystal(K[i]+N*R[i]*.8,N-G[i]*.2,.26*(1-i/34),.065*(1-i/40),'ff3c04','ffa81c',5,GLOW,.5,i)
 B=Skin(.05);B.tube([(0,-.48,z0),(0,.44,z0+.03)],[.30,.33],'000000')
 for h in(-1,1):
  for i in range(8):y=.42-.13*i;o,n=B.at((0,y,z0),(h*.72,0,.62));m.horn(o-n*.02,n+V(0,-.7,.2),.17,.060,'4a3844','d8a878',(0,-.1,.1),SATIN,8,7,.5)
  H=V(0,.50+.10+.06*2.6,z0+.04+.06+.06+.255*.35+b)
  for i in range(3):m.horn(H+V(h*(.12+.07*i),-.04-.03*i,.17-.07*i),(h*(.3+.4*i),-1,.5-.2*i),.26-.03*i,.060,'4a3844','e0b080',(0,0,.2),SATIN,9,8,.5)
 m.scale=.80;m.cy=.02;m.view=(1.0,-.26,PITCH);return m

def bluetenkaiserin(t,walk=0):
 m=Model();m.idle=.22;b=.04*sin(t);O=V(0,0,.08+b);P=lambda *a:O+V(*a);fc='ffc88c';pk,lt,dp='e03c78','ffa8c8','b8245c';H=P(0,.08,1.56);s=Skin(.04);s.blob(H,(.205,.19,.20),fc);s.limb(P(0,.04,1.38),P(0,.03,1.30),.055,.065,fc);s.tube([P(0,.03,1.28),P(0,.03,1.08),P(0,.02,.94)],[.125,.085,.13],pk);m.skin(s,h=.018,kind=SATIN);m.neck(H-V(0,.02,.20),(0,.1,1),1.12)
 for h in(-1,1):eye(m,s,H,(h*.40,.90,-.02),.050,'2c9044',tall=1.3);o,n=s.at(H,(h*.64,.76,-.32));m.decal(s,o,n,Z,oval(.034,.022),'f89090')
 grin(m,s,H+V(0,.06,-.06),(0,1,-.22),.036,.034,smile=.45)
 # hair, crown
 for a,e,l,w,cu in((2.1,.5,.42,.20,-1.0),(-2.1,.5,.42,.20,-1.0),(1.35,.55,.48,.21,-1.05),(-1.35,.55,.48,.21,-1.05),(2.8,.4,.42,.2,-1.1),(-2.8,.4,.42,.2,-1.1),(.75,.8,.30,.14,-1.0),(-.75,.8,.30,.14,-1.0)):blatt(m,H+V(sin(a)*.07,cos(a)*.05-.01,.14),(sin(a),cos(a)*.8,e),(0,0,1),l,w,pk,lt,cu)
 for i in range(5):a=(i-2)*.42;q=H+V(sin(a)*.17,.10*cos(a)-.02,.20);u=L01(8);m.loft([q+V(sin(a)*(.18*x+.10*x*x),-.04*x,(.34-.05*abs(i-2))*x) for x in u],[.036*(1-x)**.5+.006 for x in u],[mix(GO,GH,x) for x in u],9,METAL);m.ball(q+V(sin(a)*.28,-.04,.34-.05*abs(i-2)),.026,GH,METAL,10)
 m.loft([H+V(.20*sin(a),.155*cos(a)-.02,.17) for a in np.linspace(-1.7,1.7,17)],[.022]*17,GO,8,METAL);m.flower(H+V(0,.19,.21),(0,1,.45),.13,'ffc020','f08c10',6,.2,tip='fff08a')
 for h in(-1,1):m.leaf(H+V(h*.10,.17,.17),(h,.2,.25),.17,.06,'4c9414','a0d440',(0,1,.4),.05,.22,.75)
 # collar of large petals behind the head, wings, dress
 f=.10*sin(t*2 if walk else t)
 for a,l,w in((.55,.86,.27),(-.55,.86,.27),(1.05,.98,.30),(-1.05,.98,.30),(1.50,1.00,.30),(-1.50,1.00,.30)):blatt(m,P(sin(a)*.08,-.10,1.30),(sin(a),-.28+f*.5,cos(a)*1.0+.12),(0,1,.35),l,w,pk,lt,-.22)
 for h in(-1,1):
  for a,l,w in((1.72,1.08,.27),(2.02,1.02,.26)):
   d=V(h*sin(a),-.12+f,cos(a)*1.0+.18);o=P(h*.08,-.06,1.18);blatt(m,o,d,(0,1,.4),l,w,pk,lt,-.20)
   for e in(-.22,0,.22):D_=unit(d);X=unit(np.cross(D_,(0,1,.4)));u=L01(7);m.loft([o+D_*l*.70*x+X*e*l*.55*x**1.2+V(0,.035-.20*l*.0-.06*x*x+.02,.012) for x in u],[.012*(1-x*.6) for x in u],'ffd848',6,GLOW)
  m.loft([P(h*.11,.05,1.24),P(h*.27,.12,1.12+.02*sin(t+h)),P(h*.40,.20,1.18+.03*sin(t+h))],[.036,.030,.026],fc,9,SATIN);m.ball(P(h*.42,.21,1.19+.03*sin(t+h)),.036,fc,SATIN,10);m.leaf(P(h*.11,.06,1.27),(h,.3,-.2),.22,.09,lt,'ffffff',(0,.6,1),-.1,.2,.95)
 for a in np.arange(7)*.9:m.leaf(P(sin(a)*.06,cos(a)*.05+.03,1.33),(sin(a),cos(a),-.35),.18,.065,'4c9414','98d03c',Z,-.15,.22,.75)
 for r,(k,z,l,w,e,o) in enumerate([(11,.46,.86,.28,-.42,.20),(11,.62,.76,.25,-.60,.16),(9,.78,.62,.22,-.85,.12),(8,.94,.42,.17,-1.15,.07)]):
  for i in range(k):a=2*pi*(i+.5*(r%2))/k;q=.04*sin(t+i*1.4);blatt(m,P(sin(a)*o,cos(a)*o,z),(sin(a),cos(a),e+q),(sin(a)*.7,cos(a)*.7,.9),l,w,mix(pk,dp,.18*(3-r)),mix(lt,pk,.18*(3-r)),.18 if r<2 else .10)
 for a in np.arange(9)*.698:m.leaf(P(sin(a)*.09,cos(a)*.09,.98),(sin(a),cos(a),-.9),.20,.075,'4c9414','98d03c',(sin(a),cos(a),.3),-.05,.22,.75)
 for i in range(11):
  a=i*2*pi/11+.28;r_=i%2;u=L01(8);B=P(sin(a)*.24,cos(a)*.24,.66-.12*r_);K=[B+V(sin(a)*(.62*x),cos(a)*(.62*x),.12*sin(x*3)-.50*x*x) for x in u];m.loft(K,[.014]*8,'f0b428',6,SATIN);m.ball(K[-1],(.034,.034,.050),'ffc828',SATIN,12)
 m.scale=.80;m.cy=.0;return m
G={f.__name__:f for f in(rankenkaiser,felsgigant,dornenkoloss,goldskorpion,eichelwacht,waldurbaer,gipfelbock,minenmaul,lavadrakon,bluetenkaiserin)}
KIT.update(G);D={**D,**G};ALL={**ALL,**G}
