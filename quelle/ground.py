# 16 materials in four-by-four tile swatches. Same sun as landscape.py.
exec(open('model.py').read())
setup(8,8,16,16*.77,50,'ground')
sc.cycles.samples=10
colors=['7bad3e','62913e','547e50','deefff','ebbb78','744a49','63945d','93bb4d','88946d','eec889','524b66','dcb37c','~188aab','~276566','71332f','a76739']
for j,c in enumerate(colors):
 x=j%4*4;y=j//4*4
 box(x+2,y+2,-.12,4,4,.24,c)
 for a in range(4):
  for b in range(4):
   u=x+a;v=y+b
   if j==11:
    for m in range(3):
     for n in range(3):box(u+(m+.5)/3,v+(n+.5)/3,U(.003,.012),U(.31,.345),U(.3,.34),.023,C(['d9aa76','e7c495','ebbf8c','dab180','edc590','efc999']),0,0,U(-.04,.04))
   elif j==15:
    for i in range(3):
     box(u+(i+.5)/3,v+.5,.03,.32,.998,.06,C(['b87038','925129','bc7748','c68750']))
     for k in [.08,.92]:pole(u+(i+.5)/3,v+k,.061,.008,.021,'78402b',None,6)
   elif j in [0,1,2,6,7,8]:
    p=['87b939','7dab37','579935','53a342','83be44','9cc947','52973c'] if j in [0,7] else [c,c,'517a42','759638','93ac51']
    for k in range(20):
     xx=u+U(.04,.96);yy=v+U(.14,.98);h=U(.05,.18)
     add([(xx-.06,yy,0),(xx+.03,yy,0),(xx+.09,yy-.05,h),(xx,yy-.07,0),(xx,yy+.07,0),(xx-.04,yy,h*.8)],[(0,1,2),(3,4,5)],C(p))
   elif j in [12,13,14]:
    for k in range(21):
     xx=u+U(.19,.81);yy=v+U(.065,.95)
     ball(xx,yy,.005,U(.05,.18),.018,.006,('!ff9a25' if k%4==0 else 'df4722') if j==14 else c,6,False)
   else:
    for k in range(11):
     xx=u+U(.091,.909);yy=v+U(.075,.95)
     ball(xx,yy,.004,U(.034,.091),.031,U(.01,.048),c,6,False)
render()
