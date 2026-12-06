import bpy, json
from mathutils import Vector
s=bpy.context.scene
print('SCENE',s.render.engine,s.render.resolution_x,s.render.resolution_y)
for o in bpy.data.objects:
 if o.type=='MESH': print('OBJ',o.name,'loc',tuple(round(x,3) for x in o.location),'dims',tuple(round(x,3) for x in o.dimensions),'mat',[m.name for m in o.data.materials])
for o in bpy.data.objects:
 if o.type in {'CAMERA','LIGHT'}: print('AUX',o.name,o.type,tuple(o.location),tuple(o.rotation_euler))
