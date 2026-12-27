# Collects the geometry of people.py without Blender, for the riding sheets.
import math,random,subprocess,re,numpy as np
from math import *
import os
Q=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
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
 def lerp(s,o,t):return Vector([a+(b-a)*t for a,b in zip(s,o)])
 def normalized(s):
  l=sqrt(s.x**2+s.y**2+s.z**2) or 1;return s*(1/l)
 def orthogonal(s):
  a=[abs(s.x),abs(s.y),abs(s.z)];x,y,z=s
  if a[0]>a[1] and a[0]>a[2]:return Vector((-y-z,x,x))
  if a[1]>=a[0] and a[1]>a[2]:return Vector((y,-x-z,y))
  return Vector((z,z,-x-y))
geo=open(Q+'model.py').read();geo=geo[geo.index('def box('):geo.index('def render(')]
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
