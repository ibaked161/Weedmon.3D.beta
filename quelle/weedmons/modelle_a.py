from forms import *
Z=V(0,0,1)
RIDE=[False] # leaves room for a saddle
def legs(s,t,walk,spec,paw,toes=None,m=None):
 """spec: hip, knee, foot, (hip r, knee r, ankle r), phase, colour. Returns the feet."""
 out=[]
 for hip,knee,foot,(a,b,c),ph,col in spec:
  dy,dz=step(t,walk,ph);f=V(foot)+(0,dy,dz);k=V(knee)+(0,dy*.45,dz*.8)
  s.tube([hip,k,f+V(0,0,c*.7)],[a,b,c],[col,col,paw])
  s.blob(f+V(0,c*.42,c*.52),(c*1.12,c*1.5,c*.72),paw);out.append(f)
 return out
def claws(m,feet,r,c,l=.1,w=.034,n=3,z=.05):
 for f in feet:
  for i in range(n):
   x=(i-(n-1)/2)*r*.95/max(1,n-1)*1.6;m.horn(V(f)+V(x,r*1.55-abs(x)*.4,z),(x*1.2,1,-.35),l,w,c,None,(0,0,-.2),SATIN,8,6)
def fox(t,walk=0,big=False):
 """Laubfenn / Hainfenn"""
 m=Model();s=Skin(.05);g,cr,dk='6f7a26','ffeccb','55651f'
 b=.012*sin(t);sw=.2*sin(t)
 s.tube([(0,-.52,.78),(0,-.15,.80+b),(0,.25,.84+b)],[.215,.205,.235],g)
 s.tube([(0,.28,.90),(0,.42,1.12+b),(0,.48,1.32+b)],[.20,.155,.15],[g,g,g])
 s.blob((0,.40,.96+b),(.17,.15,.24),cr,pitch=.35)
 H=V(0,.55,1.42+b);m.neck((0,.40,1.12),(0,.5,1),1.30 if not big else 1.2);m.sy=.86;m.scale=.785 if not big else .78;m.cy=-.12
 s.blob(H,(.225,.24,.205),g);s.tube([H+V(0,.12,-.05),H+V(0,.36,-.10)],[.135,.062],[g,cr])
 s.tube([H+V(0,.10,-.11),H+V(0,.31,-.155)],[.105,.052],cr)
 for h in(-1,1):s.blob(H+V(h*.13,.10,-.09),(.10,.12,.09),cr)
 F=legs(s,t,walk,[((h*.14,y,z),(h*.155,y+q,.40),(h*.155,y+e,0),(rr,.075,.062),ph,g) for h,y,q,e,z,rr,ph in [(-1,.25,.02,.03,.74,.13,0),(1,.25,.02,.03,.74,.13,pi),(-1,-.5,-.10,-.02,.72,.17,pi),(1,-.5,-.10,-.02,.72,.17,0)]],cr)
 m.skin(s,h=.022)
 for h in(-1,1):
  eye(m,s,H,(h*.62,.66,.10),.075,'c8761d',tall=1.25)
  # large ears with a warm inside
  e=H+V(h*.15,-.05,.14);d=unit((h*.72,-.32,.75+.05*sin(t)));N=unit((h*.2,1,.25))
  m.leaf(e,d,.52,.155,g,'6d7f29',N,.05,.55,.9,peak=.36);m.leaf(e+N*.02+d*.05,d,.41,.10,'f0b493','d98d72',N,.05,.5,.9,peak=.36)
  # twig antlers
  a=H+V(h*.085,.03,.17);p=[a,a+V(h*.05,0,.20),a+V(h*.17,-.03,.40),a+V(h*.22,-.05,.60 if not big else .72)]
  bark='7a4a22';m.loft(p,[.036,.031,.024,.012],bark,9)
  q=[p[1],p[1]+V(h*.16,.05,.10),p[1]+V(h*.30,.06,.27)];m.loft(q,[.026,.02,.01],bark,8)
  tips=[(p[3],(h*.25,.1,1)),(p[3],(h*1,.1,.35)),(q[2],(h*.8,.1,.8)),(p[2],(-h*.8,.2,.8))]
  if big:tips+=[(q[2],(h*.2,.2,1)),(q[1],(h*.7,.3,-.1)),(p[3]-V(0,0,.12),(-h,.1,.5)),(p[2]+V(0,0,.05),(h*.3,-.4,.8))]
  for i,(o,d) in enumerate(tips):m.leaf(o,d,.25,.085,'6f9a2c','b5d04a',(0,1,.35),.1,.2,.7)
  if big:
   for o in (p[3]+V(0,.05,.03),q[2]+V(0,.06,0),p[1]+V(h*.02,.06,.04)):m.flower(o,(h*.15,1,.35),.095,'fffaf0','f2b52b',tip='ffe9e2')
 p,n=s.at(H+V(0,.30,-.09),(0,1,.25));m.ball(p,(.045,.032,.03),'2a1a18',SATIN,14,n)
 for h in(-1,1):grin(m,s,H+V(0,.20,-.115),(h*.85,.55,.02),.085,.075,smile=.6)
 # chest ruff, then a collar of leaves
 for r,(z,k,l) in enumerate([(1.16,7,.21),(1.04,7,.22),(.92,6,.2)]):
  fur(m,s,[((0,.36,z),(sin(a),cos(a),.1)) for a in np.linspace(-1.05,1.05,k)],l,.075,cr,'ffe3b4',.72,rnd=r)
 for r,(y,z,k) in enumerate([(.20,.96,9),(.06,.93,9)]+([(-.12,.92,9),(-.30,.90,8)] if big else [])):
  for i,a in enumerate(np.linspace(-1.95,1.95,k)):
   if r==0 and abs(a)<.1 and 0:continue
   p,n=s.at((0,y,z-.1),(sin(a),-.12,cos(a)));d=unit(V(n[0]*.7,-.62,.05-.5*abs(sin(a))))
   m.leaf(p+n*.012,d,.27 if not big else .31,.088,'5f8526','a9c844',n,.16,.2,.7)
 if big:
  for y,a in[(.2,.85),(.2,-.85),(-.05,1.2),(-.05,-1.2),(-.25,.65),(-.25,-.65),(.24,0)]:
   p,n=s.at((0,y,.86),(sin(a),0,cos(a)));m.flower(p+n*.07,n,.115,'fffaf0','f2b52b',tip='ffe9e2')
 # tail: layered broad leaves
 T=V(0,-.66,.86)
 for i,(x,z,y,l,w) in enumerate([(0,1,-.62,.98,.24),(.30,.85,-.72,.82,.20),(-.30,.85,-.72,.82,.20),(.42,.42,-.9,.64,.17),(-.42,.42,-.9,.64,.17),(0,.62,-1,.76,.20),(0,.15,-1,.5,.14)]):
  k=1.28 if big else 1.15
  m.leaf(T,(x+sw*.5*z,y,z),l*k,w*k,'648a26','bfd654',(x*.8,.75,.55) if z>.5 else (x,.2,1),-.16,.26,.66,peak=.5)
 return m
def dragon(t,walk=0,big=True):
 """Glutdrak / Glutling"""
 m=Model();s=Skin(.045);r1,dk,be=('d2461a','5a2320','f0a85a') if big else ('c4471d','55281f','eda75c')
 b=.012*sin(t);sw=.13*sin(t);K=1 if big else .82
 s.tube([(0,-.62,.60),(0,-.2,.66+b),(0,.28,.69+b)],[.275*K,.325*K,.30*K],r1)
 s.tube([(0,.34,.76),(0,.58,.96+b),(0,.70,1.12+b)],[.25*K,.195*K,.175*K],r1)
 tail=[(0,-.7,.56),(sw*.4,-1.02,.50),(sw,-1.32,.62),(sw*1.5,-1.46,.90),(sw*1.7,-1.38,1.16)]
 s.tube(tail,[.215*K,.155*K,.115*K,.085*K,.058*K],r1)
 H=V(0,.82,1.20+b);m.neck((0,.52,.95),(0,1,.6),1.24 if big else 1.3);m.sy=.82;m.scale=1.0;m.cy=-.12
 s.blob(H,(.205,.24,.165),r1);s.tube([H+V(0,.10,.0),H+V(0,.42,-.055)],[.15,.088],r1)
 jaw=V(0,.34,-.215 if big else -.17);s2=Skin(.03);s2.tube([H+V(0,0,-.13),H+jaw],[.115,.055],[be,be])
 for h in(-1,1):s.blob(H+V(h*.115,.16,.105),(.05,.11,.035),dk if big else r1,pitch=-.2);s.blob(H+V(h*.045,.44,-.01),(.035,.045,.03),r1)
 F=legs(s,t,walk,[((h*.21*K,y,z),(h*.31*K,y+q,.36),(h*.31*K,y+e,0),(rr*K,.12*K,.10*K),ph,c2) for h,y,q,e,z,rr,ph,c2 in [(-1,.30,-.03,.05,.64,.17,0,dk),(1,.30,-.03,.05,.64,.17,pi,dk),(-1,-.52,-.09,.0,.60,.21,pi,dk),(1,-.52,-.09,.0,.60,.21,0,dk)]],dk)
 def paint(v,n,c):
  be_=rgb(be);u=np.clip((-n[:,2]-.18)*4+0,0,1)*(np.abs(v[:,0])<.2)*(v[:,2]>.2)
  neck=np.clip((n[:,1]-.45)*4,0,1)*(np.abs(v[:,0])<.14)*(v[:,1]<.93)*(v[:,1]>.3)*(v[:,2]>.5);u=np.maximum(u,neck)[:,None]
  band=(.82+.18*np.sin((v[:,2]*1.0+v[:,1]*.55)*42))[:,None];c=c*(1-u)+be_*band*u
  # glowing scale pattern on the flanks
  a=np.sin(v[:,1]*17+np.sin(v[:,2]*13)*1.4)*np.sin(v[:,2]*21+v[:,1]*6)
  g=(np.clip(a*3-1.3,0,1)*np.clip((v[:,2]-.42)*5,0,1)*(1-u[:,0]))[:,None]*(.85 if not big else .6)
  return c*(1-g)+rgb('ff8a1e')*g
 m.skin(s,paint,h=.023,kind=SATIN);m.skin(s2,h=.02)
 m.decal(s2,H+V(0,.20,-.10),(0,.1,1),(0,1,0),oval(.075,.17),'7c1f2b');m.ball(H+V(0,.25,-.135),(.05,.12,.02),'ef6f6f')
 for h in(-1,1):
  p,n=s.at(H+V(0,.25,-.06),(h,.1,-.12));m.decal(s,p,n,(0,.12,1),oval(.15,.043),'6e1620',off=.008);m.decal(s,p,n,(0,.12,1),oval(.10,.018,18,0,-.018),'ef6f6f',off=.012)
  eye(m,s,H+V(0,.04,0),(h*.8,.55,.22),.066 if big else .078,'ffb31a',white='ffd34a' if big else None,slit=big,tall=.95 if big else 1.15,lid=dk if big else None)
  for i in range(3):m.horn(H+V(h*.062,.34-.085*i,-.075),(0,.1,-1),.055,.016,'fff3dc',n=7,steps=4)
  p=H+V(h*.045,.475,.012);m.ball(p,(.012,.018,.012),'2a0f10')
 # swept crest and spines
 for i,(x,z,l) in enumerate([(0,.17,.44),(.11,.14,.40),(-.11,.14,.40),(.17,.05,.33),(-.17,.05,.33),(.17,-.06,.24),(-.17,-.06,.24)]):
  m.leaf(H+V(x,-.06,z*.8),(x*1.7,-1,.62-abs(x)*2.2),l*(1.2 if big else .85),.095,'d94a12','ffab2a',(x*3,.3,1),.10,.35,.8,peak=.25)
 sp=[(.62,1.06,.24),(.48,.98,.25),(.30,.96,.26),(.10,.955,.25),(-.10,.95,.24),(-.30,.93,.22),(-.50,.90,.20),(-.70,.79,.17),(-.88,.71,.14),(-1.04,.67,.12)]
 for y,z,l in sp:
  if RIDE[0] and -.38<y<.40:continue
  z=s.march([[0,y,z+.6]],(0,0,-1))[0][2];m.leaf((0,y+.05,z-.03),(0,-.75,.8),l*(1 if big else .72),.075,'d94a12','ffab2a',(1,0,0),.0,.12,.9,peak=.28)
 if big:
  for h in(-1,1):
   for y in(.30,-.52):
    for j in range(3):p,n=s.at((h*.24,y,.56),(h,.25-.3*j,.5-.2*j));m.leaf(p-n*.02,(h*.3,-.6,.75-.25*j),.17,.07,'7d3a2a','c06a3a',n,.1,.3,.8,peak=.3)
 claws(m,F,.10*K,'fff0d8',.12*K,.036*K)
 m.flame(V(tail[-1])+V(0,0,-.02),.72 if big else .66,.20 if big else .165,t)
 return m
def ridged(v,f,s=0):
 """Thin wandering cracks."""
 x,y,z=v.T;a=np.sin(x*f+1.7*np.sin(y*f*.7+s))+np.sin(y*f*1.1+1.5*np.sin(z*f*.8+s*2))+np.sin(z*f*1.2+1.6*np.sin(x*f*.9+s*3));return np.abs(a)
def drake(t,walk=0):
 """Glutdrak: low, broad and armoured, with an open jaw and a blazing tail."""
 m=Model();s=Skin(.042);red,dk,be='b8371a','4a222b','e9a94f'
 b=.014*sin(t);sw=.10*sin(t);m.sy=.85;m.cy=-.06;m.scale=.94
 s.tube([(0,-.62,.46),(0,-.15,.50+b),(0,.30,.56+b)],[.28,.33,.335],red)
 s.tube([(0,.36,.62),(0,.56,.84+b),(0,.68,1.0+b)],[.29,.235,.20],red)
 tail=[(0,-.70,.44),(sw*.3,-1.02,.38),(sw*.7,-1.32,.44),(sw,-1.52,.66),(sw*1.2,-1.55,.94),(sw*1.3,-1.42,1.16)]
 s.tube(tail,[.25,.20,.165,.13,.09,.04],red)
 H=V(0,.80,1.12+b);m.neck((0,.56,.88),(0,1,.8),1.34);m.view=(1.12,-.38,-radians(29))
 s.blob(H,(.235,.25,.19),red);s.tube([H+V(0,.12,.02),H+V(0,.34,-.005),H+V(0,.50,-.03)],[.165,.125,.098],red)
 for h in(-1,1):
  s.blob(H+V(h*.055,.545,.015),(.045,.05,.04),red);s.blob(H+V(h*.17,.03,-.09),(.08,.13,.09),red)
  s.blob((h*.27,-.50,.46),(.17,.27,.25),red);s.blob((h*.30,.30,.56),(.17,.21,.20),red)
 F=legs(s,t,walk,[((h*.32,y,.50),(h*.47,y+q,.31),(h*.48,y+e,0),(.19,.158,.135),ph,red) for h,y,q,e,ph in[(-1,.30,-.02,.12,0),(1,.30,-.02,.12,pi)]]+[((h*.31,-.50,.42),(h*.42,-.52,.27),(h*.44,-.42,0),(.19,.145,.125),ph,red) for h,ph in((-1,pi),(1,0))],dk)
 def paint(v,n,c):
  x,y,z=v.T;under=np.clip((-n[:,2]-.05)*5,0,1)*(np.abs(x)<.24)*(z>.10)*(z<.62)*(np.abs(x)<.21)
  front=np.clip((n[:,1]-.30)*6,0,1)*np.clip((.175-np.abs(x))*40,0,1)*(z<H[2]-.16)*(z>.2)*(y>.28)
  tl=np.clip((-n[:,2]-.25)*5,0,1)*(y<-.7)*(np.abs(x-sw*.8)<.16);tl=np.maximum(tl,np.clip((-n[:,1]-.30)*5,0,1)*(y<-1.35)*(np.abs(x-sw)<.10)*(z<1.05))
  u=np.maximum(np.maximum(under,front),tl);groove=np.clip(1.5-np.abs(np.sin((y*(y>-.7)+z)*19))*5.5,0,1)
  scale=1+.24*np.sin(x*50+y*50)*np.sin(z*50-y*50+x*9)
  low=np.clip((.36-z+.05*noise_(v,11))*6,0,1)*(y>-.95);c=c*(scale*(.90+.16*np.clip(n[:,2],0,1)))[:,None]
  c=c*(1-low[:,None])+rgb(dk)*(scale*1.15)[:,None]*low[:,None]
  crack=np.clip(1-ridged(v,10.5,.4)*4.2,0,1)*np.clip((z-.24)*6,0,1)*np.clip(noise_(v,4.2)*1.6+.45,0,1)*(1-u)*(1-.75*((y>.72)&(z>.8)))
  heat=np.clip(1-ridged(v,10.5,.4)*1.1,0,1)*np.clip((z-.24)*6,0,1)*np.clip(noise_(v,4.2)*1.6+.5,0,1)*(1-u)*(1-.8*((y>.72)&(z>.8)))
  c=c*(1-.55*heat[:,None])+rgb('f06a14')*.55*heat[:,None];c=c*(1-crack[:,None])+rgb('ffc22c')*crack[:,None]
  mouth=(y>H[1]+.10)*(n[:,2]<-.35)*(np.abs(x)<.12)*(z>H[2]-.2);c=np.where(mouth[:,None],rgb('8a2430'),c)
  plate=rgb(be)*(1-.55*groove)[:,None]*(.93+.07*scale)[:,None];return c*(1-u[:,None])+plate*u[:,None]
 m.skin(s,paint,h=.0165,kind=MATTE,soft=.05)
 # lower jaw, hanging open
 g=.03*sin(t);hinge=H+V(0,.03,-.155);tip_=H+V(0,.40,-.335+g);j=Skin(.03)
 for h in(-1,1):j.tube([hinge+V(h*.095,0,0),(hinge+tip_)/2+V(h*.085,0,-.01),tip_+V(h*.035,0,0)],[.075,.062,.058],be)
 j.tube([hinge+V(0,0,-.05),tip_+V(0,-.02,-.02)],[.085,.05],be);m.skin(j,lambda v,n,c:np.where((n[:,2:3]>.45)&(np.abs(v[:,:1])<.085),rgb('8a2430'),c*(.94+.06*np.sin(v[:,1:2]*60))),h=.018,kind=SATIN)
 m.ball(hinge+V(0,.07,.03),(.115,.13,.10),'6e1624',0,18);d=unit(tip_-hinge);m.ball((hinge+tip_)/2+V(0,.03,.045),(.058,.135,.026),'e8636c',SATIN,16,np.cross((1,0,0),d),d)
 for h in(-1,1):
  for y,l in((.475,.105),(.36,.06),(.27,.055)):
   p=s.march([H+V(h*(.062 if y>.4 else .088),y,-.45)],(0,0,1))[0];m.horn(p+V(0,0,.012),(h*.08,.05,-1),l,.022 if y<.4 else .028,'fff6e0',n=8,steps=5,kind=SATIN)
  for q,l in((.90,.08),(.62,.05)):p=hinge*(1-q)+tip_*q+V(h*(.055 if q>.8 else .092),0,.045);m.horn(p,(h*.1,.05,1),l,.021,'fff6e0',n=8,steps=5,kind=SATIN)
  eye(m,s,H+V(0,.07,.01),(h*.80,.52,.20),.083,'f08a10',white='fff0c4',slit=True,tall=.92,look=(0,.02),lid='8f2412')
  p=H+V(h*.062,.575,.035);m.ball(p,(.016,.02,.013),'2a0d10')
  # brow ridge that sweeps into the longest crest plate
  m.blade(H+V(h*.125,.27,.105),(h*.36,-1,.42),.86 if not RIDE[0] else .66,.112,bend=(0,-.06,.02),normal=(h*.8,0,.6),flat=.62,ridges=7)
  for (x,y,z),d_,l,w in[((.075,.0,.15),(.14,-1,.74),.60,.120),((.17,-.09,.06),(.44,-1,.20),.58,.122),((.19,-.10,-.05),(.55,-1,-.10),.44,.105)]:m.blade(H+V(h*x,y,z),(h*d_[0],d_[1],d_[2]),l*(1+.02*sin(t))*(.72 if RIDE[0] else 1),w,bend=(0,-.06,.05),normal=(h*.9,.15,.35),flat=.45)
  # cheek thorns
  for y,z,a,l in((-.02,-.10,-.10,.30),(.02,-.19,-.55,.24)):m.blade(H+V(h*.18,y,z),(h*.75,-.95,a),l,.085,'8f2212','c9471c',normal=(h*.4,.2,1),flat=.5,ridges=3)
  # stone plates on shoulders, forearms and thighs
  for c0,d0,dr,l,w in[((h*.2,.30,.56),(h,.05,.62),(h*.12,-1,.22),.38,.135),((h*.40,.32,.36),(h,.35,.30),(h*.1,-.25,1),.22,.075),((h*.24,-.48,.46),(h,.22,.30),(h*.05,-.35,1),.27,.095)]:
   p,n=s.at(c0,d0);dr=unit(V(dr)-n*np.dot(dr,n));m.blade(p-dr*l*.42+n*.012,dr,l,w,'3d2830','8b6a70',(0,0,0),n,.36,3)
 for y,z,l in((.34,.12,.20),(.21,.16,.29),(.07,.18,.40)):m.blade(H+V(0,y,z-.02),(0,-.95,.80),l,.085,normal=(1,0,0),flat=.55,ridges=4)
 for y,l in((.50,.26),(.28,.40),(.02,.44),(-.24,.38),(-.48,.30),(-.70,.22),(-.90,.16),(-1.08,.12)):
  if RIDE[0] and -.36<y<.40:continue
  z=s.march([[sw*max(0,-y-.7),y,2.]],(0,0,-1))[0][2];m.blade((sw*max(0,-y-.7),y+.09,z-.05),(0,-1,.58),l,.150*(l/.44)**.6,bend=(0,0,.10),normal=(1,0,0),flat=.42,ridges=4)
 for f in F:
  for i in(-1,0,1):m.horn(V(f)+V(i*.105,.20-abs(i)*.035,.085),(i*.22,1,-.30),.19,.058,'fff3d8','ffffff',(0,-.05,-.28),SATIN,10,7,power=.62)
 m.blaze(V(tail[-1])+V(0,.02,-.10),.78,t);return m
def noise_(v,f=6,s=0):
 x,y,z=v.T;return (np.sin(x*f+s)*np.sin(y*f*1.13+s*2)+np.sin(y*f*.9+z*f*1.3+s)*np.sin(x*f*1.7-z*f*.6+s*.7)+np.sin(z*f*2.1+x*f*.8)*.5)/1.6
def seal(t,walk=0,big=False):
 """Blubbi / Blubbon"""
 m=Model();s=Skin(.055);bl,cr,lt='28589c' if not big else '1b2f7c','fff1dc','7cc4ee'
 b=.014*sin(t);sw=.16*sin(t)
 s.tube([(0,-.55,.40),(0,-.15,.44+b),(0,.25,.52+b)],[.27,.30,.28],bl)
 s.tube([(0,.30,.62),(0,.46,.90+b),(0,.50,1.08+b)],[.25,.20,.20],bl);s.blob((0,.42,.68+b),(.20,.20,.30),cr,pitch=.3)
 H=V(0,.56,1.20+b);m.neck((0,.44,.92),(0,.4,1),1.22);m.sy=.84;m.scale=1.12 if not big else 1.07;m.cy=-.22;s.blob(H,(.25,.255,.225),bl);s.blob(H+V(0,.19,-.095),(.165,.145,.135),cr)
 for h in(-1,1):s.blob(H+V(h*.065,.285,-.06),(.075,.06,.055),cr)
 tail=[(0,-.6,.38),(sw*.3,-.95,.32),(sw*.8,-1.24,.46),(sw*1.3,-1.34,.78),(sw*1.5,-1.22,1.10)]
 s.tube(tail,[.255,.19,.14,.105,.065],bl)
 F=legs(s,t,walk,[((h*.21,y,z),(h*.29,y+q,.22),(h*.31,y+e,0),(rr,.115,.10),ph,bl) for h,y,q,e,z,rr,ph in [(-1,.30,.0,.08,.46,.16,0),(1,.30,.0,.08,.46,.16,pi),(-1,-.50,-.04,.06,.38,.19,pi),(1,-.50,-.04,.06,.38,.19,0)]],bl)
 def paint(v,n,c):
  u=np.clip((-n[:,2]-.25)*4,0,1)*(v[:,2]>.12);c=c*(1-u[:,None])+rgb(cr)*u[:,None];return c*(1+.10*n[:,2:3])
 m.skin(s,paint,h=.024,kind=SATIN)
 for h in(-1,1):
  eye(m,s,H,(h*.60,.72,.12),.082 if not big else .076,'2f6fd0',tall=1.2,lid=None if not big else '1b358f')
  for i,(y,z,r) in enumerate([(.02,.62,.05),(-.14,.52,.042),(-.30,.62,.048),(-.44,.46,.036),(.1,.46,.03),(-.04,.40,.026),(-.60,.52,.032),(-.24,.42,.022),(-.78,.42,.026)]):
   p,n=s.at((0,y,.42),(h,0,(z-.42)*2.4));m.decal(s,p,n,(0,0,1),oval(r,r,16),lt)
  # webbed fins behind the cheeks
  e=H+V(h*.19,-.04,-.0);k=1.45 if big else 1
  for i,a in enumerate(np.linspace(-.35,.95,5 if big else 4)):m.leaf(e,(h*.8,-.78,a),.36*k*(1-.09*abs(i-1.6)),.095*k,'9fd8f6','4a93e0',(h*.55,.6,.3),.06,.25,.8,peak=.66,kind=SATIN)
  if not big:m.leaf(e,(h*.8,-.78,.25),.30,.10,'cbeefd','7cc4ee',(h*.55,.7,.3),.05,.2,.9,peak=.6)
  if big:
   for i in range(0 if RIDE[0] else 3):m.leaf((h*.13,-.02-.24*i,.74-.05*i),(h*.55,-.75,.5),.26-.03*i,.07,'8fd2f5','3f7fd6',(h,.2,.4),.05,.2,.8)
 p,n=s.at(H+V(0,.22,-.05),(0,1,.35));m.ball(p,(.05,.036,.032),'1d1828',SATIN,14,n)
 grin(m,s,H+V(0,.18,-.10),(0,1,-.12),.095,.095,smile=.5)
 claws(m,F,.10,'fffaf0',.07 if not big else .11,.026 if not big else .034)
 B=V(tail[-1])+V(0,.02,.20 if not big else .24);r=.185 if not big else .235;m.ball(B,r,'58b4f2',GEM,26);m.ball(B+V(-.05,.10,.09)*(r/.185),(r*.3,r*.3,r*.2),'f4fcff',GLOW,12,(-.4,.7,.6))
 for d in ((.09,.13,.02),(-.10,.13,-.06)):m.ball(B+V(d)*(r/.185),r*.12,'d6f3ff',GLOW,8)
 if big:crown(m,H+V(0,-.02,.20),.17,'2f7be8')
 return m
def crown(m,p,r,gem,tilt=0,h=.17):
 g='f2b52b';n=30;v=[];p=V(p)
 for j in range(n):
  a=2*pi*j/n;k=(cos(a*5)+1)/2;top=.07+h*k**1.6
  for rr,z in ((1,0),(1.03,.06),(1.12+.05*k,top),(.98,top),(.9,0)):v.append(p+V(r*rr*sin(a),r*rr*cos(a),z))
 f=[(j*5+i,((j+1)%n)*5+i,((j+1)%n)*5+i+1,j*5+i+1) for j in range(n) for i in range(4)];m.mesh(v,f,g,METAL)
 m.loft([p+V(r*1.05*sin(a),r*1.05*cos(a),.025) for a in np.linspace(0,2*pi,25)],[.026]*25,'d8901c',8,METAL,cap=False)
 for i in range(5):
  a=2*pi*i/5;m.ball(p+V(r*1.19*sin(a),r*1.19*cos(a),.07+h+.02),.03,'ffd765',METAL,10)
  m.ball(p+V(r*1.10*sin(a),r*1.10*cos(a),.085),(.036,.045,.02),gem if i%2==0 else 'e23b3b',GEM,10,(sin(a),cos(a),0))
A={'leafenn':lambda t,w=0:fox(t,w),'hainfenn':lambda t,w=0:fox(t,w,True),'glutdrak':drake,'glutling':lambda t,w=0:dragon(t,w,False),'blubbi':lambda t,w=0:seal(t,w),'blubbon':lambda t,w=0:seal(t,w,True)}
