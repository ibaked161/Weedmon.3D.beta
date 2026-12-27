"""Mounts beyond the first seven: where the rider sits and how large the mount is.
id, kind, then optional changes: y (along the back), z (seat height), g (growth), lift."""
from forms import *
LAND='glutkeiler rindenbaer felsbock raureiffuchs kieselkatz gletscherluchs hagelhirsch blitzlaeufer nachtgalopp waldurbaer gipfelbock lavadrakon eisgeweih reifschweif reifpanda lavastachler mw286 mw201 mw281 mw310'.split()
SWIM='wellenhai kaiserpingeis korallenaxol brandungsmanta schaumrochen narwalkoenig mw362 runenoktopus mw377'.split()
FLY='mondflatter funkenfalter sonnenphoenix donnerrabe kosmowacht nachtgalopp mondorakel mondkauz mw310'.split()
MEHR=[('land',i) for i in LAND]+[('swim',i) for i in SWIM]+[('fly',i) for i in FLY]
SITZ={
 'glutkeiler':dict(g=1.24,dz=-.16),'rindenbaer':dict(y=-.06,g=1.42),'felsbock':dict(y=-.24),'gipfelbock':dict(y=-.22),'mw281':dict(y=-.20),
 'kaiserpingeis':dict(y=-.24,z=1.02,g=1.15),'brandungsmanta':dict(g=1.85,lift=-.10),'schaumrochen':dict(g=1.58,lift=-.10),
 'narwalkoenig':dict(g=1.75),'mw362':dict(g=1.6),'runenoktopus':dict(y=-.50,z=1.06,g=1.22,lift=-.34),'mw377':dict(y=-.60,z=.92,g=1.24,lift=-.26),
 ('fly','mw310'):dict(g=1.62),'mondflatter':dict(y=-.26,g=1.20),'mondkauz':dict(y=-.34,z=.84,g=1.06),'mondorakel':dict(y=-.34,z=.84,g=1.14),
}
# Forms that fold their wings, or have none, spread some to fly.
WEIT=('mondkauz','mondorakel')
FEDERN={'kosmowacht':(.10,.80,('6a34c8','ffe49a','8a54e0'),1.00),'nachtgalopp':(.12,1.02,('5a3cc0','e0ccff','8a64e0'),1.18)}
def baer(t):
 """Rindenbaer on all fours: it sits upright otherwise and could only carry pickaback."""
 from baukasten import quad
 from modelle_g import moos,pilz,blaetter,unit
 S=dict(c='7a4a20',belly='e4b478',muzzle='e4b478',p='6a3e1a',claw='f4e4c4',leg=.32,fat=.31,long=.36,neck=.16,head=.33,snout=.12,nose=.46,lw=.135,lean=.75,ears='round',ek=.95,ei='c08850',eye='e09410',es=1.0,jaw=0,fang=0)
 m=quad(S)(t,1);z=.32+.31*.85;b=.012*sin(t);s=Skin(.05);s.tube([(0,-.38,z),(0,0,z+b),(0,.28,z+.04+b)],[.30,.29,.33],'000000')
 for i,(y,a) in enumerate([(y,a) for y in(-.44,-.20,.06) for a in(-1.05,1.05)]+[(-.46,-.4),(-.46,.4)]):o,n=s.at((0,y,z),(sin(a),0,cos(a)));moos(m,o+n*.02,n,.20,16,seed=i)
 for h in(-1,1):
  for y,q,w in((.20,.10,.13),(.06,-.02,.115)):o,n=s.at((0,y,z),(h,0,q*2));pilz(m,o,n,w)
 B=V(.02,-.52,z+.22+b);A=[B,B+V(.02,-.04,.20),B+V(-.01,-.05,.38)];m.loft(A,[.06,.045,.028],'6a4018',9)
 for d in((.8,0,.6),(-.8,.1,.55),(0,-.6,.8)):e=A[1]+unit(d)*.26;m.loft([A[1],e],[.032,.018],'6a4018',7);blaetter(m,e,[V(d)*.6+V(0,.15,.5),V(d)+V(.1,.5,-.1),V(d)+V(-.1,-.5,0)],.20,.08,('4c9410','a4d43c'),(0,.6,.6))
 blaetter(m,A[2],[(0,.1,1),(.8,.2,.5),(-.8,.2,.5)],.22,.085,('4c9410','a4d43c'),(0,.7,.5));m.scale=.95;return m
def model(kind,id,t):
 from modelle_g import ALL
 from baukasten import K,birdy,deep,plume
 if id=='rindenbaer':return baer(t)
 if id=='mw281':from baukasten import quad;return quad(deep(dict(K[id][1],mane=('ffb01c','ee4408',.44))))(t,1)
 if kind=='fly' and id in WEIT:return birdy(deep(dict(K[id][1],auf=1,fly=1,ws=1.02)))(t,0)
 m=ALL[id](t,1 if kind=='land' else 0)
 if kind=='fly' and id in FEDERN:
  y,z,c,k=FEDERN[id]
  for h in(-1,1):plume(m,(h*.14,y,z),h,t,c,k)
 return m
def clear(m,y,z):
 """Remove crystals, plants and spikes where the saddle goes; the body itself stays."""
 keep=[]
 m.parts=[q for q in m.parts if len(q[0])]
 for q in m.parts:
  p=np.asarray(q[0]).reshape(-1,3);lo,hi=p.min(0),p.max(0);c=(lo+hi)/2
  small=(hi-lo)[:2].max()<.62
  if small and abs(c[0])<.36 and y-.36<c[1]<y+.40 and hi[2]>z-.02:continue
  keep.append(q)
 m.parts=keep
def seat(m,kind,id):
 o=SITZ.get((kind,id)) or SITZ.get(id) or {}
 m.parts=[q for q in m.parts if len(q[0])]
 big=max(m.parts,key=lambda q:np.ptp(np.asarray(q[0]).reshape(-1,3),axis=0).prod());p=np.asarray(big[0]).reshape(-1,3)
 y=o.get('y',-.10)
 if 'z' in o:z=o['z']
 else:
  w=(np.abs(p[:,0])<.12)&(np.abs(p[:,1]-y)<.12);z=np.percentile(p[w][:,2],97)-.02+o.get('dz',0) if w.any() else .8
 return y,float(z),o.get('g',1.45),o.get('lift',{'land':0,'swim':-.18,'fly':0}[kind])
