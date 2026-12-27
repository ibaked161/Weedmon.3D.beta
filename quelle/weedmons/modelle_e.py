"""Six evolved forms whose shape does not come out of a construction kit."""
from baukasten_b import *
from baukasten import noise
def rohr(m,K,R,col,n=16,kind=SATIN,N0=(0,0,1)):
 """Tube whose colour depends on (0..1 along, angle); angle 0 lies on the side of N0. Returns the frames."""
 K=np.array(K,float);T=np.gradient(K,axis=0);k=len(K);v=[];cc=[];F=[];prev=V(N0)
 for i in range(k):
  t=unit(T[i]);a=unit(prev-t*np.dot(prev,t));prev=a;b=np.cross(t,a);F.append((a,b))
  for j in range(n):g=2*pi*j/n;v.append(K[i]+(a*cos(g)+b*sin(g))*R[i]);cc.append(rgb(col(i/(k-1),(g+pi)%(2*pi)-pi)))
 f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]
 m.mesh(v,f,np.array(cc),kind);m.ball(K[-1],R[-1]*1.02,col(1,0),kind,10);return F
def ringel(p,A,B,l,h0,h1,curl,n=30,power=2.2):
 """Curve in the plane of A and B whose heading turns from h0 to h1 and then rolls up."""
 A,B=unit(A),unit(B);K=[V(p)]
 for i in range(1,n):u=i/(n-1);g=h0+(h1-h0)*min(1,u*2)+curl*u**power;K.append(K[-1]+(A*cos(g)+B*sin(g))*l/(n-1))
 return K
def blattfeder(m,o,X,Y,l,w,core,rim,dome=.05,edge=.66):
 """Flame-shaped fin: dark core, bright ragged rim."""
 pts=[(0,-.09),(.0,.10),(.22,.27),(.42,.36),(.74,.52),(.66,.34),(.80,.31),(1.12,.36),(.96,.18),(1.28,.06),(.98,-.04),(1.10,-.24),(.78,-.17),(.76,-.36),(.50,-.25),(.24,-.21)]
 def col(x,y,e):
  r=abs(sin(atan2(y/w,x/l+.08)*9));k=e+.13*sin(x/l*23)*(1-r)
  return mix(rim,'fff6b0',max(0,e-.86)*3) if k>edge else mix(core,'000000',.22)*(.9+.5*r) if r<.3 else mix(core,'6aa0ff',.25*r*k)
 pane(m,o,X,Y,[(a*l,b*w) for a,b in pts],col,dome)

def abgrundlaterne(t,walk=0):
 m=Model();b=.045*sin(t);O=V(0,0,.20+b);P=lambda *a:O+V(*a);c,be='2a3488','8c98cc';kau=.05*sin(t+.6);s=Skin(.05);sw=.16*sin(t)*(1.5 if walk else 1)
 s.blob(P(0,-.12,.62),(.45,.44,.44),c);E=P(sw*.4,-.98,.70);s.tube([P(0,-.30,.62),P(sw*.2,-.66,.66),E],[.36,.22,.10],c)
 U=P(0,.30,.90);s.blob(U,(.45,.50,.29),c,pitch=.30);W=P(0,.33,.18-kau);s.blob(W,(.48,.56,.22),be,pitch=-.10);J=[Skin(),Skin()];J[0].blob(U,(.45,.50,.29),c,pitch=.30);J[1].blob(W,(.48,.56,.22),c,pitch=-.10);s.limb(P(0,-.05,.30),P(0,.16,.22),.33,.33,be)
 for h in(-1,1):s.limb(P(h*.20,.36,1.10),P(h*.30,.60,1.06),.10,.075,c)
 def paint(v,n,cc):
  z=v[:,2]-O[2];cc=blend(cc,np.clip(n[:,2]-.25,0,1)*.45*(z>.5),'3c4cae');cc=blend(cc,(np.abs(np.sin(v[:,0]*17))<.22)*.6*(z<.30)*(n[:,2]<.4)*(v[:,1]>-.1),'5a66a0')
  q=np.hypot(v[:,1]-.05,z-.62);return blend(cc,(np.abs(np.sin(q*24))>.95)*.7*(v[:,1]<-.02)*(v[:,1]>-.36)*(np.abs(n[:,0])>.4),'161c50')
 m.skin(s,paint,h=.021,kind=SATIN)
 m.ball(P(0,.04,.52),(.38,.42,.28),'1c0814',SATIN,26);m.ball(P(0,.32,.375-kau),(.36,.42,.04),'2a0c1c',SATIN,26);m.ball(P(0,.36,.40-kau),(.17,.28,.05),'a83850',SATIN,20)
 # rims and teeth follow the two jaws
 for Q,C,dz,sg,k in((J[0],U,-.42,-1,17),(J[1],W,.36,1,19)):
  r=[Q.at(C,(sin(a),cos(a),dz)) for a in np.linspace(-1.75,1.75,29)];m.loft([p+n*.0 for p,n in r],[.040]*29,'39469e' if sg<0 else '9aa6dc',10,SATIN)
  for i in range(k):
   a=(i/(k-1)*2-1)*1.62;p,n=Q.at(C,(sin(a),cos(a),dz));h=(.20 if sg<0 else .26)*(.72+.42*(i%2))*(1-.30*abs(a));m.horn(p-n*.035,(n[0]*.18,n[1]*.18+.05,sg),h,.050,'f0d8b0','fffcf0',(0,-.10,0),SATIN,9,7,power=.7)
 f0,f1='1e2c84','4c9cff';k_=dict(line=.42,notch=.17,cup=.12)
 fan(m,E+V(0,.06,0),(-sw*.9,-1,0),(0,0,1),-1.15,1.15,lambda q:.60*(.70+.50*abs(2*q-1)),f0,f1,7,**k_)
 fan(m,P(0,.02,1.00),(0,-.60,1),(0,-1,-.5),-.45,.80,lambda q:.66*(1-.35*q),f0,f1,6,**k_);fan(m,P(0,-.42,.86),(0,-.9,.8),(0,-1,-.6),-.40,.70,.36,f0,f1,4,**k_)
 for h in(-1,1):
  fl=.30*sin(t+.5);fan(m,P(h*.40,-.06,.46),(h*(.95+.2*fl),-.75,-.10+fl*.6),(0,-.4,-1),-.62,.85,lambda q:.92*(1.05-.35*q),f0,f1,6,**k_);fan(m,P(h*.22,-.10,.18),(h*.45,-.6,-1),(0,-1,0),-.5,.7,.32,f0,f1,4,**k_)
  for y,z,r in((-.02,.86,.040),(-.16,.80,.050),(-.30,.74,.036),(-.12,.64,.030),(-.44,.74,.034),(-.58,.71,.030),(-.72,.70,.026),(-.84,.70,.022)):o,n=s.at(P(0,y,.62),(h,0,(z-.62)*2.2));m.ball(o,(r*1.15,r*1.5,r*.45),'48c8ff',GLOW,12,n);m.ball(o+n*r*.3,(r*.5,r*.7,r*.3),'e8fbff',GLOW,8,n)
  eye(m,s,U,(h*.80,.40,.30),.115,'ff9a10',white='ffe04a',slit=False,tall=.95);o,n=s.at(U,(h*.78,.42,.72));Q=[J[0].at(U,(h*x,y,z))[0] for x,y,z in((.95,.05,.66),(.84,.36,.56),(.66,.66,.26))];m.loft(Q,[.035,.085,.045],'161a54',10,SATIN)
  m.ball(P(h*.09,.76,1.10),(.03,.03,.02),'141840',SATIN,10,(0,1,.3))
 for i in range(5):m.horn(P(0,.44-.13*i,1.165-.02*i),(0,-.5,1),.13+.02*(i%2),.045,c,f1,(0,-.3,0),SATIN,8,7,.4,(1,0,0))
 for i in range(5):a=(i-2)*.5;o,n=s.at(W,(sin(a),cos(a)*.6-.3,-.8));m.horn(o-n*.02,(sin(a)*.5,-.35,-1),.17,.05,'3a4aa8',f1,(0,-.4,0),SATIN,8,7,.4)
 q=L01(16);B=P(0,.26,1.14);K=[B+V(.03*sin(t+u*2),-.10*sin(u*3.1)+.74*u**1.5,.62*sin(u*2.15)) for u in q];m.loft(K,[.058*(1-u*.5) for u in q],'2a2460',11,SATIN);o=K[-1]+V(0,.02,-.17);m.ball(o,(.125,.125,.155),'ffc81c',GLOW,20);m.ball(o+V(-.02,.09,.03),(.05,.04,.07),'fffbe0',GLOW,10)
 for i in range(7):a=i*2*pi/7;m.leaf(o+V(0,0,.16),(sin(a),cos(a),-.75),.27,.075,'d8860c','ffd848',(sin(a),cos(a),.5),-.35,.2,.9)
 m.horn(o+V(0,0,-.12),(0,0,-1),.13,.04,'ffc81c','fff0a0',(0,0,0),GLOW,8)
 m.scale=.84;m.cy=-.06;m.sy=.92;m.view=(1.02,-.10,PITCH);return m

def blitzkarpfen(t,walk=0):
 m=Model();b=.04*sin(t);O=V(0,.06,.16+b);sw=.07*sin(t)*(1.6 if walk else 1);g0,bl='f4b81c','2350cc'
 pts=np.array([(0,.66,.86),(0,.42,1.04),(0,.10,1.17),(0,-.24,1.13),(0,-.52,.93),(0,-.64,.63),(0,-.54,.34),(0,-.28,.15)],float);R=[.17,.225,.235,.215,.180,.140,.100,.060]
 u0=np.linspace(0,1,len(pts));u=np.linspace(0,1,22);from_=lambda a:np.interp(u,u0,a)
 from scipy.interpolate import CubicSpline
 K=CubicSpline(u0,pts)(u)+O;K[:,0]+=sw*np.sin(u*5+t)*u*1.3;R=CubicSpline(u0,R)(u);T=np.gradient(K,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];NN=np.stack([T[:,0]*0,-T[:,2],T[:,1]],1)*-1
 NN*=np.sign((NN*(K-(O+V(0,-.10,.55)))).sum(1))[:,None]  # points to the outside of the bow
 s=Skin(.04);s.tube(list(K),list(R),g0);H=K[0]+V(0,.06,-.02);s.blob(H,(.215,.235,.20),'ffd034')
 i_=lambda p:((p[:,None]-K[None])**2).sum(2).argmin(1)
 def paint(v,n,cc):
  i=i_(v);side=((v-K[i])*NN[i]).sum(1)/R[i];w=u[i];cc=blend(cc,(-side-.30+.10*np.sin(w*60))*6*(w>.12),bl);cc=blend(cc,np.clip(side-.4,0,1)*.5,'ffe468');return blend(cc,(.10-np.hypot(v[:,1]-H[1]-.20,v[:,2]-H[2]+.04))*9,'fff4d8')
 m.skin(s,paint,h=.019,kind=SATIN);coat(m,2300,.080,.080,.12,lambda p,N:T[i_(p)],.16,lambda p,N:p[:,1]>H[1]-.02,kind=SATIN,base=.62,jitter=.05,dark=.14)
 m.neck(K[2],(0,1,-.2),1.10)
 ff=lambda i,d,l,w,h=0,edge=.62:blattfeder(m,K[i]+NN[i]*R[i]*.6*(1 if h==0 else 0)+V(h*R[i]*.7,0,0),d,None_(d,h),l,w,bl,'ffcc20',.06*(h or 1),edge)
 def None_(d,h):d=unit(d);y=np.cross((1,0,0),d) if h==0 else np.cross(d,(0,-.5*h,.9*h));return unit(y)
 w=.12*sin(t)
 ff(5,(w,-.80,1.0),.80,.62);ff(9,(w,-1,.62),1.02,.78);ff(13,(-w,-1,-.10),.86,.72)
 for h in(-1,1):
  fl=.25*sin(t+.5);ff(4,(h*(.80+fl),-.80,-.22+fl*.5),.78,.72,h);ff(8,(h*.5,-.10,-1),.40,.50,h);ff(12,(h*.45,.45,-.8),.34,.44,h)
 e=K[-1]
 blattfeder(m,e-T[-1]*.05,(w,.95,-.28),(0,.28,.95),1.02,.86,bl,'ffcc20',.05,.62);blattfeder(m,e-T[-1]*.10,(-w,.80,.30),(0,-.3,.80),.72,.66,bl,'ffcc20',-.05,.62);blattfeder(m,K[-3],(w,-.85,-.55),(0,-.55,.85),.74,.66,bl,'ffcc20',.05,.62)
 for h in(-1,1):
  eye(m,s,H,(h*.80,.62,.26),.062,'2a78e8',white='ffffff',tall=1.05);o,n=s.at(H,(h*.74,.62,.62));m.loft([o+V(h*.04,-.11,.05),o+n*.02,o+V(-h*.04,.10,-.05)],[.02,.040,.018],'c07c08',9,SATIN)
  m.leaf(H+V(h*.17,-.12,.04),(h*.7,-1,.35),.30,.09,'e8a010','ffe880',(h,0,.4),.1,.2,.9);m.leaf(H+V(h*.17,-.10,-.08),(h*.7,-1,-.15),.26,.08,'e8a010','ffe880',(h,0,.2),.1,.2,.9)
  for i,(d,l,c) in enumerate([((h*.55,.45,.55),.62,2.4),((h*.85,.35,-.5),.78,-2.2),((h*.40,.55,-1),.66,2.6)]):
   q=L01(20);d=unit(d);x=unit(np.cross(d,(1,0,0)));o=H+V(h*.10,.19,-.03-.03*i);m.loft([o+d*l*a+x*.10*sin(a*7+t+i)*a**.6+V(0,0,-.05*a*a) for a in q],[.028*(1-a)**.6+.004 for a in q],[mix('f0a818','ffe860',a) for a in q],8,SATIN)
 for i in range(4):m.leaf(H+V(0,-.02-.09*i,.17+.02*i),(0,-.9,.75),.24,.06,'e8a010','ffe880',(0,1,.4),.1,.2,.9)
 m.ball(H+V(0,.215,-.085),(.115,.095,.05),'f8c838',SATIN,18,(0,1,-.25));m.ball(H+V(0,.235,-.09),(.092,.078,.045),'7a1420',SATIN,18,(0,1,-.25));m.ball(H+V(0,.262,-.125),(.055,.035,.03),'f07884',SATIN,14,(0,1,-.25))
 m.scale=.80;m.cy=-.02;m.sy=.92;m.view=(1.02,-.20,PITCH);return m

def schimmer(x,y,z=0):
 a=.5+.5*sin(x*6+z*5+1);b=.5+.5*sin(y*7-z*6+x*3);return mix(mix('8c84f4','a0d0ff',a),'f4a4ec',b*.60)
def perlenschimmer(t,walk=0):
 m=Model();m.idle=.36;b=.05*sin(t);O=V(0,0,.12+b);P=lambda *a:O+V(*a);pu=1+.04*sin(t);s=Skin(.05);H=P(0,0,1.16);s.blob(H,(.60*pu,.58*pu,.44),'c0b8fa')
 irid=lambda v,n,cc:np.clip(np.array([schimmer(*(p-O)) for p in v])*(.86+.30*np.clip(n[:,2:3],0,1)),0,1)
 m.skin(s,irid,h=.024,kind=SATIN)
 # bell: a wide rim that ripples and curls
 n_=108;rows=12;v=[];cc=[]
 for i in range(rows+1):
  q=i/rows
  for j in range(n_):
   g=2*pi*j/n_;w=sin(9*g+.5*sin(t));r=(.57+.32*sin(q*1.45)+.05*q*w)*pu;z=1.13-.25*q**1.2+.055*w*q*q+(.07*max(0,q-.72)/.28);p=V(r*sin(g),r*cos(g)*.95,z);v.append(O+p);cc.append(schimmer(*p)*(1-.14*(1-w)*q) if q<.90 else mix('fbeaff','ffffff',.5))
 m.mesh(v,[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(rows) for j in range(n_)],np.array(cc),SATIN)
 for i in range(9):  # ribs over the dome
  g=2*pi*(i+.5)/9
  if abs(sin(g))<.5 and cos(g)>0:continue
  K=[s.at(H,(sin(g)*cos(e),cos(g)*cos(e),sin(e)))[0] for e in np.linspace(1.35,.15,9)];m.loft(K,[.012+.012*k/8 for k in range(9)],'f2e0ff',7,SATIN)
 for r,k,z,l,wd in((.44,14,.92,.30,.125),(.30,10,.84,.42,.12)):  # petals below the bell
  for i in range(k):a=2*pi*i/k+r*3;m.leaf(P(sin(a)*r,cos(a)*r,z),(sin(a)*.45,cos(a)*.45,-1),l,wd,'f6f0ff','c4b8fa',(sin(a),cos(a),.4),.18,.25,.94,peak=.6)
 for i in range(9):
  a=2*pi*(i+.5)/9;d=V(sin(a),cos(a),0);side=V(copysign(1,sin(a)),0,0);B=unit(V(0,0,1)*(.35+.65*abs(sin(a)))+side*(1-abs(sin(a))));l=1.12+.14*(i%3);wv=.12*sin(t+i*1.3);dn=unit(d*.75+V(0,0,-1))
  K=[P(*(d*.30+V(0,0,.90)))];n=30
  for j in range(1,n):
   q=j/(n-1);g=.55*sin(q*4.2+wv*3+i)*(1-q)-(0)+4.9*max(0,q-.42)**1.5/.58**1.5;K.append(K[-1]+(dn*cos(g)+unit(d*.6+B*.7)*sin(g))*l/(n-1))
  R=[.115*(1-q)**.55*(.8+.2*sin(q*9+i))+.016 for q in L01(n)];m.loft(K,[(r*1.10,r*.55) for r in R],[mix('b8b4ff','ff86d4',min(1,q*1.35)) for q in L01(n)],12,SATIN,1.,d)
 for r,(k,l,w,e,o) in enumerate([(8,.42,.34,.42,.15),(5,.40,.34,1.3,.08),(1,.50,.42,9,.0)]):
  for i in range(k):
   a=2*pi*i/k+r*.5;d=unit((sin(a),cos(a),e));Y=unit(np.cross(d,(sin(a),cos(a),0) if k>1 else (0,1,0)))
   if k==1:d=V(0,0,1);Y=V(1,0,0)
   pane(m,P(sin(a)*o,cos(a)*o-.05,1.55),d,Y,[(0,-.10*w),(.35*l,-.48*w),(.72*l,-.30*w),(1.02*l,0),(.72*l,.30*w),(.35*l,.48*w),(0,.10*w)],lambda x,y,q:mix(mix('6cb0ff','e898f4',min(1,x/l*1.1)),'fff0ff',(q>.84)*.85+.35*(abs(y)<.012)),.05)
 for h in(-1,1):eye(m,s,H,(h*.33,.94,.12),.070,'4a2c40',tall=1.35);o,n=s.at(H,(h*.56,.84,-.06));m.decal(s,o,n,Z,oval(.055,.034),'f8a0cc')
 grin(m,s,H+V(0,.08,-.07),(0,1,.10),.085,.125,smile=.4)
 orbs(m,t,[(-.86,.10,1.72,.105),(-.70,.05,1.98,.06),(-.98,.12,1.16,.065),(.88,.10,1.62,.07),(1.00,.10,1.36,.055),(-.92,.25,.42,.075),(.94,.20,.46,.095)],'eeb0f0')
 m.scale=.86;m.cy=-.02;return m

def runenoktopus(t,walk=0):
 m=Model();m.idle=.34;b=.03*sin(t);O=V(0,0,.10);P=lambda *a:O+V(*a);c,g_='2850d8','f6c030';s=Skin(.06);s.blob(P(0,-.10,1.36+b),(.50,.48,.50),c);s.limb(P(0,-.02,1.02+b),P(0,.0,.52),.34,.30,c);H=P(0,.02,.92+b)
 for h in(-1,1):s.blob(P(h*.20,.27,.92+b),.135,'2040b8')
 def paint(v,n,cc):
  z=v[:,2]-O[2]-b;cc=blend(cc,np.clip(n[:,2]*.5,0,.4),'5a86f4');k=np.maximum(cracks(v*V(1,1,.9),3.3,.030,8),(cracks(v,5.5,.045,3)*(noise(v,3,2)>.5)));cc=blend(cc,k*1.5*(z>1.06),g_);return blend(cc,(noise(v,9,5)-.45)*5*(z<1.0),'4a90ff')
 m.skin(s,paint,h=.022,kind=SATIN)
 for i in range(8):
  a=[.24,.95,1.75,2.5,-2.5,-1.75,-.95,-.24][i];d=V(sin(a),cos(a)*.95,0);sx=1 if sin(a)>0 else -1;hebt=i in(2,5);front=i in(0,1,6,7);w=.10*sin(t+i*1.4)*(1.8 if walk else 1)
  if hebt:l,A,B,h0,h1,cu=1.95,V(sx,-.10,0),V(0,.12,1),-.40,1.10,5.2
  elif front:l,A,B,h0,h1,cu=1.62+.12*(i in(1,6)),unit(d+V(sx*.10,0,0)),unit(V(sx*.85,.0,.60)),0,.05,6.6
  else:l,A,B,h0,h1,cu=1.70,d,unit(V(0,.15,1)+V(-sx*.0,0,0)),-.30,.05,6.2
  n=44;K=ringel(P(*(d*.17+V(0,0,.52 if not hebt else .66))),A,B,l,h0,h1+w,cu,n,3.0);R=[.128*(1-j/(n-1))**.62+.026 for j in range(n)]
  if not hebt:
   for j in range(n):q=j/(n-1);K[j]=K[j]+V(0,0,-(.50-.16)*min(1,sin(min(1,q/.34)*pi/2)**1.5)+(.10*sin(t+i+q*4)*q if walk else .02*sin(t+i)*q))
   low=min(K[j][2]-R[j] for j in range(n));K=[k-V(0,0,min(0,low-.0)*min(1,j/12)) for j,k in enumerate(K)]
  N0=V(0,0,1) if not hebt else V(-sx,0,1)
  inner=-1 if 0 else 1;Bn=-unit(B)
  def col(q,g):
   k=abs(g);spot=sin(q*46+2.5*cos(g*2))*cos(g*3)
   return rgb(g_) if .30<k<1.05 and q>.04 else rgb('3a7cf4' if spot<.5 else g_) if k<=.30 else mix(c,'14247c',min(1,(k-1.05)*.7))
  # colour stripe on the outside of the roll, suckers inside
  T=np.gradient(np.array(K),axis=0);out=[unit(np.cross(np.cross(A,B),unit(x))) for x in T];out=[-o for o in out]
  if not hebt and not front or hebt:F=rohr(m,K,R,col,36,SATIN,out[0])
  else:F=rohr(m,K,R,col,36,SATIN,V(0,0,1))
  for j in range(9,n-3,2):
   x,y=F[j]
   for e in((2.35,) if j%4==1 else (-2.35,)) if not front else (sx*1.9*(1 if np.dot(y,B)*sx>0 else -1),):z=x*cos(e)+y*sin(e);m.ball(K[j]+z*R[j]*.90,(R[j]*.42,R[j]*.42,R[j]*.24),'b8b4f4',SATIN,12,z);m.ball(K[j]+z*R[j]*1.08,(R[j]*.20,R[j]*.20,R[j]*.10),'4a4ab8',SATIN,8,z)
  if hebt:
   j=int(n*.62);o=K[j]+out[j]*R[j]*.7
   for a2,l2 in((-.5,.18),(0,.26),(.5,.18)):e=unit(out[j]*cos(a2)+unit(T[j])*sin(a2));m.loft([o,o+e*l2*.6,o+e*l2],[.034,.028,.024],g_,8,METAL);m.ball(o+e*l2,.032,'ffe07a',METAL,8)
 for h in(-1,1):
  sk=Skin();sk.blob(P(h*.20,.27,.92+b),.137,c);eye(m,sk,P(h*.20,.27,.92+b),(h*.35,1,.05),.098,'d8481c',white='ffb42c',tall=.95)
  o=P(h*.20,.40,1.05+b);m.loft([o+V(h*.30,-.22,.24),o+V(h*.18,-.08,.08),o+V(0,.02,.015),o+V(-h*.16,.03,-.07)],[(.014,.03),(.03,.06),(.034,.06),(.02,.04)],[mix(g_,'fff0a0',.4),g_,g_,g_],10,METAL)
  for i,(x,l) in enumerate([(.10,.27),(.21,.25),(.31,.30)]):m.horn(P(h*x,.37-.10*i,1.10+.02*i+b),(h*(.25+.35*i),-.05-.2*i,1),l,.045,g_,'fff0a0',(0,-.2,.1),METAL,9,8,.55)
 m.horn(P(0,.40,.98+b),(0,-.10,1),.46,.075,g_,'fff0a0',(0,-.25,0),METAL,10,9,.5);m.crystal(P(0,.44,1.05+b),(0,.15,1),.24,.070,'2a8cf8','d0f0ff',6,GEM,.5)
 m.scale=.86;m.cy=.02;return m

def punktgigant(t,walk=0):
 m=Model();b=.012*sin(t);ZB=V(0,0,b);c,g_='3a3264','f4b83a';s=Skin(.035);H=V(0,.60,.48+b);auf=.05+.03*sin(t);s.blob(V(0,-.12,.42)+ZB,(.40,.56,.24),'2c2650');s.limb(V(0,.25,.46)+ZB,H,.25,.22,c);s.blob(H,(.33,.28,.27),c);s.blob(H+V(0,.18,-.09),(.18,.13,.11),c)
 m.skin(s,lambda v,n,cc:blend(blend(cc,np.clip(n[:,2]-.2,0,1)*.45,'6a5c98'),(np.abs(np.sin(v[:,1]*22))<.25)*.6*(v[:,1]<.2),'181430'),h=.020,kind=SATIN);m.neck(H-V(0,.16,0),(0,1,.1),1.10)
 def schale(h,k,off,span,L,jag,spots,z0,a0=.02):
  """One wing case: k scales it, jag sets the points of its rear edge."""
  n1,n2=64,54;v=[];cc=[]
  for i in range(n1+1):
   for j in range(n2+1):
    w,f=i/n1,j/n2;g=a0+f*span;pr=sin(pi*(.14+.56*w))**.70;za=((f*jag)%1)**1.6;yy=.42-L*w*(1+.26*(za-.30)*w**6)
    x=.58*k*pr*sin(g)+.09*f**5*k+auf*w;z=z0+.62*k*pr*cos(g)+.08*w**5*za+.05*f**6;p=V(h*x,yy+off,z)+ZB;v.append(p)
    q=mix('f0401f','b81c18',min(1,f*.6+.35*w));q=mix(q,'ff9a6a',.55*max(0,1-hypot((w-.28)*3.2,(f-.30)*3.6)))
    for a,e,r in spots:
     if hypot((w-a)*L,(f-e)*span*.56*k)<r:q=rgb('2a2048')
    if w>.965 or f>.965 or f<.018 or w<.03:q=rgb(g_)
    cc.append(q)
  m.mesh(v,[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)],np.array(cc),SATIN)
  E=[v[(n1)*(n2+1)+j] for j in range(n2+1)];m.loft(E,[.020]*len(E),g_,7,METAL);E=[v[i*(n2+1)+n2] for i in range(n1+1)];m.loft(E,[.026]*len(E),g_,8,METAL);E=[v[j] for j in range(n2+1)];m.loft(E,[.024]*len(E),g_,8,METAL)
 for h in(-1,1):
  schale(h,1.02,-.06,1.02,1.16,2,[(.50,.55,.10),(.28,.60,.08),(.76,.55,.09)],.40,1.05);schale(h,1.14,.0,1.52,1.28,3,[(.30,.26,.125),(.56,.62,.135),(.64,.20,.12),(.28,.74,.115),(.86,.46,.095),(.10,.48,.07)],.44)
  eye(m,s,H,(h*.58,.84,.12),.102,'c8281c',white='ffe44a',tall=1.08);o,n=s.at(H,(h*.58,.80,.58));m.loft([o+V(h*.20,-.09,.12),o+V(h*.08,-.01,.045)+n*.02,o+V(-h*.13,.06,-.06)],[(.016,.03),(.03,.055),(.02,.035)],g_,9,METAL)
  # cheek plate and horned helmet
  m.leaf(H+V(h*.27,.02,-.03),(h*.75,-.45,-.75),.30,.12,g_,'ffe890',(h,.4,.2),-.15,.15,.9,METAL);m.leaf(H+V(h*.29,.05,-.04),(h*.70,-.40,-.75),.23,.080,c,'5a4c88',(h,.4,.2),-.15,.15,.9,SATIN)
  for i,(x,y,l,e) in enumerate([(.10,.14,.30,.25),(.19,.06,.36,.7),(.27,-.04,.34,1.2)]):m.horn(H+V(h*x,y,.21-.05*i),(h*e,-.75,.9),l,.062,g_,'ffee9a',(0,-.15,.12),METAL,10,9,.5)
  q=L01(10);B=H+V(h*.12,.06,.20);K=[B+V(h*(.10*a+.12*a*a),.12*a+.05*a*a+.03*sin(t+a),.52*a) for a in q];m.loft(K,[.040*(1-.25*a) for a in q],'d83c28',10,SATIN);o=K[-1]+V(0,0,.06);m.ball(o,.115,'342c60',SATIN,20);m.ball(o+V(-.04,.085,.05),(.03,.02,.03),'ffffff',GLOW,8)
  for i in range(3):o=V(h*(.33-.03*i),.16-.27*i,.30)+ZB;m.leaf(o,(h*1,-.1,.15),.24,.10,c,'5a4c88',(0,.2,1),-.25,.2,.9,SATIN)
 m.horn(H+V(0,.20,.17),(0,-.25,1),.30,.060,g_,'ffee9a',(0,-.30,0),METAL,10,9,.5);m.crystal(H+V(0,.25,.16),(0,.3,1),.13,.045,'e8301c','ffc0a0',6,GEM,.5)
 for i in range(3):m.horn(V(0,.30-.13*i,.78+.09*i)+ZB,(0,-.6,1),.20,.055,c,g_,(0,-.2,0),SATIN,9,8,.45)
 # armoured legs
 for h in(-1,1):
  for i,y in enumerate((.36,.08,-.22,-.50)):
   e=i-1.5;dy,dz=step(t,walk,pi*(i%2)+(pi if h>0 else 0),.12,.10);q=V(h*.28,y,.34);k=V(h*.58,y-e*.10+dy*.5,.38+dz);f=V(h*.74,y-e*.22+dy,.03+dz);D=f-k;m.loft([q,k],[.095,.105],c,12,SATIN);m.ball(k,(.112,.112,.112),'4a4078',SATIN,14);m.horn(k+V(h*.02,0,.05),(h*.8,.1,.9),.17,.05,g_,'ffee9a',(0,0,.1),METAL,8)
   for a0,a1,r in((0,.42,.108),(.36,.74,.092)):m.loft([k+D*a0,k+D*(a0+a1)/2,k+D*a1],[r*.86,r,r*.92],c,12,SATIN);m.loft([k+D*(a1-.10),k+D*a1],[r*1.04,r*1.06],g_,12,METAL)
   m.horn(k+D*.68,D,np.linalg.norm(D)*.42,.085,'4a4078','1c1638',(h*.12,0,0),SATIN,10,8,.6)
 grin(m,s,H+V(0,.12,-.10),(0,1,-.10),.075,.022,smile=.15,inner='14102a',tongue=None)
 m.scale=.93;m.sy=.92;m.cy=-.02;m.view=(.86,-.34,PITCH);return m

def prismenlibelle(t,walk=0):
 m=Model();O=V(0,.10,.36+.05*sin(t));P=lambda *a:O+V(*a);c,g_='1c7c90','f0a024';s=Skin(.03);s.blob(P(0,.14,.62),(.24,.30,.24),c);H=P(0,.56,.66);s.blob(H,(.215,.19,.20),c);s.blob(H+V(0,.13,-.12),(.10,.09,.09),c);s.limb(P(0,.3,.62),H,.12,.12,c)
 q=L01(10);Y=V(0,1,-.2);K=[P(.10*sin(t+u*2)*u,-.10-1.22*u,.60-.20*u-.12*u*u) for u in q];R=[.150-.0095*i for i in range(10)]
 for i in range(9):s.limb(K[i],K[i+1],R[i]*1.05,R[i]*.92,c)
 def paint(v,n,cc):
  y=(-(v[:,1]-O[1])-.10)/1.22*9;cc=blend(cc,np.clip(n[:,2]*.6,0,.5),'4ab8bc');cc=blend(cc,(.09-np.minimum(y%1,1-y%1))*22*(y>.2),'123c50');return blend(cc,(np.abs(np.sin(v[:,2]*26))<.3)*.5*(y<-.3),'145060')
 m.skin(s,paint,h=.019,kind=SATIN,soft=.012);m.neck(P(0,.34,.62),(0,1,0),1.12)
 for i in range(8):
  o=(K[i]+K[i+1])/2;r=(R[i]+R[i+1])/2
  for x in(-.62,.62):n=unit((x,0,1));e=o+n*r*1.10;p=[(r*.62,0),(0,.066),(-r*.62,0),(0,-.066)];m.ball(e,(r*.62,.070,.030),'b86c10',METAL,8,n,Y);m.ball(e+n*.012,(r*.44,.050,.030),'ffb42c',METAL,8,n,Y)
 m.horn(K[-1],(0,-1,-.45),.30,.075,g_,'d8481c',(0,0,-.1),SATIN,10)
 f=.10*sin(t*2 if walk else t)
 def irid(l):
  def g(x,y,e):
   x,y=x/l,y/l;a=.5+.5*sin(x*8+y*13);b=.5+.5*sin(x*6-y*17+1.4);q=mix(mix('7cb4ff','f48cf0',a),'8cf4e0',b*.55);v=min(1,abs(sin(atan2(y,x+.10)*13))*4)*min(1,abs(sin(x*15+abs(y)*16))*5);return rgb('b87820') if e>.955 else mix('ffffff',q,.45+.55*v)
  return g
 for h in(-1,1):
  for y,D,l in((.24,(h*.62,-.42,.80+f),1.30),(.02,(h*.95,-.80,.20+f),1.28)):
   X=unit(D);Y=unit(V(0,.85,.55)-X*np.dot(X,V(0,.85,.55)));pane(m,P(h*.12,y,.80),X,Y,[(a*l,b_*l) for a,b_ in((0,-.03),(0,.03),(.20,.11),(.55,.23),(.86,.24),(1.02,.05),(.90,-.17),(.52,-.20),(.18,-.09))],irid(l),.03);m.loft([P(h*.12,y,.80)+X*l*u+Y*l*.17*sin(min(1,u*1.15)*1.9) for u in L01(8)[:7]],[.020*(1-u*.5) for u in L01(7)],g_,7,METAL)
  o,n=s.at(H,(h*.72,.66,.12));m.ball(o-n*.02,(.150,.150,.115),'0c4c58',SATIN,22,n,Z);m.ball(o+n*.012,(.135,.135,.105),'30e0d4',GEM,24,n,Z);m.ball(o+n*.085+V(-h*.02,.01,.05),(.036,.04,.014),'ffffff',GLOW,10);m.ball(o+n*.108,(.036,.060,.012),'0a4450',SATIN,12,n,Z)
  # mask, helmet horns, shoulder plates
  m.loft([H+V(h*.24,-.02,.21),H+V(h*.15,.14,.18),H+V(h*.03,.21,.06)],[(.02,.05),(.03,.07),(.02,.045)],g_,10,METAL)
  for i,(x,y,l,e) in enumerate([(.08,.02,.40,.20),(.18,-.06,.30,.65)]):m.horn(H+V(h*x,y,.16),(h*e,-.60,.95),l,.062,g_,'ffe88a',(0,-.20,.15),METAL,10,9,.5)
  m.leaf(P(h*.10,.34,.80),(h*.75,-.75,.10),.42,.15,g_,'ffe08a',(h*.5,0,1),-.2,.18,.9,METAL);m.leaf(P(h*.14,.29,.835),(h*.75,-.75,.10),.28,.085,'2c98a8','7ae8e0',(h*.5,0,1),-.2,.18,.9,SATIN);m.leaf(P(h*.20,.24,.66),(h*.7,-.6,-.5),.30,.12,g_,'ffe08a',(h,0,.4),-.2,.18,.9,METAL)
  for i,y in enumerate((.32,.14,-.04)):
   sg=.05*sin(t+i*1.3);e=1-i;a=P(h*.16,y,.46);k=P(h*.42,y+.12*e,.40+sg);k2=P(h*.52,y+.26*e,.12+sg);f_=P(h*.56,y+.34*e,-.18+sg);m.loft([a,k],[.055,.050],'1c6474',10,SATIN);m.ball(k,.062,g_,METAL,12);m.loft([k,k2],[.048,.040],c,10,SATIN);m.ball(k2,.046,'1c6474',SATIN,10);m.horn(k2,f_-k2,np.linalg.norm(f_-k2),.050,g_,'d8481c',(-h*.05,-.05*e,0),METAL,9,8,.6)
 m.crystal(H+V(0,.15,.13),(0,.4,1),.15,.045,'30d8e8','e0ffff',6,GEM,.5);grin(m,s,H+V(0,.10,-.10),(0,1,-.35),.050,.018,smile=.1,tongue=None)
 m.scale=.80;m.cy=-.20;m.sy=.90;m.view=(1.02,-.22,-radians(26));return m
E={'abgrundlaterne':abgrundlaterne,'blitzkarpfen':blitzkarpfen,'perlenschimmer':perlenschimmer,'runenoktopus':runenoktopus,'punktgigant':punktgigant,'prismenlibelle':prismenlibelle}
KIT.update(E);D={**D,**E};ALL={**ALL,**E}
