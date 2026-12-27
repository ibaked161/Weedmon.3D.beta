"""Mounts beyond the first seven: where the rider sits and how large the mount is.
id, kind, then optional changes: y (along the back), z (seat height), g (growth), lift."""
from forms import *
LAND='glutkeiler rindenbaer felsbock raureiffuchs kieselkatz gletscherluchs hagelhirsch blitzlaeufer nachtgalopp waldurbaer gipfelbock lavadrakon eisgeweih reifschweif reifpanda lavastachler mw286 mw201 mw281 mw310'.split()
SWIM='wellenhai kaiserpingeis korallenaxol brandungsmanta schaumrochen narwalkoenig mw362 runenoktopus mw377'.split()
FLY='mondflatter funkenfalter sonnenphoenix donnerrabe kosmowacht nachtgalopp mondorakel mondkauz mw310'.split()
MEHR=[('land',i) for i in LAND]+[('swim',i) for i in SWIM]+[('fly',i) for i in FLY]
SITZ={
 'glutkeiler':dict(g=1.24,dz=-.16),'rindenbaer':dict(y=-.40,z=.96,g=1.30),'felsbock':dict(y=-.24),
 'kaiserpingeis':dict(y=-.24,z=1.02,g=1.15),'brandungsmanta':dict(g=1.85,lift=-.10),'schaumrochen':dict(g=1.58,lift=-.10),
 'narwalkoenig':dict(g=1.75),'mw362':dict(g=1.6),'runenoktopus':dict(y=-.16,g=1.0,lift=-.35),'mw377':dict(y=-.16,g=1.10,lift=-.28),
 ('fly','mw310'):dict(g=1.62),'mondflatter':dict(y=-.26,g=1.20),'mondkauz':dict(y=-.34,z=.84,g=1.06),'mondorakel':dict(y=-.34,z=.84,g=1.14),
}
# Forms that fold their wings, or have none, spread some to fly.
WEIT=('mondkauz','mondorakel')
FEDERN={'kosmowacht':(.10,.80,('6a34c8','ffe49a','8a54e0'),1.00),'nachtgalopp':(.12,1.02,('5a3cc0','e0ccff','8a64e0'),1.18)}
def model(kind,id,t):
 from modelle_g import ALL
 from baukasten import K,birdy,deep,plume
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
