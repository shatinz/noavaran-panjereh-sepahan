import bpy, math, os
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BLEND = os.path.join(ROOT, "assets", "source", "ts143.blend")
OUT_DIR = os.path.join(ROOT, "renders", "ts143_code_continuation")
os.makedirs(OUT_DIR, exist_ok=True)
FRAME_DIR = os.path.join(OUT_DIR, "frames")
OUT_MP4 = os.path.join(OUT_DIR, "TS143_continuation_raw.mp4")
os.makedirs(FRAME_DIR, exist_ok=True)

bpy.ops.wm.open_mainfile(filepath=BLEND)
scene = bpy.context.scene
scene.frame_set(50)

# Freeze the source model in its assembled state; this script never overwrites the source .blend.
source_objects = [o for o in list(bpy.data.objects) if o.type == "MESH"]
for obj in source_objects:
    obj.animation_data_clear()
    obj.location = (0, 0, 0)
    obj.rotation_euler = (0, 0, 0)
    obj.scale = (1, 1, 1)
    obj.hide_render = False

# Natural satin silver for all aluminium surfaces; polymer, EPDM, glass and hardware stay distinct.
for mat_name in ("aluminium_dark", "aluminium_inner"):
    mat = bpy.data.materials.get(mat_name)
    if not mat:
        continue
    mat.diffuse_color = (0.58, 0.62, 0.67, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.52, 0.57, 0.62, 1.0)
        bsdf.inputs["Metallic"].default_value = 0.88
        bsdf.inputs["Roughness"].default_value = 0.27

# Keep the source geometry intact and create a separate, temporary two-member corner assembly.
rig = bpy.data.objects.new("TS143_Profile_Corner_Rig", None)
scene.collection.objects.link(rig)
rig.empty_display_type = "PLAIN_AXES"
rig.empty_display_size = 0.25
rig.location = (0.0, 0.0, 1.10)

for src_name, dup_name in (
    ("frame_jamb_left_outer", "Corner_Vertical_Profile"),
    ("frame_sill_outer", "Corner_Horizontal_Profile"),
):
    src = bpy.data.objects.get(src_name)
    if not src:
        raise RuntimeError("Missing source profile mesh: " + src_name)
    dup = bpy.data.objects.new(dup_name, src.data.copy())
    scene.collection.objects.link(dup)
    dup.data.materials.clear()
    silver = bpy.data.materials.get("aluminium_dark")
    if silver:
        dup.data.materials.append(silver)
    dup.parent = rig
    dup.location = (0.0, 0.0, 0.0)
    # Profile mesh vertices are in assembled world coordinates; recenter Z around the rig pivot.
    for vertex in dup.data.vertices:
        vertex.co.z -= 1.10
    dup.hide_render = False
    dup.keyframe_insert(data_path="hide_render", frame=1)
    dup.hide_render = True
    dup.keyframe_insert(data_path="hide_render", frame=205)

# Hide the full door during the isolated corner-profile rotation; reveal it for installation/reveal.
for obj in source_objects:
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=1)
    obj.hide_render = False
    obj.keyframe_insert(data_path="hide_render", frame=109)

# Animate the corner assembly: full 360-degree rotation, then approach and seat into the frame corner.
rig.rotation_euler = (0, 0, 0)
rig.location = (0.0, -1.8, 1.10)
rig.keyframe_insert(data_path="rotation_euler", frame=1)
rig.keyframe_insert(data_path="location", frame=1)
rig.rotation_euler.z = 2.0 * math.pi
rig.keyframe_insert(data_path="rotation_euler", frame=108)
rig.location = (0.0, -1.8, 1.10)
rig.keyframe_insert(data_path="location", frame=108)
rig.location = (0.0, 0.0, 1.10)
rig.keyframe_insert(data_path="location", frame=204)

# Smooth full-panel sliding demonstration after the installation reveal.
moving_ids = {
    "sash_moving_outer", "sash_moving_inner", "sash_interlock_profile",
    "glass_moving_dgu", "sash_moving_beads_blocks", "pa_barrier_sash_moving",
    "sash_top_guide_shoes", "gasket_glazing_moving", "hardware_bogie_front",
    "hardware_bogie_rear", "hardware_connecting_rod", "hardware_handle",
    "hardware_gearbox", "hardware_lock_transmission"
}
for name in moving_ids:
    obj = bpy.data.objects.get(name)
    if obj:
        obj.location.x = 0.0
        obj.keyframe_insert(data_path="location", frame=216)
        obj.location.x = -0.65
        obj.keyframe_insert(data_path="location", frame=286)
        obj.keyframe_insert(data_path="location", frame=360)

# Materials and environment.
def make_mat(name, color, metallic=0.0, rough=0.5):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    if bs:
        bs.inputs["Base Color"].default_value = (*color, 1.0)
        bs.inputs["Metallic"].default_value = metallic
        bs.inputs["Roughness"].default_value = rough
    return m

studio_mat = make_mat("Studio_Warm_White", (0.45, 0.48, 0.52), 0.0, 0.82)
wall_mat = make_mat("Architecture_Limestone", (0.69, 0.70, 0.68), 0.0, 0.78)
floor_mat = make_mat("Interior_Stone", (0.36, 0.38, 0.39), 0.0, 0.65)
green_mat = make_mat("Garden_Green", (0.10, 0.22, 0.12), 0.0, 0.9)
trunk_mat = make_mat("Garden_Wood", (0.18, 0.11, 0.06), 0.0, 0.9)

def add_cube(name, loc, scale, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        o.data.materials.append(mat)
    if bevel:
        mod = o.modifiers.new("Soft_Edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    return o

def visibility_from(obj, first_frame=109):
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=1)
    obj.hide_render = False
    obj.keyframe_insert(data_path="hide_render", frame=first_frame)

# Neutral studio floor for the isolated profile scene.
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.055))
studio_floor = bpy.context.object
studio_floor.name = "Studio_Floor"
studio_floor.data.materials.append(studio_mat)

# Architectural setting appears with the complete sliding door.
arch_objects = []
arch_objects.append(add_cube("Wall_Left", (-2.05, 0.52, 1.16), (1.7, 0.22, 2.65), wall_mat, 0.025))
arch_objects.append(add_cube("Wall_Right", (2.05, 0.52, 1.16), (1.7, 0.22, 2.65), wall_mat, 0.025))
arch_objects.append(add_cube("Wall_Head", (0, 0.52, 2.52), (5.8, 0.22, 0.55), wall_mat, 0.025))
arch_objects.append(add_cube("Interior_Floor", (0, -0.2, -0.11), (6.0, 5.5, 0.12), floor_mat, 0.02))

# Minimal garden forms behind the glazing, intentionally secondary to the product.
for i, x in enumerate((-2.6, -1.9, 1.9, 2.6)):
    trunk = add_cube("Garden_Trunk_%d" % i, (x, 2.3, 0.85), (0.10, 0.10, 1.7), trunk_mat, 0.015)
    arch_objects.append(trunk)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.72, location=(x, 2.3, 1.75))
    crown = bpy.context.object
    crown.name = "Garden_Crown_%d" % i
    crown.scale = (1.0, 0.65, 0.85)
    crown.data.materials.append(green_mat)
    arch_objects.append(crown)

for obj in arch_objects:
    visibility_from(obj, 109)

# Lighting: broad softboxes create legible satin-metal reflections.
def add_area(name, loc, power, size, color=(1.0, 1.0, 1.0)):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = power
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = (Vector((0, 0, 1.0)) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj

add_area("Key_Softbox", (0.0, -3.8, 4.6), 1900, 4.0)
add_area("Left_Fill", (-3.6, -2.0, 2.3), 1100, 3.2, (0.82, 0.90, 1.0))
add_area("Right_Rim", (3.2, 1.2, 3.6), 1600, 2.8, (1.0, 0.88, 0.72))
add_area("Top_Strip", (0.0, 0.0, 5.0), 900, 3.0)

world = bpy.data.worlds.new("TS143_World") if not bpy.data.worlds else bpy.data.worlds[0]
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.36, 0.40, 0.45, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.65

# Camera animation: close technical study, then a wider architectural product reveal.
cam_data = bpy.data.cameras.new("TS143_Product_Camera")
cam = bpy.data.objects.new("TS143_Product_Camera", cam_data)
scene.collection.objects.link(cam)
scene.camera = cam
cam.data.lens = 55
cam.data.clip_end = 200

def aim_camera(loc, target):
    cam.location = loc
    direction = Vector(target) - cam.location
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

camera_keys = [
    (1,   (0.5, -7.5, 2.15), (0.0, 0.0, 0.80)),
    (108, (2.8, -6.2, 2.65), (0.0, 0.0, 1.10)),
    (109, (3.0, -7.5, 2.75), (0.0, 0.0, 1.10)),
    (216, (3.0, -7.3, 2.75), (0.0, 0.0, 1.10)),
    (360, (3.0, -7.3, 2.75), (0.0, 0.0, 1.10)),
]
for frame, loc, target in camera_keys:
    aim_camera(loc, target)
    cam.keyframe_insert(data_path="location", frame=frame)
    cam.keyframe_insert(data_path="rotation_euler", frame=frame)

# Render setup.
scene.frame_start = 1
scene.frame_end = 360
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 8
scene.render.resolution_x = 720
scene.render.resolution_y = 405
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.render.image_settings.file_format = "JPEG"
scene.render.image_settings.quality = 92
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.ffmpeg.constant_rate_factor = "HIGH"
scene.render.ffmpeg.ffmpeg_preset = "GOOD"
scene.render.filepath = os.path.join(FRAME_DIR, "frame_")
scene.render.image_settings.color_mode = "RGB"
scene.render.film_transparent = False
scene.view_settings.view_transform = "AgX"
try:
    scene.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass

# Keep Blender's default eased interpolation for this first render.

# Save a reproducible, separate scene file and render.
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, "TS143_video_scene.blend"))
print("RENDER_START", FRAME_DIR, flush=True)
bpy.ops.render.render(animation=True)
print("RENDER_DONE", FRAME_DIR, flush=True)