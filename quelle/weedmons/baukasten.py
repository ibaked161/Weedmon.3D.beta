"""Construction kit: a few body plans with exchangeable parts. One entry per form."""
from modelle_d import *
from modelle_d import noise
GEMK=GEM
def cracks(v,f=3.2,w=.055,sd=0):
 a=np.sin(v[:,0]*f*2.1+np.sin(v[:,1]*f*1.7+sd)*1.6)+np.sin(v[:,1]*f*2.3+np.sin(v[:,2]*f*1.9+sd)*1.7)+np.sin(v[:,2]*f*2.2+np.sin(v[:,0]*f*1.8)*1.5);return np.clip(1-np.abs(a)/(w*12),0,1)
def pattern(S,v,n,c,z0):
 """Belly plus one optional marking: spots, stripes, bolts, glow, patch, stars."""
 if S.get('belly'):c=blend(c,(-n[:,2]-.15)*3*(v[:,2]>z0-.45),S['belly'])
 k=S.get('mark');col=S.get('mc')
 if k=='spots':
  R=np.random.RandomState(3);D=R.normal(size=(46,3));D/=np.linalg.norm(D,axis=1)[:,None];P=D*V(.34,.62,.36)+V(0,-.1,z0)
  for q in P:c=blend(c,(.05-np.linalg.norm(v-q,axis=1)*.45)*22,col)
 if k=='stripes':c=blend(c,(np.sin(v[:,1]*13+np.abs(v[:,0])*6)-.45)*5*(n[:,2]>-.2)*(v[:,2]>z0-.25),col)
 if k=='glow':c=blend(c,cracks(v,3.4,.026)*1.7,col)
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
  a=H+V(h*r*.36,-.02,r*.78);q=np.linspace(0,1,9);K=[a+V(h*(.42*sin(x*1.7)),-.10*sin(x*2.6),.78*x)*k for x in q];m.loft(K,[.042*(1-x*.72)*k**.5 for x in q],[mix(c,tip,x) for x in q],9,SATIN)
  for i in range(n):
   x=.24+.70*i/max(1,n-1)*.92;o=K[int(x*8)];s=1 if i%2 else -.55;d=V(h*s,.22,.95 if i%2 else .8);l=(.32-.05*i)*k;m.horn(o,d,l,.028*k**.5,c,tip,(-h*s*.25,0,.35),SATIN,8,7)
   if tuft:
    for j in range(3):m.leaf(o+unit(d)*l*(.5+.22*j),(h*(1-j),.5,.6),.17,.065,tuft[0],tuft[1],(0,1,.3),.1,.2,.8)
  if tuft:m.leaf(K[-1],(h*.2,.1,1),.18,.07,tuft[0],tuft[1],(0,1,.3),.1,.2,.8)
def horns(m,H,r,c,tip,l=.5,w=.075,shape='back'):
 for h in(-1,1):
  d,b={'back':((h*.35,-.7,.75),(0,-.25,.25)),'bull':((h*1,.05,.35),(-h*.35,.15,.75)),'up':((h*.3,-.1,1),(h*.1,-.35,0))}[shape];m.horn(H+V(h*r*.48,-.02,r*.70),d,l,w,c,tip,b,SATIN,12,12)
def tail(m,S,t,P,walk):
 k=S.get('tail');c,tp=S.get('tc',(S['c'],S['c']));sw=.13*sin(t);z=S.get('ts',1.);P=V(P)
 if not k:return
 if k in('bush','flame'):
  q=np.linspace(0,1,9);C=[P+V(sw*x*x,-.60*sin(x*2.0),.08+.72*x**1.5)*z for x in q];T=Skin(.06);T.tube(C,[(.06+.17*sin(pi*min(1,x*.84+.04))**.8)*z for x in q],[mix(c,tp,min(1,x*1.2)) for x in q]);kd=FIRE if k=='flame' else 0
  m.skin(T,(lambda v,n,cc:cc*(.88+.12*np.sin(np.arctan2(v[:,0],v[:,1]+v[:,2])*8+v[:,2]*6))[:,None]) if k!='flame' else None,h=.028,soft=.12,kind=SATIN if k=='flame' else 0)
  for a in range(7):g=a*.9;m.leaf(C[-1-(a%2)]-V(0,0,.04),unit(C[-1]-C[-3]+V(.10*sin(g),.10*cos(g),.05)),(.34+.10*sin(t+a)*(k=='flame'))*z,.11*z,mix(c,tp,.8),tp,(sin(g),cos(g),.2),.12,.15,1,kind=GLOW if k=='flame' else 0)
 if k=='mane':
  for i in range(17):x=.045*(i-8)/2;m.leaf(P+V(x*.4,.03,.05),(x*2.4+sw,-1,.55-.55*(i%4)/3),(1.05-.08*(i%3))*z,.10,c if i%3 else tp,tp,(x*4,.3,1),-.75+.14*(i%4),.2,.9,peak=.55)
 if k=='thin':
  q=np.linspace(0,1,14);C=[P+V(sw*x*2,-.72*sin(x*1.8),.05-.22*sin(x*3.1)+.55*x*x)*z for x in q];m.loft(C,[(.085*(1-x*.72))*z for x in q],[mix(c,tp,x**2) for x in q],12,SATIN)
  e=S.get('tip')
  if e=='flame':m.flame(C[-1]-V(0,0,.03),.50*z,.14*z,t)
  if e=='bush':
   for a in range(8):g=a*.8;m.leaf(C[-1],V(.45*sin(g),-.35+.3*cos(g),.8),.30*z,.085*z,tp,tp,(sin(g),cos(g),.2),.15,.2,.95)
 if k=='clover':
  C=[P,P+V(0,-.16,.12),P+V(sw,-.26,.36)];m.loft(C,[.06,.05,.045],c,9)
  for i in range(4):
   a=pi/4+i*pi/2;d=V(0,cos(a),sin(a));o=C[-1]+V(0,-.02,.18)+d*.03
   for s_ in(-1,1):m.ball(o+d*.17+V(0,-d[2],d[1])*s_*.065,(.115,.115,.035),tp,SATIN,16,(1,0,0),Z)
 if k=='ring':
  q=np.linspace(0,1,9);C=[P+V(sw*x*x,-.62*sin(x*2.1),.62*x**1.4)*z for x in q];T=Skin(.03)
  for i in range(8):T.limb(C[i],C[i+1],(.13+.12*sin(pi*i/9))*z,(.13+.12*sin(pi*(i+1)/9))*z,c if i%2 else tp)
  A=np.array(C);m.skin(T,lambda v,n,cc:np.where((((v[:,None]-A[None])**2).sum(2).argmin(1)%2==1)[:,None],rgb(c),rgb(tp)),h=.026)
 if k=='puff':m.ball(P+V(0,-.06,.10),(.17*z,.17*z,.17*z),c,0,18);[m.leaf(P+V(0,-.06,.10),(sin(a)*.8,-.6,cos(a)*.8+.2),.27*z,.09,c,tp,(sin(a),.3,cos(a)),.05,.2,.95) for a in np.linspace(0,5.4,7)]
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
   if k=='crystal':m.crystal(p-nn*.07,nn+V(0,-.35,.15),.58*g,.155*g,c,tp,6,GEM,.5,i+a)
   if k=='flame':
    for u,(kk,c0,c1) in enumerate([(1,c,tp),(.62,'ffe552',c)]):m.horn(p-nn*.04+V(sin(a)*.03*u,.02*u,0),nn*.8+V(.06*sin(t+i),-.75,.55),.55*g*kk,.15*kk,c0,c1,(0,-.35,.12),GLOW,12,9,.4,(1,0,0),.62)
   if k=='leaves':
    for j in(-1,1):m.leaf(p-nn*.02,unit(V(nn[0]*.8+.35*j,-.75,.35)),.40*g*1.15,.125*g*1.1,c,tp,nn,.18,.25,.72)
   if k=='fur':m.leaf(p-nn*.03,unit(V(nn[0]*.7,-.8,.25)),.36*g,.11,c,tp,nn,.12,.2,.95)
   if k=='cloud':m.ball(p+nn*.02,(.17*g*1.2,)*3,c if (i+int(a*2))%3 else tp,0,16)
def eyes(m,s,H,S,r=.08,d=(.52,.84,.08)):
 for h in(-1,1):
  eye(m,s,H,(h*d[0],d[1],d[2]),r*S.get('es',1.),S.get('eye','3a2a22'),tall=1.18,lid=S.get('lid'))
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
def plume(m,sh,h,t,cs,k=1.,up=.24,amp=.42,n=9):
 """Open feathered wing; cs: long feathers, tips, coverts."""
 dk,tp,cv=cs;f=up+amp*sin(t);sh=V(sh);BK=unit((0,-.74,-.60));D=lambda a:unit((h*cos(a),-.30,sin(a)));arm=[sh,sh+D(f)*.36*k,sh+D(f)*.36*k+D(f+.22)*.40*k];m.loft(arm,[.085*k,.07*k,.04*k],cv,10)
 for i in range(n):
  q=i/(n-1);o=arm[0]*(1-q*2)+arm[1]*q*2 if q<.5 else arm[1]*(2-2*q)+arm[2]*(2*q-1);d=unit(D(f+.22)*(.12+1.0*q)+BK*(1.05-.80*q));N=unit(np.cross(D(f+.1),BK)*h);N=N if N[2]>0 else -N
  m.leaf(o,d,(.46+.36*q)*k,.10*k,dk,tp,N,.03,.12,.8,peak=.7);m.leaf(o+N*.03,d,(.27+.16*q)*k,.09*k,cv,mix(cv,tp,.4),N,.03,.15,.88,peak=.6);m.leaf(o-N*.03,d,(.40+.30*q)*k,.10*k,mix(cv,'ffffff',.35),tp,-N,0,.05,.95,peak=.7)

def quad(S):
 """Four legs: from otter to stag. leg, fat, long, neck and head set the build."""
 def make(t,walk=0):
  m=Model();s=Skin(.05);c=S['c'];p=S.get('p',c);leg,fat,L,nk,hr,sn=[S.get(k,d) for k,d in(('leg',.42),('fat',.24),('long',.40),('neck',.34),('head',.30),('snout',.16))];b=.012*sin(t);z0=leg+fat*.85
  s.tube([(0,-L-.02,z0),(0,0,z0+b),(0,L-.08,z0+.04+b)],[fat*.95,fat*.96,fat*1.06],c);H=V(0,L+.10+nk*S.get('lean',.35),z0+.10+nk+hr*.35+b);s.tube([(0,L-.10,z0+.08),H-V(0,.04,hr*.3)],[fat*.92,hr*S.get('nt',.62)],c);s.blob(H,(hr,hr*.92,hr*.92),c)
  mz=S.get('muzzle',S.get('belly',c));s.tube([H+V(0,hr*.45,-hr*.22),H+V(0,hr*.72+sn,-hr*.36)],[hr*.50,hr*S.get('nose',.34)],[mz,mz]);w=S.get('lw',.10);x=fat*.62
  if S.get('cheek'):[s.blob(H+V(h*hr*.62,hr*.25,-hr*.38),hr*.44,S['cheek']) for h in(-1,1)]
  legs(s,t,walk,[((h*x,y,z0-.05),(h*(x+.02),y+q,leg*.52),(h*(x+.02),y+q*.6,0),(w*1.45,w*.98,w*.82),ph,c) for h,y,q,ph in[(-1,L-.12,.02,0),(1,L-.12,.02,pi),(-1,-L,-.06,pi),(1,-L,-.06,0)]],p)
  if S.get('tail')=='lizard':
   q=np.linspace(0,1,7);z=S.get('ts',1.);s.tube([V(.16*sin(t)*x_*x_,-L-.10-.95*x_*z,z0-.05-.30*sin(x_*1.9)*z0+.18*x_*x_) for x_ in q],[fat*.72*(1-x_)**.8+.02 for x_ in q],c)
  def paint(v,n,cc):cc=pattern(S,v,n,cc,z0);return S['paint'](v,n,cc,H,hr) if 'paint' in S else cc
  m.skin(s,paint,h=.022,kind=S.get('kind',0));m.neck(H-V(0,.10,hr*.75),(0,.35,1),S.get('hs',1.18),.2)
  eyes(m,s,H,S,.27*hr,S.get('ed',(.56,.80,.10)))
  o,n=s.at(H+V(0,hr*.72+sn*.6,-hr*.32),(0,1,.35))
  if S.get('nosec','2a1c20'):m.ball(o,(.17*hr,.13*hr,.12*hr),S.get('nosec','2a1c20'),SATIN,14,n)
  grin(m,s,H+V(0,hr*.45+sn*.6,-hr*.42),(0,1,-.45),.28*hr,(.27 if S.get('grin',1) else .06)*hr,smile=.5,tongue='ef7d86' if S.get('grin',1) else None)
  if S.get('ears'):ear(m,H,hr,S['ears'],S.get('ec',c),S.get('ei','e9a89c'),t,S.get('ek',1.))
  if S.get('antler'):antler(m,H,hr,*S['antler'])
  if S.get('horns'):horns(m,H,hr,*S['horns'])
  if S.get('horn'):m.horn(H+V(0,hr*.62,hr*.55),(0,.65,1),.52,.05,*S['horn'],(0,-.2,.1),SATIN)
  if S.get('ruff'):
   r0,r1,l=S['ruff'];kd=GLOW if S.get('ruffglow') else 0
   for j,(u,kn) in enumerate([(.95,11),(.60,11),(.25,9)]):
    P0=V(0,L-.10,z0+.08)*(1-u)+(H-V(0,.04,hr*.3))*u;fur(m,s,[(P0,(sin(a),cos(a)*.75+.1,.55*cos(a)**2*0+.05)) for a in np.linspace(-2.4,2.4,kn)],l,l*.40,r0 if j%2 else mix(r0,r1,.35),r1,.55,rnd=j)
  if S.get('mane'):
   c0,c1,l=S['mane'];g=S.get('maneglow')
   for a in np.linspace(-2.2,2.2,15):
    for j in range(2):d=V(sin(a),-.42-.45*j,cos(a)*.95+.10);o,n=s.at(H,unit(d));m.horn(o-n*.04,unit(d+V(.06*sin(t+a*3),-.25,.18)),l*(1-.18*j)*(1+.07*sin(t+a*5)),l*.28,c0,c1,(0,-.25,.15),GLOW if g else 0,10,8,.42,(0,1,0),.66) if g else m.leaf(o-n*.03,unit(d+V(0,-.3,0)),l,l*.30,c0,c1,(0,.6,.6),-.1,.2,.92)
  if S.get('cloud'):
   R=np.random.RandomState(2);T=Skin(.012)
   for a in np.linspace(-2.5,2.5,13):
    for j in range(3):T.blob(H+V(sin(a+j*.2)*(hr*1.0+.09*j),.02-.17*j,cos(a+j*.2)*(hr*1.0+.09*j)),.145+.05*R.rand(),S['cloud'][int(R.rand()>.6)])
   m.skin(T,lambda v,n,cc:cc*(1-.20*np.clip(-n[:,2:3],0,1)),h=.028)
  if S.get('curtain'):
   c0,c1=S['curtain']
   for i in range(9):
    u=i/8;P0=H*(1-u)+V(0,L-.2,z0+fat)*u
    for h in(-1,1):m.leaf(P0+V(h*.05,-hr*.55*(1-u),hr*.65*(1-u)),(h*(.75+.1*sin(t+i)),-.75,.10),.48,.12,c0,c1,(h*.3,.2,1),-.42,.2,.88,peak=.5)
  ridge(m,S,t,s,z0,L);tail(m,S,t,(0,-L-fat*.80,z0+.04),walk)
  if S.get('shell'):
   c0,c1,rim=S['shell'];T=Skin(.03);T.blob((0,-.04,z0+.06),(fat*1.55,L+.24,fat*1.42),c0);m.skin(T,lambda v,n,cc:blend(blend(cc,cracks(v,2.8,.026,1)*1.8,c1),(z0-.02-v[:,2])*20,rim),h=.024)
   if S.get('shellgems'):
    for i,(x_,y) in enumerate([(0,.24),(0,-.06),(0,-.36),(.30,.12),(-.30,.12),(.32,-.22),(-.32,-.22)]):o,n=T.at((0,y,z0+.05),(x_,0,.5));m.crystal(o-n*.08,n+V(0,-.15,.2),.42 if not x_ else .32,.16,*S['shellgems'],6,GEM,.45,i)
  if S.get('wings'):
   for h in(-1,1):
    k,cs,z=S['wings'];o=(h*fat*.5,L*.45,z0+fat*.75)
    membrane(m,o,h,t,cs[0],cs[1:],z) if k=='web' else plume(m,o,h,t,cs,z,.55,.25)
  if S.get('claw'):claws(m,[],0,'ffffff')
  m.scale=S.get('scale',1.);m.sy=.90;m.cy=S.get('cy',-.04);return m
 return make

def birdy(S):
 def make(t,walk=0):
  m=Model();s=Skin(.05);c=S['c'];fat=S.get('fat',.25);hr=S.get('head',.22);b=.04*sin(t)*S.get('fly',1);O=V(0,0,(.12 if S.get('fly',1) else 0)+b);P=lambda *a:O+V(*a);own=S.get('owl')
  if own:s.tube([P(0,-.08,.42),P(0,0,.74)],[.36,.37],c);H=P(0,.05,1.18);s.blob(H,(.37,.31,.31),c);s.limb(P(0,0,.8),H,.33,.30,c);m.idle=.55
  else:m.idle=.62;s.tube([P(0,-.38,.44),P(0,-.08,.58),P(0,.18,.72)],[fat*.5,fat*.95,fat],c);H=P(0,.34,1.0);s.tube([P(0,.18,.76),H],[fat*.82,hr*.85],c);s.blob(H,(hr,hr*1.05,hr*.95),c);m.neck(P(0,.24,.84),(0,.6,1),S.get('hs',1.2))
  be=S.get('belly',c)
  def paint(v,n,cc):
   cc=blend(cc,(n[:,1]*.8-n[:,2]*.6-.2)*4*(v[:,2]<H[2]-(.18 if own else .05)),be)
   if own:
    for h in(-1,1):cc=blend(cc,(.20-np.hypot(v[:,0]-h*.145,v[:,2]-H[2]))*40*(v[:,1]>.1),S['face'])
   if S.get('mark')=='glow':cc=blend(cc,cracks(v,2.4,.05,2)*1.1*(v[:,2]<H[2]-.1),S['mc'])
   return cc
  m.skin(s,paint,h=.023);hr_=.36 if own else hr
  eyes(m,s,H,S,.10 if own else .062,(.46,.88,.04) if own else (.72,.70,.12));k0,k1=S.get('beak',('f7b52a','d98412'))
  if own:o,n=s.at(H,(0,1,-.12));m.horn(o-n*.02,(0,1,-.35),.15,.06,k0,k1,(0,-.2,-.5),SATIN)
  else:m.horn(H+V(0,hr*.85,0),(0,1,-.10),S.get('bl',.26),hr*.44,k0,k1,(0,-.10,-.5),SATIN);m.horn(H+V(0,hr*.85,-hr*.35),(0,1,-.45),.12,hr*.24,k1,None,(0,0,0),SATIN)
  cs=S['wing']
  for h in(-1,1):
   if own or S.get('folded'):
    x0,z1=(.33,.90) if own else (fat*.85,.72)
    for r,(k,l) in enumerate([(5,.56),(5,.44),(4,.30)]):
     for i in range(k):q=i/(k-1);o=P(h*(x0+.03*r),.16-.36*q,z1-.02*r);d=unit((h*(.16+.5*max(0,sin(t))*walk),-.45-.45*q,-1));m.leaf(o,d,l+.14*q,.11,[cs[0],mix(cs[0],cs[2],.5),cs[2]][r],[cs[1],cs[1],mix(cs[2],cs[1],.5)][r],(h,.1-.3*q,.25),-.06,.18,.85,peak=.6)
   else:plume(m,P(h*fat*.65,.08,.80),h,t,cs,S.get('ws',1.),.34,.40)
   y=P(h*.12,-.02 if own else -.12,.20 if own else .34);e=V(y[0],y[1]+.05,.10 if own else y[2]-.22);m.loft([y,e],[.09,.045],c,10);ft=S.get('foot','f0a51c')
   for a in(-.55,0,.55,pi):d=V(sin(a),cos(a),-.30);m.loft([e,e+d*.14],[.036,.028],ft,7,SATIN);m.horn(e+d*.14,d+V(0,0,-.5),.08,.024,'3a2a26',None,(0,0,-.3),SATIN,6)
  T=S.get('train',.62)
  for i in range(7):a=(i-3)*.21;m.leaf(P(0,-.34 if own else -.42,.42),(sin(a),-cos(a),-.25),T-.03*abs(i-3),.10,cs[0] if i%2 else c,cs[1],(sin(a)*.4,.1,1),.05,.15,.8,peak=.7)
  if S.get('streamers'):
   for i,x in enumerate((-.5,-.2,.2,.5)):q=np.linspace(0,1,12);K=[P(0,-.42,.42)+V(x*u*.9+.05*sin(t+u*4),-.95*sin(u*1.7),-.10*u+.55*u*u*(.6+.4*(i%2))) for u in q];m.loft(K,[.055*(1-u*.4) for u in q],[mix(cs[0],S['streamers'],u) for u in q],8,SATIN,.35);m.ball(K[-1],(.07,.07,.04),S['streamers'],GLOW,12)
  cr=S.get('crest')
  if cr:
   for i in range(5):x=(i-2)*.055;m.leaf(H+V(x,-.02,hr_*.80),(x*4,-.75+.10*i%2,.75),cr[2]*(1-.12*abs(i-2)),.07,cr[0],cr[1],(x*2,.6,.6),.25,.25,.85)
  if S.get('tufts'):
   for h in(-1,1):
    for i in range(3):m.leaf(H+V(h*(.16+.05*i),.05-.03*i,.22-.04*i),(h*(.7+.15*i),-.25,.8-.2*i),.38-.05*i,.09,c,S['tufts'],(-h*.2,.7,.5),.12,.3,.85)
  if own:
   for r,z in enumerate((.92,.80,.68)):fur(m,s,[(P(0,.03,z),(sin(a),cos(a),.1)) for a in np.linspace(-.8,.8,6-r%2)],.17,.08,be,mix(be,c,.25),.7,rnd=r)
  if S.get('bolts'):
   for h in(-1,1):o,n=s.at(P(0,.05,.62),(h*.75,.75,.0));m.decal(s,o,n,Z,sized(BOLT,.30),S['bolts'],GLOW,.012)
  if S.get('moon'):o,n=s.at(P(0,0,.62),(0,1,0));m.decal(s,o,n,Z,[(.11*cos(a),.11*sin(a)) for a in np.linspace(.9,5.4,14)]+[(.045+.085*cos(a),.085*sin(a)) for a in np.linspace(4.9,1.4,12)],S['moon'],GLOW,.03)
  m.scale=S.get('scale',1.);m.cy=-.06;m.sy=.95;return m
 return make

def mothy(S):
 """Butterflies and moths: outline, rings and veins from the entry."""
 def make(t,walk=0):
  m=Model();m.idle=.38;s=Skin(.04);c=S['c'];O=V(0,0,.42+.05*sin(t));P=lambda *a:O+V(*a);s.blob(P(0,0,.44),(.17,.16,.23),c);s.limb(P(0,-.02,.28),P(0,-.05,-.04),.13,.03,S.get('body',c));H=P(0,.06,.84);s.blob(H,(.225,.215,.215),c);m.skin(s,h=.021);m.neck(P(0,0,.66),(0,0,1),1.15,.12)
  a0,a1,rim,ring,core=S['w'];f=.30+.42*sin(t*2 if walk else t);v_=S.get('veins',7)
  def col(cx,cy,R):
   def g(x,y,e):
    q=mix(a0,a1,min(1,hypot(x,y)*.85));d=hypot(x-cx,y-cy)
    if S.get('flake'):
     w=atan2(y-cy,x-cx);k=abs(cos(3*w));q=rgb('ffffff') if d<R*1.25 and (k>.965 or (R*.62<d<R*.86 and k>.86)) else q
    elif R*.55<d<R:q=rgb(ring)
    elif d<=R*.55:q=rgb(core)
    return rgb(rim) if e>S.get('rim',.88) else q*(.74+.26*min(1,abs(sin(atan2(y+.1,x+.02)*v_))*4))
   return g
  for h in(-1,1):
   X=V(h*cos(f),-sin(f),0);Y=V(0,-.10,1);pane(m,P(h*.09,-.07,.46),X,Y,S.get('up',[(0,0),(.10,.36),(.50,.82),(1.06,.94),(1.12,.52),(.92,.08),(.55,-.10),(.2,-.10)]),col(.66,.48,.17));pane(m,P(h*.08,-.10,.36),X,Y,S.get('low',[(0,0),(.36,-.02),(.74,-.18),(.78,-.52),(.52,-.86),(.34,-.60),(.14,-.36)]),col(.44,-.38,.13))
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
  R=[.045+.13*min(1,u*3.2) if u<.7 else .175-.05*(u-.7)/.3 for u in q];s.tube(K,R,c);H=K[-1]+V(0,.10,.13);s.blob(H,(.215,.24,.185),c);s.tube([H+V(0,.12,-.04),H+V(0,.40,-.09)],[.14,.10],c)
  A=np.array(K)
  def paint(v,n,cc):
   i=((v[:,None]-A[None,::2])**2).sum(2).argmin(1)*2;up=(i>=21);T=np.gradient(A,axis=0)[i];T/=np.linalg.norm(T,axis=1)[:,None];F=np.where(up[:,None],V(0,1,0),V(0,0,-1));k=np.clip(((n*F).sum(1)-.45)*6,0,1);cc=blend(cc,k,S['belly']);return blend(cc,k*(np.sin((v*T).sum(1)*46)>.55)*.35,'000000')
  m.skin(s,paint,h=.022,kind=SATIN);m.neck(H-V(0,.08,.14),(0,.4,1),1.25,.2);eyes(m,s,H,S,.062,(.66,.68,.28));c0,c1=S['leaf']
  for h in(-1,1):o,n=s.at(H+V(0,.34,-.05),(h*.45,.9,.35));m.ball(o,(.018,.022,.01),'20301a',0,8,n)
  grin(m,s,H+V(0,.2,-.10),(0,1,-.45),.075,.02,smile=.4,tongue=None);horns(m,H,.20,*S['horns'],.46,.045,'back')
  for i in range(3,33,2):
   T=unit(K[min(33,i+1)]-K[max(0,i-1)]);N=V(0,-1,.1) if i>21 else V(0,0,1);o,n=s.at(K[i],unit(N-T*np.dot(N,T)));l=.24+.10*(i>21)
   for e in(-1,1):m.leaf(o-n*.02,unit(n*.75-T*.55+np.cross(T,n)*e*.45),l,.085,c0,c1,np.cross(T,n)*e*.4+n,.12,.25,.75)
  for h in(-1,1):
   for i in range(4):m.leaf(H+V(h*.17,-.04,.04-.07*i),(h*.8,-.55,.35-.35*i),.32,.08,c0,c1,(h*.3,.5,.6),.05,.25,.75)
   k=np.linspace(0,1,8);m.loft([H+V(h*.09,.40,-.06)+V(h*.30*u,.10*sin(u*3),-.10*u-.10*sin(u*4+t)) for u in k],[.013*(1-u*.7) for u in k],S.get('barb','f0e6c8'),6,SATIN)
  if S.get('flower'):
   for i in(6,12,18,24,29):T=unit(K[i+1]-K[i-1]);N=V(0,-.3,1) if i<22 else V(1 if i%2 else -1,.1,.3);o,n=s.at(K[i],unit(N-T*np.dot(N,T)));m.flower(o+n*.04,n,.14,*S['flower'],tip=S['flower'][0])
  m.view=(.75,-.35,PITCH);m.scale=S.get('scale',1.);m.cy=.02;return m
 return make

def spider(S):
 def make(t,walk=0):
  m=Model();m.idle=.5;s=Skin(.05);c=S['c'];b=.015*sin(t);s.blob((0,-.40,.58+b),(.44,.46,.42),S.get('ab',c));H=V(0,.14,.50+b);s.blob(H,(.27,.25,.23),S.get('hc',c));m.skin(s,lambda v,n,cc:pattern(S,v,n,cc,.5),h=.023);m.neck((0,0,.4),(0,1,.1),1.2)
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

def golem(S):
 def make(t,walk=0):
  m=Model();m.idle=.42;c=S['c'];b=.015*sin(t);ro=.05*sin(t)*walk
  m.rock((ro,0,.98+b),.42,c,3,0,(1.05,.78,.98));m.rock((ro,.02,.62+b),.27,mix(c,'000000',.12),5,0,(1.1,.85,.7));H=V(ro*1.4,.10,1.46+b);m.rock(H,.25,c,11,0,(1.05,.95,.92));m.rock(H+V(0,.12,.10),.20,mix(c,'ffffff',.10),12,0,(1.15,.7,.38))
  for h in(-1,1):
   sw=.22*sin(t+(h>0)*pi)*walk;m.rock((h*.50+ro,0,1.18+b),.23,c,7+h,0,(1,.95,.9));m.rock((h*.62,.04+sw*.5,.86+b),.17,mix(c,'000000',.15),17+h,0,(.95,.95,1.1));m.rock((h*.66,.10+sw,.50+b),.27,c,27+h,0,(.92,1,1.05))
   dy,dz=step(t,walk,0 if h>0 else pi,.16,.10);m.rock((h*.22,dy*.5,.36),.17,mix(c,'000000',.15),37+h);m.rock((h*.25,.05+dy,.14+dz),.215,c,47+h,0,(1,1.2,.72));m.ball(H+V(h*.10,.25,-.015),(.066,.042,.03),S['glow'],GLOW,14,(0,1,0),Z)
  m.crystal((ro,.31,.94+b),(0,1,.1),.12,.13,S['glow'],'ffc040',6,GLOW,.4)
  for i,(x,y,z,d) in enumerate(S.get('gems',[])):m.crystal((x,y,z+b),d,.40,.11,*S['bc'],6,GEM,.5,i)
  m.scale=S.get('scale',1.);return m
 return make
def deep(x,key=''):
 """The film curve lifts colours; start deeper so that they match the originals."""
 import colorsys
 if isinstance(x,dict):return {k:deep(v,k) for k,v in x.items()}
 if isinstance(x,tuple):return tuple(deep(v,key) for v in x)
 if isinstance(x,str) and len(x)==6 and key not in('eye','moon','bolts','glow') and all(q in '0123456789abcdef' for q in x):
  h,s,v=colorsys.rgb_to_hsv(*[int(x[i:i+2],16)/255 for i in(0,2,4)]);s=min(1,s*1.28);v=v*(.80 if s>.25 else .93);return '%02x%02x%02x'%tuple(int(q*255+.5) for q in colorsys.hsv_to_rgb(h,s,v))
 return x
PLAN={'quad':quad,'vogel':birdy,'falter':mothy,'schlange':serpent,'spinne':spider,'golem':golem}
mask=lambda col,lo=.0:(lambda v,n,c,H,r:blend(c,(np.clip((r*.52-np.hypot(np.abs(v[:,0])-r*.46,v[:,2]-H[2]-r*.05))*26,0,1))*(v[:,1]>H[1]),col))
K={
 'kleeotter':('quad',dict(c='6fa53a',belly='e8f0c0',leg=.26,fat=.26,long=.38,neck=.20,head=.34,snout=.06,ears='round',ek=.75,ei='4f7d28',tail='clover',tc=('4d8a22','6cb52c'),scale=1.24)),
 'reifpanda':('quad',dict(c='4f79bd',belly='2f4f8c',p='22407c',muzzle='f4f7ff',cheek='f4f7ff',leg=.26,fat=.29,long=.38,neck=.20,head=.36,snout=.05,ears='round',ec='f4f7ff',ei='4f79bd',tail='ring',tc=('f0f5ff','4f8fd8'),ts=1.15,paint=mask('27478a'),eye='4a78d0',scale=1.18)),
 'sternwelpe':('quad',dict(c='2b2a58',belly='efe0d8',p='efe0d8',leg=.34,fat=.23,long=.34,neck=.28,head=.35,snout=.10,ears='point',ek=1.05,ei='8a5ac0',eye='b060f0',tail='bush',tc=('2b2a58','7a3cc8'),ts=1.05,mark='stars',paint=lambda v,n,c,H,r:blend(c,sum(np.clip((.05-np.abs(v[:,1]-y)-np.abs(v[:,2]-z))*50,0,1) for y,z in((-.22,.60),(-.08,.48),(-.32,.46)))+np.clip((.06-np.abs(v[:,0])-np.abs(v[:,2]-H[2]-.25))*50,0,1)*(v[:,1]>H[1]),'ffd257'),ruff=('efe0d8','ffffff',.20),scale=1.16)),
 'frostluchs':('quad',dict(c='c3d4f0',belly='f6f8ff',p='7fb4ee',leg=.40,fat=.23,long=.36,neck=.28,head=.33,snout=.05,cheek='f6f8ff',ears='tuft',ei='8fb4e8',eye='2f8fe8',mark='spots',mc='5a78ac',tail='puff',tc=('c3d4f0','f6f8ff'),ruff=('f6f8ff','ffffff',.22),scale=1.10)),
 'hagelhirsch':('quad',dict(c='8db0e2',belly='f2f6ff',p='3a558c',leg=.62,fat=.20,long=.36,neck=.46,head=.24,snout=.16,lw=.075,ears='side',ei='c8b4d8',eye='1f6fc8',antler=('3f9fe8','c8f0ff',.92,5),mark='spots',mc='f2f6ff',ruff=('f2f6ff','ffffff',.22),tail='puff',ts=.8,tc=('f2f6ff','ffffff'),grin=0,scale=.92)),
 'nachtgalopp':('quad',dict(c='2f2b60',belly='3c3878',p='8a8ab8',leg=.64,fat=.23,long=.42,neck=.50,head=.23,snout=.24,nose=.42,lw=.085,ears='point',ek=.9,ei='6a4ab0',eye='b088ff',horn=('b8b8d8','f4f0ff'),curtain=('4a2a9c','a070e8'),tail='mane',tc=('4a2a9c','a070e8'),ts=1.0,nosec=None,grin=0,scale=.86)),
 'mw271':('quad',dict(c='7a3a1c',belly='b8662c',p='2e2422',mark='glow',mc='ff8a1a',leg=.40,fat=.25,long=.38,neck=.28,head=.29,snout=.20,ears='point',ei='ff9a2a',eye='ffb020',lid='3a1a10',mane=('ffb01c','ee4a10',.46),maneglow=1,tail='flame',tc=('ffb01c','ee4a10'),ts=1.0,grin=0,scale=1.06)),
 'mw201':('quad',dict(c='74481f',belly='9a6a34',p='4a2c14',leg=.32,fat=.35,long=.42,neck=.12,head=.31,snout=.16,nose=.46,lw=.135,ears='round',ei='4a2c14',eye='d8a020',lid='4a2c14',back='leaves',bc=('4c7a14','96be30'),bs=1.05,bn=7,horns=('fff2d8','fff2d8',.01,.01,'up'),scale=1.10)),
 'mx0700':('quad',dict(c='5a4698',belly='8a78c0',p='e8b43a',leg=.44,fat=.27,long=.42,neck=.30,head=.27,snout=.14,muzzle='f0c850',mark='glow',mc='e8b43a',eye='ffd24a',lid='e8b43a',cloud=('c8c4ea','9c98cc'),tail='thin',tc=('5a4698','f0c040'),tip='bush',ts=1.05,grin=1,scale=1.0)),
 'mw286':('quad',dict(c='5c504a',belly='8a7a70',p='3c3430',mark='glow',mc='f07818',leg=.22,fat=.30,long=.44,neck=.02,head=.25,snout=.18,nose=.5,lw=.125,lean=1.6,eye='ff8a1a',lid='3c3430',nosec=None,back='crystal',bc=('e02c04','ff9a30'),bs=1.05,bn=6,tail='lizard',ts=.85,grin=0,kind=SATIN,scale=1.10)),
 'mx2086':('quad',dict(c='6a4a34',belly='9a7048',p='44301f',leg=.20,fat=.26,long=.36,neck=.06,head=.25,snout=.10,nose=.55,lw=.13,lean=2.6,eye='ffa020',lid='44301f',nosec=None,shell=('4a3a34','ff7a14','8a5a30'),shellgems=('e03804','ff9a30'),tail='lizard',ts=.45,grin=0,kind=SATIN,scale=1.22)),
 'mw310':('quad',dict(c='4a3a5c',belly='e88a3a',p='34283f',mark='glow',mc='e8641c',leg=.42,fat=.25,long=.40,neck=.44,head=.24,snout=.22,nose=.42,lw=.105,eye='ffc02a',lid='34283f',horns=('f0a03a','fff0c0',.46,.065,'back'),nosec=None,back='flame',bc=('ff8a1c','d8380c'),bs=.62,bn=6,wide=0,tail='lizard',ts=1.05,wings=('web',('34283f','c83c10','ffa030'),1.05),kind=SATIN,scale=.94)),
 'donnerrabe':('vogel',dict(c='2c2a52',belly='3e3a72',wing=('241f48','5a48c8','3a3478'),beak=('5a5a78','2a2a40'),eye='ffc82a',crest=('2c2a52','5a48c8',.30),bolts='ffd02a',foot='5a5a78',ws=1.05,scale=.94)),
 'sonnenphoenix':('vogel',dict(c='e8701c',belly='ffd070',wing=('d8380c','ffb82a','f08a1c'),eye='3a2a22',crest=('d8280c','ff9a2a',.44),streamers='ffcf3a',ws=1.12,train=.7,scale=.90)),
 'mondkauz':('vogel',dict(owl=1,fly=0,c='7a62b8',belly='efe2e6',face='efe2e6',wing=('4c3a8c','a890dc','8a72c8'),eye='ffb01c',tufts='a890dc',moon='ffe08a',train=.5,scale=1.26)),
 'mw205':('falter',dict(c='8a5a34',fur='e8d8b0',body='6a4426',w=('2f5a9c','5a8ac8','e8dca8','f0c040','20305c'),rim=.84,ant='8a5a34',eye='2a2430',scale=1.02)),
 'polarmotte':('falter',dict(c='e4e0f8',body='b8b0e0',w=('8a9ae8','b4b8f4','e8ecff','ffffff','ffffff'),flake=1,rim=.93,ant='c0b8ec',eye='4a78d8',scale=1.02)),
 'mw210':('schlange',dict(c='4c8a24',belly='f0e4b8',leaf=('3c7418','a4c83c'),horns=('b88a4a','f0dca8'),flower=('f4a8c8','ffd040'),eye='e0a020',scale=1.12)),
 'mw196':('spinne',dict(c='4a3424',ab='4a3424',hc='c8a868',leg=('4a3424','d8b878'),bc=('3f7a18','8cc03a'),petal='d868a8',scale=1.12)),
 'mw289':('golem',dict(c='8a7c70',glow='ff8a1c',scale=1.12)),
}
KIT={i:PLAN[p](deep(S)) for i,(p,S) in K.items()}
