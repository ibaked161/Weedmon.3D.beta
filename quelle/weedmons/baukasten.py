"""Construction kit: a few body plans with exchangeable parts. One entry per form."""
from modelle_d import *
from modelle_d import noise
GEMK=GEM
_seeds={}
def cracks(v,f=3.2,w=.055,sd=0,shade=False):
 """Edges between irregular plates (Voronoi cells); shade returns the tone per plate."""
 from scipy.spatial import cKDTree
 k=(round(f,2),sd)
 if k not in _seeds:
  R=np.random.RandomState(int(sd*7+f*31)%9999);g=1/f;G=np.stack(np.meshgrid(*[np.arange(-1.6,1.61,g)]*2,np.arange(-.3,2.4,g),indexing='ij'),-1).reshape(-1,3);_seeds[k]=G+R.uniform(-.42,.42,G.shape)*g;_seeds[k]=(cKDTree(_seeds[k]),R.rand(len(G)))
 T,tone=_seeds[k];d,i=T.query(v,k=2)
 if shade:return tone[i[:,0]]
 return np.clip(1.25-(d[:,1]-d[:,0])/w,0,1)
def coat(m,n,l,w,lift=.35,flow=(0,-1,-.45),tip=.18,skip=None,seed=1,base=.80,kind=0,part=None,jitter=.35,dark=.12):
 """Fur, feathers or scales: overlapping blades that follow the last skin."""
 q=m.parts[-1] if part is None else part;R=np.random.RandomState(seed);i=R.randint(0,len(q[0]),n);p,N,c=q[0][i,0],q[1][i,0],q[2][i,0]
 if skip is not None:k=~skip(p,N);p,N,c=p[k],N[k],c[k]
 n=len(p);F=flow(p,N) if callable(flow) else np.broadcast_to(V(flow),p.shape);F=F+R.normal(size=p.shape)*jitter*.5;F=F-N*(F*N).sum(1,keepdims=True);F/=np.linalg.norm(F,axis=1,keepdims=True)+1e-9
 L=(l*(.75+.5*R.rand(n)))[:,None];L=L*np.clip(p[:,2:3]/.16,.35,1);W=w*(.8+.4*R.rand(n))[:,None];D=F+N*lift;D/=np.linalg.norm(D,axis=1,keepdims=True);X=np.cross(D,N);X/=np.linalg.norm(X,axis=1,keepdims=True)+1e-9
 v=np.stack([p-X*W*.5-N*.012,p+X*W*.5-N*.012,p+D*L*.5-X*W*.46+N*.006,p+D*L*.5+X*W*.46+N*.006,p+D*L+N*.004],1);g=(1-dark*R.rand(n))[:,None]
 cc=np.stack([c*base*g,c*base*g,c*g,c*g,np.clip(c*(1-tip)+tip,0,1)*g],1);NN=np.repeat((N+X*0)[:,None],5,1);o=np.arange(n)[:,None]*5
 f=np.concatenate([o+[0,1,3],o+[0,3,2],o+[2,3,4]]);m.mesh(v.reshape(-1,3),f,cc.reshape(-1,3),kind,n=NN.reshape(-1,3))
def lock(m,p,d,l,r,c,tip,wave=.12,ph=0.,up=0.,kind=0,flat=.55,n=14,side=(1,0,0)):
 """One thick strand of hair or a tongue of fire, curling at the end."""
 d=unit(d);x=unit(np.cross(d,side)) if abs(np.dot(d,unit(side)))<.95 else V(0,0,1);y=V(side);q=np.linspace(0,1,n)
 K=[V(p)+d*l*u+x*l*wave*sin(u*4.6+ph)*u+y*l*wave*.45*sin(u*3.7+ph*1.3)*u+V(0,0,up*l*u*u) for u in q]
 m.loft(K,[max(.004,r*(.55+.45*sin(min(1,u*2.4)*pi/2))*(1-max(0,u-.35)/.65)**.85) for u in q],[mix(c,tip,u**1.2) for u in q],9,kind,flat,side)
def pattern(S,v,n,c,z0):
 """Belly plus one optional marking: spots, stripes, bolts, glow, patch, stars."""
 if S.get('belly'):c=blend(c,(-n[:,2]-.15)*3*(v[:,2]>z0-.45),S['belly'])
 k=S.get('mark');col=S.get('mc')
 if k=='spots':
  R=np.random.RandomState(3);D=R.normal(size=(46,3));D/=np.linalg.norm(D,axis=1)[:,None];P=D*V(.34,.62,.36)+V(0,-.1,z0)
  for q in P:c=blend(c,(.042-np.linalg.norm(v-q,axis=1)*.52)*34,col)
 if k=='stripes':c=blend(c,(np.sin(v[:,1]*13+np.abs(v[:,0])*6)-.45)*5*(n[:,2]>-.2)*(v[:,2]>z0-.25),col)
 if k=='glow':c=c*(.74+.46*cracks(v,S.get('mf',3.6),.03,0,True))[:,None];c=blend(c,cracks(v,S.get('mf',3.6),S.get('mw',.030))*(1.0 if S.get('mall') else np.clip(.2+noise(v,2.2,4)*1.6,0,1.2)),col)
 if k=='rueck':c=blend(c,(n[:,2]-.42+.18*np.sin(v[:,1]*21)*np.cos(v[:,0]*13))*6*(v[:,2]>z0-.05)*(v[:,1]<S.get('long',.4)+.05),col)
 if k=='blitz':
  for y0,z1 in((-.26,z0-.02),(.10,z0+.04)):
   q=v[:,2]-z1;x=np.abs(((q*5.2)%1)-.5)*.30-.075;c=blend(c,(.042-np.abs(v[:,1]-y0-x-q*.35))*60*(np.abs(q)<.21)*(np.abs(n[:,0])>.25),col)
 if k=='plates':c=c*(.72+.5*cracks(v,3.4,.03,2,True))[:,None];c=blend(c,cracks(v,3.4,.022,2)*.8,col)
 if k=='patch':c=blend(c,(noise(v,3.4,2)-.18)*7,col)
 return c
def ear(m,H,r,kind,c,inn,t,k=1.):
 for h in(-1,1):
  if kind=='round':p=H+V(h*r*.80,-.05,r*.72);m.ball(p,(r*.42*k,r*.42*k,r*.20),c,SATIN,18,(h*.35,1,.2),Z);m.ball(p+V(h*.02,r*.12,.01),(r*.27*k,r*.27*k,r*.14),inn,SATIN,16,(h*.35,1,.2),Z);continue
  l,w,d={'point':(1.45,.52,(h*.42,-.08,1)),'long':(2.5,.40,(h*.55,-.45,1)),'tuft':(1.55,.50,(h*.48,-.05,1)),'side':(1.25,.40,(h*1,-.15,.30))}[kind];N=V(h*.25,1,.18);E=H+V(h*r*.58,-.04,r*.58)
  d=V(d)+V(0,.04*sin(t),0);m.leaf(E,d,r*l*k,r*w*k,c,c,N,.04,.5,1,peak=.32);m.leaf(E+V(0,.035,.02),d,r*l*.76*k,r*w*.62*k,inn,inn,N,.04,.45,1,peak=.32)
  if kind=='tuft':
   for i in(-1,0,1):m.leaf(E+unit(d)*r*l*.86,unit(V(d)+V(i*.25,0,0)),r*.62,r*.09,'22304a','22304a',N,.1,.2,1)
def antler(m,H,r,c,tip,k=1.,n=4,tuft=None):
 for h in(-1,1):
  a=H+V(h*r*.36,-.02,r*.78);q=np.linspace(0,1,9);K=[a+V(h*(.50*sin(x*1.9)),-.16*sin(x*2.6),.80*x-.06*sin(x*5))*k for x in q];m.loft(K,[.062*(1-x*.66)*k**.5 for x in q],[mix(c,tip,x) for x in q],9,SATIN)
  for i in range(n):
   x=.24+.70*i/max(1,n-1)*.92;o=K[int(x*8)];s=1 if i%2 else -.55;d=V(h*s,.22,.95 if i%2 else .8);l=(.36-.045*i)*k;m.horn(o,d,l,.046*k**.5,c,tip,(-h*s*.25,0,.35),SATIN,8,7)
   if tuft:
    for j in range(3):m.leaf(o+unit(d)*l*(.5+.22*j),(h*(1-j),.5,.6),.17,.065,tuft[0],tuft[1],(0,1,.3),.1,.2,.8)
  if tuft:m.leaf(K[-1],(h*.2,.1,1),.18,.07,tuft[0],tuft[1],(0,1,.3),.1,.2,.8)
def horns(m,H,r,c,tip,l=.5,w=.075,shape='back'):
 for h in(-1,1):
  d,b={'back':((h*.35,-.7,.75),(0,-.25,.25)),'sweep':((h*.30,-1,.55),(h*.12,-.1,.22)),'bull':((h*1,.05,.35),(-h*.35,.15,.75)),'up':((h*.3,-.1,1),(h*.1,-.35,0))}[shape];m.horn(H+V(h*r*.48,-.02,r*.70),d,l,w,c,tip,b,SATIN,12,12)
def tail(m,S,t,P,walk):
 k=S.get('tail');c,tp=S.get('tc',(S['c'],S['c']));sw=.13*sin(t);z=S.get('ts',1.);P=V(P)
 if not k:return
 if k in('bush','flame'):
  q=np.linspace(0,1,9);C=[P+V(sw*x*x,-.60*sin(x*2.0),.08+.72*x**1.5)*z for x in q];T=Skin(.06);T.tube(C,[(.06+.17*sin(pi*min(1,x*.84+.04))**.8)*z for x in q],[mix(c,tp,min(1,x*1.2)) for x in q]);kd=FIRE if k=='flame' else 0
  
  if k=='bush':
   A=np.array(C);G=np.gradient(A,axis=0);G/=np.linalg.norm(G,axis=1)[:,None];st=S.get('tstar');fl=lambda p,n:G[((p[:,None]-A[None])**2).sum(2).argmin(1)]
   m.skin(T,(lambda v,n,cc:blend(cc,(np.sin(v[:,0]*31+v[:,2]*17)*np.sin(v[:,1]*29+v[:,2]*23)-.80)*14,st)) if st else None,h=.030,soft=.12);q_=m.parts[-1];coat(m,900,.26*z,.085*z,.30,fl,.30,part=q_,seed=3,jitter=.25);coat(m,500,.17*z,.06*z,.18,fl,.45,part=q_,seed=4,jitter=.25)
  else:
   for a in range(9):g=a*2.4;e=(a%3)/3;lock(m,C[0]*(1-.25*e)+C[2]*.25*e,unit(C[5]-C[0]+V(.30*sin(g),.22*cos(g),.12*cos(g))),(1.0-.13*(a%4))*z,.15*z,c,tp,.10,t+a,.38,GLOW,.6)
   for a in range(4):lock(m,C[0],unit(C[5]-C[0]+V(.15*sin(a*1.6),.1*cos(a*1.6),0)),.62*z,.10*z,'fff0a0',c,.10,t+a,.36,GLOW,.6)
  for a in range(7 if k=='bush' else 0):g=a*.9;m.leaf(C[-1-(a%2)]-V(0,0,.04),unit(C[-1]-C[-3]+V(.10*sin(g),.10*cos(g),.05)),(.34+.10*sin(t+a)*(k=='flame'))*z,.11*z,mix(c,tp,.8),tp,(sin(g),cos(g),.2),.12,.15,1,kind=GLOW if k=='flame' else 0)
 if k=='mane':
  for i in range(16):x=(i%4-1.5)*.5;e=i//4;lock(m,P+V(x*.10,.02,.05-.03*e),(x*.5+sw,-1,.50-.42*e),(1.18-.10*(i%3)-.05*e)*z,.090*z,c,tp if i%3 else 'd8b8ff',S.get('wave',.13),i*.8+.5*sin(t),-.55+.16*e)
 if k=='thin':
  q=np.linspace(0,1,14);C=[P+V(sw*x*2,-.72*sin(x*1.8),.05-.22*sin(x*3.1)+.55*x*x)*z for x in q];m.loft(C,[(.085*(1-x*.72))*z for x in q],[mix(c,tp,x**2) for x in q],12,SATIN)
  e=S.get('tip')
  if e=='flame':m.flame(C[-1]-V(0,0,.03),.50*z,.14*z,t)
  if e=='bush':
   for a in range(8):g=a*.8;m.leaf(C[-1],V(.45*sin(g),-.35+.3*cos(g),.8),.30*z,.085*z,tp,tp,(sin(g),cos(g),.2),.15,.2,.95)
 if k=='clover':
  C=[P,P+V(0,-.16,.12),P+V(sw,-.26,.36)];m.loft(C,[.06,.05,.045],c,9)
  for i in range(4):
   a=pi/4+i*pi/2;d=V(0,cos(a),sin(a));o=C[-1]+V(0,-.02,.17)
   for s_ in(-1,1):m.ball(o+d*.155+V(0,-d[2],d[1])*s_*.070,(.125,.125,.035),tp,SATIN,16,(1,0,0),Z)
 if k=='ring':
  q=np.linspace(0,1,9);C=[P+V(sw*x*x,-.62*sin(x*2.1),.62*x**1.4)*z for x in q];T=Skin(.03)
  for i in range(8):T.limb(C[i],C[i+1],(.12+.13*sin(pi*i/9))*z,(.12+.13*sin(pi*(i+1)/9))*z,c)
  A=np.array(C);m.skin(T,lambda v,n,cc:np.where((((v[:,None]-A[None])**2).sum(2).argmin(1)%4>1)[:,None],rgb(c),rgb(tp)),h=.026);G=np.gradient(A,axis=0);coat(m,1100,.17,.065,.25,lambda p,n:G[((p[:,None]-A[None])**2).sum(2).argmin(1)],.25,jitter=.2)
 if k=='puff':
  T=Skin(.03);T.blob(P+V(0,-.05,.10),(.15*z,.16*z,.17*z),c);m.skin(T,h=.026);coat(m,900,.13*z,.055*z,.45,(0,-.8,.6),.25)
 if k=='blitz':
  for h in((-1,1) if S.get('zwei') else (0,)):
   K=[P,P+V(h*.10,-.20,-.02),P+V(h*.20+sw,-.32,.22*z)];m.loft(K,[.075,.065,.045],c,10,SATIN);o=K[-1]+V(h*.05,-.05,.30*z);plate(m,o,unit((.0,-1,.12)),unit((h*.25,.10,1)),sized(BOLT,.72*z),.035,tp,GLOW,mix(tp,'c87800',.45))
 if k=='lizard':pass
def ridge(m,S,t,s,z0,L):
 """Everything that grows on a back."""
 k=S.get('back')
 if not k:return
 c,tp=S['bc'];z=S.get('bs',1.);C=lambda y:V(0,y,z0-.05);n=S.get("bn",5)
 rows=[(0,1.,0)]+([(-.62,.72,.5),(.62,.72,.5)] if S.get('wide',1) else [])+([(-1.15,.6,0),(1.15,.6,0),(-.32,.9,.25),(.32,.9,.25),(-.88,.7,.25),(.88,.7,.25)] if k in('leaves','fur','cloud') else [])
 for a,w,o in rows:
  for i in range(n):
   q=(i+o)/(n-.5);y=L-.02-(1.95*L)*q;p,nn=s.at(C(y),(sin(a),0,cos(a)));g=w*z*(.62+.55*sin(pi*min(1,q*.95+.12)))
   if k=='crystal':m.crystal(p-nn*.07,nn+V(0,-.30,.25),.66*g,.17*g,c,tp,6,GEM,.55,i+a);m.crystal(p-nn*.05,nn+V(0,-.30,.25),.46*g,.075*g,'ffb030' if S.get('hot') else tp,'ffe48a' if S.get('hot') else tp,5,GLOW if S.get('hot') else GEM,.6,i+a+.5)
   if k=='flame':
    lock(m,p-nn*.04,unit(nn*.8+V(.06*sin(t+i),-.75,.50)),.62*g,.15*g,c,tp,.10,t+i,.25,GLOW,.5);lock(m,p-nn*.03,unit(nn*.8+V(0,-.70,.50)),.38*g,.10*g,'fff0a0',c,.08,t+i,.22,GLOW,.6)
   if k=='leaves':
    for j in(-1,1):m.leaf(p-nn*.02,unit(V(nn[0]*.8+.35*j,-.75,.35)),.46*g*1.15,.115*g*1.1,mix(c,'000000',.18*((i+j)%3)),tp,nn,.22,.25,.72)
   if k=='leaves' and S.get('bloom') and (i*3+int(abs(a)*10)+(a>0))%7==0:m.flower(p+nn*.13,unit(nn+V(0,.3,.1)),.15,S['bloom'],'ffd040',tip='ffe0ea')
   if k=='fur':m.leaf(p-nn*.03,unit(V(nn[0]*.7,-.8,.25)),.36*g,.11,c,tp,nn,.12,.2,.95)
   if k=='cloud':m.ball(p+nn*.02,(.17*g*1.2,)*3,c if (i+int(a*2))%3 else tp,0,16)
def clover(m,p,n,z,c,tp):
 """Four heart shaped leaflets lying on a surface."""
 n=unit(n);u=unit(np.cross(n,(.2,.1,1)));w=np.cross(n,u)
 for i in range(4):
  a=pi/4+i*pi/2;d=u*cos(a)+w*sin(a);e=u*-sin(a)+w*cos(a)
  for h in(-1,1):m.ball(V(p)+d*.115*z+e*h*.052*z,(.092*z,.092*z,.026*z),mix(c,tp,.25+.5*(i%2)),SATIN,14,n)
  m.loft([V(p)+n*.024*z,V(p)+d*.17*z+n*.030*z],[.010*z,.004*z],mix(tp,'ffffff',.35),6)
def deko(m,S,s,z0,H,hr):
 """Pieces on body and head: (kind, where, height angle, y, size, colours...)."""
 for d in S.get('deko',[]):
  k,on,a,y,z=d[:5];c,tp=d[5:7]
  for h in(-1,1):
   if a==0 and h<0:continue
   if on=='kopf':o,n=s.at(H,(h*sin(a),y,cos(a)))
   elif on=='brust':o,n=s.at((0,.1,z0+.12),(h*sin(a),1,.12))
   elif on=='bein':o,n=V(h*S.get('fat',.24)*.62+h*S.get('lw',.1)*.7,y+S.get('lw',.1)*.6,z0*.42),V(h*.6,.9,.1)
   else:o,n=s.at((0,y,z0),(h*sin(a),0,cos(a)))
   if k=='klee':clover(m,o+n*.05,n,z,c,tp)
   if k=='bluete':m.flower(o+n*.12,n,.16*z,c,tp,tip=d[7] if len(d)>7 else c)
   if k=='kristall':
    dn=unit(n*.55+V(0,-.55,.6))
    for i,(x,l) in enumerate([(0,1),(.10,.72),(-.10,.72),(.18,.5),(-.18,.5)]):m.crystal(o-n*.04+V(0,x*.9,-abs(x)*.5)*z,unit(dn+V(0,x*1.2,-.2*abs(x))),.42*z*l,.085*z,c,tp,6,GEM,.55,i)
   if k=='zapfen':m.crystal(o,(h*.10,.05,-1),.36*z,.062*z,c,tp,6,GEM,.35,1);m.crystal(o+V(0,-.07,0),(h*.15,-.05,-1),.26*z,.05*z,c,tp,6,GEM,.35,2)
   if k=='stein':m.crystal(o-n*.02,n,.11*z,.10*z,c,tp,6,GEM,.4,1)
def eyes(m,s,H,S,r=.08,d=(.52,.84,.08)):
 for h in(-1,1):
  eye(m,s,H,(h*d[0],d[1],d[2]),r*S.get('es',.90),S.get('eye','3a2a22'),tall=1.15)
  if S.get('lid'):o,n=s.at(H,(h*(d[0]+.03),d[1],d[2]+r*2.6));X=np.cross(Z,n);k=[o+X*x*r*1.7*1+Z*(h*x*.75+.12*(1-x*x))*r*1.0+n*r*(.55-.25*x*x) for x in(-1,-.5,0,.5,1)];m.loft(k,[r*.16,r*.36,r*.42,r*.36,r*.16],S['lid'],9,SATIN)
  if S.get('blush'):o,n=s.at(H,(h*(d[0]+.26),d[1]-.2,d[2]-.32));m.decal(s,o,n,Z,oval(.05,.035),S['blush'])
def membrane(m,S0,h,t,c,web,k=1.,up=.25,back=-.45):
 f=up+.38*sin(t);D=lambda a:unit((h*cos(a),back,sin(a)));S0=V(S0);W=S0+D(f+.72)*.55*k;m.loft([S0,W],[.055*k,.042*k],c,9,SATIN);m.horn(W,D(f+1.8),.14*k,.032,'f2e6cc',None,(0,0,0),SATIN,7)
 tips=[W+D(f+a)*l*k for a,l in((.55,.86),(.02,.92),(-.52,.80),(-1.05,.62))]
 for q in tips:m.loft([W,(W+q)/2+V(0,-.03,.03),q],[.034*k,.026*k,.010],c,8,SATIN)
 E=tips+[S0+V(0,-.34*k,-.12)]
 for i in range(4):
  A,B=E[i],E[i+1];v=[];cc=[];r=8;R0=W if i<3 else None
  for a in range(r+1):
   for j in range(r+1):
    u=j/r;e=A*(1-u)+B*u;ro=W if i<3 else W*(1-u)+S0*u;e=e+(ro-e)*.24*sin(pi*u);q=a/r;v.append(ro*(1-q)+e*q+V(0,-.05*sin(pi*u)*q,0));cc.append(mix(web[0],web[1],.15+.75*q*(.55+.45*sin(pi*u))))
  m.mesh(v,[(a*(r+1)+j,a*(r+1)+j+1,(a+1)*(r+1)+j+1,(a+1)*(r+1)+j) for a in range(r) for j in range(r)],np.array(cc),SATIN)
def plume(m,sh,h,t,cs,k=1.,up=.24,amp=.42,n=11,streak=None):
 """Open feathered wing in three layers; cs: long feathers, tips, coverts."""
 dk,tp,cv=cs;f=up+amp*sin(t);sh=V(sh);D=lambda a:unit((h*cos(a),-.22,sin(a)));BK=unit(V(0,-.42,-.90)+D(f)*.10);arm=[sh,sh+D(f+.30)*.36*k,sh+D(f+.30)*.36*k+D(f+.02)*.44*k];m.loft(arm,[.075*k,.058*k,.030*k],cv,10,0,.8)
 def at(q):return arm[0]*(1-q*2)+arm[1]*q*2 if q<.5 else arm[1]*(2-2*q)+arm[2]*(2*q-1)
 N=unit(np.cross(D(f+.1),BK)*h);N=N if N[1]>0 else -N
 for i in range(n):
  q=i/(n-1);d=unit(D(f+.10)*(.05+1.15*q**1.5)+BK*(1.05-.72*q**1.3));l=(.52+.34*sin(q*pi*.62))*k;m.leaf(at(q)-N*.02*(i%2),d,l,.092*k,dk,tp,N,.05,.10,.74,peak=.72)
 for r,(L_,w_,g) in enumerate([(.34,.082,.35),(.19,.070,0.)]):
  for i in range(n-2):
   q=(i+.5*r)/(n-2);d=unit(D(f+.10)*(.05+1.0*q**1.5)+BK*(1.05-.70*q));c=streak if streak and r==0 and i%2 else mix(cv,dk,g);st=streak and c is streak;m.leaf(at(q)+N*(.022+.018*r+.02*bool(st)),d,(L_+.10*q)*k,w_*k,c,c if st else mix(c,tp,.45),N,.05,.12,.85,peak=.62,kind=GLOW if st else 0)
def feet(m,s,F,w,claw,toe):
 """Toes with claws, or a hoof."""
 for f in F:
  if toe=='hoof':m.loft([f+V(0,w*.25,.0),f+V(0,w*.18,.12)],[w*1.05,w*.86],claw,12,SATIN);continue
  for i in(-1,0,1):
   o=f+V(i*w*.62,w*1.55-abs(i)*w*.30,w*.38);m.ball(o,(w*.40,w*.52,w*.38),toe,0,12)
   if claw:m.horn(o+V(0,w*.38,w*.02),(i*.15,1,-.30),w*.62,w*.17,claw,None,(0,0,-.35),SATIN,7,6)
def quad(S):
 """Four legs: from otter to stag. leg, fat, long, neck and head set the build."""
 def make(t,walk=0):
  m=Model();s=Skin(.05);c=S['c'];p=S.get('p',c);leg,fat,L,nk,hr,sn=[S.get(k,d) for k,d in(('leg',.42),('fat',.24),('long',.40),('neck',.34),('head',.30),('snout',.16))];b=.012*sin(t);z0=leg+fat*.85;up=S.get('rear',.04)
  s.tube([(0,-L-.02,z0),(0,0,z0+b+up*.4),(0,L-.08,z0+up+b)],[fat*.95,fat*S.get('waist',.92),fat*1.08],c);H=V(0,L+.10+nk*S.get('lean',.35),z0+up+.06+nk+hr*.35+b);s.tube([(0,L-.10,z0+up+.04),H-V(0,.04,hr*.3)],[fat*.92,hr*S.get('nt',.62)],c);s.blob(H,(hr,hr*.92,hr*.92),c)
  mz=S.get('muzzle',S.get('belly',c));jaw=S.get('jaw',.75 if sn>=.13 else 0);nr=hr*S.get('nose',.34);U=H+V(0,hr*.72+sn,-hr*.24+S.get('roar',0)*hr);Q=H+V(0,hr*.35,-hr*.34);J=Q+unit((0,1,-.30-jaw*.75))*(hr*.40+sn*.92)
  s.tube([H+V(0,hr*.45,-hr*.14),U],[hr*.46,nr],[mz,mz]);w=S.get('lw',.10);x=fat*.62
  if S.get('cheek'):[s.blob(H+V(h*hr*.62,hr*.25,-hr*.38),hr*.44,S['cheek']) for h in(-1,1)]
  F=legs(s,t,walk,[((h*x,y,z0-.03),(h*(x+.03),y+q,leg*.55),(h*(x+.02),y+q*.5,0),(w*(1.75 if y>0 else 2.05),w*1.02,w*.76),ph,c) for h,y,q,ph in[(-1,L-.12,.03,0),(1,L-.12,.03,pi),(-1,-L,-.09,pi),(1,-L,-.09,0)]],p)
  if S.get('tail')=='lizard':
   q=np.linspace(0,1,9);z=S.get('ts',1.);TT=[V(.18*sin(t+x_*2)*x_*x_,-L-.10-.98*x_*z,z0-.04-.42*sin(x_*1.7)*z0+.34*x_**2.4) for x_ in q];s.tube(TT,[fat*.74*(1-x_)**.75+.022 for x_ in q],c)
   if S.get('tail2'):
    for i in range(1,9):T=unit(TT[i]-TT[i-1]);lock(m,TT[i]+V(0,0,fat*.6*(1-q[i])**.75),unit(V(0,-.5,1)),.26*(1.1-q[i]*.5),.07,*S['tail2'],.1,t+i,.1,GLOW if S.get('hot') else SATIN,.4) if S.get('hot') else m.horn(TT[i],(0,-.4,1),.20,.05,*S['tail2'],(0,-.3,0),SATIN)
  def paint(v,n,cc):
   if S.get('top'):cc=blend(cc,(n[:,2]-.05+.22*np.sin(v[:,0]*14+v[:,1]*17))*4*(v[:,2]>z0-.05)*(v[:,1]<L+.1),S['top'])
   if S.get('mask'):cc=blend(cc,(v[:,1]>H[1]-.02)*np.clip((hr*1.2-np.linalg.norm(v-H,axis=1))*20,0,1),S['mask'])
   cc=pattern(S,v,n,cc,z0);cc=blend(cc,(np.linalg.norm((v-H)*V(1.15,1,1.25)-V(0,hr*.85,-hr*.45),axis=1)<hr*.62)*1.*(S.get('muzzle') is not None),mz)
   if S.get('p2'):cc=blend(cc,(leg*.36-v[:,2])*16,S['p2'])
   return S['paint'](v,n,cc,H,hr) if 'paint' in S else cc
  m.skin(s,paint,h=.022,kind=S.get('kind',0));body=m.parts[-1];m.neck(H-V(0,.10,hr*.75),(0,.35,1),S.get('hs',1.18),.2)
  g=S.get('coat','fur');face=lambda p,n:((p[:,1]>H[1]+hr*.28)&(np.linalg.norm(p-H,axis=1)<hr*1.15+sn))|(p[:,2]<.05)
  if g=='fur':z=S.get('fl',1.);coat(m,6800,.090*z,.040*z,.20,(0,-1,-.40),.14,face,part=body,base=.90,dark=.10,jitter=.28);coat(m,1500,.040,.026,.16,(0,-1,-.2),.10,lambda p,n:~face(p,n)|(p[:,2]<H[2]-hr*1.4)|(np.linalg.norm(p-U,axis=1)<nr*1.25),part=body,seed=7,base=.92,dark=.08)
  if g=='short':coat(m,4200,.050,.028,.22,(0,-1,-.35),.14,lambda p,n:p[:,2]<.05,part=body)
  if g=='samt':coat(m,4200,.045,.026,.18,(0,-1,-.35),.12,face,part=body,base=.92,dark=.08)
  if g=='scales':coat(m,2600,.085,.080,.13,(0,-1,-.15),.10,face,part=body,kind=SATIN,base=.62,jitter=.10,dark=.20)
  # lower jaw, tongue and teeth
  if jaw:
   j=Skin(.03);j.tube([Q,J],[hr*.36,nr*.72],[mz,mz]);m.skin(j,h=.022,kind=S.get('kind',0));I=(Q+V(0,hr*.30,hr*.0)+(U+J)/2)/2;m.ball((Q*.45+(U+J)*.275)+V(0,-.01,0),(nr*.74,hr*.32+sn*.42,nr*.52),'6e1424',SATIN,18,Z,(0,1,0));m.ball(Q*.35+J*.65+V(0,.0,nr*.62),(nr*.40,hr*.18+sn*.30,nr*.16),'ef7480',SATIN,14,Z,(0,1,0))
   for h in(-1,1):
    fg=S.get('fang',.10);m.horn(U+V(h*nr*(.62+.22*(fg>.2)),nr*(.05+.45*(fg>.2)),-nr*.35),(h*.10,.10,-1),fg+nr*.2,.024+fg*.10,'fff6e4','ffe9c0',(0,-.18,0),SATIN,10);m.horn(J+V(h*nr*.44,-nr*.05,nr*.55),(0,0,1),fg*.55,.022,'fffaf0',None,(0,0,0),SATIN,8)
  elif sn<.13 and S.get('lach',1):
   grin(m,s,U+V(0,-nr*.55,-nr*.10),(0,1,-.52),.30*hr,.36*hr,smile=.42)
  else:grin(m,s,H+V(0,hr*.45+sn*.6,-hr*.42),(0,1,-.45),.26*hr,.06*hr,smile=.5,tongue=None)
  eyes(m,s,H,S,.27*hr,S.get('ed',(.60,.76,.20)))
  if S.get('nosec','2a1c20'):m.ball(U+V(0,nr*.86,nr*.30),(.18*hr,.12*hr,.13*hr),S.get('nosec','2a1c20'),SATIN,14,(0,1,.3))
  else:
   for h in(-1,1):m.ball(U+V(h*nr*.42,nr*.74,nr*.48),(.05*hr,.05*hr,.03*hr),'1c1414',0,8,(h*.4,1,.6))
  feet(m,s,F,w,S.get('claw','3a2c28'),S.get('toe',p))
  if S.get('ears'):ear(m,H,hr,S['ears'],S.get('ec',c),S.get('ei','e9a89c'),t,S.get('ek',1.))
  if S.get('kiemen'):
   k0,k1=S['kiemen'];kn=S.get('kn',3);kl=S.get('kl',1.)
   for h in(-1,1):
    for i in range(kn):
     a=1.15-1.75*i/(kn-1);q=np.linspace(0,1,9);B=H+V(h*hr*.80,-.05,hr*(.42-.42*i/(kn-1)*2+.1));D_=unit((h*cos(a),-.38,sin(a)+.05*sin(t+i)));G=[B+D_*.42*kl*u+V(0,-.06*u,.10*u*u) for u in q];m.loft(G,[.040*(1-u*.6) for u in q],k0,8,SATIN);X=unit(np.cross(D_,(0,1,0)))
     for j in range(1,9):
      for e in(-1,1):m.leaf(G[j],unit(D_*.75+X*e),.15*kl**.5*(1.1-abs(j-4)*.07),.042,k0,k1,(0,1,.2),.05,.2,.95,peak=.55)
  if S.get('saum'):
   for i in range(16):
    q=i/15;y=L*.7-(2*L+.75*S.get('ts',1))*q;zz=(s.march([(0,y,2.)],(0,0,-1),2.6)[0][2] if q<.97 else z0*.6);l=(.10+.30*sin(pi*q**1.5));lock(m,(0,y,zz-.03),(.10*sin(t+i),-.62,1),l,.085,*S['saum'],.08,i,0,SATIN,.22,8)
  if S.get('dosen'):
   z=S['dosen']
   for h in(-1,1):
    if S.get('dseite'):o,n=s.at((0,L-.18,z0-.02),(h,.15,.15));D_=unit((h*.15,.35,1));o=o+n*.05-D_*.16*z
    else:o=H+V(h*hr*.52,-.03,hr*.70);D_=unit((h*.36,-.12+.03*sin(t),1))
    q=[(0,'8a8a98',.150),(.05,'c8c8d4',.165),(.09,'c8c8d4',.165),(.10,'7ad010',.140),(.24,'b8f43c',.150),(.36,'7ad010',.140),(.37,'c8c8d4',.165),(.42,'e4e4ec',.165),(.46,'8a8a98',.145),(.48,'5a5a68',.02)];revolve(m,o,D_,[(r_*z,z_*z*1.1,rgb(c_)) for z_,c_,r_ in q],None,24,SATIN);m.ball(o+D_*.26*z+V(-.05,.13,.02)*z,(.022*z,.022*z,.07*z),'f4ffd0',GLOW,8)
  if S.get('backe'):
   for h in(-1,1):
    for i in range(3):o,n=s.at(H,(h*.90,.42,-.22-.16*(i-1)));m.horn(o-n*.02,unit((h,.05,.30-.32*i)),.24,.045,S['backe'],'ffe98a',(0,-.15,0),GLOW,8,6,.4)
  if S.get('antler'):antler(m,H,hr,*S['antler'])
  if S.get('horns'):horns(m,H,hr,*S['horns'])
  if S.get('horn'):
   q=np.linspace(0,1,14);o=H+V(0,hr*.60,hr*.55);m.loft([o+V(0,.34*sin(u*2.6),.62*u-.02) for u in q],[.075*(1-u)**.75+.004 for u in q],[mix(S['horn'][0],S['horn'][1],u)*(.82 if i%3==0 else 1) for i,u in enumerate(q)],10,SATIN)
  if S.get('ruff'):
   r0,r1,l=S['ruff'];A0,A1=V(0,L-.02,z0+up-.02),H-V(0,.06,hr*.62);R=np.random.RandomState(2)
   for u in(0.,.28,.56,.84):
    for a in np.linspace(-2.5,2.5,17):
     P0=A0*(1-u)+A1*u;d=V(sin(a),cos(a)*.8+.15,.0);o,n=s.at(P0,d);lock(m,o-n*.03,unit(n*.45+V(0,-.05,-.9)),l*(1.05+.3*R.rand()),.058,mix(r0,r1,R.rand()*.6),r1,.10,a*2+u*5,0,0,.5,8)
  if S.get('mane'):
   c0,c1,l=S['mane'];kd=GLOW if S.get('hot') else 0
   for j,(rr,ll,cc0,cc1) in enumerate([(0,1.,c0,c1),(1,.80,c0,c1),(2,.62,'fff0a0' if S.get('hot') else c1,c0)]):
    for i,a in enumerate(np.linspace(-1.95,1.95,13-2*j)):
     d=V(sin(a),-.10-.42*j,cos(a)*.95+.12);o,n=s.at(H-V(0,.05*j,0),unit(d));lock(m,o-n*.05,unit(V(d[0]*.62,-.95,d[2]*.70+.30)),l*ll*(1.15+.18*sin(i*2.3)),l*.24*(1-.12*j),cc0,cc1,.11,t+i*1.3,.18,kd,.5)
  if S.get('cloud'):
   R=np.random.RandomState(2);T=Skin(.010)
   for i in range(64):
    a=R.uniform(-2.6,2.6);j=R.rand();cz=S.get('cz',1.);T.blob(H+V(sin(a)*(hr*cz*(.95+.45*j)),.06-.46*j*cz,cos(a)*(hr*cz*(.95+.42*j))-.02),(.085+.085*R.rand())*cz,S['cloud'][int(R.rand()>.6)])
   m.skin(T,lambda v,n,cc:cc*(.80+.24*np.clip(n[:,2:3]+.4,0,1)),h=.024)
   for i in range(9 if cz==1 else 15):
    a=-2+i*.5 if cz==1 else R.uniform(-2.3,2.3);e_=1. if cz==1 else 1+.28*R.rand();o=H+V(sin(a)*hr*1.38*cz*e_,-.06-(e_-1)*1.3,cos(a)*hr*1.34*cz*e_);q=np.linspace(0,1,14);X=unit(V(cos(a),0,-sin(a)));Y=unit(V(sin(a),.45,cos(a)));m.loft([o+(X*cos(6.5*u)+Y*sin(6.5*u))*.11*(1-.72*u) for u in q],[.030*(1-u*.4) for u in q],S['cloud'][1],8,SATIN)
   if S.get('bolts'):
    for i in range(4):a=-1.2+i*.8;lock(m,H+V(sin(a)*hr*.9,-.42,cos(a)*hr*.9),(sin(a)*.5,-1,.10+.12*cos(a)),.75,.045,S['bolts'],'ffe88a',.24,t+i*2,.1,GLOW,.7)
  if S.get('curtain'):
   c0,c1=S['curtain']
   for i in range(12):
    u=i/11;P0=(H+V(0,-hr*.35,hr*.72))*(1-u)+V(0,L-.22,z0+up+fat*.95)*u
    for h in(-1,1):lock(m,P0+V(h*.04,0,0),(h*(.55+.12*sin(t+i)),-1.05,.05-.25*(i%3)),(.62+.08*sin(i*1.9))*S.get('cl',1.),.078*S.get('cl',1.),c0 if i%3 else mix(c0,c1,.4),c1 if i%2 else 'e0c8ff',S.get('wave',.14),i*.9+.4*sin(t),S.get('cu',-.42),0,.6)
   for i in range(5):lock(m,H+V((i-2)*.03,hr*.15,hr*.80),((i-2)*.35,.55-.5*(i%2),.2),.30,.055,c0,c1,.16,i,-.7,0,.6)
  ridge(m,S,t,s,z0+up*.5,L);tail(m,S,t,(0,-L-fat*.80,z0+.04),walk)
  deko(m,S,s,z0,H,hr)
  if S.get('tusk'):
   for h in(-1,1):
    q=np.linspace(0,1,9);B=U+V(h*nr*.80,-nr*.25,-nr*.45);z=S['tusk'];m.loft([B+V(h*.16*sin(u*2.4),.10*sin(u*2.2),.34*u**1.6-.05*sin(u*3))*z for u in q],[.055*z*(1-u)**.6+.003 for u in q],'fff0d0',10,SATIN)
  if S.get('tree'):
   c0,c1=S['tree'];B=V(0,-.05,z0+up*.5+fat*.8);K=[B,B+V(.02,-.05,.20),B+V(-.02,-.10,.40)];m.loft(K,[.07,.05,.035],'5a3a1c',9)
   for i in range(5):a=i*1.257;e=K[1+i%2]+V(.22*sin(a),.22*cos(a),.13);m.loft([K[1],e],[.03,.018],'5a3a1c',7);[m.leaf(e,(sin(a+j*.9),cos(a+j*.9),.35+.3*(j%2)),.24,.085,c0,c1,Z,-.15,.22,.75) for j in range(6)]
   for j in range(7):m.leaf(K[2],(sin(j*.9),cos(j*.9),.5),.26,.09,c0,c1,Z,-.15,.22,.75)
  if S.get('shell'):
   c0,c1,rim=S['shell'];T=Skin(.03);T.blob((0,-.04,z0+.05),V(fat*1.78,L+.32,fat*1.72)*S.get('sz',1.),c0);m.skin(T,lambda v,n,cc:blend(blend(cc*(.6+.75*cracks(v,2.3,.03,5,True))[:,None],cracks(v,2.3,.045,5)*1.2,c1),(z0-.04-v[:,2])*20,rim),h=.024,kind=SATIN)
   if S.get('shellgems'):
    for i,(x_,y) in enumerate([(0,.26),(0,-.04),(0,-.34),(.42,.14),(-.42,.14),(.44,-.22),(-.44,-.22),(.95,.0),(-.95,.0)]):
     o,n=T.at((0,y,z0+.05),(x_,0,.5));g=(1.0-.3*abs(y+.04) if not x_ else .72 if abs(x_)<.6 else .45);m.crystal(o-n*.09,n+V(0,-.12,.25),.46*g,.18*g,*S['shellgems'],6,GEM,.45,i);m.crystal(o-n*.06,n+V(0,-.12,.25),.30*g,.085*g,'ffb030','ffe48a',5,GLOW,.5,i+.4)
  if S.get('wings'):
   for h in(-1,1):
    k,cs,z=S['wings'];o=(h*fat*.45,L*.40,z0+up*.7+fat*.78)
    membrane(m,o,h,t,cs[0],cs[1:],z,.42,-.30) if k=='web' else plume(m,o,h,t,cs,z,.55,.25)
  m.scale=S.get('scale',1.);m.sy=.90;m.cy=S.get('cy',-.04);return m
 return make

def birdy(S):
 def make(t,walk=0):
  m=Model();s=Skin(.05);c=S['c'];fat=S.get('fat',.25);hr=S.get('head',.22);b=.04*sin(t)*S.get('fly',1);O=V(0,0,(.12 if S.get('fly',1) else 0)+b);P=lambda *a:O+V(*a);own=S.get('owl')
  if own:s.tube([P(0,-.08,.42),P(0,0,.74)],[.36,.37],c);H=P(0,.05,1.18);s.blob(H,(.37,.31,.31),c);s.limb(P(0,0,.8),H,.33,.30,c);m.idle=.55
  else:m.idle=S.get('idle',.62);s.tube([P(0,-.38,.44),P(0,-.08,.58),P(0,.18,.72)],[fat*.5,fat*.95,fat],c);H=P(0,.34,1.0);s.tube([P(0,.18,.76),H],[fat*.82,hr*.85],c);s.blob(H,(hr,hr*1.05,hr*.95),c);m.neck(P(0,.24,.84),(0,.6,1),S.get('hs',1.2))
  be=S.get('belly',c)
  def paint(v,n,cc):
   cc=blend(cc,(n[:,1]*.8-n[:,2]*.6-.2)*4*(v[:,2]<H[2]-(.18 if own else .05)),be)
   if own:
    for h in(-1,1):cc=blend(cc,(.20-np.hypot(v[:,0]-h*.145,v[:,2]-H[2]))*40*(v[:,1]>.1),S['face'])
   if S.get('moon'):z=v[:,2]-O[2]-.66;cc=blend(cc,np.clip((.125-np.hypot(v[:,0],z))*60,0,1)*(1-np.clip((.115-np.hypot(v[:,0]-.055,z-.035))*60,0,1))*(v[:,1]>.1),S['moon'])
   return cc
  m.skin(s,paint,h=.023);hr_=.36 if own else hr;fc=lambda p,n:(p[:,1]>H[1]+.02)&(np.abs(p[:,2]-H[2])<hr_*.75)
  coat(m,2600,.13 if own else .10,.075 if own else .058,.16,(0,-.55,-1),.16,fc,base=.72,jitter=.12,dark=.18)
  eyes(m,s,H,S,.10 if own else .062,(.46,.88,.04) if own else (.72,.70,.12));k0,k1=S.get('beak',('f7b52a','d98412'))
  if own:o,n=s.at(H,(0,1,-.12));m.horn(o-n*.02,(0,1,-.35),.15,.06,k0,k1,(0,-.2,-.5),SATIN)
  elif S.get('caw'):
   m.horn(H+V(0,hr*.80,hr*.10),(0,1,.22),S.get('bl',.26),hr*.40,k0,k1,(0,-.10,-.45),SATIN);m.horn(H+V(0,hr*.78,-hr*.34),(0,1,-.62),S.get('bl',.26)*.78,hr*.28,k0,k1,(0,-.05,-.05),SATIN);m.ball(H+V(0,hr*.95,-hr*.14),(hr*.24,hr*.42,hr*.20),'8c1e2c',SATIN,14,Z,(0,1,0))
  else:m.horn(H+V(0,hr*.85,0),(0,1,-.10),S.get('bl',.26),hr*.44,k0,k1,(0,-.10,-.5),SATIN);m.horn(H+V(0,hr*.85,-hr*.35),(0,1,-.45),.12,hr*.24,k1,None,(0,0,0),SATIN)
  cs=S['wing']
  for h in(-1,1):
   if (own or S.get('folded')) and not S.get('auf'):
    x0,z1=(.33,.90) if own else (fat*.85,.72)
    wl=S.get('wl',1.)
    for r,(k,l) in enumerate([(7,.66*wl),(7,.50*wl),(6,.34*wl),(5,.20)]):
     for i in range(k):q=i/(k-1);o=P(h*(x0+.03*r),.16-.36*q,z1-.02*r);d=unit((h*(.16+.5*max(0,sin(t))*walk),-.45-.45*q,-1));m.leaf(o,unit(d+V(h*.35,-.5,0)*(wl-1)),l+.14*q*wl,.11*wl**.5,[cs[0],mix(cs[0],cs[2],.5),cs[2],cs[2]][r],[cs[1],cs[1],mix(cs[2],cs[1],.6),cs[1]][r],(h,.1-.3*q,.25),-.06,.18,.85,peak=.6)
   else:plume(m,P(h*.30,-.04,.88) if own else P(h*fat*.62,.06,.78),h,t,cs,S.get('ws',1.),.42,.36,streak=S.get('streak'))
   y=P(h*.12,-.02 if own else -.12,.20 if own else .34);e=V(y[0],y[1]+.05,.10 if own else y[2]-.22);m.loft([y,e],[.09,.045],c,10);ft=S.get('foot','f0a51c')
   for a in(-.55,0,.55,pi):d=V(sin(a),cos(a),-.30);m.loft([e,e+d*.14],[.036,.028],ft,7,SATIN);m.horn(e+d*.14,d+V(0,0,-.5),.08,.024,'3a2a26',None,(0,0,-.3),SATIN,6)
  T=S.get('train',.62)
  for i in range(7):a=(i-3)*.21;m.leaf(P(0,-.34 if own else -.42,.42),(sin(a),-cos(a),-.25),T-.03*abs(i-3),.10,cs[0] if i%2 else c,cs[1],(sin(a)*.4,.1,1),.05,.15,.8,peak=.7)
  if S.get('schweif'):
   for i,x in enumerate((-1,-.62,-.3,.3,.62,1)):lock(m,P(x*.10,-.40,.42),(x*1.15,-.62,.05-.35*abs(x)),1.12+.12*(i%2),.095,cs[0] if i%2 else 'c81c08',S['schweif'],.26,i*1.3+.4*sin(t),.62-.25*(i%2),0,.5,18)
  if S.get('streamers'):
   for i,x in enumerate((-.5,-.2,.2,.5)):lock(m,P(x*.12,-.40,.42),(x*1.3,-1,-.25+.2*(i%2)),1.15,.085,cs[0],S['streamers'],.20,t*.5+i*1.7,.35,0,.5,18);lock(m,P(x*.2,-.38,.40),(x*2,-.8,-.5),.75,.07,cs[2],S['streamers'],.24,t*.5+i*2.9,.4,0,.5,16)
  cr=S.get('crest')
  if cr:
   for i in range(7):x=(i-3)*.045;lock(m,H+V(x,-.02,hr_*.78),(x*6,-.62-.1*(i%2),.70),cr[2]*(1.1-.12*abs(i-3)),.055,cr[0],cr[1],.16,i*1.1,.15,0,.5)
  if own:
   for h in(-1,1):
    for i in range(4):m.leaf(H+V(h*(.03+.045*i),.27-.02*i,.10+.045*i),(h*.85,.18,.62),.30-.02*i,.055,S['face'],'ffffff',(0,1,.2),.05,.2,.95)
  if S.get('tufts'):
   for h in(-1,1):
    for i in range(3):m.leaf(H+V(h*(.16+.05*i),.05-.03*i,.22-.04*i),(h*(.7+.15*i),-.25,.8-.2*i),.38-.05*i,.09,c,S['tufts'],(-h*.2,.7,.5),.12,.3,.85)
  if own:
   for r,z in enumerate((.94,.86)):fur(m,s,[(P(0,.03,z),(sin(a),cos(a),.1)) for a in np.linspace(-.8,.8,6-r%2)],.17,.08,be,mix(be,c,.25),.7,rnd=r)
  if S.get('bolts'):
   for h in(-1,1):o,n=s.at(P(0,.05,.62),(h*.75,.75,.0));m.decal(s,o,n,Z,sized(BOLT,.36),S['bolts'],GLOW,.05)
  if 0:o,n=0,0;m.decal(s,o,n,Z,[(.11*cos(a),.11*sin(a)) for a in np.linspace(.9,5.4,14)]+[(.045+.085*cos(a),.085*sin(a)) for a in np.linspace(4.9,1.4,12)],S['moon'],GLOW,.11)
  m.scale=S.get('scale',1.);m.cy=-.06;m.sy=.95;return m
 return make

def mothy(S):
 """Butterflies and moths: outline, rings and veins from the entry."""
 def make(t,walk=0):
  m=Model();m.idle=.38;s=Skin(.04);c=S['c'];O=V(0,0,.42+.05*sin(t));P=lambda *a:O+V(*a);s.blob(P(0,0,.44),(.17,.16,.23),c);s.limb(P(0,-.02,.28),P(0,-.05,-.04),.13,.03,S.get('body',c));H=P(0,.06,.84);s.blob(H,(.225,.215,.215),c);m.skin(s,h=.021);coat(m,1500,.11,.045,.35,(0,-.3,-1),.3,lambda p,n:(p[:,1]>H[1]+.05)&(p[:,2]>H[2]-.14));m.neck(P(0,0,.66),(0,0,1),1.15,.12)
  a0,a1,rim,ring,core=S['w'];f=.30+.42*sin(t*2 if walk else t);v_=S.get('veins',7)
  def col(cx,cy,R):
   def g(x,y,e):
    q=mix(a0,a1,min(1,hypot(x,y)*.85));d=hypot(x-cx,y-cy)
    if S.get('flake'):
     w=atan2(y-cy,x-cx);k=abs(cos(3*w));q=rgb('ffffff') if d<R*1.25 and (k>.965 or (R*.62<d<R*.86 and k>.86)) else q
    elif R*.55<d<R:q=rgb(ring)
    elif d<=R*.55:q=rgb(core)
    g=S.get('grad');q=mix(q,g,min(1,max(0,-y*1.5-.15))) if g and not d<R else q
    if e>S.get('rim',.88):return rgb(S.get('edge',rim)) if e>.965 or (S.get('dots') and abs(sin(atan2(y-.3,x-.5)*9))>.80) else rgb(rim)
    return q*(.74+.26*min(1,abs(sin(atan2(y+.1,x+.02)*v_))*4))
   return g
  for h in(-1,1):
   X=V(h*cos(f),-sin(f),0);Y=V(0,-.10,1);pane(m,P(h*.09,-.07,.46),X,Y,S.get('up',[(0,0),(.10,.36),(.50,.82),(1.06,.94),(1.12,.52),(.92,.08),(.55,-.10),(.2,-.10)]),col(.66,.48,S.get('rr',(.17,.13))[0]));pane(m,P(h*.08,-.10,.36),X,Y,S.get('low',[(0,0),(.36,-.02),(.74,-.18),(.78,-.52),(.52,-.86),(.34,-.60),(.14,-.36)]),col(.44,-.38,S.get('rr',(.17,.13))[1]))
   for gx,gy,gz in S.get('gems',[]):o=P(h*.09,-.09,.42)+X*gx+Y*gy;m.crystal(o,(0,0,-1),.24*gz,.055*gz,'5a9cf4','d4f0ff',6,GEM,.4,gx)
   a=H+V(h*.07,0,.18);q=np.linspace(0,1,8);K=[a+V(h*.34*u,.05,.40*u-.06*u*u) for u in q];m.loft(K,[.022]*8,S.get('ant',rim),7,SATIN)
   for i in range(1,8):
    for e in(-1,1):m.leaf(K[i],(h*.5+e*.6,.1,.9-.5*e*h),.13*(1.15-abs(i-4)*.12),.030,S.get('ant',rim),S.get('ant',rim),(0,1,0),.05,.1,1)
  eyes(m,s,H,S,.066,(.44,.88,.03));grin(m,s,H+V(0,.08,-.07),(0,1,-.14),.05,.05,smile=.5)
  for r in range(3):fur(m,s,[(P(0,.02,.62-.09*r),(sin(a),cos(a),.12)) for a in np.linspace(-1.7,1.7,10-r)],.18,.07,S.get('fur',c),mix(S.get('fur',c),'ffffff',.4),.65,rnd=r)
  m.scale=S.get('scale',1.);return m
 return make

def serpent(S):
 def make(t,walk=0):
  m=Model();s=Skin(.03);c=S['c'];q=np.linspace(0,1,34);K=[]
  for u in q:
   if u<.62:a=-.6+u/.62*2*pi*1.05;r=.56-.10*u;K.append(V(cos(a)*r+.03*sin(t+u*9),sin(a)*r*.80-.16,.17+.10*max(0,u-.40)))
   else:w=(u-.62)/.38;K.append(V(K0[0]*(1-w)**1.6+.10*sin(w*5+t*.5)*(1-w),K0[1]*(1-w)+.30*w+.16*sin(w*3.1),.19+1.02*w))
   K0=K[-1] if u<.62 else K0
  R=[(.045+.13*min(1,u*3.2) if u<.7 else .175-.05*(u-.7)/.3)*S.get('dick',1.) for u in q];s.tube(K,R,c);H=K[-1]+V(0,.10,.13);s.blob(H,(.215,.24,.185),c);s.tube([H+V(0,.12,-.04),H+V(0,.40,-.09)],[.14,.10],c)
  A=np.array(K)
  def paint(v,n,cc):
   i=((v[:,None]-A[None,::2])**2).sum(2).argmin(1)*2;up=(i>=21);T=np.gradient(A,axis=0)[i];T/=np.linalg.norm(T,axis=1)[:,None];F=np.where(up[:,None],V(0,1,0),V(0,0,-1));k=np.clip(((n*F).sum(1)-.45)*6,0,1);cc=blend(cc,k,S['belly']);return blend(cc,k*(np.sin((v*T).sum(1)*46)>.55)*.35,'000000')
  m.skin(s,paint,h=.022,kind=SATIN);G_=np.gradient(A,axis=0);coat(m,2600,.075,.070,.12,lambda p,n:-G_[((p[:,None]-A[None])**2).sum(2).argmin(1)],.12,lambda p,n:(p[:,1]>H[1]+.05)&(p[:,2]>H[2]-.2),kind=SATIN,base=.62,jitter=.08,dark=.2);m.neck(H-V(0,.08,.14),(0,.4,1),1.35,.2);eyes(m,s,H,S,.062,(.66,.68,.28));c0,c1=S['leaf']
  for h in(-1,1):o,n=s.at(H+V(0,.34,-.05),(h*.45,.9,.35));m.ball(o,(.018,.022,.01),'20301a',0,8,n)
  grin(m,s,H+V(0,.2,-.10),(0,1,-.45),.075,.02,smile=.4,tongue=None);horns(m,H,.20,*S['horns'],.46 if not S.get('wisteria') else .58,.045,'back' if not S.get('wisteria') else 'sweep')
  if S.get('wisteria'):
   for i,(j,h) in enumerate([(25,1),(27,-1),(29,1),(31,-1),(23,-1),(30,1)]):
    o=K[j]+V(h*.17,-.10,.02)
    for e in range(9):
     for f in range(3):a=f*2.1+e;m.leaf(o+V(h*.02*e+.03*sin(t+e*.4),-.012*e,-.050*e),(sin(a),cos(a),-.7),.13*(1.1-e*.07),.048,S['wisteria'],'ffe0ee',(0,0,1),.1,.2,.9)
   for f in range(5):m.leaf(K[0],unit(K[0]-K[2]+V(.25*sin(f*1.26),.25*cos(f*1.26),.25)),.30,.075,'c83a5a','f08aa0',(0,0,1),.2,.2,.8)
  for i in range(3,33,2):
   T=unit(K[min(33,i+1)]-K[max(0,i-1)]);N=V(0,-1,.1) if i>21 else V(0,0,1);o,n=s.at(K[i],unit(N-T*np.dot(N,T)));l=.24+.10*(i>21)
   for e in(-1,1):m.leaf(o-n*.02,unit(n*.75-T*.55+np.cross(T,n)*e*.45),l,.085,c0,c1,np.cross(T,n)*e*.4+n,.12,.25,.75)
  for h in(-1,1):
   for i in range(4):m.leaf(H+V(h*.17,-.04,.04-.07*i),(h*.8,-.55,.35-.35*i),.32,.08,c0,c1,(h*.3,.5,.6),.05,.25,.75)
   k=np.linspace(0,1,8);m.loft([H+V(h*.09,.40,-.06)+V(h*.30*u,.10*sin(u*3),-.10*u-.10*sin(u*4+t)) for u in k],[.013*(1-u*.7) for u in k],S.get('barb','f0e6c8'),6,SATIN)
  if S.get('flower'):
   for i in(6,12,18,24,29):T=unit(K[i+1]-K[i-1]);N=V(0,-.3,1) if i<22 else V(1 if i%2 else -1,.1,.3);o,n=s.at(K[i],unit(N-T*np.dot(N,T)));m.flower(o+n*.06,n,.20,*S['flower'],tip=S['flower'][0])
  m.view=(.75 if not S.get('wisteria') else 1.0,-.35,PITCH);m.scale=S.get('scale',1.);m.cy=.02;return m
 return make

def spider(S):
 def make(t,walk=0):
  m=Model();m.idle=.5;s=Skin(.05);c=S['c'];b=.015*sin(t);s.blob((0,-.40,.58+b),(.44,.46,.42),S.get('ab',c));H=V(0,.14,.50+b);s.blob(H,(.27,.25,.23),S.get('hc',c));m.skin(s,lambda v,n,cc:pattern(S,v,n,cc,.5),h=.023);coat(m,2600,.10,.035,.45,(0,-1,-.4),.2,lambda p,n:p[:,1]>.30);m.neck((0,0,.4),(0,1,.1),1.2)
  for h in(-1,1):
   for i in range(4):
    a=[.62,.18,-.28,-.78][i];y=.22-.13*i;o=V(h*.18,y,.46);sw,li=step(t,walk,(i%2)*pi+(h>0)*pi,.12,.12);k=o+V(h*.42*cos(a),.42*sin(a)+sw*.4,.40+li*.5);f=V(h*(.42+.55*cos(a)),y+.92*sin(a)+sw,.0+li);u=np.linspace(0,1,12);K=[(1-x)**2*o+2*x*(1-x)*(k+V(0,0,.12))+x*x*f for x in u];m.loft(K,[.092*(1-x*.72) for x in u],[S['leg'][int(x*5.99)%2] for x in u],9,SATIN)
   for (x,z,r) in((.10,.03,.082),(.20,.10,.040)):
    o,n=s.at(H,(h*x*3.2,1,z*3));m.ball(o,(r,r*1.1,r*.6),S.get('eye','1c1418'),SATIN,16,n,Z);m.ball(o+n*r*.45+V(-r*.3,0,r*.4),r*.25,'ffffff',GLOW,8)
   o,n=s.at(H,(h*.22,1,-.55));m.horn(o,(0,.4,-1),.13,.032,'3a2a22',None,(0,0,0),SATIN,8)
  c0,c1=S['bc']
  for r,(kn,l,e) in enumerate([(8,.50,.25),(6,.52,.9),(3,.62,3)]):
   for i in range(kn):a=2*pi*i/kn+r*.4;m.leaf((0,-.38,.84+b+.03*r),(sin(a),cos(a)*.9,e),l,.15 if S.get('petal') else .115,(S.get('petal') or c0) if r else c0,c1,(0,0,1),.28,.25,.78,peak=.5)
  m.scale=S.get('scale',1.);return m
 return make

def slab(m,p,size,c,seed=0,yaw=0,tilt=0,e=.50):
 """Rounded stone block with worn edges and fine cracks."""
 n=26;a=np.linspace(-pi/2,pi/2,n);b=np.linspace(-pi,pi,2*n);f=lambda x:np.sign(x)*np.abs(x)**e;A,B=np.meshgrid(a,b,indexing='ij');v=np.stack([f(np.cos(A))*f(np.cos(B)),f(np.cos(A))*f(np.sin(B)),f(np.sin(A))],-1).reshape(-1,3);R=np.random.RandomState(seed+5)
 u=v*V(size);u=u*(1+.035*np.sin(u[:,:1]*19+seed)+.03*np.sin(u[:,1:2]*17+seed*2)+.03*np.sin(u[:,2:]*15+seed*3));cy,sy_=cos(yaw),sin(yaw);u=np.stack([u[:,0]*cy-u[:,1]*sy_,u[:,0]*sy_+u[:,1]*cy,u[:,2]],1);ct,st=cos(tilt),sin(tilt);u=np.stack([u[:,0]*ct-u[:,2]*st,u[:,1],u[:,0]*st+u[:,2]*ct],1)
 q=u+V(seed*.37%1,0,.8);col=rgb(c)*(.62+.62*cracks(q,3.4,.03,seed%5,True))[:,None]*(.94+.10*noise(q,7,seed))[:,None];col=blend(col,cracks(q,3.4,.020,seed%5)*1.0,mix(c,'000000',.62));N_=2*n
 m.mesh(u+V(p),[(i*N_+j,i*N_+j+1,(i+1)*N_+j+1,(i+1)*N_+j) for i in range(n-1) for j in range(N_-1)],col,0)
def golem(S):
 def make(t,walk=0):
  m=Model();m.idle=.42;c=S['c'];b=.015*sin(t);ro=.05*sin(t)*walk;dk=mix(c,'000000',.30)
  slab(m,(ro,0,1.10+b),(.44,.30,.27),c,1);slab(m,(ro,.0,.74+b),(.29,.24,.17),dk,2);H=V(ro*1.4,.12,1.56+b);slab(m,H,(.25,.22,.20),c,3,e=.42);slab(m,H+V(0,.035,.13),(.275,.235,.070),mix(c,'ffffff',.06),4,e=.42);m.ball(H+V(0,.150,-.005),(.20,.09,.075),'1c1210',0,18,Z,(0,1,0))
  for h in(-1,1):
   sw=.24*sin(t+(h>0)*pi)*walk;slab(m,(h*.58+ro,0,1.27+b),(.22,.23,.20),c,5+h,h*.2,-h*.2);slab(m,(h*.70,.03+sw*.5,.97+b),(.15,.16,.16),dk,8+h);slab(m,(h*.74,.09+sw,.60+b),(.235,.25,.27),c,11+h,h*.15)
   for i in range(3):slab(m,(h*.74+(i-1)*.145,.27+sw,.40+b),(.068,.085,.10),mix(c,'ffffff',.04),20+i,e=.5)
   dy,dz=step(t,walk,0 if h>0 else pi,.16,.10);slab(m,(h*.21,dy*.5,.46),(.15,.16,.13),dk,14+h);slab(m,(h*.24,.05+dy,.17+dz),(.20,.25,.165),c,17+h,h*-.15);m.ball(H+V(h*.095,.225,.0),(.050,.034,.022),S['glow'],GLOW,14,(0,1,0),Z);m.ball(H+V(h*.095,.243,.0),(.026,.018,.012),'fff2b0',GLOW,10,(0,1,0),Z)
  g=V(ro,.285,1.04+b);m.ball(g,(.15,.17,.03),'1c1210',0,20,(0,1,0),Z);m.crystal(g+V(0,.0,-.13),(0,.05,1),.30,.085,'ff5a10','ffc040',4,GLOW,.6);m.crystal(g+V(0,.035,-.08),(0,.05,1),.18,.045,'ffd860','fff6c8',4,GLOW,.6)
  for i in range(5):a=[-.36,.35,-.2,.28,.0][i];m.leaf((a+ro,.10,1.36+b),(a,.5,.7),.12,.05,'5a7a24','9ab83c',(0,1,1),.2,.2,.8) if S.get('moss') else None
  m.scale=S.get('scale',1.);return m
 return make
def deep(x,key=''):
 """The film curve lifts colours; start deeper so that they match the originals."""
 import colorsys
 if isinstance(x,dict):return {k:deep(v,k) for k,v in x.items()}
 if isinstance(x,tuple):return tuple(deep(v,key) for v in x)
 if isinstance(x,str) and len(x)==6 and key not in('eye','moon','bolts','glow','bc','shellgems','mc','streak','bloom') and all(q in '0123456789abcdef' for q in x):
  h,s,v=colorsys.rgb_to_hsv(*[int(x[i:i+2],16)/255 for i in(0,2,4)]);s=min(1,s*1.28);v=v*(.80 if s>.25 else .93);return '%02x%02x%02x'%tuple(int(q*255+.5) for q in colorsys.hsv_to_rgb(h,s,v))
 return x
PLAN={'quad':quad,'vogel':birdy,'falter':mothy,'schlange':serpent,'spinne':spider,'golem':golem}
K={
 'kleeotter':('quad',dict(c='74ab3a',belly='eef4cc',muzzle='f6f4da',leg=.26,fat=.25,long=.40,neck=.20,head=.33,snout=.05,nose=.36,ears='round',ek=.70,ec='5a8f2a',ei='e8a0a0',claw='4a5a24',tail='clover',tc=('5a9428','86c83a'),fl=.8,fang=.05,scale=1.24)),
 'reifpanda':('quad',dict(c='3f74c0',top='f0f5ff',p='234a90',mask='f4f7ff',muzzle='ffffff',leg=.28,fat=.29,long=.38,neck=.20,head=.35,snout=.05,ears='round',ec='f0f5ff',ei='3f74c0',tail='ring',tc=('f0f5ff','4f8fd8'),ts=1.05,paint=lambda v,n,c,H,r:blend(c,np.clip((r*.36-np.hypot((np.abs(v[:,0])-r*.52)*.8,v[:,2]-H[2]-r*.06))*30,0,1)*(v[:,1]>H[1]+r*.2),'2f63b0'),eye='1c2c5a',fang=.05,scale=1.02,cy=-0.17)),
 'sternwelpe':('quad',dict(c='34326a',belly='f0e2d8',muzzle='f4e8de',p2='f0e2d8',toe='f0e2d8',leg=.36,fat=.22,long=.34,neck=.27,head=.33,snout=.12,ears='point',ei='e8a8c0',eye='a050e8',tail='bush',tc=('4a2a9c','a45cf0'),tstar='ffe9a0',ts=.92,paint=lambda v,n,c,H,r:blend(c,sum(np.clip((.062-np.sqrt(np.abs(v[:,1]-y)*np.abs(v[:,2]-z))*2.2-np.hypot(v[:,1]-y,v[:,2]-z)*.6)*60,0,1) for y,z in((-.20,.62),(-.04,.50),(-.34,.50)))+np.clip((.085-np.sqrt(np.abs(v[:,0])*np.abs(v[:,2]-H[2]-r*.72))*2.2-np.hypot(v[:,0],v[:,2]-H[2]-r*.72)*.6)*60,0,1)*(v[:,1]>H[1]),'ffcf3a'),ruff=('f0e2d8','ffffff',.21),fang=.05,scale=1.05,cy=-0.1)),
 'frostluchs':('quad',dict(c='dfe6f6',belly='fbfcff',muzzle='ffffff',p2='7cc0f8',toe='7cc0f8',claw='3a6ab0',leg=.42,fat=.22,long=.36,neck=.27,head=.33,snout=.05,ears='tuft',ei='f0a8b0',eye='1f8ff0',mark='spots',mc='8698bc',tail='puff',tc=('dfe6f6','ffffff'),ts=1.25,ruff=('eef2ff','ffffff',.22),nosec='e08a98',fang=.06,scale=1.04)),
 'hagelhirsch':('quad',dict(c='8fc0f0',belly='f8faff',muzzle='f4f2f0',mask='eceaf0',p2='f0eef4',claw='2c4470',toe='hoof',leg=.62,fat=.20,long=.36,neck=.44,head=.225,snout=.15,lw=.078,ears='side',ei='f0b0b8',ec='eceaf0',eye='1a3a6a',antler=('3fa8f0','c8f2ff',.98,6),mark='spots',mc='ffffff',ruff=('f4f6ff','ffffff',.28),tail='puff',ts=1.1,tc=('f4f6ff','ffffff'),jaw=0,coat='short',scale=0.83)),
 'nachtgalopp':('quad',dict(c='4c4a96',belly='5a58a8',p2='e4e4f8',claw='8c8cc0',toe='hoof',leg=.66,fat=.215,long=.38,neck=.58,head=.215,snout=.20,nose=.48,lw=.084,lean=.34,ears='point',ek=.8,ei='a880e8',eye='d8b8ff',horn=('c8c8e4','ffffff'),curtain=('6a40cc','b88cf8'),cl=1.15,wave=.28,cu=-.20,tail='mane',tc=('6a40cc','b88cf8'),ts=1.0,nosec=None,jaw=0,lach=0,coat='samt',paint=lambda v,n,c,H,r:blend(blend(c,sum(np.clip((.022-np.hypot(v[:,1]-y,v[:,2]-z))*90,0,1) for y,z in((.22,.92),(.12,.98),(.02,.95),(.10,.84),(-.06,.88))),'f0ecff'),np.clip((.105-np.hypot(v[:,1]+.30,v[:,2]-.86))*60,0,1)*(1-np.clip((.096-np.hypot(v[:,1]+.245,v[:,2]-.89))*60,0,1)),'ffd84a'),cy=-.10,scale=0.78)),
 'mw271':('quad',dict(c='6a4a3c',belly='c8601c',mask='e0561a',muzzle='f08a3a',p2='e0501a',toe='e0501a',mark='glow',mc='ff7a14',mw=.05,leg=.40,fat=.24,long=.40,neck=.26,head=.27,snout=.22,nose=.38,ears='point',ec='d84a14',ei='ffa04a',eye='ffb020',lid='3a1408',mane=('ffa81c','f04408',.52),hot=1,tail='flame',tc=('ffa81c','f04408'),ts=.95,jaw=.35,fl=.8,scale=0.98,cy=-0.11)),
 'mw201':('quad',dict(c='8a5a2c',belly='a87440',muzzle='d8b07c',p='7a4c22',claw='f0e0c0',leg=.32,fat=.34,long=.42,neck=.12,head=.30,snout=.17,nose=.46,lw=.135,ears='round',ek=.85,ei='5a3418',eye='3a2412',back='leaves',bc=('3f7a10','a4cc34'),bloom='f07898',bs=1.12,bn=7,fang=.21,fl=1.25,scale=1.08)),
 'mx0700':('quad',dict(c='6a56b8',belly='8a78c8',p2='f0b83a',toe='f0b83a',claw='fff0c8',leg=.46,fat=.27,long=.42,neck=.30,head=.25,snout=.15,nose=.50,lw=.12,mask='f0b83a',muzzle='f8d468',mark='glow',mc='ffc83a',mf=2.4,mw=.070,mall=1,eye='fff0a0',es=.8,lid='c88a1c',cloud=('dcdaf6','a8a4d8'),cz=1.36,bolts='ffc42a',tail='thin',tc=('6a56b8','ffc83a'),tip='bush',ts=1.05,jaw=1.9,roar=.40,fang=.15,coat='samt',scale=.86)),
 'mw286':('quad',dict(c='7a6a60',belly='9a8a7c',p='5a4c46',claw='d8c8b0',mark='glow',mc='ff7a18',mf=4.4,leg=.24,fat=.30,long=.44,neck=.02,head=.24,snout=.20,nose=.5,lw=.13,lean=1.7,eye='ffa01a',lid='4a3c36',nosec=None,back='crystal',hot=1,bc=('e02c04','ff7414'),bs=1.12,bn=6,horns=('ff8a2a','ffd070',.26,.06,'back'),tail='lizard',tail2=('f0480c','ffb040'),ts=.80,jaw=0,lach=0,coat=None,scale=1.04,cy=-0.1)),
 'mx2086':('quad',dict(c='6e6468',belly='d8b078',muzzle='a89078',p='5c5258',claw='f0e0c8',mark='plates',mc='3a3236',leg=.20,fat=.24,long=.34,neck=.06,head=.20,hs=1.05,snout=.13,nose=.58,lw=.125,lean=4.2,eye='ffa020',lid='3c3438',nosec=None,shell=('5c5258','ff7a14','4a4046'),sz=1.18,shellgems=('e83404','ff7c18'),tail='lizard',ts=.52,deko=[('kristall','bein',.01,.26,.5,'e83404','ff8a24')],jaw=.35,fang=.04,coat=None,cy=.02,scale=1.10)),
 'mw310':('quad',dict(c='5a4270',belly='f08a30',muzzle='e07024',p='4a3460',claw='ffe0b0',leg=.40,fat=.23,long=.36,neck=.46,rear=.20,head=.215,snout=.24,nose=.40,lw=.112,lean=.45,eye='ffc02a',lid='34243f',horns=('ff9a2a','fff0c0',.46,.075,'back'),nosec=None,back='flame',bc=('ff9a1c','e83808'),hot=1,bs=.55,bn=6,wide=0,tail='lizard',tail2=('ffa01c','e83808'),ts=1.10,wings=('web',('4a3460','e04408','ffa838'),1.32),jaw=.8,fang=.09,coat='scales',scale=0.74,cy=-0.12)),
 'donnerrabe':('vogel',dict(c='3c3a6c',belly='4a4884',wing=('3a34a0','7466f4','3e3a80'),streak='ffc81e',beak=('6a6a8c','34344c'),eye='ffd83a',crest=('34325e','6a5af0',.30),bolts='f8b400',foot='e0a02a',caw=1,idle=.58,ws=1.18,head=.215,bl=.34,scale=0.73)),
 'sonnenphoenix':('vogel',dict(c='f08a20',belly='ffe8b8',streak='ffb01e',wing=('e04008','ffc83a','ffa024'),eye='4a2a1a',beak=('ffd24a','f0a020'),crest=('e83808','ffb02a',.66),schweif='ffc83a',idle=.50,ws=1.18,train=.55,scale=0.68)),
 'mondkauz':('vogel',dict(owl=1,fly=0,c='9a80d4',belly='f4e8ea',face='f4e8ea',wing=('6a4cb8','e0d0fa','a88cdc'),eye='ffb01c',lid='7a60b8',tufts='d8c8f4',moon='ffd84a',train=.5,foot='c08a4a',scale=1.22)),
 'mw205':('falter',dict(c='e8d4a8',fur='f4e8c8',body='8a5a34',w=('2c4a8c','3f78c0','f0dc9a','ffc83a','2a78c8'),grad='6cc4b0',edge='5a3a20',dots=1,rim=.80,ant='b06a2c',eye='2a2430',low=[(0,0),(.36,-.02),(.74,-.16),(.82,-.50),(.70,-1.02),(.52,-.78),(.34,-.92),(.24,-.55),(.12,-.36)],scale=0.93)),
 'polarmotte':('falter',dict(c='f2eefc',body='b8b0e0',w=('8a9cf0','b8bcf8','f0f2ff','ffffff','ffffff'),edge='6a7ad8',flake=1,rim=.92,ant='b8b0ec',eye='3a78e0',scale=0.92)),
 'mw210':('schlange',dict(c='5c9a28',belly='f6ecc4',dick=1.06,leaf=('4c8a18','b8d848'),horns=('e0a8b0','fbeee0'),flower=('ffb8d4','ffd040'),wisteria='f07cb0',eye='f0a020',scale=0.93)),
 'mw196':('spinne',dict(c='5a4430',ab='5a4430',hc='e0b860',leg=('4a3a30','e0c898'),bc=('3f8a14','a0d83a'),bloom='f078b0',petal='58a020',scale=0.94)),
 'mw289':('golem',dict(c='a8988a',glow='ff8a1c',moss=0,scale=1.10)),
 'kleehain':('quad',dict(c='5f9c30',belly='f0eccc',muzzle='f6f4da',p2='f0e8cc',toe='f0e8cc',claw='5a4a30',leg=.32,fat=.27,long=.44,neck=.36,head=.27,snout=.10,nose=.40,ears='round',ek=.62,ei='e8a0a0',eye='5a3a14',tail='clover',ts=1.35,tc=('4a8a20','8acc3c'),deko=[('klee','koerper',.95,.26,1.35,'4a9420','9ada48'),('klee','koerper',1.2,-.10,1.15,'4a9420','9ada48'),('klee','koerper',.35,.02,1.05,'4a9420','9ada48'),('klee','koerper',.8,-.36,.9,'4a9420','9ada48')],fl=.8,cy=-.12,scale=1.06)),
 'reifschweif':('quad',dict(c='3a66ac',top='eef3ff',p='2a4c8c',claw='c8d4ea',mask='eef3ff',muzzle='ffffff',leg=.36,fat=.29,long=.44,neck=.24,head=.31,snout=.14,ears='round',ec='eef3ff',ei='3a66ac',eye='3a9cf0',lid='2a4c8c',tail='ring',tc=('eef3ff','4a78c0'),ts=1.32,paint=lambda v,n,c,H,r:blend(c,np.clip((r*.38-np.hypot((np.abs(v[:,0])-r*.52)*.8,v[:,2]-H[2]-r*.10))*30,0,1)*(v[:,1]>H[1]+r*.1),'2f58a4'),ruff=('eef3ff','ffffff',.24),deko=[('stein','brust',0,.40,1.5,'2f8cf0','c0ecff'),('kristall','bein',0.01,.32,.62,'3f98f0','c8f0ff'),('kristall','koerper',1.25,.30,.8,'3f98f0','c8f0ff')],fang=.09,cy=-.24,scale=.88)),
 'kosmowacht':('quad',dict(c='3c3870',belly='e8d8d0',muzzle='f0e2d4',p2='f0dcc0',toe='f0dcc0',claw='fff4e0',leg=.46,fat=.25,long=.42,neck=.34,head=.27,snout=.20,nose=.38,ears='point',ek=.9,ec='4a4488',ei='e8b080',eye='ffc83a',lid='28244e',mark='sterne',curtain=('6a34c8','b070f4'),cl=1.35,wave=.24,cu=-.10,tail='mane',tc=('6a34c8','b070f4'),ts=.92,paint=lambda v,n,c,H,r:blend(c,np.maximum(sum(np.clip((.050-np.sqrt(np.abs(v[:,1]-y)*np.abs(v[:,2]-z))*2.2-np.hypot(v[:,1]-y,v[:,2]-z)*.6)*60,0,1) for y,z in((.12,.66),(.02,.78),(-.14,.72),(-.28,.80),(-.34,.62)))*(np.abs(v[:,0])>.08),np.clip((.075-np.sqrt(np.abs(v[:,0])*np.abs(v[:,2]-H[2]-r*.72))*2.2-np.hypot(v[:,0],v[:,2]-H[2]-r*.72)*.6)*60,0,1)*(v[:,1]>H[1])),'ffcf3a'),ruff=('e8d4dc','ffffff',.30),jaw=0,fl=.8,cy=-.12,scale=.90)),
 'gletscherluchs':('quad',dict(c='dde4f4',belly='fbfcff',muzzle='ffffff',p2='5ab0f4',toe='5ab0f4',claw='2a5aa0',leg=.44,fat=.27,long=.44,neck=.32,head=.31,snout=.08,ears='tuft',ei='f0a8b0',eye='2f9cf4',mark='spots',mc='8698bc',tail='puff',ts=1.5,tc=('dde4f4','ffffff'),ruff=('eef2ff','ffffff',.27),nosec='e08a98',deko=[('kristall','koerper',.62,.18,1.30,'3f98f0','c8f0ff'),('kristall','koerper',.50,-.10,1.0,'3f98f0','c8f0ff'),('zapfen','kopf',1.75,.25,1.15,'3f98f0','c8f0ff')],jaw=0,scale=.97)),
 'eisgeweih':('quad',dict(c='a8ccf4',belly='ffffff',muzzle='f4f6ff',mask='f0f2fc',p2='f4f6ff',claw='2f6ac0',toe='hoof',leg=.64,fat=.21,long=.40,neck=.48,head=.21,snout=.17,lw=.080,ears='side',ei='c8d4f0',ec='f0f2fc',eye='3a8ce8',antler=('2f9cf0','b8ecff',1.12,8,('3fa8f4','d8f6ff')),mark='spots',mc='ffffff',ruff=('f0f4ff','ffffff',.40),tail='bush',ts=.72,tc=('e4ecff','ffffff'),deko=[('kristall','koerper',.85,.24,1.15,'3f98f0','c8f0ff')],jaw=0,lach=0,coat='samt',cy=-.08,scale=.70)),
 'mw281':('quad',dict(c='6e5a50',belly='d8641c',mask='7a5a4a',muzzle='b88a64',p2='e8641c',toe='e8641c',claw='fff0d0',mark='glow',mc='ff7a14',mw=.05,leg=.42,fat=.28,long=.44,neck=.26,head=.29,snout=.17,nose=.46,lw=.125,ears='round',ek=.7,ec='c84a14',ei='ffa04a',eye='ffb020',lid='3a1408',mane=('ffb01c','ee4408',.72),hot=1,tail='thin',tc=('8a4a20','ff7a14'),tip='flame',ts=1.05,jaw=.45,coat='samt',scale=.96)),
 'mondorakel':('vogel',dict(owl=1,fly=0,c='8f74cc',belly='f6ecf4',face='f8f0f6',wing=('5236a4','d8c4f8','9478d4'),wl=1.42,eye='ffb01c',lid='5a409c',tufts='dcc8fa',crest=('6a4cb8','dcc8fa',.46),moon='ffd84a',train=.8,foot='e0a83a',beak=('f0c860','c89020'),scale=1.10)),
 'auroramotte':('falter',dict(c='f6f2ff',body='b0a4ec',w=('7a80ea','b0a8f8','ecebff','ffffff','ffffff'),edge='5a4ac8',flake=1,rim=.90,rr=(.21,.15),ant='a898ec',eye='3a78e0',fur='ffffff',up=[(0,0),(.08,.40),(.46,.92),(1.14,1.06),(1.20,.58),(.98,.10),(.55,-.10),(.2,-.10)],low=[(0,0),(.40,-.02),(.86,-.16),(.92,-.50),(.78,-.98),(.60,-.70),(.40,-.96),(.26,-.58),(.12,-.36)],gems=[(1.18,.44,.8),(1.02,.06,.8),(.92,-.46,.8),(.78,-.96,1.25),(.40,-.94,1.0)],scale=.84)),
 'mw206':('spinne',dict(c='43342e',ab='4a3630',hc='e8c878',leg=('3a2c2c','d8b880'),bc=('d83a80','ff9cc0'),petal='f070a8',scale=.98)),
 'lavastachler':('quad',dict(c='6a564a',belly='8a7060',mask='d8b890',muzzle='c8a684',p='5a463c',claw='fff0d0',mark='glow',mc='ff7a18',mf=4.2,mw=.036,leg=.28,fat=.33,long=.50,neck=.02,head=.24,snout=.24,nose=.38,lw=.145,lean=1.8,ears='round',ek=.55,ec='4a3a32',ei='7a5a4a',eye='ff7a1a',lid='3a2a24',paint=lambda v,n,c,H,r:blend(c,np.clip((r*.26-np.abs(np.abs(v[:,0])-r*.50))*30,0,1)*(v[:,1]>H[1]-r*.4)*(v[:,2]>H[2]-r*.45)*(np.linalg.norm(v-H,axis=1)<r*1.5+.2),'4a3830'),back='crystal',hot=1,bc=('e02c04','ff7414'),bs=1.22,bn=9,tail='lizard',tail2=('f0480c','ffb040'),ts=.70,deko=[('kristall','koerper',1.25,.26,.7,'e02c04','ff8a24')],jaw=0,lach=0,coat=None,kind=SATIN,cy=-.10,scale=.94)),
 'mw191':('quad',dict(c='7a4e26',belly='94663a',muzzle='e0c8a0',p='6a4220',claw='f0e0c0',leg=.26,fat=.34,long=.42,neck=.06,head=.29,snout=.15,nose=.50,lw=.13,lean=.9,ears='round',ek=.8,ei='e0a080',eye='d8a020',lid='4a2c14',back='leaves',bc=('3f7a10','a4cc34'),bs=.95,bn=6,tree=('3f7a10','a4cc34'),tusk=1.0,deko=[('bluete','koerper',.95,.12,1.5,'f470a4','ffd040','ffc0d8'),('bluete','koerper',.75,-.26,1.2,'f470a4','ffd040','ffc0d8')],jaw=0,lach=0,scale=1.06)),
 'mw195':('falter',dict(c='f0e4c4',fur='fbf4dc',body='c8a878',w=('a8dca0','c4ecb8','f0dca0','2a4a9c','ffffff'),grad='e4eccc',edge='7a5a2c',rim=.90,rr=(.11,.07),ant='7a9a2c',eye='4a3a24',low=[(0,0),(.34,-.02),(.66,-.14),(.70,-.42),(.60,-.72),(.74,-1.06),(.66,-1.16),(.50,-1.02),(.40,-.66),(.18,-.40)],scale=.92)),
 'mw279':('golem',dict(c='8a7060',glow='ff8a1c',scale=1.02)),
 'mw300':('quad',dict(c='6a4c68',belly='f09a3a',muzzle='7a5470',p='583c5a',claw='fff0d0',leg=.30,fat=.22,long=.36,neck=.36,rear=.12,head=.215,snout=.22,nose=.40,lw=.105,lean=.55,eye='ffc02a',lid='3a2438',horns=('ff9a2a','ffd070',.32,.055,'back'),nosec=None,tail='lizard',tail2=('6a3a30','c85a24'),ts=1.0,wings=('web',('5a3c5c','c83a1c','ff9a34'),1.28),jaw=.8,fang=.08,coat='scales',cy=-.12,scale=.80)),
}
KIT={i:PLAN[p](deep(S)) for i,(p,S) in K.items()}
# Forms that are finished and part of the game.
SPIEL=['kleeotter','reifpanda','sternwelpe','frostluchs','hagelhirsch','mw271','mw201','mondkauz','mw205','polarmotte','mw196','mw289','mw286','mw310','kleehain','reifschweif','kosmowacht','gletscherluchs','eisgeweih','mw281','mondorakel','auroramotte','mw206','lavastachler','mw191','mw195','mw279','mw300','nachtgalopp','donnerrabe','mw210','mx2086','mx0700','sonnenphoenix']
D={**D,**{i:KIT[i] for i in SPIEL}};ALL={**ALL,**D}
