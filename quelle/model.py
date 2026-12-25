import bpy,math,random,json,sys,os
from math import *
from mathutils import Vector,Matrix
from random import uniform as U,choice as C,random as R
random.seed(123)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES';sc.cycles.samples=9;sc.cycles.max_bounces=2;sc.cycles.diffuse_bounces=1;sc.cycles.use_denoising=False
sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
world=sc.world=bpy.data.worlds.new("Sky");world.use_nodes=True
sky=world.node_tree.nodes.get('Background');sky.inputs[0].default_value=(.51,.71,1.,1);sky.inputs[1].default_value=.79
bpy.ops.object.light_add(type='SUN');sun=bpy.context.object;sun.data.energy=5;sun.data.angle=.11;sun.data.color=(1,.79,.51);sun.rotation_euler=Vector((.79,-.56,-.92)).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add();cam=sc.camera=bpy.context.object;cam.data.type='ORTHO';angle=acos(.77);cam.rotation_euler=(angle,0,0);cam.data.clip_end=400
def setup(x,y,w,h,ppm,name):
 cam.location=(x,-y-sin(angle)*100,cos(angle)*100);cam.data.ortho_scale=w
 sc.render.resolution_x=int(w*ppm);sc.render.resolution_y=round(h*ppm);sc.render.filepath='/tmp/'+name+'.png'
pal={}
def mat(c):
 if isinstance(c,int):return c
 if c in pal:return pal[c]
 name=c;glow=c[0]=='!';aqua=c[0]=='~';c=c.strip('#!~')
 m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 rgb=tuple((int(c[i:i+2],16)/255)**2.2 for i in [0,2,4])+(1,)
 p.inputs['Base Color'].default_value=rgb;p.inputs['Roughness'].default_value=.64 if not aqua else .18
 if glow:p.inputs['Emission Color'].default_value=rgb;p.inputs['Emission Strength'].default_value=2.2
 if aqua:p.inputs['Metallic'].default_value=.25
 pal[name]=len(pal);return pal[name]
vs=[];fs=[];ms=[];sm=[];objs=[];origin=(0,0,0);turn=0
def add(v,f,c,s=False):
 i=len(vs);cx,cy,cz=origin;a,b=cos(turn),sin(turn)
 vs.extend((cx+x*a-y*b,-cy-y*a-x*b,z+cz) for x,y,z in v)
 fs.extend(tuple(i+j for j in reversed(face)) for face in f)
 ms.extend([mat(c)]*len(f));sm.extend([s]*len(f))
 if len(vs)>85000:flush()
def flush():
 if not fs:return
 mesh=bpy.data.meshes.new("Model");mesh.from_pydata(vs,[],fs)
 for n in pal:mesh.materials.append(bpy.data.materials[n])
 mesh.polygons.foreach_set('material_index',ms);mesh.polygons.foreach_set('use_smooth',sm);mesh.update()
 ob=bpy.data.objects.new('Part',mesh);sc.collection.objects.link(ob);objs.append(ob)
 vs.clear();fs.clear();ms.clear();sm.clear()
def box(x,y,z,w,d,h,c,rx=0,ry=0,rz=0):
 v=[(a*w/2,b*d/2,k*h/2) for k in [-1,1] for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 if rx or ry or rz:
  from mathutils import Euler
  q=Euler((rx,ry,rz)).to_matrix();v=[q@Vector(p) for p in v]
 add([(x+a,y+b,z+k) for a,b,k in v],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],c)
def pipe(p,q,r,c,r2=None,n=9,s=True):
 a,b=Vector(p),Vector(q);d=(b-a).normalized();u=d.orthogonal().normalized();v=d.cross(u)
 ring=[u*cos(2*pi*i/n)+v*sin(2*pi*i/n) for i in range(n)]
 add([a+r*l for l in ring]+[b+(r if r2==None else r2)*l for l in ring],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],c,s)
def pole(x,y,z,h,r,c,r2=None,n=10):pipe((x,y,z),(x,y,z+h),r,c,r2,n)
sp={}
def ball(x,y,z,w,d,h,c,n=8,s=True,rot=0,jit=0):
 if n not in sp:
  t=n//2;v=[(0,0,-1)]+[(cos(a*2*pi/n)*sin(pi*b/t),sin(a*2*pi/n)*sin(pi*b/t),-cos(pi*b/t)) for b in range(1,t) for a in range(n)]+[(0,0,1)]
  f=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+i+n*j,1+(i+1)%n+n*j,1+(i+1)%n+n*(j+1),1+i+n*(j+1)) for j in range(t-2) for i in range(n)]+[(len(v)-1,1+n*(t-2)+i,1+n*(t-2)+(i+1)%n) for i in range(n)]
  sp[n]=(v,f)
 v,f=sp[n];a,b=cos(rot),sin(rot)
 add([(x+(i*w*a+k*h*b)*l,y+j*d*l,z+(-i*w*b+k*h*a)*l) for (i,j,k) in v for l in [U(1-jit,1+jit) if jit else 1]],f,c,s)
def render():
 flush();print("POLYS",sum(len(o.data.polygons) for o in objs),flush=True);bpy.ops.render.render(write_still=True)
