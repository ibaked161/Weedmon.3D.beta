# Two unevolved forms from the original stone lineages.
import sys
sys.argv.append('0')
exec(open('rivals.py').read().split('models=')[0])
setup(0,0,24,6,80,'young')
sky.inputs[1].default_value=1.35
base=add
def add(v,f,c,s=False):
 base([(x*.92,.855*y-.39*(z-.65),.39*y+.855*(z-.65)+.65) for x,y,z in v],f,c,s)
for i in range(2):
 for j in range(8):
  t=j*pi/4;turn=.42+.098*sin(t)
  origin=((j-3.5)*3,((i-.5)*3+.451)/.77,0)
  z=.59+.05*sin(t)
  if i==0:
   nug(0,0,z,.75,'89746b',.635,.644)
   for h in [-1,1]:
    nug(.57*h,.125,z-.192,.284,'776262',.412,.296)
    nug(.241*h,.538,z+.096,.124,'372637',.08,.175)
    nug(.241*h,.602,z+.116,.059,'!ffae16',.048,.101)
    nug(.342*h,.264,z+.413,.24,'bbaa8c')
   for k in range(8):nug(.346*sin(k),.351*cos(k),z+.553+.033*sin(t+k),.171,'abc332')
   for h in [-1,1]:b(.096*h,-.038,z+.797,.116,.136,.283,'bce64c',h*.61)
   grin(.61,z-.045)
  else:
   feet(.366,.416,.235,'5d9136',True)
   b(0,0,z,.609,.766,.451,'dfb477')
   nug(0,-.183,z+.195,.683,'46555c',.715,.457)
   for h in [-1,1]:
    for k in range(3):
     y=-.661+k*.388
     nug(h*.401,y,z+.285,.277,'688072')
     gem(h*.407,y,z+.327,.516,'0bc84d' if k!=1 else 'a2aab9',h*.47)
   b(0,.596,z+.22,.423,.433,.398,'6eac44')
   b(0,.781,z+.144,.359,.302,.272,'ffe1a3')
   eyes(.204,.901,z+.376,.094,'216442')
   gem(0,.557,z+.53,.742,'0bea65',.341);grin(1.05,z+.126)
render()
