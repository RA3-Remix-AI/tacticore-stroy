"""
Equivalent Native Blender 4.x Python Previs Script for PV-05 (1:1 True Meter Scale)
Run after installing Blender:
    blender --background --python pv05_pioneer_apoc_blender.py --render-anim
"""
import math
import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 120
scene.render.filepath = "//pv05_blender_"

def add_box(name, loc, dim, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = dim
    if parent:
        obj.parent = parent
    return obj

def add_cyl(name, loc, radius, depth, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if parent:
        obj.parent = parent
    return obj

# 1. Ocean Reference Plane (720m x 520m)
add_box("Ocean_Plane", (40, 0, -0.2), (720, 520, 0.4))

# 2. Pioneer Heavy Quad-Ducted Transport (32m span x 28m long x 9m tall)
bpy.ops.object.empty_add(type='PLAIN_AXES', location=(-8, 0, 26.5))
pio = bpy.context.active_object
pio.name = "SOV_Pioneer_32m"
add_box("Pioneer_Fuselage", (0, 0, 0), (26.0, 5.4, 4.8), pio)
add_box("Pioneer_FwdWing", (5.5, 0, 0.8), (4.2, 24.0, 1.4), pio)
add_box("Pioneer_AftWing", (-7.5, 0, 1.2), (4.2, 25.5, 1.4), pio)
for i, (dx, dy, dz) in enumerate([(5.5, 12.8, 0.8), (5.5, -12.8, 0.8), (-7.5, 13.5, 1.2), (-7.5, -13.5, 1.2)]):
    add_cyl(f"Pioneer_Duct_{i+1}", (dx, dy, dz), 3.2, 4.2, parent=pio)

# 3. Suspended Apocalypse Tank (11m x 6.8m x 4.8m, 9.5m hoist below Pioneer belly)
bpy.ops.object.empty_add(type='PLAIN_AXES', location=(1.0, 0, -2.4))
pivot = bpy.context.active_object
pivot.name = "Hoist_Pivot"
pivot.parent = pio

bpy.ops.object.empty_add(type='PLAIN_AXES', location=(0, 0, -9.5))
tank = bpy.context.active_object
tank.name = "SOV_Apocalypse_11m"
tank.parent = pivot
add_box("Apoc_Hull", (0, 0, 0), (10.8, 5.4, 2.2), tank)
for sx in (-3.4, 3.4):
    for sy in (-2.7, 2.7):
        add_box(f"Apoc_Track_{sx}_{sy}", (sx, sy, -1.2), (4.6, 1.5, 2.0), tank)

bpy.ops.object.empty_add(type='PLAIN_AXES', location=(-0.4, 0, 1.8))
turret = bpy.context.active_object
turret.name = "Apoc_Turret"
turret.parent = tank
add_box("Apoc_TurretBody", (0, 0, 0), (5.6, 4.4, 2.0), turret)
add_cyl("Apoc_Gun_L", (5.4, -0.95, 0.1), 0.34, 7.6, rot=(0, math.pi / 2, 0), parent=turret)
add_cyl("Apoc_Gun_R", (5.4, 0.95, 0.1), 0.34, 7.6, rot=(0, math.pi / 2, 0), parent=turret)

# 4. Target: Empire Naginata Cruiser (76m x 18m x 22m)
bpy.ops.object.empty_add(type='PLAIN_AXES', location=(115, 58, 3.5), rotation=(0, 0, -0.28))
nag = bpy.context.active_object
nag.name = "EMP_Naginata_76m"
add_box("Naginata_Hull", (0, 0, 0), (76.0, 15.0, 7.0), nag)
add_box("Naginata_Tower", (8.0, 0, 11.0), (18.0, 8.5, 15.0), nag)

# 5. Camera (28mm Anamorphic hero wide tracking shot framing full Pioneer + Apocalypse + Naginata)
bpy.ops.object.camera_add(location=(-38, -56, 12.5))
cam = bpy.context.active_object
cam.data.lens = 28.0
scene.camera = cam
cns = cam.constraints.new(type='TRACK_TO')
cns.target = tank
cns.track_axis = 'TRACK_NEGATIVE_Z'
cns.up_axis = 'UP_Y'

# Keyframes (1..120 @ 24fps): Transport -> Turret Slew 75 deg -> Fire & Recoil 15 deg
for f in range(1, 121):
    t = (f - 1) / 24.0
    pio.location = (-8.0 + t * 5.2, 0.0, 26.5 + math.sin(t * 2.4) * 0.45)
    pio.keyframe_insert("location", frame=f)
    slew = max(0.0, min(1.0, (t - 1.05) / 1.40))
    turret.rotation_euler = (0.0, 0.0, math.radians(-34.0 * (slew * slew * (3 - 2 * slew))))
    turret.keyframe_insert("rotation_euler", frame=f)
    swing = 0.0 if t < 2.62 else 16.5 * math.exp(-(t - 2.62) * 1.35) * math.sin((t - 2.62) * 4.4)
    pivot.rotation_euler = (0.0, math.radians(swing), 0.0)
    pivot.keyframe_insert("rotation_euler", frame=f)
    cam.location = (-32.0 + t * 8.0, -42.0 + t * 1.5, 10.5 + t * 0.9)
    cam.keyframe_insert("location", frame=f)

print("PV-05 Blender 1:1 Previs Scene Ready.")
