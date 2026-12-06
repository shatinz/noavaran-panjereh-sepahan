import bpy
s=bpy.context.scene
print('render props',[p.identifier for p in s.render.bl_rna.properties])
print('image formats',s.render.image_settings.bl_rna.properties['file_format'].enum_items.keys())
print('render file_format',s.render.image_settings.file_format)
print('ffmpeg?',hasattr(s.render,'ffmpeg'), [p.identifier for p in s.render.ffmpeg.bl_rna.properties] if hasattr(s.render,'ffmpeg') else None)
print('ffmpeg props', [p.identifier for p in s.render.bl_rna.properties if 'format' in p.identifier.lower() or 'file' in p.identifier.lower()])