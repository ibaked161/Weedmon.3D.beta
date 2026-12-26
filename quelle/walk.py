# Walk cycles for all companions, rendered from the Blender model scripts.
import sys,os,textwrap
from scene import *
from PIL import Image
import json
W=np.array(json.load(open(Q+'tone.json')))
IN=np.array([[.856627153315983,.0951212405381588,.0482516061458583],[.137318972929847,.761241990602591,.101439036467562],[.11189821299995,.0767994186031903,.811302368396859]])
def feats(rgb):
 l=np.clip(rgb,1e-10,None)@IN.T
 l=(np.clip(np.log2(np.maximum(l,1e-10)),-12.47393,4.026069)+12.47393)/16.5
 x=l;x2=x*x;x4=x2*x2
 s=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
 # AgX sigmoid plus smooth cross terms absorb the contrast look and the export filter
 r,g,b=s.T;L=l-.6
 c=[np.ones_like(r),r,g,b,r*r,g*g,b*b,r*g,g*b,r*b,r**3,g**3,b**3,r*r*g,r*r*b,g*g*r,g*g*b,b*b*r,b*b*g,r*g*b,L[:,0],L[:,1],L[:,2]]
 return np.stack(c,1)
def young():
 ns=rivNS();body=youS[youS.index('  if i==0:'):youS.rindex('render()')]
 exec('def young(i,t):\n z=.59+.05*sin(t)\n'+textwrap.indent(textwrap.dedent(body),' '),ns);return ns
# id: namespace, function, screen offset, gait, view group
S={}
for id,f,g in [('glutdrak','dragon','legs'),('blubbi','blubbi','legs'),('honigwirr','bee','air'),('pilzknirps','shroom','waddle'),('mooskrabb','rock','legs'),('minzhopp','rabbit','legs')]:S[id]=(monNS,lambda n,t,f=f:n[f](t),.69,g,'m')
for id,f,o,g in [('blubbon','water',.435,'legs'),('honigfuerstin','queen',.80,'air'),('pilzmeister','mushroom',.62,'waddle')]:S[id]=(evoNS,lambda n,t,f=f:n[f](t),o,g,'m')
for id,f,a,g in [('mx1428','lava',(),'air'),('mx0391','quartz',(),'air'),('mx1747','guard',(2,),'legs'),('mx0319','scorpion',(),'crawl'),('mx0975','guard',(4,),'legs'),('mx1705','guard',(5,),'legs'),
 ('sturmfalke','bird',(6,),'air'),('wolkenschaf','sheep',(),'legs'),('daemmerflaum','bird',(8,),'air'),('flockenrobbe','seal',(False,),'swim'),('gletscherrobbe','seal',(True,),'swim'),('pingeis','penguin',(),'waddle'),
 ('zitterigel','hedgehog',(False,),'legs'),('donnerigel','hedgehog',(True,),'legs'),('sturmling','storm',(),'air'),('glutling','ember',(False,),'legs'),('glutferkel','ember',(True,),'legs'),('teichkroet','frog',(),'legs'),('hornkaefer','beetle',(),'crawl')]:
 S[id]=(rivNS,lambda n,t,f=f,a=a:n[f](t,*a),.451,g,'r')
for id,i in [('mx1746',0),('mx1704',1)]:S[id]=(young,lambda n,t,i=i:n['young'](i,t),.451,'legs' if i else 'air','y')
def warp(t,gait,group,view):
 def f(v):
  out=[]
  for x,y,z in v:
   if gait!='air':
    if gait=='swim':x+=.13*sin(t-y*2)*max(0,-y)
    else:
     top=.5 if gait!='waddle' else .36
     w=max(0,1-z/top)*min(1,max(0,(abs(x)-.08)/.12))
     s=tanh(7*x)*(tanh(7*y) if gait=='legs' else cos(6.9*y) if gait=='crawl' else 1)
     y+=(.23 if gait=='legs' else .13)*w*sin(t)*s;z+=.17*w*max(0,cos(t)*s)
    if gait=='waddle':a=.075*sin(t);x,z=x*cos(a)+z*sin(a),z*cos(a)-x*sin(a)
    if gait=='legs':z+=.035*abs(sin(t))
   if group=='r':
    if view==0:x,y,z=x*.943,(y*.921-(z-.69)*.389)*.943,(y*.389+(z-.69)*.921)*.943+.69
    else:x,y,z=x*.943,y*.943,(z-.69)*.943+.69
   elif group=='y':
    if view==0:x,y,z=x*.92,.855*y-.39*(z-.65),.39*y+.855*(z-.65)+.65
    else:x,y,z=x*.92,y*.92,(z-.65)*.92+.65
   out.append((x,y,z))
  return out
 return f
def frame(id,ns,view,j,spp):
 make,fn,off,gait,group=S[id];t=j*pi/4
 ns['origin']=(0,.798/.77,0);ns['turn']=[0,-pi/2,pi][view];ns['warp']=warp(t,gait,group,view)
 fn(ns,t);r=render(ns,0,spp,1.35 if group=='y' else 1.18);a=r[...,3:4]
 rgb=np.clip((feats((r[...,:3]/np.maximum(a,1e-4)).reshape(-1,3))@W).reshape(240,240,3),0,1)
 return np.dstack([rgb*(a>.003),a])
def sheet(id,cols,spp):
 ns=S[id][0]()
 return np.vstack([np.hstack([frame(id,ns,v,j,spp) for j in cols]) for v in range(3)])
if __name__=='__main__':
 for id in sys.argv[1:] or S:
  im=Image.fromarray((sheet(id,range(8),56)*255+.5).astype(np.uint8),'RGBA')
  im.save(Q+'../walk-'+id+'.webp',quality=90,method=6);print(id,flush=True)
