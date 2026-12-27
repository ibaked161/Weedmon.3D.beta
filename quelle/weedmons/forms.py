"""Sculpting kit for the Weedmons. +Y is forward, Z is up, the ground is z=0.

Bodies are smooth unions of tapered limbs (see field.c) turned into a mesh. Faces,
spots and stripes are shapes projected onto that mesh. Leaves, crystals, feathers and
flames are separate surfaces with colour gradients.
"""
import ctypes,subprocess,os,json
import numpy as np
from math import *
from skimage.measure import marching_cubes
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
BIN='/tmp/weedmon-render/'
def build(src,out,*flags):
 if not os.path.exists(BIN+out) or os.path.getmtime(BIN+out)<os.path.getmtime(HERE+src):
  os.makedirs(BIN,exist_ok=True);subprocess.run(['gcc','-O3','-march=native','-ffast-math',*flags,HERE+src,'-o',BIN+out,'-lm'],check=True,stderr=subprocess.DEVNULL)
 return BIN+out
L=ctypes.CDLL(build('field.c','field.so','-shared','-fPIC'));F32=np.float32
fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
V=lambda *a:np.array(a[0] if len(a)==1 else a,float)
def unit(v):
 v=V(v);return v/(np.linalg.norm(v)+1e-12)
def rgb(c):
 if isinstance(c,str):return np.array([int(c[i:i+2],16)/255 for i in (0,2,4)])**2.2
 return np.asarray(c,float)
def mix(a,b,t):return rgb(a)*(1-t)+rgb(b)*t
MATTE,GLOW,METAL,GEM,SATIN,FIRE=0,1,2,3,4,5
class Skin:
 """One smooth body. k is the softness of the joints between its parts."""
 def __init__(s,k=.05):s.p=[];s.c=[];s.k=k;s.w=[]
 def limb(s,a,b,r,q,c):
  s.p.append([0,*a,*b,r,q,0,0,0,0,0,0,0]);s.c.append(rgb(c));return s
 def tube(s,pts,rs,c):
  cs=c if isinstance(c,(list,tuple)) else [c]*len(pts)
  for i in range(len(pts)-1):s.limb(pts[i],pts[i+1],rs[i],rs[i+1],cs[i])
  return s
 def blob(s,p,r,c,pitch=0,yaw=0,roll=0):
  r=(r,)*3 if np.isscalar(r) else r
  a,b,g=cos(pitch),sin(pitch),0
  X=np.array([[1,0,0],[0,a,b],[0,-b,a]]);a,b=cos(yaw),sin(yaw);Z=np.array([[a,b,0],[-b,a,0],[0,0,1]])
  a,b=cos(roll),sin(roll);Y=np.array([[a,0,-b],[0,1,0],[b,0,a]])
  s.p.append([1,*p,*r,*(Y@X@Z).ravel()]);s.c.append(rgb(c));return s
 @property
 def P(s):return np.array(s.p,F32)
 def d(s,q):
  q=np.ascontiguousarray(q,F32).reshape(-1,3);o=np.zeros(len(q),F32);P=s.P
  L.eval(fp(P),len(P),ctypes.c_float(s.k),fp(q),ctypes.c_long(len(q)),fp(o));return o
 def normal(s,q):
  q=np.asarray(q,float).reshape(-1,3);e=.004
  g=np.stack([s.d(q+np.eye(3)[i]*e)-s.d(q-np.eye(3)[i]*e) for i in range(3)],1)
  return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
 def march(s,o,d,far=2.):
  """First surface point on each ray."""
  o=np.array(o,float).reshape(-1,3);d=np.broadcast_to(V(d),o.shape);t=np.zeros(len(o))
  for _ in range(60):t+=np.clip(s.d(o+d*t[:,None]),-.05,.2)*.8
  return o+d*np.minimum(t,far)[:,None]
 def at(s,c,d):
  """Surface point seen from c in direction d, with its normal."""
  d=unit(d);p=s.march(V(c)+d*1.4,-d)[0];return p,s.normal(p)[0]
 def colour(s,q,soft=.035):
  P=s.P;q=np.ascontiguousarray(q,F32);o=np.zeros((len(q),len(P)),F32)
  L.each(fp(P),len(P),fp(q),ctypes.c_long(len(q)),fp(o))
  w=np.exp(-(o-o.min(1,keepdims=True))/soft);w/=w.sum(1,keepdims=True);return w@np.array(s.c)
class Model:
 def __init__(m):m.parts=[];m.scale=1;m.lift=0;m.sy=1;m.cy=0;m.necks=[];m.idle=None;m.view=None
 def neck(m,p,d,scale=1.,soft=.22):
  """Everything beyond p in direction d belongs to the head: it may turn and grow."""
  m.necks.append((V(p),unit(d),scale,soft))
 def mesh(m,v,f,c,kind=0,smooth=True,n=None):
  v=np.asarray(v,float);f=np.asarray(f,int)
  if len(f) and f.shape[1]==4:f=np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]])
  c=rgb(c) if isinstance(c,str) else np.asarray(c,float)
  if c.ndim==1:c=np.broadcast_to(c,v.shape)
  p=v[f];g=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);a=np.linalg.norm(g,axis=1)
  ok=a>1e-12;f=f[ok];g=g[ok]
  if n is None and smooth:
   n=np.zeros_like(v)
   for i in range(3):np.add.at(n,f[:,i],g)
   n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-15
  g=g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-15)
  nn=n[f] if smooth else np.repeat(g[:,None],3,1)
  m.parts.append((v[f],nn,np.asarray(c)[f],np.full(len(f),kind)))
 def skin(m,s,paint=None,h=.026,kind=0,soft=.035):
  P=s.P;r=np.where(P[:,0]<.5,np.maximum(P[:,7],P[:,8]),P[:,4:7].max(1))[:,None]
  e=np.concatenate([P[:,1:4]-r,P[:,1:4]+r]+([(P[:,4:7]-r)[P[:,0]<.5],(P[:,4:7]+r)[P[:,0]<.5]]))
  lo=(e.min(0)-.12).astype(F32);n=np.ceil((e.max(0)+.12-lo)/h).astype(int);o=np.zeros(n,F32)
  L.grid(fp(P),len(P),ctypes.c_float(s.k),fp(lo),ctypes.c_float(h),*[int(i) for i in n],fp(o))
  v,f,_,_=marching_cubes(o,0);v=v*h+lo;nn=s.normal(v);c=s.colour(v,soft)
  if paint:c=paint(v,nn,c)
  m.mesh(v,f[:,::-1],c,kind,n=nn);return s
 def ball(m,p,r,c,kind=0,n=18,d=(0,0,1),up=(0,1,0)):
  """Ellipsoid whose third radius points along d."""
  r=(r,)*3 if np.isscalar(r) else r;w=unit(d);u=np.cross(up,w);u=unit(u) if np.linalg.norm(u)>1e-3 else unit(np.cross((1,.2,0),w));q=np.cross(w,u)
  a=np.linspace(0,pi,n//2+1);b=np.linspace(0,2*pi,n+1)[:-1]
  s=np.array([[sin(i)*cos(j),sin(i)*sin(j),cos(i)] for i in a for j in b])
  v=V(p)+s[:,:1]*r[0]*u+s[:,1:2]*r[1]*q+s[:,2:]*r[2]*w
  k=n;f=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n//2) for j in range(k)]
  m.mesh(v,f,c,kind)
 def decal(m,s,p,n,up,poly,c,kind=0,off=.006,rings=5):
  """Project a flat, star shaped outline onto a skin."""
  n=unit(n);up=V(up);up=unit(up-n*np.dot(up,n));x=np.cross(up,n)
  poly=np.array(poly,float);k=len(poly);ce=poly.mean(0);v=[ce]
  for i in range(1,rings+1):v.extend(ce+(poly-ce)*i/rings)
  v=np.array(v);q=V(p)+v[:,:1]*x+v[:,1:]*up+n*.22;q=s.march(q,-n,.5);nn=s.normal(q)
  f=[(0,1+j,1+(j+1)%k) for j in range(k)]
  f=[(a,b,b2,b2) for a,b,b2 in f]+[(1+i*k+j,1+(i+1)*k+j,1+(i+1)*k+(j+1)%k,1+i*k+(j+1)%k) for i in range(rings-1) for j in range(k)]
  m.mesh(q+nn*off,f,c,kind,n=nn)
 def loft(m,pts,rs,c,n=14,kind=0,flat=1.,normal=(0,0,1),smooth=True,cap=True):
  """Round or flattened tube through pts; c may be a list of colours."""
  pts=np.array(pts,float);k=len(pts);T=np.gradient(pts,axis=0);v=[];cc=[]
  cs=c if isinstance(c,(list,tuple)) else [c]*k
  N=V(normal);prev=None
  for i in range(k):
   t=unit(T[i]);a=N-t*np.dot(N,t) if prev is None else prev-t*np.dot(prev,t);a=unit(a);prev=a;b=np.cross(t,a)
   r=rs[i];r=(r,r*flat) if np.isscalar(r) else r
   for j in range(n):
    g=2*pi*j/n;v.append(pts[i]+b*cos(g)*r[0]+a*sin(g)*r[1]);cc.append(rgb(cs[i]))
  f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]
  if cap:
   for e,i in ((0,0),(1,k-1)):
    v.append(pts[i]);cc.append(rgb(cs[i]));z=len(v)-1
    f+=[(z,i*n+(j+1)%n,i*n+j,i*n+j) if not e else (z,i*n+j,i*n+(j+1)%n,i*n+(j+1)%n) for j in range(n)]
  m.mesh(v,f,np.array(cc),kind,smooth)
 def horn(m,p,d,l,r,c,tip=None,bend=(0,0,0),kind=0,n=12,steps=9,flat=1.,normal=(0,0,1),power=.8):
  d=unit(d)*l;b=V(bend)*l;s=np.linspace(0,1,steps)
  pts=[V(p)+d*i+b*i*i for i in s];m.loft(pts,[max(.004,r*(1-i)**power) for i in s],[mix(c,c if tip is None else tip,i) for i in s],n,kind,flat,normal)
 def leaf(m,p,d,l,w,c,tip=None,normal=(0,0,1),curl=.25,fold=.22,vein=.74,kind=0,peak=.42,side=0,steps=12):
  """Pointed leaf, feather or fur tuft with a folded middle rib."""
  d=unit(d);N=V(normal);N=unit(N-d*np.dot(N,d));x=np.cross(d,N);v=[];cc=[]
  for i in range(steps+1):
   s=i/steps;q=s/peak if s<peak else (1-s)/(1-peak);wd=w*max(.012,sin(q*pi/2)**.85)
   o=V(p)+d*l*s+N*curl*l*(s*s)+x*side*l*s*s;k=mix(c,c if tip is None else tip,s)
   for j in (-1,-.55,0,.55,1):
    v.append(o+x*wd*j+N*(abs(j)*wd*fold-wd*.05));cc.append(k*(vein if j==0 else 1-.10*abs(j)))
  f=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(steps) for j in range(4)]
  m.mesh(v,f,np.array(cc),kind)
 def crystal(m,p,d,l,r,c,tip=None,n=6,kind=GEM,shoulder=.62,seed=0,flat=1.):
  d=unit(d);a=unit(np.cross(d,(.31,.2,.9)));b=np.cross(d,a);R=np.random.RandomState(int(abs(seed)*977)%99991)
  rows=[(-.05,.62),(shoulder*.55,1),(shoulder,.86),(1,.02)]
  v=[V(p)+d*l*s+(a*cos(2*pi*j/n+seed)+b*sin(2*pi*j/n+seed)*flat)*r*k for s,k in rows for j in range(n)]
  for i in range(3):
   for j in range(n):
    q=[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j];z=mix(c,tip or c,(i+.5)/3)*(.50+.42*R.rand())
    m.mesh(np.array(v)[q],[(0,1,2,3)],np.clip(z,0,1),kind,False)
 def rock(m,p,r,c,seed=0,kind=0,squash=(1,1,1),n=34,cut=.86):
  """Faceted boulder: a sphere cut by random planes."""
  R=np.random.RandomState(int(abs(seed)*977)%99991);D=R.normal(size=(n,3));D/=np.linalg.norm(D,axis=1,keepdims=True);H=cut+.18*R.rand(n)
  from scipy.spatial import HalfspaceIntersection,ConvexHull
  try:pts=HalfspaceIntersection(np.c_[np.r_[D,-D[:8]],-np.r_[H,H[:8]]],np.zeros(3)).intersections
  except Exception:return
  pts=np.clip(pts,-1.3,1.3)*np.array(squash)*r;h=ConvexHull(pts);v=pts+V(p)
  for s,e in zip(h.simplices,h.equations):
   q=v[s];
   if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),e[:3])<0:q=q[::-1]
   z=int(abs(e[:3]@[91,57,131])*7)%7;m.mesh(q,[(0,1,2)],np.clip(rgb(c)*(.84+.05*z),0,1),kind,False)
 def flame(m,p,l,r,t,lean=(0,-.2,0),seed=0,cols=('ffe066','ff9d1c','ef4a12')):
  """Licking tongues, bright at the root."""
  for i,(a,k,w) in enumerate([(0,1,1),(1.9,.72,.62),(4.1,.6,.6),(5.4,.46,.5)]):
   o=V(cos(a),sin(a),0)*r*(.55 if i else 0);s=np.linspace(0,1,12);sw=.13*l*sin(t+i*1.7+seed)
   pts=[V(p)+o*(1-.3*q)+V(lean)*l*q*q+V(sw*sin(q*4+i),sw*cos(q*3+i)*.6,l*k*q) for q in s]
   m.loft(pts,[max(.004,r*w*(sin(min(1,(q+.012)/.27)*pi/2) if q<.26 else (1-(q-.26)/.74)**1.15)) for q in s],[mix(cols[0],cols[1],min(1,q*2.1)) if q<.48 else mix(cols[1],cols[2],(q-.48)/.52) for q in s],14,GLOW)
 def blaze(m,p,size,t):
  """Large fire with one tall curling tongue and smaller ones around it."""
  s=Skin(.024);p=V(p);z=size;r=.20*z;s.blob(p+V(0,0,.22*z),(r*1.25,r*1.25,.24*z),'ffd23a')
  for a,l,w,ph in((0,1.0,.15,0),(.5,.60,.10,1.3),(1.57,.50,.09,2.6),(2.7,.68,.10,4.0),(3.75,.48,.09,5.1),(4.71,.56,.09,3.2),(5.75,.46,.085,.6)):
   o=V(cos(a),sin(a),0)*(0 if l==1 else r*.95);k=np.linspace(0,1,8);g=.06*z*sin(t+ph)
   pts=[p+o*(1+.62*sin(q*pi*.62)-.25*q*q)+V(g*q*q+(.10*z*sin(q*5.2+.4) if l==1 else 0),(-.10*z*sin(q*5.2+.4) if l==1 else 0)+g*q,.12*z+l*z*q*(1+.05*sin(t+ph*2))) for q in k]
   s.tube(pts,[max(.006,w*z*(1-q)**.85) for q in k],'ffd23a')
  def paint(v,n,c):
   q=np.clip((v[:,2]-p[2])/(1.15*z),0,1);d=np.hypot(v[:,0]-p[0],v[:,1]-p[1])/z
   a=np.clip(q*2.1+d*.55,0,1)[:,None];b=np.clip(q*1.9-.75,0,1)[:,None]
   return (rgb('fff3a6')*(1-a)+rgb('ffab14')*a)*(1-b)+rgb('f0400c')*b
  m.skin(s,paint,h=.022,kind=FIRE)
 def blade(m,p,d,l,w,c='c23c0e',tip='ffb428',bend=(0,0,0),normal=(1,0,0),flat=.42,ridges=5):
  """Thick, ribbed horn plate."""
  d=unit(d)*l;b=V(bend)*l;q=np.linspace(0,1,ridges*3+1)
  m.loft([V(p)+d*i+b*i*i for i in q],[max(.004,w*(.50+.50*sin(min(1,i/.36)*pi/2))*(1-max(0,i-.30)/.70)**.80*(1.05 if j%3==1 else .97)) for j,i in enumerate(q)],[mix(c,tip,min(1,.12+i*1.15))*(.66 if j%3==0 else 1) for j,i in enumerate(q)],14,SATIN,flat,normal)
 def flower(m,p,d,r,c,heart,n=5,up=.35,tip=None):
  d=unit(d);a=unit(np.cross(d,(.3,.5,.8)));b=np.cross(d,a)
  for i in range(n):
   g=2*pi*i/n;q=a*cos(g)+b*sin(g);m.leaf(V(p)+d*r*.08,q+d*up,r,r*.42,c,tip,d,.12,.2,.95,peak=.62,steps=7)
  m.ball(V(p)+d*r*.13,(r*.24,r*.24,r*.16),heart,d=d,n=10)
 def data(m,turn,pitch,off=(0,0,0),look=0.,nod=0.):
  p,n,c,k=[np.concatenate([q[i] for q in m.parts]) for i in range(4)]
  for o,d,sc,soft in m.necks:
   w=np.clip(((p-o)@d)/soft+.5,0,1);w=w*np.clip((p[...,1]-o[1]+.8)/.2,0,1);w=(w*w*(3-2*w))[...,None];a=look*w[...,0];b=nod*w[...,0]
   def turned(q):
    x,y,z=q[...,0],q[...,1],q[...,2];y,z=y*np.cos(b)-z*np.sin(b),y*np.sin(b)+z*np.cos(b)
    return np.stack([x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a),z],-1)
   p=o+turned(p-o)*(1+(sc-1)*w);n=turned(n)
  p=(p-V(0,m.cy,0))*V(1,m.sy,1)
  a,b=cos(turn),sin(turn);R=np.array([[a,-b,0],[-b,-a,0],[0,0,1]]);R=np.array([[1,0,0],[0,cos(pitch),-sin(pitch)],[0,sin(pitch),cos(pitch)]])@R
  # R mirrors one axis like the town renders, so the winding is flipped below.
  return ((p*m.scale+V(0,0,m.lift))@R.T+V(off))[:,::-1],(n@R.T)[:,::-1],c[:,::-1],k
def mouth(w,h,smile=.35):
 """Open smile: curved upper lip, round lower jaw."""
 a=[(x,smile*w*(x/w)**2) for x in np.linspace(-w,w,13)]
 return a+[(w*cos(g),smile*w-h*sin(g)*(1+smile*w/h)) for g in np.linspace(0,pi,15)[1:-1]]
def oval(a,b,n=22,x=0,y=0,rot=0):
 return [(x+a*cos(g)*cos(rot)-b*sin(g)*sin(rot),y+a*cos(g)*sin(rot)+b*sin(g)*cos(rot)) for g in np.linspace(0,2*pi,n,endpoint=False)]
def eye(m,s,c,d,r,iris='6a3a1e',up=(0,0,1),white=None,slit=False,tall=1.18,look=(0,0),dark='1d1420',lid=None):
 """Glossy eye resting on the skin in direction d from c."""
 p,n=s.at(c,d);U=V(up);U=unit(U-n*np.dot(U,n));X=np.cross(U,n)
 at=lambda x,y,z:p+X*x*r+U*y*r+n*z*r
 m.ball(at(0,0,-.12),(r*1.06,r*tall*1.06,r*.42),dark,SATIN,22,n,U)
 if white:m.ball(at(0,0,-.05),(r*.95,r*tall*.95,r*.42),white,SATIN,22,n,U)
 lx,ly=look;k=.66 if white else .84
 m.ball(at(lx,ly-.08*(not white),.02),(r*k,r*tall*k,r*.42),iris,SATIN,22,n,U)
 m.ball(at(lx,ly+(.06 if not white else 0),.085),(r*(.22 if slit else k*.74),r*tall*k*(.86 if slit else .77),r*.4),'120c14',SATIN,18,n,U)
 m.ball(at(lx-.28,ly+.4,.3),(r*.26,r*.3,r*.2),'ffffff',GLOW,12,n,U)
 m.ball(at(lx+.24,ly-.42,.3),(r*.12,r*.13,r*.16),'ffffff',GLOW,10,n,U)
 if lid:m.ball(at(0,.86,.0),(r*1.25,r*.42,r*.56),lid,0,16,n,unit(U+X*.0))
 return p,n
def grin(m,s,c,d,w,h,up=(0,0,1),smile=.35,inner='7c1f2b',tongue='ef7d86',teeth=False):
 p,n=s.at(c,d);m.decal(s,p,n,up,mouth(w*1.1,h*1.08,smile),'3a1418',off=.004);m.decal(s,p,n,up,mouth(w,h,smile),inner,off=.008)
 if tongue:m.decal(s,p,n,up,oval(w*.56,h*.34,18,0,smile*w-h*(.98)),tongue,off=.013)
 return p,n
def plate(m,p,X,Y,poly,th,c,kind=0,edge=None):
 """Flat cut-out shape with thickness, spanned by X and Y."""
 X,Y=unit(X),unit(Y);N=np.cross(X,Y);poly=np.array(poly,float);k=len(poly);ce=poly.mean(0)
 for z in(-th,th):
  v=[V(p)+X*a+Y*b+N*z for a,b in poly];tri=ears(poly);m.mesh(v,[(a,b,q,q) for a,b,q in tri],c,kind,False)
 v=[V(p)+X*a+Y*b+N*z for z in(-th,th) for a,b in poly];m.mesh(v,[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)],c if edge is None else edge,kind,False)
def ears(poly):
 i=list(range(len(poly)));P=np.array(poly);cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 if sum(cr(P[0],P[j],P[j+1]) for j in range(1,len(P)-1))<0:i.reverse()
 o=[];g=0
 while len(i)>3 and g<999:
  g+=1
  for j in range(len(i)):
   a,b,c=i[j-1],i[j],i[(j+1)%len(i)]
   if cr(P[a],P[b],P[c])<=1e-9:continue
   if any(cr(P[a],P[b],P[q])>=0 and cr(P[b],P[c],P[q])>=0 and cr(P[c],P[a],P[q])>=0 for q in i if q not in(a,b,c)):continue
   o.append((a,b,c));i.pop(j);break
 return o+[tuple(i)]
def snowflake(m,p,X,Y,r,c='e4f6ff'):
 X,Y=unit(X),unit(Y);p=V(p)
 for i in range(6):
  a=pi*i/3+pi/6;d=X*cos(a)+Y*sin(a);m.loft([p,p+d*r],[r*.10]*2,c,8,SATIN);m.ball(p+d*r,r*.13,c,SATIN,8)
  for h in(-.75,.75):
   q=X*cos(a+h)+Y*sin(a+h);m.loft([p+d*r*.52,p+d*r*.52+q*r*.38],[r*.085]*2,c,8,SATIN)
BOLT=[(-.10,.5),(.24,.5),(.06,.12),(.26,.12),(-.16,-.5),(-.02,-.06),(-.24,-.06)]
STAR=[(cos(pi*i/4+pi/2)*(1 if i%2==0 else .36),sin(pi*i/4+pi/2)*(1 if i%2==0 else .36)) for i in range(8)]
STAR5=[(cos(pi*i/5+pi/2)*(1 if i%2==0 else .46),sin(pi*i/5+pi/2)*(1 if i%2==0 else .46)) for i in range(10)]
sized=lambda poly,s:[(a*s,b*s) for a,b in poly]
def revolve(m,p,axis,prof,c,n=36,kind=0,wob=0,fwd=(0,1,0)):
 """Surface of revolution; prof holds (radius, height, colour)."""
 d=unit(axis);a=V(fwd);a=unit(a-d*np.dot(a,d));b=np.cross(d,a);v=[];cc=[]
 for r,z,k in prof:
  for j in range(n):g=2*pi*j/n;v.append(V(p)+d*(z+wob*r*r*sin(3*g+.6))+(a*cos(g)+b*sin(g))*r);cc.append(rgb(c if k is None else k))
 m.mesh(v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(prof)-1) for j in range(n)],np.array(cc),kind)
def step(t,walk,phase=0,amp=.24,lift=.15):
 """Foot offset (y,z) of a walk cycle; planted while standing."""
 return (amp*sin(t+phase),lift*max(0,cos(t+phase))) if walk else (0,0)
def fur(m,s,pts,l,w,c,tip=None,down=.5,curl=.2,rnd=0):
 """Overlapping tufts at surface points."""
 for i,(o,d) in enumerate(pts):
  p,n=s.at(o,d);g=unit(n*(1-down)+V(0,0,-1)*down);m.leaf(p-n*.03,g,l*(1+.18*sin(i*2.4+rnd)),w,c,tip,n,-curl*.3,.25,1,peak=.36,steps=8)
