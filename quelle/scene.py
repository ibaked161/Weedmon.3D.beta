# Runs the geometry of the Blender scripts without Blender and hands it to trace.c.
import math,random,subprocess,re,numpy as np
from math import *
import os
Q=os.path.dirname(os.path.abspath(__file__))+'/'
class Vector:
 __slots__='x','y','z'
 def __init__(s,p):s.x,s.y,s.z=p
 def __iter__(s):return iter((s.x,s.y,s.z))
 def __getitem__(s,i):return (s.x,s.y,s.z)[i]
 def __len__(s):return 3
 def __add__(s,o):return Vector((s.x+o[0],s.y+o[1],s.z+o[2]))
 def __sub__(s,o):return Vector((s.x-o[0],s.y-o[1],s.z-o[2]))
 def __mul__(s,k):return Vector((s.x*k,s.y*k,s.z*k))
 __rmul__=__mul__
 def cross(s,o):return Vector((s.y*o[2]-s.z*o[1],s.z*o[0]-s.x*o[2],s.x*o[1]-s.y*o[0]))
 def normalized(s):
  l=sqrt(s.x**2+s.y**2+s.z**2) or 1;return s*(1/l)
 def orthogonal(s):
  a=[abs(s.x),abs(s.y),abs(s.z)];x,y,z=s
  if a[0]>a[1] and a[0]>a[2]:return Vector((-y-z,x,x))
  if a[1]>=a[0] and a[1]>a[2]:return Vector((y,-x-z,y))
  return Vector((z,z,-x-y))
model=open(Q+'model.py').read();monsS=open(Q+'mons.py').read();evoS=open(Q+'evolutions.py').read();rivS=open(Q+'rivals.py').read();youS=open(Q+'young.py').read()
geo=model[model.index('def box('):model.index('def render(')]
class Rig:
 def __init__(s):s.v=[];s.t=[];s.sm=[];s.m=[];s.pal={}
def space(src):
 """Namespace with the shared primitives and the helpers of one model script."""
 rig=Rig();ns=dict(math.__dict__);ns.update(Vector=Vector,U=random.uniform,origin=(0,0,0),turn=0,sin=sin,cos=cos,pi=pi,abs=abs)
 ns['warp']=None
 def add(v,f,c,smooth=False):
  if ns['warp']:v=ns['warp'](v)
  i=len(rig.v);cx,cy,cz=ns['origin'];a,b=cos(ns['turn']),sin(ns['turn'])
  rig.v.extend((cx+x*a-y*b,-cy-y*a-x*b,z+cz) for x,y,z in v)
  k=rig.pal.setdefault(c,len(rig.pal))
  for face in f:
   q=[i+j for j in reversed(face)];rig.t.extend((q[0],q[j],q[j+1]) for j in range(1,len(q)-1))
   rig.sm.extend([smooth]*(len(q)-2));rig.m.extend([k]*(len(q)-2))
 ns['add']=add;ns['rig']=rig
 exec(geo,ns);exec(src,ns)
 return ns
monNS=lambda:space(monsS[monsS.index("black="):monsS.index('for i,fn in enumerate')])
evoNS=lambda:space(evoS[evoS.index("black="):evoS.index('for i,fn in enumerate')])
def rivNS():return space(monsS[monsS.index("black="):monsS.index('def dragon')]+rivS[rivS.index('white='):rivS.index('models=')])
def render(ns,cy,spp=64,skyk=1.18,size=240):
 rig=ns['rig'];v=np.array(rig.v,np.float32);t=np.array(rig.t);sm=np.array(rig.sm)
 p=v[t];fn=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);ar=np.linalg.norm(fn,axis=1,keepdims=True)+1e-20;u=fn/ar
 vn=np.zeros_like(v)
 for k in range(3):
  a=p[:,(k+1)%3]-p[:,k];b=p[:,(k+2)%3]-p[:,k]
  ang=np.arccos(np.clip((a*b).sum(1)/(np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)+1e-20),-1,1))
  np.add.at(vn,t[:,k],u*ang[:,None])
 vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-20
 n=np.where(sm[:,None,None],vn[t],u[:,None,:])
 keep=ar[:,0]>1e-10
 data=np.concatenate([p.reshape(-1,9),n.reshape(-1,9),np.array(rig.m,np.float32)[:,None]],1).astype(np.float32)[keep]
 mats=[]
 for c in rig.pal:
  h=c.strip('#!~');mats.append([(int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1 if c[0]=='!' else 2 if c[0]=='~' else 0])
 head=np.array([len(data),len(mats),size,size,spp],np.int32).tobytes()+np.array([80,cy,.51*skyk,.71*skyk,1*skyk,5,5*.79,5*.51,0,0,0,0],np.float32).tobytes()
 out=subprocess.run(['/tmp/trace'],input=head+np.array(mats,np.float32).tobytes()+data.tobytes(),stdout=subprocess.PIPE,check=True).stdout
 rig.__init__()
 return np.frombuffer(out,np.float32).reshape(size,size,4)
