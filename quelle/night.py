exec(open('town.py').read().replace('render()',''))
sc.render.filepath='/tmp/night.png';sky.inputs[0].default_value=(.24,.39,.87,1);sky.inputs[1].default_value=.36
sun.data.color=(.25,.48,1);sun.data.energy=1.48;sun.rotation_euler=Vector((-.9,.2,-1)).to_track_quat('-Z','Y').to_euler()
def light(x,y,z,p):
 b=bpy.data.lights.new("Light",'POINT');b.energy=p;b.color=(1,.404,.088);b.shadow_soft_size=.57
 o=bpy.data.objects.new('Light',b);o.location=(x,-y,z);sc.collection.objects.link(o)
for m in data['houses']:
 x=m['x']+m['w']/2;y=m['y']+m['h']-.15
 light(x-m['w']*.5,y+.82,2.1,128)
 for a in [-1,1]:light(x+a*(m['w']-.32)*.294,y+.61,1.22,57)
for x,y in [(106.35,125.4),(115.68,125.41),(115.69,129.52),(106.4,129.42),(136.4,126),(136.4,129.3),(110.4,135.3)]:light(x,y,2.17,165)
sc.cycles.samples=6
render()
