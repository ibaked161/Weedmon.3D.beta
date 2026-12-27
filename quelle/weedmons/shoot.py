"""Camera, light and colour. The camera is lower than in the town so that faces show."""
import subprocess,sys,os,json
from forms import *
from PIL import Image,ImageFilter
# Film curve fitted to the Blender renders of the town.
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
W=np.array(json.load(open(HERE+'tone.json')));PITCH=-radians(23)
def shoot(m,turn,size=240,ppm=80,foot=184,spp=40,pitch=PITCH,sky=1.15,look=0,nod=0):
 p,n,c,k=m.data(turn,pitch,(0,-(foot-size/2)/ppm/.77,0),look,nod)
 d=np.concatenate([p.reshape(-1,9),n.reshape(-1,9),c.reshape(-1,9),k[:,None]],1).astype(np.float32)
 h=np.array([len(d),0,size,size,spp],np.int32).tobytes()+np.array([ppm,0,.60*sky,.74*sky,.98*sky,4.7,4.7*.86,4.7*.66,0,0,0,0],np.float32).tobytes()
 o=subprocess.run([build('trace.c','trace')],input=h+d.tobytes(),stdout=subprocess.PIPE,check=True).stdout
 return grade(np.frombuffer(o,np.float32).reshape(size,size,4))
def grade(r):
 a=r[...,3:4];x=r[...,:3]/np.maximum(a,1e-4)
 # The town's film curve, blended with a plain one that keeps the originals' strong colours.
 t=np.clip((feats(x.reshape(-1,3))@W).reshape(x.shape),0,1)
 y=x*.50;s=np.clip((y*(2.51*y+.03))/(y*(2.43*y+.59)+.14),0,1)**(1/2.2)
 q=.35*t+.65*s;g=q@np.array([.3,.59,.11]);q=np.clip(g[...,None]+(q-g[...,None])*1.04,0,1)
 import cv2
 f=q.astype(np.float32)*(a>.004);d=cv2.bilateralFilter(cv2.medianBlur(f,3)*.35+f*.65,5,.10,1.3);return np.dstack([np.clip(d,0,1),a])
def img(a):return Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8),'RGBA')
