# Assemble editable models with named collections and a render camera.
# blender -b --python-exit-code 1 -P gallery.py -- /tmp/Weedmon.blend
exec(open('model.py').read())
exec(open('people.py').read())
setup(0,0,13.2,12.8,170,'gallery')
sc.cycles.samples=24
sun.rotation_euler=Vector((.65,.5,-1)).to_track_quat('-Z','Y').to_euler()
sky.inputs[1].default_value=1.18
groups=[
 ('Trainer',looks,['Neon Scout','Neon Scout · Trainerin','Nachtblau','Nachtblau · Trainerin']),
 ('Sonnenruh',['ruben','lina','mira','tom','elli','jost'],['Ruben','Lina','Mira','Tom','Elli','Jost']),
 ('Bewohner',['bodo','theo','worker','villager','healer','shop'],['Bodo','Theo','Handwerker','Dorfbewohnerin','Heiler','Händler']),
 ('Arenaliga',leaders,[k.title() for k in leaders])
]
def part(label):
 global first
 flush()
 for obj in objs[first:]:
  obj.name=root.name+' · '+label
  obj.data.name=obj.name
  obj.parent=root
  layer.objects.link(obj)
  sc.collection.objects.unlink(obj)
 first=len(objs)
first=0
for row,(name,styles,labels) in enumerate(groups):
 layer=bpy.data.collections.new(name)
 sc.collection.children.link(layer)
 for j,(style,label) in enumerate(zip(styles,labels)):
  root=bpy.data.objects.new(label,None);root.empty_display_size=.1
  root.location=((j-(len(styles)-1)/2)*(2.17 if row<3 else 1.59),((1.5-row)*3.16-.91)/.77,0)
  layer.objects.link(root)
  character(0,style,part=part)
for matName in pal:
 material=bpy.data.materials[matName]
 material.diffuse_color=material.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active
  space.overlay.show_overlays=False
  space.shading.color_type='MATERIAL'
  space.shading.show_cavity=True
  space.region_3d.view_perspective='CAMERA'
  space.region_3d.view_camera_zoom=0
sc.render.filepath='//Weedmon.png'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[-1]),compress=True)
