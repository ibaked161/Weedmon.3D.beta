from modelle_a import *
def bee(t,walk=0,queen=False):
 m=Model();s=Skin(.05);ye,br,cr='f0b01e','4a2416','fff0cf';b=.05*sin(t);O=V(0,0,.30+b)
 P=lambda *a:O+V(*a)
 s.tube([P(0,.30,.56),P(0,.02,.42),P(0,-.34,.36),P(0,-.66,.24),P(0,-.90,.10)],[.20,.25,.31,.25,.06],ye)
 def paint(v,n,c):
  q=-(v[:,1])*.93-(v[:,2]-O[2])*.33;k=np.clip(sin_(q*17.5-1.25)*7+.5,0,1)*(v[:,1]<-.12);k=np.maximum(k,np.clip((q-.76)*30,0,1))[:,None];return c*(1-k)+rgb(br)*k
 m.skin(s,paint,h=.023,kind=SATIN);m.horn(P(0,-.90,.10),(0,-1,-.45),.13,.045,br)
 h2=Skin(.05);H=P(0,.36,.62);m.neck(P(0,.16,.5),(0,1,.4),1.12);m.scale=1.22;m.sy=.88;m.cy=-.16
 h2.blob(H,(.31,.27,.285),ye);m.skin(h2,h=.024)
 for r,(rad,z) in enumerate([(.30,0),(.27,.05)]):
  for i in range(17):
   a=2*pi*i/17+r*.18;d=V(sin(a),.05,cos(a));o=P(0,.17-.07*r,.50)+d*rad*.75;m.leaf(o,d+V(0,.45-.35*r,0),.23,.085,cr,'ffe2a8',(0,1,.1),-.15,.3,.98,peak=.4,steps=7)
 for h in(-1,1):
  eye(m,h2,H,(h*.47,.86,.10),.078,'6a3414',tall=1.25);p,n=h2.at(H,(h*.75,.75,-.24));m.decal(h2,p,n,Z,oval(.05,.032),'f48a4a')
  a=[H+V(h*.10,.03,.24),H+V(h*.15,.09,.42),H+V(h*.24,.17,.53+.02*sin(t+h))];m.loft(a,[.026,.022,.02],br,8);m.ball(a[-1],.082,'f7ae1a',SATIN,16)
  for i in range(3):
   y=.10-.23*i;q=.05*sin(t+i*2+h);m.loft([P(h*.17,y,.22),P(h*.27,y+.05,.06+q),P(h*.25,y+.09,-.06+q)],[.06,.052,.045],br,10,SATIN);m.ball(P(h*.25,y+.10,-.07+q),.052,br,SATIN,10)
  f=.38*sin(t*1+.4)
  for i,(d,l,w) in enumerate([((h*.62,-.42,.86+f*.5),.80,.20),((h*.86,-.66,.34+f*.35),.60,.16)]):
   e=P(h*.13,-.12-.10*i,.66);wing(m,e,d,l,w,'fff3dd','e9c9a0' if not queen else 'f0b98a',(h*-.35,.85,.42))
 p,n=h2.at(H,(0,1,-.20));grin(m,h2,H,(0,1,-.25),.075,.085,smile=.5)
 if queen:
  crown(m,H+V(0,-.02,.25),.155,'e23b3b')
  # honey coloured cape with a fur hem, flower and brooch
  c=Skin(.03)
  for i,a in enumerate(np.linspace(-2.0,2.0,11)):
   d=V(sin(a),0,cos(a));m.leaf(P(0,.10,.46)+d*.29,d*.32+V(0,-1,-.05),.50,.115,'e8782a','c4381f',d,.10,.12,.93,peak=.62)
   m.ball(P(0,.10,.46)+d*.345+V(0,-.46,-.02),(.062,.062,.055),cr,n=10)
  m.flower(P(.24,-.02,.74),(.8,.2,.75),.12,'fffaf0','f2b52b');m.flower(P(-.24,-.02,.74),(-.8,.2,.75),.12,'fffaf0','f2b52b')
  m.ball(P(0,.44,.30),(.075,.075,.04),'f2b52b',METAL,16,(0,1,-.2));m.ball(P(0,.475,.295),(.048,.048,.035),'ee7a1c',GEM,14,(0,1,-.2))
 return m
sin_=np.sin
def wing(m,p,d,l,w,c,vein,normal):
 d=unit(d);N=V(normal);N=unit(N-d*np.dot(N,d));x=np.cross(d,N);n=26;v=[V(p)];o=[]
 for j in range(n+1):
  g=pi*j/n;s=.5-.5*cos(g);r=w*(sin(g)**.8)*(0.45+.75*s)
  o.append((s*l,r))
 out=[V(p)+d*a+x*r for a,r in o]+[V(p)+d*a-x*r*.8 for a,r in o[::-1]][1:-1]
 ce=V(p)+d*l*.6;k=len(out);m.mesh([ce]+out,[(0,1+j,1+(j+1)%k,1+(j+1)%k) for j in range(k)],c,SATIN)
 m.loft(out+[out[0]],[.012]*(k+1),vein,6,cap=False)
 for a in(-.42,.05,.5):m.loft([V(p)+d*l*.05+N*.004,V(p)+d*l*.45+x*a*w*.9+N*.006,V(p)+d*l*.84+x*a*w*1.35+N*.004],[.011,.009,.005],vein,6)
def mushroom(t,walk=0,big=False):
 m=Model();s=Skin(.05);sk,cap,dp,sp,un=('eebf86','c93d5c','8f2440','fbe3b4','ecc58c') if not big else ('e3ad72','7a34b0','4d1d7c','f7cf6a','e9bf92')
 b=.015*sin(t);wd=.07*sin(t) if walk else .02*sin(t)
 s.tube([(0,0,.30),(0,0,.52+b)],[.25,.22],sk);H=V(0,.12,.86+b);s.blob(H,(.345,.29,.29),sk)
 for h in(-1,1):
  dy,dz=step(t,walk,0 if h>0 else pi,.16,.10);s.limb((h*.13,0,.24),(h*.15,dy,.10+dz),.12,.11,sk);s.blob((h*.155,dy+.05,.075+dz),(.12,.16,.08),sk)
  a=.12*sin(t+(pi if h>0 else 0))*(1 if walk else .3);s.limb((h*.20,.03,.52+b),(h*.36,.10+a,.36),.075,.065,sk)
 m.skin(s,h=.022)
 for h in(-1,1):
  eye(m,s,H,(h*.42,.9,-.02),.062,'4a2a1a',tall=1.45);p,n=s.at(H,(h*.72,.72,-.26));m.decal(s,p,n,Z,oval(.055,.035),'f59a8a')
 grin(m,s,H,(0,1,-.22),.062,.075,smile=.55)
 # leafy collar
 for r in range(2 if big else 1):
  for i in range(11):
   a=2*pi*(i+.5*r)/11;d=V(sin(a),cos(a),0);front=max(0,cos(a));m.leaf(V(0,.0,.66-.05*r+b)+d*.17,d+V(0,0,-.55-.30*r-.2*front),(.40 if abs(sin(a))>.6 else .30)+.05*r,.115,'567d1f','a4c43a',d+V(0,0,1.0),-.12,.25,.72,peak=.45)
 if big:
  for i in range(7):a=2*pi*i/7+.3;d=V(sin(a),cos(a)*.9-.1,0);m.leaf(V(0,-.02,.44)+d*.2,d*.5+V(0,0,-1),.30,.10,'4f7420','8fb234',d,.05,.25,.7)
  m.flower((.30,.20,.40),(.8,.7,.3),.11,'a04be0','f7d04a',tip='c98cf5')
 ax=unit((wd,-.50,1));C=H+V(0,-.15,.215);m.idle=.5
 R=.62 if not big else .68;ht=.60
 prof=[(.0,.10,un),(.20,.07,un),(.42,.0,un),(R*.88,-.10,un),(R*.98,-.115,'fff0cc' if big else un),(R*1.02,-.06,cap),(R*1.0,.04,cap),(R*.92,.18,cap),(R*.76,.33,cap),(R*.55,.46,cap),(R*.32,.55,cap),(R*.12,ht-.01,cap),(0,ht,cap)]
 revolve(m,C,ax,prof,cap,44,SATIN,.10)
 a1=V(0,1,0);a1=unit(a1-ax*np.dot(a1,ax));b1=np.cross(ax,a1)
 pr=np.array([(r,z) for r,z,_ in prof[5:]])
 for i in range(26):  # gills
  g=2*pi*i/26;d=a1*cos(g)+b1*sin(g);m.loft([C+ax*.045+d*.27,C+ax*-.06+d*R*.62,C+ax*-.105+d*R*.9],[.012,.016,.008],'c99a63',5)
 for g,q,r in [(.35,.38,.135),(-.75,.52,.12),(1.45,.45,.13),(2.4,.40,.12),(-1.75,.42,.14),(-2.75,.5,.12),(.15,.86,.15),(-.25,.12,.075),(.95,.14,.08),(-1.25,.10,.08),(1.9,.12,.075),(2.9,.13,.08),(-2.25,.12,.07)]:
  k=np.linspace(0,1,len(pr));rr,zz=np.interp(q,k,pr[:,0]),np.interp(q,k,pr[:,1]);r2,z2=np.interp(q+.03,k,pr[:,0]),np.interp(q+.03,k,pr[:,1])
  d=a1*cos(g)+b1*sin(g);T=unit(d*(r2-rr)+ax*(z2-zz));N=unit(np.cross(np.cross(ax,d),T));N=N if np.dot(N,d+ax)>0 else -N
  m.ball(C+d*rr+ax*(zz+.1*rr*rr*sin(3*g+.6)),(r,r*.92,.035),sp,SATIN,18,N,T)
 for q,rr,l in ([((.36,-.42,.42),.20,.17)]+([((.52,-.22,.26),.17,.15),((.18,-.58,.40),.15,.14)] if big else [((.50,-.26,.25),.13,.12)])):  # small side caps
  o=C+V(q);d=unit(V(q)*V(1,1,.4)+V(0,0,.25));revolve(m,o,d,[(0,0,un),(rr*.9,-.02,un),(rr,.03,cap),(rr*.85,l*.6,cap),(rr*.45,l*.95,cap),(0,l,cap)],cap,20,SATIN);m.loft([o-d*.16,o+d*.02],[.05,.06],un,8)
 m.scale=1.24 if not big else 1.16;return m
def noise(v,f=6,s=0):
 x,y,z=v.T;return (np.sin(x*f+s)*np.sin(y*f*1.13+s*2)+np.sin(y*f*.9+z*f*1.3+s)*np.sin(x*f*1.7-z*f*.6+s*.7)+np.sin(z*f*2.1+x*f*.8)*.5)/1.6
def tortoise(t,walk=0):
 """Mooskrabb"""
 m=Model();s=Skin(.045);g,dg,mo='77706c','4d484a','6f8a24';b=.012*sin(t)
 s.blob((0,-.05,.46),(.40,.56,.24),g);H=V(0,.72,.56+b);s.limb((0,.4,.48),H,.21,.20,g);s.blob(H,(.25,.26,.20),g);s.blob(H+V(0,.18,-.05),(.18,.16,.12),g)
 for h in(-1,1):s.blob(H+V(h*.15,.10,.11),(.10,.14,.05),g,pitch=-.2,roll=h*.25)
 F=legs(s,t,walk,[((h*.34,y,.42),(h*.45,y+q,.28),(h*.46,y+q,0),(.20,.175,.165),ph,dg) for h,y,q,ph in [(-1,.36,.05,0),(1,.36,.05,pi),(-1,-.44,-.05,pi),(1,-.44,-.05,0)]],g)
 m.skin(s,h=.025);m.neck((0,.52,.5),(0,1,.3),1.38)
 for f in F:
  for i in(-1,0,1):m.ball(f+V(i*.10,.23-abs(i)*.05,.05),(.052,.06,.05),'d9cfc0',SATIN,10)
 sh=Skin(.05);sh.blob((0,-.10,.62+b),(.56,.66,.52),'9b948c')
 def shell(v,n,c):
  k=np.clip((noise(v,5.2,1.3)+.10+(v[:,2]-1.0)*.9)*7,0,1)[:,None];q=np.clip(noise(v,9,4)*1.2,0,.35)[:,None]
  return c*(1-q)*(1-k)+(rgb(mo)*(1+.35*noise(v,19)[:,None]))*k
 m.skin(sh,shell,h=.026)
 for i in range(24):  # hanging moss around the rim
  a=2*pi*i/24;d=V(sin(a),cos(a),0);p,n=sh.at((0,-.1,.60),d+V(0,0,.10))
  if abs(a-0)>.35 and abs(a-2*pi)>.35:
   for j in(0,1):m.leaf(p+V(0,0,.10*j)-n*.02,n*.42+V(0,0,-1)+V(sin(i*3)*.2,0,0),.24,.10,'5b7a1c' if j else '4a6718','9db83a',n,-.1,.2,.8,peak=.4,steps=7)
 for i in range(38):
  a=i*2.4;e=.35+.6*((i*.618)%1);d=V(sin(a)*cos(e),cos(a)*cos(e),sin(e));p,n=sh.at((0,-.1,.62),d)
  if noise(p[None],5.2,1.3)[0]+.1+(p[2]-1)*.9>.05:m.leaf(p-n*.02,n*.6+V(sin(i),cos(i*2),-.2)*.6,.13,.06,'6d8c22','b1c94a',n,0,.2,.8,steps=6)
 for h in(-1,1):  # spiral fossils
  p,n=sh.at((0,-.1,.62),(h,.15,.10));u=unit(Z-n*n[2]);x=np.cross(u,n);m.ball(p,(.185,.185,.05),'b8b0a2',d=n,n=20)
  m.loft([p+n*(.055+.012*(1-q))+(x*cos(q*13)+u*sin(q*13))*.165*(1-q*.93) for q in np.linspace(0,1,46)],[.021]*46,'8a8276',7)
  eye(m,s,H,(h*.70,.72,.12),.072,'e08a16',white='ffc12e',slit=True,tall=.9,lid=dg)
  m.horn(H+V(h*.17,.04,.13),(h*.42,.06,1),.32,.09,'8d867f','cfc6b8',(h*.05,.35,0),n=10);m.horn(H+V(h*.07,.20,.10),(h*.1,.5,1),.10,.045,'b5ada2','d8cfc0')
 grin(m,s,H+V(0,.15,-.06),(0,1,-.20),.11,.03,smile=.3,tongue=None)
 for x,y,k in[(-.02,.0,1),(.28,-.42,.7),(-.30,-.38,.55)]:
  p,n=sh.at((0,-.1,.62),(x,y+.1,.75));m.loft([p,p+V(0,0,.15*k),p+V(.02,0,.24*k)],[.022,.018,.014],'6f8f25',8)
  for a in(-1,1):m.leaf(p+V(.02,0,.23*k),(a,.12+.05*sin(t),.55),.27*k,.10*k,'5f8a20','b4d04a',(-a*.4,.3,1),-.12,.25,.72)
 m.scale=1.08;m.sy=.88;m.cy=.06;return m
def rabbit(t,walk=0):
 m=Model();s=Skin(.05);g,cr,le='9fcf9b','fff4de','4f8a2c';b=.015*sin(t);hop=.06*max(0,sin(t)) if walk else 0
 s.tube([(0,-.40,.52),(0,-.08,.56+b),(0,.20,.62+b)],[.25,.225,.21],g);s.tube([(0,.22,.72),(0,.32,.95+b)],[.19,.16],g)
 H=V(0,.40,1.16+b);m.neck((0,.30,.88),(0,.3,1),1.16);m.idle=None;s.blob(H,(.285,.275,.25),g);s.blob(H+V(0,.20,-.09),(.15,.12,.10),cr);s.blob(H+V(0,.12,-.14),(.19,.14,.09),cr)
 F=legs(s,t,walk,[((h*.13,.22,.50),(h*.15,.27,.28),(h*.15,.30,0),(.10,.08,.075),ph,g) for h,ph in((-1,0),(1,pi))]+[((h*.17,-.42,.46),(h*.24,-.28,.26),(h*.22,-.38,0),(.20,.12,.085),ph,g) for h,ph in((-1,pi),(1,0))],cr)
 m.skin(s,h=.023)
 for h in(-1,1):
  eye(m,s,H,(h*.60,.78,.05),.078,'a02a52',tall=1.3);p,n=s.at(H,(h*.80,.62,-.26));m.decal(s,p,n,Z,oval(.055,.036),'f7a6b4')
  d=unit((h*.40,-.95-.08*sin(t),.62));e=H+V(h*.13,-.06,.16);N=unit((h*.45,.75,.45))
  m.leaf(e,d,.98,.17,'a9d6a2','f7a9c0',N,-.18,.45,.95,peak=.58,steps=16);m.leaf(e+N*.014+d*.06,d,.86,.125,'f9b9cc','f48fb2',N,-.18,.42,.92,peak=.6,steps=16)
  m.leaf(H+V(h*.06,-.02,.21),(h*.75,-.25,.8),.30,.095,le,'8dbb3e',(0,.7,.7),-.1,.25,.72);m.leaf(H+V(h*.04,.02,.22),(h*1,.1,.35),.24,.085,le,'8dbb3e',(0,.5,1),-.1,.25,.72)
 p,n=s.at(H+V(0,.2,-.05),(0,1,.35));m.ball(p,(.034,.024,.022),'e2607e',SATIN,10,n);grin(m,s,H+V(0,.12,-.10),(0,1,-.12),.062,.07,smile=.55)
 for r,(z,l) in enumerate([(.90,.21),(.80,.23),(.70,.22)]):fur(m,s,[((0,.22,z),(sin(a),cos(a),.1)) for a in np.linspace(-1.15,1.15,8)],l,.085,cr,'ffe9c4',.62,rnd=r)
 for i in range(10):
  a=(i-4.5)/4.5*1.7;p,n=s.at((0,-.02,.60),(sin(a),0,cos(a)));m.leaf(p,V(n[0]*.55,-.85,-.15),.34,.115,'5f9a35' if i%2 else 'b5dba4','a5cf5a' if i%2 else 'e6f4d4',n,.14,.22,.75)
 T=V(0,-.68,.66)
 q=Skin(.03)
 for i in range(12):a=i*2.4;e=asin(1-2*(i+.5)/12);q.blob(T+V(sin(a)*cos(e),cos(a)*cos(e),sin(e))*.115,.125,cr)
 m.skin(q,h=.026);m.scale=1.08;m.lift=hop;m.cy=-.08;m.sy=.9;return m
def lavarock(t,walk=0):
 """Erzwisp"""
 m=Model();b=.02*sin(t);m.ball((0,0,.52),(.47,.40,.46),'ff7a14',GLOW,24);k='4a3236';m.idle=.42
 m.ball((0,.20,.80+b),(.29,.24,.27),'ff8a1c',GLOW,20)
 R=[((0,-.02,1.02),.36,1,(1,1,.85)),((-.30,.02,.86),.28,2,(1,1,1.1)),((.30,.0,.86),.28,3,(1,1,1.1)),((0,.33,.98),.215,4,(.75,.8,1.45)),((0,.36,.55),.24,5,(1.35,.8,.75)),((-.30,.24,.55),.24,6,(1,1,1)),((.30,.24,.55),.24,7,(1,1,1)),((.18,-.28,1.16),.20,8,(1,1,1)),((0,-.34,.72),.36,9,(1.2,.8,1.2)),((-.36,-.20,.55),.30,10,(1,1,1)),((.36,-.20,.55),.30,11,(1,1,1)),((0,.20,.25),.28,12,(1.4,1,.75)),((.16,-.26,1.36),.13,13,(1,1,1))]
 for p,r,sd,q in R:m.rock(V(p)+V(0,0,b*(p[2]>.7)),r*.92,k,sd,MATTE,q)
 for h in(-1,1):
  sw=(.14*sin(t+(pi if h>0 else 0)) if walk else 0);l=max(0,cos(t+(pi if h>0 else 0)))*.08 if walk else 0
  m.rock((h*.62,.14+sw,.40+l),.25,k,20+h);m.rock((h*.66,.30+sw,.20+l),.27,k,30+h,MATTE,(1.05,1.05,.82));m.rock((h*.30,.10-sw,.15),.22,k,40+h,MATTE,(1,1.2,.75))
  m.ball((h*.58,.18+sw,.30+l),(.2,.2,.1),'ff6a10',GLOW,14)
  o=V(h*.155,.465,.79+b);m.ball(o,(.088,.105,.05),'ff7414',GLOW,18,(h*.25,1,0));m.ball(o+V(h*.008,.03,0),(.052,.066,.04),'ffe678',GLOW,14,(h*.25,1,0))
 m.loft([(-.07,.555,.60+b),(0,.58,.615+b),(.07,.555,.60+b)],[.014]*3,'ff8a1c',8,GLOW)
 for x,y,z,s in[(-.2,.36,1.04,.5),(.22,.33,1.05,-.6),(-.38,.36,.70,.8),(.38,.36,.70,-.8)]:m.loft([(x,y,z),(x+.03,y+.01,z+.07),(x+s*.12,y-.03,z+.16)],[.02,.024,.008],'ffa325',7,GLOW)
 m.scale=1.22;return m
def urchin(t,walk=0):
 """Granitwachtis"""
 m=Model();s=Skin(.04);b=.05*sin(t);C=V(0,0,.80+b);m.idle=.45;s.blob(C,(.46,.44,.45),'b9adec')
 m.skin(s,lambda v,n,c:c*(1+.10*noise(v,16)[:,None]),h=.026)
 F=unit((0,1,.10));k=0
 for i in range(62):
  e=asin(1-2*(i+.5)/62);a=i*2.39996;d=V(sin(a)*cos(e),cos(a)*cos(e),sin(e));q=np.dot(d,F)
  if q>.70:continue
  edge=q>.36;m.crystal(C+d*.38,d+V(0,-.10,0),(.58 if not edge else .32)*(1+.18*sin(i*1.7)),.115 if not edge else .075,'4b22a6','b594f2',6,GEM,.55,i)
 for h in(-1,1):
  p,n=s.at(C,(h*.40,1,.16));m.ball(p,(.076,.092,.035),'17121f',SATIN,18,n);m.ball(p+n*.028+V(-.022,0,.032),.024,'ffffff',GLOW,8);m.ball(p+n*.03+V(.02,0,-.036),.011,'ffffff',GLOW,8)
  p,n=s.at(C,(h*.66,1,-.12));m.decal(s,p,n,Z,oval(.055,.034),'f29ad0')
 p,n=s.at(C,(0,1,-.06));x=V(1,0,0)
 for h in(-1,1):m.loft([p+n*.008+V(h*(.035+.035*cos(g)),0,-.034*sin(g)) for g in np.linspace(0,pi,9)],[.011]*9,'2a1f3a',7)
 m.scale=1.12;return m
B={'honigwirr':lambda t,w=0:bee(t,w),'honigfuerstin':lambda t,w=0:bee(t,w,True),'pilzknirps':lambda t,w=0:mushroom(t,w),'pilzmeister':lambda t,w=0:mushroom(t,w,True),'mooskrabb':tortoise,'minzhopp':rabbit,'mx1428':lavarock,'mx0391':urchin}
A_=A;A=B
