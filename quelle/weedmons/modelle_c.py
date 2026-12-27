from modelle_b import *
def beast(t,walk=0,kind=2):
 """Basaltiron 2, Opalkolossis 4, Jadeoson 5"""
 m=Model();s=Skin(.045 if kind!=2 else .035);b=.012*sin(t)
 g,dk={2:('8d8272','5f564c'),4:('9a94ae','736d8c'),5:('4d7a34','35582a')}[kind]
 s.tube([(0,-.50,.62),(0,-.1,.68+b),(0,.32,.66+b)],[.30,.36,.31],g)
 H=V(0,.78,.74+b) if kind!=4 else V(0,.80,.70+b);m.neck((0,.55,.66),(0,1,.25),1.22)
 s.limb((0,.38,.68),H,.27,.21,g)
 if kind==4:s.tube([H,H+V(0,.24,-.06),H+V(0,.40,-.08)],[.20,.16,.125],g)
 elif kind==5:s.blob(H+V(0,.02,.02),(.22,.24,.19),g);s.tube([H+V(0,.12,.02),H+V(0,.33,-.01)],[.15,.10],g)
 else:s.blob(H,(.25,.24,.21),g);s.limb(H,H+V(0,.22,-.06),.17,.12,g)
 F=legs(s,t,walk,[((h*.25,y,.56),(h*.33,y+.02,.32),(h*.33,y,0),(.22,.175,.165),ph,g) for h,y,ph in[(-1,.34,0),(1,.34,pi),(-1,-.46,pi),(1,-.46,0)]],g if kind!=2 else dk)
 if kind!=2:s.tube([(0,-.72,.56),(0,-.98,.42)],[.12,.05],g)
 def paint(v,n,c):
  q=np.clip(noise(v,8,2)*.8,-.12,.25)[:,None];c=c*(1-q);u=np.clip((-n[:,2]-.3)*4,0,1)[:,None]*(v[:,2:3]>.25)
  return c*(1-u)+(rgb('d9c58e') if kind==5 else rgb(dk))*u
 m.skin(s,paint,h=.025,kind=MATTE if kind==2 else SATIN);claws(m,F,.155,{2:'c9c0ae',4:'f3f0fb',5:'f0e6c8'}[kind],.09,.045)
 for h in(-1,1):
  if kind==2:
   for y,z,r,sd in[(.36,.56,.23,1),(-.46,.56,.24,2)]:m.rock((h*.32,y,z),r,g,sd+h,MATTE,(.8,1,1.05))
   for f in F:m.rock(V(f)+V(0,.02,.13),.20,'746a5e',int(f[1]*9)%50+3,MATTE,(1,1.1,.72))
   m.rock((h*.17,.72,.93+b),.115,'a2968a',7+h,MATTE,(1,1.3,.8))
  if kind==4:
   for j,(y,z,r) in enumerate([(.36,.52,.15),(-.44,.52,.16),(-.05,.66,.17),(.2,.80,.13),(-.5,.76,.13)]):
    p,n=s.at((h*.05,y,z),(h,.15,.15));opal(m,p,n,r,j+(h>0)*7)
    if j<2:
     p,n=s.at((h*.25,y,z-.22),(h*.8,.6,0));opal(m,p,n,r*.7,j+3)
  if kind==5:
   for y in(.36,-.44):p,n=s.at((h*.2,y,.52),(h,.2,.25));m.ball(p,(.17,.19,.06),'d9cfae',SATIN,8,n);m.ball(p+n*.035,(.12,.14,.05),'5a5644',SATIN,8,n);m.crystal(p-n*.02,n,.13,.092,'0e8a3f','4fe07a',4,GEM,.5,y)
  eye(m,s,H+V(0,.05,0),(h*.8,.62,.24),.062,{2:'ffc400',4:'35b7d8',5:'4fb7e8'}[kind],white={2:'ffd21e',4:'9ff0ff',5:'eafcff'}[kind],slit=True,tall=.9,lid={2:'746a5e',4:'8b84ac',5:'3d6329'}[kind])
  if kind==4:m.leaf(H+V(h*.15,-.06,.13),(h*.6,-.35,.8),.24,.085,'9d96bb','d6d0ec',(h*.1,1,.2),0,.4,.8)
  if kind==5:
   for i in range(4):m.crystal(H+V(h*(.06+.05*i),-.08-.02*i,.15-.03*i),(h*.25*i,-.75,.65),.22-.02*i,.055,'12934a','66e58c',5,GEM,.5,i)
 if kind==2:
  for i,(x,y,l,r) in enumerate([(0,.02,.62,.17),(.17,-.18,.40,.12),(-.17,-.16,.40,.12),(.12,.24,.34,.10),(-.13,.24,.34,.10),(0,-.40,.44,.13),(.2,-.46,.28,.09),(-.2,-.46,.28,.09)]):m.crystal((x,y,.90+b),(x*1.4,-.32,1),l,r,'4f9a12','d8f03a',5,GEM,.5,i)
  for i in range(7):m.rock((.26*sin(i*2.1),.30-.13*i,.92+b),.15,'7d7263',50+i,MATTE,(1,1,.7))
  m.crystal(H+V(.13,-.02,.16),(.4,-.2,1),.24,.07,'5aa516','e2f54a',5,GEM);grin(m,s,H+V(0,.12,-.04),(0,1,-.15),.10,.022,smile=-.12,tongue=None)
 if kind==4:
  for h,l,r,y in[(0,.62,.11,.36)]:
   m.loft([H+V(0,y+.05*q-.0+.16*sin(q*1.7),.02+l*q) for q in np.linspace(0,1,14)],[r*(1-q)**.7+.004 for q in np.linspace(0,1,14)],[mix('b9c9f2','fdf6ff',q) if int(q*13)%3 else 'e6a8d8' for q in np.linspace(0,1,14)],12,GEM)
  m.horn(H+V(0,.20,.13),(0,.25,1),.20,.06,'c9c2ea','ffffff',(0,.2,0),GEM)
  i=0
  for y,n_,z in[(.30,3,.90),(.08,3,.98),(-.16,3,1.0),(-.40,3,.94),(-.62,1,.82)]:
   if RIDE[0] and y in(.08,-.16):continue
   for x in np.linspace(-.24,.24,n_) if n_>1 else [0]:
    i+=1;m.crystal((x,y,z-.10-abs(x)*.45+b),(x*2.2,-.28,1),(.62 if abs(x)<.1 else .42)*(1-.35*abs(y+.1)),.19,OP[i%6],OP[(i+2)%6],6,GEM,.5,i)
  grin(m,s,H+V(0,.26,-.10),(h or .8,.5,-.1),.06,.02,smile=.2,tongue=None)
 if kind==5:
  sh=Skin(.04);sh.blob((0,-.10,.72+b),(.46,.62,.42),'5a5a46')
  def bands(v,n,c):
   e=v[:,2]-.72+.06*np.abs(((np.arctan2(v[:,0],v[:,1]+.1)*3.2)%2)-1)
   k=((e>.02)&(e<.10))|((e>.20)&(e<.26));q=((e>.10)&(e<.20));return np.where(k[:,None],rgb('d8c49c'),np.where(q[:,None],rgb('7a6a50'),np.where((e<=.02)[:,None],rgb('4a4637'),rgb('3f6a34'))))
  m.skin(sh,bands,h=.022,kind=SATIN,soft=.01)
  for i,(x,y,l,r) in enumerate([(0,.24,.42,.13),(0,-.04,.52,.15),(0,-.32,.46,.14),(0,-.56,.34,.11),(.25,.12,.32,.11),(-.25,.12,.32,.11),(.27,-.20,.34,.115),(-.27,-.20,.34,.115),(.22,-.48,.28,.09),(-.22,-.48,.28,.09)]):
   p,n=sh.at((0,-.1,.72),(x,y+.1,.42));m.crystal(p-n*.05,n+V(0,-.35,.25),l,r,'0f8a44','62e88e',5,GEM,.5,i)
  for i in range(16):
   a=2*pi*i/16;p,n=sh.at((0,-.1,.62),(sin(a),cos(a),0));m.horn(p-n*.04,n+V(0,0,-.25),.15,.075,'cdbb92','efe3c2',kind=SATIN,n=5,steps=3)
  grin(m,s,H+V(0,.18,-.05),(0,1,-.12),.085,.07,smile=.35)
 m.scale=1.06 if kind==4 else 1.08;m.sy=.86;m.cy=.02 if kind==4 else -.02;return m
OP=['5cc4f5','f277c4','ffd45e','74e8b4','a488fa','ff9d74']
def opal(m,p,n,r,sd):
 for i in range(3):
  a=sd+i*2.1;u=unit(np.cross(n,(.2,.4,.9)));w=np.cross(n,u);m.crystal(V(p)+(u*cos(a)+w*sin(a))*r*.38-n*.03,n+(u*cos(a)+w*sin(a))*.45,r*.95,r*.52,OP[(sd+i)%6],OP[(sd+i+3)%6],5,GEM,.4,sd+i)
def scorpion(t,walk=0):
 m=Model();c1,c2,tip='d99a48','a8692a','8a4d1c';b=.02*sin(t)
 for i in range(7):
  y=.34-.145*i;w=[.27,.31,.32,.30,.26,.21,.16][i];m.ball((0,y,.42+b),(w,.115,.17),c1 if i%2 else 'e6ae60',SATIN,20,(0,.35,1),(0,1,0))
 s=Skin(.04);H=V(0,.52,.46+b);s.blob(H,(.27,.22,.17),'e6ae60');s.blob(H+V(0,.12,-.04),(.17,.13,.11),'e6ae60');m.skin(s,h=.022,kind=SATIN)
 sw=.10*sin(t)
 for i in range(10):
  q=i/9;a=-1.35+q*4.15;R=.52;p=V(sw*q*1.4,-.70-.0+R*.62*-cos(a-.25)*1.0+.10,.95-cos(a+1.35-1.57+.25)*0+.0);p=V(sw*q*1.4,-.72-.44*sin(q*pi*1.12)+.52*q*q,.44+1.42*sin(q*pi*.56));m.ball(p,.185-.06*q,c1 if i%2 else 'e6ae60',SATIN,16);last=p
 m.horn(last+V(0,.06,.02),(0,1,-.28),.36,.10,c2,'5e2c10',(0,-.35,-.55),SATIN)
 for h in(-1,1):
  g=.05*sin(t+h)
  m.loft([H+V(h*.17,.05,-.03),H+V(h*.44,.14,.04+g),H+V(h*.56,.36,.02+g)],[.07,.075,.085],c1,10,SATIN)
  p=H+V(h*.55,.46,.02+g);m.ball(p,(.16,.21,.13),'e6ae60',SATIN,18,Z);op=.10+.06*sin(t*1)
  m.horn(p+V(h*.08,.10,.0),(h*.35,1,0),.48,.135,c1,c2,(-h*.75,-.12,0),SATIN,flat=.8);m.horn(p+V(-h*.07,.12,0),(-h*(.35-op),1,0),.38,.11,c1,c2,(h*.35,0,0),SATIN,flat=.8)
  for i in range(4):
   dy,dz=step(t,walk,pi*(i%2)+(pi if h>0 else 0),.10,.10);y=.26-.19*i;m.loft([(h*.22,y,.40),(h*.50,y+.02+dy*.5,.58+dz),(h*.68,y-.03+dy,.24+dz),(h*.76,y+dy,.02+dz)],[.05,.046,.036,.012],[c1,c1,c2,tip],9,SATIN)
  p,n=s.at(H,(h*.42,.8,.42));m.ball(p,(.05,.055,.035),'1a1216',SATIN,14,n);m.ball(p+n*.03+V(-.012,0,.016),.015,'ffffff',GLOW,8)
  m.horn(H+V(h*.06,.24,-.07),(h*-.1,1,-.5),.10,.032,c2,tip,(0,0,-.3),SATIN,8)
 m.scale=1.08;m.sy=.92;m.cy=.10;return m
def bird(t,walk=0,owl=False):
 m=Model();s=Skin(.05);b=.045*sin(t)
 if not owl:
  bl,cr,dk='6f93b4','fff1d8','4a6a8c';fl=sin(t);O=V(0,0,.10+b);P=lambda *a:O+V(*a)
  s.tube([P(0,-.42,.42),P(0,-.10,.58),P(0,.18,.74)],[.12,.22,.235],bl);H=P(0,.38,1.02);s.tube([P(0,.2,.78),H],[.19,.18],bl);s.blob(H,(.215,.235,.205),bl);m.neck(P(0,.26,.84),(0,.6,1),1.25)
  def paint(v,n,c):
   k=np.clip((n[:,1]*.8-n[:,2]*.75-.15)*5,0,1)*(v[:,2]<H[2]-.02)*(v[:,1]<.52);k=np.maximum(k,np.clip((-n[:,2]-.1)*4,0,1)*(v[:,2]<H[2]))[:,None];return c*(1-k)+rgb(cr)*k
  m.skin(s,paint,h=.023)
  for i,(x,l) in enumerate([(0,.42),(.09,.36),(-.09,.36),(.15,.28),(-.15,.28)]):m.leaf(H+V(x,-.05,.15-abs(x)*.3),(x*1.6,-1,.30),l,.07,bl,dk,(x*2,.3,1),.06,.3,.8,peak=.35)
  for h in(-1,1):
   sh=P(h*.17,.08,.82);up=.24+.42*fl;BK=unit((0,-.74,-.60));D=lambda a:unit((h*cos(a),-.30,sin(a)))
   arm=[sh,sh+D(up)*.36,sh+D(up)*.36+D(up+.22)*.40];m.loft(arm,[.085,.07,.04],bl,10)
   for i in range(9):
    q=i/8;o=arm[0]*(1-q*2)+arm[1]*q*2 if q<.5 else arm[1]*(2-2*q)+arm[2]*(2*q-1);d=unit(D(up+.22)*(.12+1.0*q)+BK*(1.05-.80*q));N=unit(np.cross(D(up+.1),BK)*h)
    N=N if N[2]>0 else -N
    m.leaf(o,d,.42+.30*q,.095,dk if i%2 else '5b80a4',cr,N,.03,.12,.8,peak=.7);m.leaf(o+N*.03,d,.25+.14*q,.085,bl,'8fb0cc',N,.03,.15,.88,peak=.6);m.leaf(o-N*.03,d,.38+.27*q,.095,'c9d6e0',cr,-N,.0,.05,.95,peak=.7)
   y=P(h*.10,-.16,.36);sw=.05*sin(t+1);s2=[y,y+V(0,.04+sw,-.17)];m.loft(s2,[.085,.05],bl,10);m.loft([s2[1],s2[1]+V(0,.02,-.09)],[.035,.035],'f0a51c',8,SATIN)
   for a in(-.6,0,.6,pi):
    q=s2[1]+V(0,.02,-.09);d=V(sin(a),cos(a),-.35);m.loft([q,q+d*.11],[.032,.027],'f0a51c',7,SATIN);m.horn(q+d*.11,d+V(0,0,-.6),.08,.024,'4a3326',None,(0,0,-.3),SATIN,6)
   eye(m,s,H,(h*.72,.70,.12),.062,'f0a416',white='ffd24a',tall=1,lid=dk)
  for i in range(7):a=(i-3)*.20;m.leaf(P(0,-.46,.40),(sin(a),-cos(a),-.18-.05*sin(t)),.62-.03*abs(i-3),.095,dk if i%2 else bl,cr if i in(0,6) else '86a6c4',(sin(a)*.4,.1,1),.05,.15,.8,peak=.7)
  m.horn(H+V(0,.19,.0),(0,1,-.10),.26,.095,'f7b52a','d98412',(0,-.12,-.55),SATIN);m.horn(H+V(0,.19,-.075),(0,1,-.45),.11,.05,'e09a1c',None,(0,0,0),SATIN)
  m.scale=.87;m.cy=-.06;m.sy=.95
 else:
  pu,lp,cr,dk='6d5590','9d85c2','f6e6d8','43315f';fl=max(0,sin(t))*(1 if walk else .12);O=V(0,0,(.10+.06*sin(t)) if walk else 0);P=lambda *a:O+V(*a);m.idle=.55
  s.tube([P(0,-.10,.38),P(0,0,.62+b*.3)],[.30,.32],pu);H=P(0,.06,1.10+b*.4);s.tube([P(0,.02,.75),H],[.28,.29],pu);s.blob(H,(.34,.29,.27),pu)
  def paint(v,n,c):
   k=np.clip((n[:,1]-.25)*4,0,1)*(np.abs(v[:,0])<.24)*(v[:,2]<H[2]-.18);f=np.zeros(len(v))
   for h in(-1,1):f=np.maximum(f,np.clip((.205-np.hypot(v[:,0]-h*.135,(v[:,2]-H[2]-.0)))*40,0,1)*(v[:,1]>.1))
   k=np.maximum(k,f*.0)[:,None];c=c*(1-k)+rgb(cr)*k;f=f[:,None];return c*(1-f)+rgb('b9a5d8')*f
  m.skin(s,paint,h=.023);m.neck(P(0,0,.85),(0,0,1),1.12)
  for r,z in enumerate((.88,.76,.64)):fur(m,s,[((0,.05,O[2]+z),(sin(a),cos(a),.1)) for a in np.linspace(-.85,.85,6-r%2)],.17,.075,cr,'ffe9cf',.7,rnd=r)
  for h in(-1,1):
   eye(m,s,H,(h*.48,.88,.05),.092,'9a4e1a',tall=1.1)
   p,n=s.at(H,(h*.86,.62,-.32));u=unit(Z-n*n[2]);m.decal(s,p,n,Z,sized(STAR5,.085),'ffc42e',SATIN,.02)
   for i in range(3):m.leaf(H+V(h*(.13+.07*i),.05-.03*i,.20-.055*i),(h*(.75+.2*i),-.25,.75-.25*i),.36-.05*i,.09,pu if i%2 else dk,lp,(-h*.2,.7,.5),.12,.3,.8)
   for r,(k,l) in enumerate([(4,.50),(5,.42),(4,.30)]):
    for i in range(k):
     q=i/(k-1);o=P(h*(.30+.025*r),.14-.32*q,.80-.03*r);d=unit((h*(.16+1.1*fl),-.55-.35*q,-1+.9*fl));m.leaf(o,d,l+.12*q,.095,[dk,pu,lp][r],['7a68c8','8b74d6','b9a2e0'][r],(h,.1-.3*q,.25),-.06,.18,.85,peak=.6)
   f=P(h*.13,.10,.07);dy=0;m.loft([P(h*.13,-.02,.30),P(h*.13,.06,.08)],[.15,.075],pu,12)
   for a in(-.5,0,.5):m.loft([f,f+V(sin(a)*.13,cos(a)*.17,-.045)],[.05,.036],'f3ac22',8,SATIN)
  for i,(x,l) in enumerate([(0,.30),(.05,.24),(-.05,.22)]):m.leaf(H+V(x,.03,.23),(x*4,-.35+.2*i,1),l,.065,'f7b428','ffd65a',(0,1,.3),.2,.3,.8)
  for i in range(5):a=(i-2)*.24;m.leaf(P(0,-.32,.40),(sin(a),-cos(a),-.35),.50,.10,dk if i%2 else pu,'8b74d6',(0,.3,1),.05,.2,.8,peak=.65)
  p,n=s.at(H,(0,1,-.10));m.horn(p-n*.02,(0,1,-.35),.13,.05,'ffbf2e','e8930f',(0,-.2,-.5),SATIN);p,n=s.at(H,(0,1,-.34));m.decal(s,p,n,Z,mouth(.045,.05,.4),'7c1f2b')
  m.scale=1.22
 return m
def sheep(t,walk=0):
 m=Model();b=.015*sin(t);w=Skin(.012);C=V(0,-.10,.66+b);wh='f4eefb'
 for i in range(46):
  e=asin(1-2*(i+.5)/46);a=i*2.39996;w.blob(C+V(sin(a)*cos(e)*.37,cos(a)*cos(e)*.47,sin(e)*.36),.165+.025*sin(i*3),wh)
 w.blob(C,(.38,.46,.34),wh)
 m.skin(w,lambda v,n,c:c*(.80+.20*np.clip(w.d(v+n*.05)[:,None]/.05,0,1))*np.array([1,1-.05,1]),h=.024)
 s=Skin(.04);H=V(0,.50,.80+b);dk='5b3f66';s.blob(H,(.215,.22,.21),dk);s.blob(H+V(0,.12,-.08),(.14,.13,.11),dk);m.neck((0,.32,.75),(0,1,.1),1.22)
 legs(s,t,walk,[((h*.18,y,.42),(h*.20,y,.24),(h*.20,y,0),(.09,.08,.082),ph,dk) for h,y,ph in[(-1,.18,0),(1,.18,pi),(-1,-.38,pi),(1,-.38,0)]],'4a3154')
 m.skin(s,h=.022,kind=MATTE)
 for h in(-1,1):
  eye(m,s,H,(h*.55,.82,.10),.066,'c86a2a',tall=1.2);m.leaf(H+V(h*.17,-.02,.04),(h,-.12,-.32+.08*sin(t)),.31,.10,dk,'7a5a86',(0,.6,.8),-.12,.4,.95,peak=.55);p,n=s.at(H,(h*.8,.6,-.22));m.decal(s,p,n,Z,oval(.045,.03),'d97a92')
 grin(m,s,H+V(0,.08,-.07),(0,1,-.14),.062,.065,smile=.5)
 q=Skin(.02)
 for i in range(11):a=i*2.4;r=.15*sqrt((i+.5)/11);q.blob(H+V(sin(a)*r,-.05+cos(a)*r*.8,.21-r*.3),.10,wh)
 m.skin(q,h=.022)
 for x,y,z,r in[(.42,-.05,1.28,.095),(-.46,.12,1.22,.09)]:m.ball((x,y,z+.05*sin(t+x*4)),r,wh)
 m.scale=1.22;m.cy=.06;m.sy=.92;return m
def snowseal(t,walk=0,ice=False):
 m=Model();s=Skin(.055);c='eaf2fc' if not ice else 'cfe4f7';sh='b9d2ee';b=.014*sin(t);sw=.12*sin(t)
 s.tube([(0,.18,.34),(0,-.18,.28),(sw*.5,-.55,.20),(sw,-.85,.24),(sw*1.3,-1.04,.42)],[.33,.31,.22,.13,.075],c);H=V(0,.36,.74+b);s.tube([(0,.2,.45),H],[.31,.28],c);s.blob(H,(.31,.29,.28),c);m.neck((0,.26,.55),(0,.3,1),1.16)
 for h in(-1,1):s.blob(H+V(h*.055,.255,-.07),(.075,.06,.055),'ffffff')
 fx=.10*sin(t) if walk else 0
 def paint(v,n,q):k=np.clip((-n[:,2]+.1)*.7+(.35-v[:,2])*.5,0,.8)[:,None];return q*(1-k)+rgb(sh)*k
 m.skin(s,paint,h=.024,kind=SATIN)
 for h in(-1,1):
  m.leaf((h*.24,.26,.28),(h*.85,.35+fx*h*2,-.42),.48,.14,c,'d3e4f6',(h*.2,-.3,1),-.10,.2,.96,peak=.6)
  m.leaf((h*.22,-.20,.22),(h*.9,-.35,-.25),.24,.09,c,'c5daf0',(0,0,1),0,.2,.96)
  m.leaf((sw*1.3+h*.02,-1.05,.42),(h*.75,-.45,.70),.36,.13,c,'b7d0ec',(0,.7,.7),.1,.25,.95,peak=.6)
  eye(m,s,H,(h*.52,.84,.08),.078,'3a78d0',tall=1.2);p,n=s.at(H,(h*.76,.66,-.16));m.decal(s,p,n,Z,oval(.066,.044),'f7a8b8')
  p,n=s.at((0,-.05,.30),(h,.1,.32))
  if not ice:snowflake(m,p+n*.012,(0,1,0),np.cross(n,(0,1,0)),.105,'7db4e6')
  else:
   for j,(y,z,r) in enumerate([(.0,.32,.07),(-.26,.30,.055),(-.48,.24,.045)]):p,n=s.at((0,y,z),(h,0,.35));m.crystal(p-n*.03,n,.09,r,'4b9be0','b6e6ff',4,GEM,.4,j)
 p,n=s.at(H+V(0,.2,-.045),(0,1,.3));m.ball(p,(.034,.024,.02),'33404f',SATIN,10,n);grin(m,s,H+V(0,.16,-.09),(0,1,-.14),.075,.085,smile=.5)
 if not ice:snowflake(m,H+V(0,-.02,.42),(1,0,0),(0,-.15,1),.185,'a9d4f4');m.ball(H+V(0,0,.27),(.10,.09,.05),'ffffff')
 else:
  for i,(x,y,l,q) in enumerate([(0,-.02,.46,0),(.12,.0,.34,.45),(-.12,.0,.34,-.45),(0,-.15,.36,0)]):m.crystal(H+V(x,y,.22),(q,-.35,1),l,.082,'5aa6e6','cdf0ff',6,GEM,.55,i)
  for i,(y,l) in enumerate([(-.02,.30),(-.20,.34),(-.38,.32),(-.56,.26)]):
   if RIDE[0] and y>-.3:continue
   z=s.march([[sw*(max(0,-y-.2)),y,1.0]],(0,0,-1))[0][2];m.crystal((sw*max(0,-y-.2),y,z-.05),(0,-.4,1),l,.075,'5aa6e6','cdf0ff',6,GEM,.55,i)
  for h in(-1,1):m.crystal((sw*1.3,-1.05,.44),(h*.55,-.5,.8),.30,.065,'5aa6e6','cdf0ff',6,GEM)
 m.scale=1.26;m.sy=.90;m.cy=-.22;return m
def penguin(t,walk=0):
 m=Model();s=Skin(.045);nv,wh='2c4270','f3f8ff';b=.012*sin(t);m.idle=.55;ro=.09*sin(t) if walk else 0
 s.blob((0,-.02,.50),(.47,.41,.45),nv);H=V(ro*.6,.02,1.02+b);s.blob(H,(.33,.31,.29),nv);s.limb((0,-.3,.24),(0,-.46,.17),.12,.05,nv)
 def paint(v,n,c):
  k=np.clip((n[:,1]-.12)*5,0,1)*np.clip((.36-np.abs(v[:,0])*1.0)*30,0,1)*(v[:,2]<.86)
  for h in(-1,1):k=np.maximum(k,np.clip((.155-np.hypot(v[:,0]-ro*.6-h*.115,(v[:,2]-H[2]+.03)*.92))*50,0,1)*(v[:,1]>.05))
  return c*(1-k[:,None])+rgb(wh)*k[:,None]
 m.skin(s,paint,h=.021,kind=SATIN)
 for h in(-1,1):
  dy,dz=step(t,walk,0 if h>0 else pi,.12,.09)
  m.ball((h*.17,.14+dy,.05+dz),(.135,.20,.055),'f2a01c',SATIN,18,Z)
  for x in(-.075,0,.075):m.ball((h*.17+x,.31+dy-abs(x)*.5,.05+dz),(.05,.06,.048),'f7b02c',SATIN,10,Z)
  a=.18*sin(t+h);m.leaf((h*.40,.0,.74),(h*(.62+a*.5),-.12,-.80),.52,.15,nv,'22345c',(h,.3,.35),-.14,.15,.95,peak=.5)
  eye(m,s,H,(h*.40,.92,.02),.066,'2f62b8',tall=1.15);p,n=s.at(H,(h*.72,.70,-.28));m.decal(s,p,n,Z,oval(.055,.036),'f7a6b0')
 p,n=s.at(H,(0,1,-.10));m.ball(p+n*.02,(.095,.045,.12),'ffb52b',SATIN,16,(0,1,-.12),Z);m.ball(p+n*.01+V(0,0,-.055),(.06,.03,.08),'e4881a',SATIN,14,(0,1,-.3),Z)
 q=Skin(.03)
 for i in range(15):a=2*pi*i/15;q.blob(H+V(sin(a)*.285,cos(a)*.265-.03,.17+.02*sin(i*2.2)),.08,'eef7ff')
 q.blob(H+V(0,-.03,.20),(.29,.27,.15),'f5fbff');m.skin(q,lambda v,n,c:c*(1-.12*np.clip(-n[:,2:3],0,1)),h=.024)
 snowflake(m,H+V(0,0,.50),(1,0,0),(0,-.1,1),.175,'b5dcf7');m.loft([H+V(0,0,.30),H+V(0,0,.40)],[.03,.03],'b5dcf7',8)
 m.scale=1.18;return m
def hedgehog(t,walk=0,big=False):
 m=Model();s=Skin(.05);ye,cr,nv='f0b428','ffefc6','2443b4' if big else '3f4590';b=.012*sin(t);O=V(0,-.12,.50+b)
 s.blob(O,(.33,.46,.31),ye);H=V(0,.36,.54+b);s.blob(H,(.25,.25,.225),ye);s.tube([H+V(0,.10,-.05),H+V(0,.35,-.07)],[.16,.065],[ye,cr if not big else ye]);m.neck((0,.20,.5),(0,1,.1),1.22)
 legs(s,t,walk,[((h*.17,y,.30),(h*.19,y,.18),(h*.19,y+.02,0),(.11,.09,.078),ph,ye) for h,y,ph in[(-1,.18,0),(1,.18,pi),(-1,-.36,pi),(1,-.36,0)]],ye)
 m.skin(s,h=.023,kind=SATIN)
 k=0
 for i in range(92):
  e=asin(1-2*(i+.5)/92);a=i*2.39996;d=V(sin(a)*cos(e),cos(a)*cos(e),sin(e))
  if d[2]<-.02 or d[1]>.62-.25*d[2]*0:continue
  if d[1]>.45 and d[2]<.45:continue
  k+=1;p,n=s.at(O+V(0,.03,.03),d);yl=not big and k%4==0;q=V(n)+V(0,-.95,.25)
  m.crystal(p-n*.05,q,(.50 if d[1]<.4 else .36)*(1+.12*sin(i*1.9)),.105,'f0a010' if yl else nv,'ffe05a' if yl else ('5f86e8' if big else '7f88d8'),4,SATIN,.35,i)
 for h in(-1,1):
  eye(m,s,H,(h*.62,.76,.16),.070,'3a62b8' if big else '4a4a7a',tall=1.2);p,n=s.at(H,(h*.86,.50,-.16));m.decal(s,p,n,Z,oval(.055,.038),'f4835a')
  if big:m.leaf(H+V(h*.14,-.04,.17),(h*.65,-.3,.8),.24,.09,ye,'ffd45a',(h*.1,1,.2),0,.4,.9)
  else:m.ball(H+V(h*.17,-.04,.17),(.075,.075,.035),ye,SATIN,14,(h*.4,.8,.3));m.ball(H+V(h*.172,-.02,.175),(.045,.045,.03),'f3a07a',MATTE,12,(h*.4,.8,.3))
  grin(m,s,H+V(0,.18,-.09),(h*.8,.6,-.05),.07,.05,smile=.6)
 p,_=s.at(H+V(0,.2,-.05),(0,1,.1));m.ball(p,(.04,.036,.036),'1b1622',SATIN,12)
 if big:
  for i,(x,y,z,r) in enumerate([(0,-.20,1.42,.15),(.36,-.10,1.24,.12),(-.36,-.14,1.22,.12),(.46,-.42,.98,.10),(-.46,-.45,.98,.10)]):m.neck_=0;plate(m,(x,y,z+.03*sin(t+i)),(1,0,0),(0,-.2,1),sized(STAR,r*(1+.12*sin(t*1+i*2))),.028,'ffd034',GLOW,'f2a51a')
  plate(m,(0,-.74,.42+b),(0,-.8,.35),(0,-.35,.8),sized([(x,-y) for x,y in BOLT],.52),.05,'ffc31f',SATIN,'d98c0d')
 m.scale=1.20;m.sy=.90;m.cy=-.02;return m
def storm(t,walk=0):
 m=Model();b=.045*sin(t);C=V(0,0,.92+b);c='625d86';m.idle=.40;s=Skin(.011)
 s.blob(C,(.46,.30,.30),c)
 for x,y,z,r in[(-.46,0,-.05,.20),(.46,0,-.05,.20),(-.33,.05,.17,.21),(.33,.05,.17,.21),(-.13,.02,.33,.22),(.15,0,.32,.21),(0,-.05,.42,.16),(-.56,0,.06,.13),(.58,-.02,.08,.13),(-.28,.10,-.20,.19),(.28,.10,-.20,.19),(0,.12,-.22,.19),(-.22,-.24,.10,.24),(.22,-.24,.10,.24),(0,-.28,.22,.24),(0,-.22,-.15,.22),(0,.20,.0,.22),(-.18,.16,.20,.17),(.18,.16,.20,.17),(-.62,.0,-.12,.10),(.64,0,-.1,.10)]:s.blob(C+V(x,y,z+.012*sin(t+x*7)),r,c)
 m.skin(s,lambda v,n,q:q*(.72+.42*np.clip((v[:,2:3]-C[2]+.35)/.8,0,1))*(.75+.25*np.clip(s.d(v+n*.06)[:,None]/.06,0,1)),h=.024,kind=MATTE)
 for h in(-1,1):
  p,n=s.at(C+V(h*.15,0,.03),(0,1,0));X=V(1,0,0)
  m.ball(p,(.098,.085,.04),'241b33',SATIN,18,n,Z);m.ball(p+n*.015,(.082,.07,.036),'ffc21a',GLOW,18,n,Z);m.ball(p+n*.035+V(-h*.012,0,0),(.03,.048,.03),'1b1426',SATIN,12,n,Z)
  m.loft([p+n*.045+V(h*.12,0,.105),p+n*.055+V(-h*.02,0,.07),p+n*.05+V(-h*.10,0,.018)],[.028,.036,.02],'4e4872',10)
  plate(m,(h*.24,.02,.38+b*.6),(1,0,0),(0,0,1),sized([(x*h,y) for x,y in BOLT],.50),.045,'ffc31f',GLOW,'e08d10')
  m.ball(C+V(h*.78,0,.26 if h>0 else -.28)+V(0,0,.03*sin(t*1+h)),.075,c);m.ball(C+V(h*.70,-.05,.42 if h>0 else -.42),.04,c)
 grin(m,s,C+V(0,0,-.11),(0,1,0),.085,.085,smile=.35)
 m.horn(s.at(C+V(-.04,0,-.10),(0,1,0))[0]+V(0,.012,.02),(0,0,-1),.045,.02,'ffffff',n=6,steps=4)
 m.scale=1.22;return m
def pig(t,walk=0):
 m=Model();s=Skin(.05);pk,dp,hf='ee8f78','d96a58','5a2c28';b=.012*sin(t)
 s.tube([(0,-.42,.58),(0,-.05,.60+b),(0,.22,.62+b)],[.32,.35,.31],pk);H=V(0,.48,.78+b);s.blob(H,(.29,.27,.26),pk);s.limb(H,H+V(0,.27,-.06),.17,.135,pk);m.neck((0,.28,.70),(0,1,.3),1.18)
 F=legs(s,t,walk,[((h*.19,y,.42),(h*.21,y,.26),(h*.21,y+.01,0),(.15,.115,.10),ph,pk) for h,y,ph in[(-1,.20,0),(1,.20,pi),(-1,-.42,pi),(1,-.42,0)]],pk)
 def paint(v,n,c):
  k=np.clip((.13-v[:,2]+np.min([np.zeros(len(v))],0))*40,0,1)[:,None];u=np.clip(noise(v,3.5,1)*.5,0,.35)[:,None];c=c*(1-u)+rgb('ffb18f')*u;return c*(1-k)+rgb(hf)*k
 m.skin(s,paint,h=.022,kind=SATIN)
 p,n=s.at(H+V(0,.15,-.05),(0,1,-.03));m.ball(p,(.145,.115,.05),'f7a48e',SATIN,22,n,Z)
 for h in(-1,1):
  m.ball(p+n*.04+V(h*.05,0,.0),(.026,.038,.016),'7a2f2c',MATTE,12,n,Z);eye(m,s,H,(h*.62,.74,.18),.066,'5a2a22',tall=1.25)
  N=V(h*.25,1,.1);m.leaf(H+V(h*.16,-.02,.18),(h*.66,.02+.05*sin(t),.72),.36,.15,pk,'e07f6a',N,.14,.45,1,peak=.38);m.leaf(H+V(h*.17,.012,.20),(h*.66,.02+.05*sin(t),.72),.27,.10,dp,'c95a4e',N,.14,.42,1,peak=.38)
  p2,n2=s.at(H,(h*.85,.48,-.2));m.decal(s,p2,n2,Z,oval(.055,.038),'f26a5c')
 grin(m,s,H+V(0,.12,-.14),(0,1,-.35),.075,.05,smile=.5)
 for i,(y,l,r) in enumerate([(.16,.36,.10),(-.06,.52,.145),(-.30,.44,.125)]):m.flame((0,y,.88+b),l,r,t+i*1.3,(0,-.25,0),i)
 m.loft([(.085*sin(q*9),-.74-.12*q,.68+.10*cos(q*9)+.05*q) for q in np.linspace(0,1,24)],[.042-.02*q for q in np.linspace(0,1,24)],pk,9,SATIN)
 m.scale=1.22;m.sy=.90;m.cy=-.02;return m
def frog(t,walk=0):
 m=Model();s=Skin(.05);g,cr,dg='4f9a4c','f8e6b8','2f6e3a';b=.018*sin(t);m.idle=.55;hop=.07*max(0,sin(t)) if walk else 0
 s.blob((0,-.05,.44+b),(.42,.40,.38),g);H=V(0,.08,.78+b);s.blob(H,(.42,.34,.27),g)
 for h in(-1,1):
  s.blob(H+V(h*.22,.12,.20),(.135,.13,.13),g);s.blob((h*.40,-.16,.28),(.17,.29,.24),g,yaw=-h*.3);s.limb((h*.44,.02,.12),(h*.46,.24,.05),.09,.075,g)
  s.tube([(h*.28,.20,.48),(h*.34,.33,.24),(h*.28,.42,.06)],[.10,.08,.07],g)
  for i in(-1,0,1):s.limb((h*.28,.42,.05),(h*.28+i*.10,.54-abs(i)*.03,.035),.045,.048,g);s.limb((h*.47,.24,.05),(h*.48+i*.11,.40-abs(i)*.03,.035),.045,.05,g)
 def paint(v,n,c):
  k=np.clip((n[:,1]-.30)*5,0,1)*np.clip((.29-np.abs(v[:,0]))*14,0,1)*(v[:,2]<.70)*(v[:,2]>.10)
  k=np.maximum(k,np.clip((-n[:,2]-.55)*5,0,1)*(v[:,2]>.3))[:,None];return c*(1-k)+rgb(cr)*k
 m.skin(s,paint,h=.023,kind=SATIN)
 for h in(-1,1):
  eye(m,s,H+V(h*.22,.12,.20),(h*.22,1,.15),.098,'e79a1e',tall=1.05)
  for i,(x,y,z,r) in enumerate([(.7,.4,-.25,.045),(.9,.1,.1,.055),(.75,-.4,.2,.06),(.5,-.8,.1,.055)]):p,n=s.at(H+V(0,-.05,-.12),(h*x,y,z));m.decal(s,p,n,Z,oval(r,r*.85,16),'9fce5a' if i%2 else dg)
  p,n=s.at((h*.40,-.16,.28),(h,.3,.35));m.decal(s,p,n,Z,oval(.06,.05,16),'9fce5a')
 grin(m,s,H,(0,1,-.16),.155,.13,smile=.32)
 # lily pad hat with lotus
 L_=H+V(0,-.12,.45);ax=unit((.06,-.12,1));a=unit(V(1,0,0)-ax*ax[0]);q=np.cross(ax,a);R=.50;v=[L_];cc=[rgb('4e8f34')];n_=40
 for r_ in(.33,.66,.95,1.04):
  for j in range(n_+1):g_=pi/2*3+.22+(2*pi-.44)*j/n_;v.append(L_+(a*cos(g_)+q*sin(g_))*R*r_+ax*(.05*r_*r_+.02*sin(g_*4)*r_+(-.05 if r_>1 else 0)));cc.append(mix('66a83e','a9d45a',r_**2) if j%5 else rgb('c3e07a'))
 f=[(0,1+j,2+j,2+j) for j in range(n_)]+[(1+i*(n_+1)+j,1+(i+1)*(n_+1)+j,2+(i+1)*(n_+1)+j,2+i*(n_+1)+j) for i in range(3) for j in range(n_)];m.mesh(v,f,np.array(cc),SATIN);m.mesh(np.array(v)-ax*.03,f,'3f7a30',SATIN)
 o=L_+a*.17+ax*.03
 for r,(k,l,e) in enumerate([(9,.25,.45),(8,.23,1.1),(5,.19,2.4)]):
  for i in range(k):g_=2*pi*(i+.5*(r%2))/k;d=a*cos(g_)+q*sin(g_);m.leaf(o+d*.03,d+ax*e,l,.075,'ffe3ee','ef86b0',ax-d*.6,.12,.35,.97,peak=.55)
 m.ball(o+ax*.06,.05,'ffd04a');m.ball(L_-a*.20+ax*.06,(.055,.055,.045),'8fdcff',GEM,14,ax)
 m.scale=1.28;m.lift=hop;return m
def beetle(t,walk=0):
 m=Model();nv,go='232b74','e8a227';b=.012*sin(t);s=Skin(.03)
 s.blob((0,-.24,.56+b),(.43,.54,.40),nv);s.blob((0,.24,.52+b),(.31,.21,.27),nv);H=V(0,.48,.48+b);s.blob(H,(.22,.19,.18),nv);m.neck((0,.36,.5),(0,1,0),1.15)
 def paint(v,n,c):
  seam=(np.abs(v[:,0])<.018)&(v[:,2]>.6)&(v[:,1]<.04);rim=np.abs((v[:,2]-b-.42)-.05*np.sin(v[:,1]*7))<.030
  rim=(rim&(v[:,1]<.16)&(np.abs(v[:,0])+.0*v[:,1]>.12))|((np.abs(v[:,1]-.10-.12*np.cos(v[:,0]*5)+.05)<.030)&(v[:,2]>.5));sw=(np.abs(np.hypot(np.abs(v[:,0])-.30,(v[:,1]+.45)*.8)-.085)<.017)&(v[:,2]>.55)
  c=np.where(seam[:,None],rgb('10143f'),c);return np.where((rim|sw)[:,None],rgb(go),c)
 m.skin(s,paint,h=.018,kind=SATIN,soft=.01)
 p,n=s.at((0,-.12,.6),(0,.12,1));m.ball(p,(.12,.13,.03),go,METAL,20,n);m.crystal(p-n*.02,n,.15,.095,'2f7fe0','a8e6ff',6,GEM,.45)
 pts=[H+V(0,.06,.10),H+V(0,.24,.30),H+V(0,.33,.60),H+V(0,.24,.90),H+V(0,.02,1.14)];m.loft(pts,[(.13,.10),(.12,.095),(.105,.085),(.075,.06),.008],[go,'f4b636','f9c64a','f4b636','fbdc7a'],14,METAL,normal=(0,1,0))
 m.horn(H+V(0,.26,.34),(0,1,.35),.26,.055,go,'fbdc7a',(0,-.1,.6),METAL)
 for h in(-1,1):
  eye(m,s,H,(h*.80,.62,.10),.062,'d4252a',white='ff5a4a',tall=1,lid=nv);m.horn(H+V(h*.07,.16,-.09),(-h*.1,1,-.5),.12,.032,'f3e6c8',None,(0,0,-.2),SATIN,8)
  for i,y in enumerate((.26,-.08,-.42)):
   dy,dz=step(t,walk,pi*(i%2)+(pi if h>0 else 0),.12,.10);q=V(h*.27,y,.40);k=V(h*.52,y+(.10-.10*i)+dy*.5,.44+dz);f=V(h*.58,y+(.17-.17*i)+dy,.04+dz)
   m.loft([q,k],[.085,.075],nv,10,SATIN);m.ball(k,.085,go,METAL,12);m.loft([k,f+V(0,0,.13)],[.078,.06],nv,10,SATIN);m.horn(f+V(0,0,.16),(h*.12,.1,-1),.18,.062,go,'f6cf6a',(0,0,0),METAL,8)
 m.scale=1.12;m.sy=.90;m.cy=.02;return m
def basalt(t,walk=0):
 """Basaltir"""
 m=Model();b=.015*sin(t);k='8a7d72';m.idle=.45
 m.rock((0,0,.52+b),.52,k,3,MATTE,(1.02,.86,.84),60,.90);m.rock((0,.05,.40+b),.50,'857868',8,MATTE,(1.05,.88,.70),60,.92)
 for h in(-1,1):
  dy,dz=step(t,walk,0 if h>0 else pi,.12,.08);m.rock((h*.52,.12+dy,.24+dz),.27,'968a7e',12+h,MATTE,(.85,1,1),50,.9);m.rock((h*.42,-.30-dy,.20+dz*.5),.23,'776b60',22+h,MATTE,(1,1,.95),50,.9);m.rock((h*.22,.38-dy*.5,.12),.16,'9a8e82',32+h,MATTE,(1.1,1,.75),40,.9)
  p=V(h*.19,.475,.56+b);m.ball(p-V(0,.02,0),(.095,.105,.05),'2b211c',MATTE,18,(h*.15,1,.05),Z);m.ball(p+V(0,.012,0),(.072,.082,.04),'ffc81a',GLOW,18,(h*.15,1,.05),Z);m.ball(p+V(-h*.008,.045,0),(.028,.058,.02),'231512',SATIN,12,(0,1,0),Z)
  m.loft([p+V(h*.12,.0,.15),p+V(-h*.09,.05,.085)],[.036,.042],'6d6157',8)
 m.loft([(-.09,.50,.34+b),(0,.515,.335+b),(.09,.50,.34+b)],[.015]*3,'3a2d28',7)
 s=Skin(.05);s.blob((0,-.02,.90+b),(.42,.36,.10),'5e8c1e')
 for i in range(9):a=2*pi*i/9;s.limb((sin(a)*.34,cos(a)*.29,.88+b),(sin(a)*.44,cos(a)*.385,.72+.06*sin(i*2.3)+b),.085,.05,'5e8c1e')
 m.skin(s,lambda v,n,c:c*(1+.3*noise(v,16)[:,None]),h=.026)
 for i in range(30):a=i*2.4;r=.38*sqrt((i+.5)/30);m.leaf((sin(a)*r,cos(a)*r*.85,.95+b),(sin(a)*.8,cos(a)*.8,.7),.16,.05,'6f9c24','b9d84a',(0,0,1),0,.2,.8,steps=6)
 for i,(x,y,l,r,d) in enumerate([(0,-.02,.42,.125,0),(.15,-.05,.26,.08,.5),(-.14,.02,.24,.08,-.5)]):m.crystal((x,y,.92+b),(d,-.1,1),l,r,'5fa616','d3f04e',5,GEM,.5,i)
 m.scale=1.36;return m
def babyturtle(t,walk=0):
 """Jadeos"""
 m=Model();s=Skin(.05);g,cr='6fae58','f4e7bc';b=.012*sin(t)
 s.blob((0,-.10,.36),(.30,.38,.18),g);H=V(0,.44,.68+b);s.limb((0,.18,.42),H,.17,.17,g);s.blob(H,(.27,.27,.235),g);s.blob(H+V(0,.17,-.06),(.17,.15,.13),g);m.neck((0,.30,.52),(0,.6,1),1.25)
 legs(s,t,walk,[((h*.24,y,.32),(h*.32,y+q,.20),(h*.36,y+q*1.6,0),(.13,.11,.10),ph,g) for h,y,q,ph in[(-1,.20,.06,0),(1,.20,.06,pi),(-1,-.36,-.05,pi),(1,-.36,-.05,0)]],g);s.limb((0,-.44,.30),(0,-.66,.24),.08,.025,g)
 def paint(v,n,c):
  k=np.clip((-n[:,2]-.05)*4,0,1)*(v[:,1]>.12)*(v[:,2]>.2);k=np.maximum(k,np.clip((n[:,1]-.5)*4,0,1)*(v[:,2]<H[2]-.12)*(v[:,2]>.2)*(np.abs(v[:,0])<.2))[:,None];q=np.clip(noise(v,9,2)-.35,0,.5)[:,None];c=c*(1-q)+rgb('3f8a3c')*q;return c*(1-k)+rgb(cr)*k
 m.skin(s,paint,h=.023,kind=SATIN)
 sh=Skin(.03);sh.blob((0,-.14,.50+b),(.40,.46,.31),'4c4a55')
 def bands(v,n,c):e=v[:,2]-.50-b;return np.where((e<.03)[:,None],rgb('6a8f3e'),np.where((e<.075)[:,None],rgb('c9d08a'),c))
 m.skin(sh,bands,h=.021,kind=SATIN,soft=.01)
 for i,(x,y,l,r,k) in enumerate([(0,-.05,.34,.15,1),(.20,.02,.26,.12,0),(-.20,.02,.26,.12,0),(.22,-.28,.26,.12,1),(-.22,-.28,.26,.12,1),(0,-.36,.30,.135,0),(.0,.18,.20,.10,0)]):
  p,n=sh.at((0,-.14,.50),(x,y+.14,.34));m.crystal(p-n*.06,n+V(0,-.2,.1),l,r,'11934a' if k else '3c3b49','6cec95' if k else '8c8ba0',6,GEM,.5,i)
 for h in(-1,1):eye(m,s,H,(h*.58,.80,.12),.076,'3f8f3a',tall=1.2);p,n=s.at(H,(h*.82,.58,-.18));m.decal(s,p,n,Z,oval(.05,.034),'e99a6a')
 grin(m,s,H+V(0,.12,-.08),(0,1,-.12),.085,.09,smile=.5)
 m.crystal(H+V(0,.02,.20),(0,-.42,1),.46,.13,'119a4c','7df0a2',6,GEM,.45,2);m.crystal(H+V(.09,-.04,.18),(.5,-.5,.8),.22,.07,'119a4c','7df0a2',5,GEM)
 m.scale=1.26;m.sy=.92;m.cy=-.02;return m
C={'mx1747':lambda t,w=0:beast(t,w,2),'mx0319':scorpion,'mx0975':lambda t,w=0:beast(t,w,4),'mx1705':lambda t,w=0:beast(t,w,5),'sturmfalke':lambda t,w=0:bird(t,w),'daemmerflaum':lambda t,w=0:bird(t,w,True),'wolkenschaf':sheep,
 'flockenrobbe':lambda t,w=0:snowseal(t,w),'gletscherrobbe':lambda t,w=0:snowseal(t,w,True),'pingeis':penguin,'zitterigel':lambda t,w=0:hedgehog(t,w),'donnerigel':lambda t,w=0:hedgehog(t,w,True),'sturmling':storm,'glutferkel':pig,'teichkroet':frog,'hornkaefer':beetle,'mx1746':basalt,'mx1704':babyturtle}
ALL={**A_,**B,**C};A=C
