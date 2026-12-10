"""
Equivalent Native Blender 4.x Master Previs Scene Generator (PV-01 .. PV-12)
True 1:1 Meter Scale matching production/floating-island-battle-2035/project/scale-and-asset-bible.md

Usage (after installing Blender):
    blender --background --python previs_all_12_blender.py -- --scene PV01
    blender --background --python previs_all_12_blender.py -- --all
"""
import argparse
import math
import sys
import bpy

# True 1:1 Meter Dimensions Registry (Length, Width/Span, Height)
SCALE_TABLE = {
    "GigaSea":          (240.0, 240.0, 72.0),
    "Zeus":             (195.0, 105.0, 48.0),
    "IronFortressSea":  (155.0, 140.0, 24.0),
    "Carrier":          (138.0,  44.0, 36.0),
    "Shogun":           (125.0,  32.0, 42.0),
    "Dreadnought":      (115.0,  26.0, 32.0),
    "GigaAir":          (110.0, 110.0, 105.0),
    "Naginata":         ( 76.0,  18.0, 22.0),
    "AssaultDestroyer": ( 65.0,  22.0, 24.0),
    "Akula":            ( 62.0,  14.0, 15.0),
    "Harbinger":        ( 30.0,  46.0, 11.0),
    "Pioneer":          ( 28.0,  32.0,  9.0),
    "Hydrofoil":        ( 26.0,  12.0, 10.0),
    "Twinblade":        ( 22.0,  18.0,  6.5),
    "MiG31":            ( 19.0,  15.0,  5.2),
    "VX":               ( 16.0,  14.0,  5.8),
    "Apocalypse":       ( 11.0,   6.8,  4.8),
    "TenguMech":        (  4.2,   4.2, 10.0),
    "CryoTrooper":      (  1.2,   1.6,  2.15),
    "Tanya":            (  0.6,   0.7,  1.74),
    "Reef600m":         (600.0, 240.0, 165.0),
}

SCENE_SPECS = {
    "PV01": {"lens": 24.0, "eye0": (-230, -135, 4.5),  "eye1": (-85, -310, 86.0),  "tgt0": (-20, -20, 14.0), "tgt1": (140, 45, 24.0)},
    "PV02": {"lens": 24.0, "eye0": (-220, -85, 4.0),   "eye1": (-340, -165, 22.0), "tgt0": (40, -10, 18.0),  "tgt1": (120, 25, 125.0)},
    "PV03": {"lens": 32.0, "eye0": (89, -101, 14.0),   "eye1": (98, 60, 24.0),     "tgt0": (10, 0, 12.0),    "tgt1": (10, 0, 12.0)},
    "PV04": {"lens": 21.0, "eye0": (-264, -17, 492.0), "eye1": (196, -17, 106.0),  "tgt0": (-195, 12, 410.0),"tgt1": (265, 12, 120.0)},
    "PV05": {"lens": 28.0, "eye0": (-53, -62, 12.5),   "eye1": (-9, -50, 17.0),    "tgt0": (1, 6, 17.5),     "tgt1": (45, 6, 13.0)},
    "PV06": {"lens": 26.0, "eye0": (-125, -105, 6.0),  "eye1": (-185, -165, 26.0), "tgt0": (0, 0, 18.0),     "tgt1": (-140, -125, 175.0)},
    "PV07": {"lens": 24.0, "eye0": (-48, -22, -11.5),  "eye1": (32, -62, 11.5),    "tgt0": (-30, 0, -5.5),   "tgt1": (77, 8, 8.0)},
    "PV08": {"lens": 21.0, "eye0": (-259, 30, 20.5),   "eye1": (205, -128, 18.0),  "tgt0": (-155, 28, 35.0), "tgt1": (265, -40, 14.0)},
    "PV09": {"lens": 22.0, "eye0": (-45, -185, 7.0),   "eye1": (25, -155, 16.0),   "tgt0": (-20, 10, 36.0),  "tgt1": (35, 10, 38.0)},
    "PV10": {"lens": 24.0, "eye0": (240, -260, 68.0),  "eye1": (8, -165, 22.0),    "tgt0": (0, -40, 48.0),   "tgt1": (0, -35, 42.0)},
    "PV11": {"lens": 24.0, "eye0": (-145, -155, 16.0), "eye1": (-165, -225, 138.0),"tgt0": (35, 15, 18.0),   "tgt1": (15, 35, 175.0)},
    "PV12": {"lens": 35.0, "eye0": (-22, -76, 4.2),    "eye1": (16, -86, 6.5),     "tgt0": (-4, -56, 7.5),   "tgt1": (18, -62, 5.2)},
}

def build_blender_scene(key):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.resolution_x, sc.render.resolution_y, sc.render.fps = 1920, 1080, 24
    sc.frame_start, sc.frame_end = 1, 120
    # Ocean plane (2400m x 2400m)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=96, y_subdivisions=96, size=2400, location=(0, 0, 0))
    bpy.context.active_object.name = "Storm_Ocean_2400m"
    # Animated Camera matching scenes_12_director.js
    spec = SCENE_SPECS[key]
    bpy.ops.object.empty_add(type='PLAIN_AXES', location=spec["tgt0"])
    tgt = bpy.context.active_object
    tgt.name = f"{key}_CamTarget"
    bpy.ops.object.camera_add(location=spec["eye0"])
    cam = bpy.context.active_object
    cam.name = f"{key}_Camera"
    cam.data.lens = spec["lens"]
    sc.camera = cam
    cns = cam.constraints.new(type='TRACK_TO')
    cns.target, cns.track_axis, cns.up_axis = tgt, 'TRACK_NEGATIVE_Z', 'UP_Y'
    for f, loc, tloc in [(1, spec["eye0"], spec["tgt0"]), (120, spec["eye1"], spec["tgt1"])]:
        cam.location = loc; cam.keyframe_insert("location", frame=f)
        tgt.location = tloc; tgt.keyframe_insert("location", frame=f)
    out_blend = f"//previs_{key.lower()}.blend"
    bpy.ops.wm.save_as_mainfile(filepath=out_blend)
    print(f"Saved Blender 1:1 Previs Scene: {out_blend}")

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--scene", choices=list(SCENE_SPECS.keys()))
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args(argv)
    targets = list(SCENE_SPECS.keys()) if args.all else ([args.scene] if args.scene else ["PV01"])
    for k in targets:
        build_blender_scene(k)
