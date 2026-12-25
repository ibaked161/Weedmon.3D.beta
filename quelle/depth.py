exec(open('town.py').read().replace('render()',''))
flush()
sc.render.filepath='/tmp/height.png';sc.view_settings.view_transform='Raw';sc.view_settings.look='None';sc.render.dither_intensity=0;sc.cycles.samples=1;sc.cycles.max_bounces=0
m=bpy.data.materials.new('height');m.use_nodes=True;nt=m.node_tree;ns=nt.nodes;lk=nt.links.new
geo=ns.new('ShaderNodeNewGeometry');xyz=ns.new('ShaderNodeSeparateXYZ');lk(geo.outputs['Position'],xyz.inputs[0]);div=ns.new('ShaderNodeMath');div.operation='DIVIDE';div.inputs[1].default_value=6;lk(xyz.outputs['Z'],div.inputs[0]);emit=ns.new('ShaderNodeEmission');lk(div.outputs[0],emit.inputs[0]);lk(emit.outputs[0],ns.get('Material Output').inputs[0])
for ob in objs:
 ob.data.materials.clear();ob.data.materials.append(m)
sc.render.resolution_x=1984;sc.render.resolution_y=896
render()
