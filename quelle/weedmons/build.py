"""Render all Weedmon sheets without Blender.

  python3 build.py                 everything
  python3 build.py ruhe            resting poses (mons, evolutions, rivals0-2, young)
  python3 build.py lauf glutdrak   walk cycles, optionally of single forms
  python3 build.py reiten 1        riding sheets mount0-44, see reiten.py, uses ../people.py
"""
import sys
from multiprocessing import Pool
from shoot import *
import modelle_a
from modelle_g import ALL,D,V,unit,mix,GLOW,SATIN,sin,cos,pi
from rider import space
from forms import Model
from reiten import MEHR,clear,seat,model
OUT=HERE+'../../'
SHEETS={
 'mons':['glutdrak','blubbi','honigwirr','pilzknirps','mooskrabb','minzhopp','leafenn'],
 'evolutions':['hainfenn','blubbon','honigfuerstin','pilzmeister'],
 'rivals0':['mx1428','mx0391','mx1747','mx0319','mx0975','mx1705'],
 'rivals1':['sturmfalke','wolkenschaf','daemmerflaum','flockenrobbe','gletscherrobbe','pingeis'],
 'rivals2':['zitterigel','donnerigel','sturmling','glutling','glutferkel','teichkroet','hornkaefer'],
 'young':['mx1746','mx1704']
}
# Newer forms have a resting sheet of their own, loaded when they first appear.
SHEETS.update({'mon-'+id:[id] for id in D})
people=open(HERE+'../people.py').read()
def resting(id,j):
 m=ALL[id](j*pi/4);turn,look,pitch=m.view or ((.98,-.42,PITCH) if m.idle is None else (m.idle,0,PITCH));return shoot(m,turn,look=look,pitch=pitch)
def walking(id,j):
 m=ALL[id](j*pi/4,1);return [shoot(m,a) for a in(0,-pi/2,pi)]
def rider(look,t):
 """Geometry of the hero from people.py, seated, in local coordinates."""
 ns=space(people);rig=ns['rig'];ns['character'](.27*sin(t),ns['looks'][look],riding=True)
 v=np.array(rig.v,float);v[:,1]*=-1;names=list(rig.pal);cols=[mix(c.strip('#!~'),c.strip('#!~'),0) for c in names];kind=[1 if c[0]=='!' else 2 if c[0]=='~' else 0 for c in names]
 return v,np.array(rig.t),np.array(rig.m),np.array(rig.sm),cols,kind
def saddle(m,y,z,h=0):
 m.ball((0,y,z),(.33,.30,.10),'6a3420',SATIN,24);m.ball((0,y,z+.045),(.27,.25,.085),'e2993a',SATIN,24)
def wings(m,t):
 fl=sin(t);O=V(0,.10,.78)
 for h in(-1,1):
  up=.30+.55*fl;BK=unit((0,-.85,-.42));D=lambda a:unit((h*cos(a),-.12,sin(a)));sh=O+V(h*.22,0,0);arm=[sh,sh+D(up+.25)*.42,sh+D(up+.25)*.42+D(up-.05)*.56];m.loft(arm,[.085,.065,.02],'7d2416',10)
  for i in range(8):
   q=i/7;o=arm[0]*(1-q*2)+arm[1]*q*2 if q<.5 else arm[1]*(2-2*q)+arm[2]*(2*q-1);d=unit(D(up)*(.10+.85*q)+BK*(1.05-.65*q));N=unit(np.cross(D(up),BK));N=N if N[2]>0 else -N
   m.leaf(o,d,.54+.16*sin(q*pi),.15,'c93413','ffb12c',N,.06,.12,.72,peak=.55);m.leaf(o+N*.03,d,.32,.10,'ef6a1a','ffd04a',N,.06,.12,.85,peak=.5)
R=['hainfenn','glutdrak','mx0975','blubbon','gletscherrobbe','sturmfalke','glutdrak']
SEAT=[(-.10,1.00),(.0,.83),(-.05,1.03),(-.10,.74),(-.08,.60),(-.08,.86),(.0,.83)]
GROW=[1.50,1.50,1.40,1.38,1.34,1.55,1.36]
def pair(k,look,j):
 t=j*pi/4;modelle_a.RIDE[0]=True
 if k>6:
  kind,id=MEHR[k-7];m=model(kind,id,t);y,z,g,up=seat(model(kind,id,0),kind,id);clear(m,y,z);z+=.012*sin(t)
  saddle(m,y,z);m.scale*=g;m.lift=up+(.05*abs(sin(t)) if kind=='land' else 0)
 else:
  m=ALL[R[k]](t,1 if k<3 or k==5 else 0);y,z=SEAT[k]
  b=.045*sin(t) if k==5 else .012*sin(t);z+=b
  if k==6:wings(m,t)
  saddle(m,y,z);m.scale*=GROW[k];m.lift=[.0,.07*abs(sin(t)),.06*abs(sin(t)),-.20,-.17,-.10,.05][k]
 # Undo the later mount transform so that the rider keeps its own proportions.
 s=m.scale;sy=m.sy;v,f,mi,sm,cols,kind=rider(look,t)
 p=np.stack([v[:,0]*.92,v[:,1]*.92+.066*np.maximum(0,v[:,2]-.9),(v[:,2]-.65)*.91],1)
 p[:,2]+=(z+.075)*s;p[:,1]+=(y-m.cy)*sy*s
 q=np.stack([p[:,0]/s,p[:,1]/(s*sy)+m.cy,p[:,2]/s],1);necks,m.necks=m.necks,[]
 body=m.parts;m.parts=[]
 for i,c in enumerate(cols):
  for flag in(True,False):
   w=(mi==i)&(sm==flag)
   if w.any():m.mesh(q,f[w],c,kind[i],bool(flag))
 riderparts=m.parts;return m,body,riderparts,necks
def shot(k,look,j,turn,spp=36):
 m,b,r,nk=pair(k,look,j)
 # The head of the mount is warped on its own, the rider is not.
 from forms import Model
 out=[]
 a=Model();a.parts=b;a.scale,a.sy,a.cy,a.lift,a.necks=m.scale,m.sy,m.cy,m.lift,nk
 c=Model();c.parts=r;c.scale,c.sy,c.cy,c.lift=m.scale,m.sy,m.cy,m.lift
 class Both:
  def data(s,*x):A=a.data(*x);C=c.data(*x);return [np.concatenate([p,q]) for p,q in zip(A,C)]
 return [shoot(Both(),tr,180,36,124.5,spp) for tr in turn]
if __name__=='__main__':
 job=sys.argv[1] if len(sys.argv)>1 else 'alles';names=sys.argv[2:]
 with Pool(os.cpu_count()) as pool:
  def save(rows,name,q):img(np.vstack([np.hstack(r) for r in rows])).save(OUT+name+'.webp',quality=q,method=6);print(name,flush=True)
  if job in('ruhe','alles'):
   for name,ids in SHEETS.items():
    if names and name not in names:continue
    o=pool.starmap(resting,[(i,j) for i in ids for j in range(8)],1);save([o[r*8:r*8+8] for r in range(len(ids))],name,92)
  if job in('lauf','alles'):
   for id in names or ALL:
    o=pool.starmap(walking,[(id,j) for j in range(8)],1);save([[f[r] for f in o] for r in range(3)],'walk-'+id,90)
  if job in('reiten','alles'):
   for k in map(int,names or range(7+len(MEHR))):
    o=pool.starmap(shot,[(k,l,j,(0,-pi/2,pi)) for l in range(4) for j in range(8)],1);save([[o[l*8+j][v] for j in range(8)] for l in range(4) for v in range(3)],'mount%d'%k,92)
