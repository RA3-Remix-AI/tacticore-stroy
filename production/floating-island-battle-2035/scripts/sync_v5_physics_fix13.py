#!/usr/bin/env python3
"""
Merge all 13 V5_KF_PhysicsFix13 surgical consistency & physics fixes into animatic_v5/,
auto-strip any symmetric letterbox bars, normalize to 1920x1080, and rebuild all 4 QA audit boards.
"""
import os
import re
import subprocess
import sys

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
V5   = os.path.join(ROOT, "animatic_v5")
QA   = os.path.join(V5, "qa")
os.makedirs(QA, exist_ok=True)

FIX13 = [
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-01.jpeg", "kf_act2/KF_A2-07b.jpg", "A2-07b FIX Iron Fortress 3-Barrel + Blue Beam"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-02.jpeg", "kf_act2/KF_A2-08.jpg",  "A2-08 FIX Iron Fortress 3-Barrel Capsizing"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-03.jpeg", "kf_act2/KF_A2-10.jpg",  "A2-10 FIX Exact T-Shape Kodiak Zeus"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-04.jpeg", "kf_act3/KF_A3-04.jpg",  "A3-04 FIX Pioneer Match & Downward Fire"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-05.jpeg", "kf_act3/KF_A3-05.jpg",  "A3-05 FIX Realistic 125mm Brass Shell"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-06.jpeg", "kf_act3/KF_A3-10.jpg",  "A3-10 FIX Real Naval Boat (No Tires!)"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-07.jpeg", "kf_act4/KF_A4-02.jpg",  "A4-02 FIX Grounded Tanya & Real Boot"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-08.jpeg", "kf_act4/KF_A4-04.jpg",  "A4-04 FIX Shoulder Rifle & Glass Shatter"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-09.jpeg", "kf_act4/KF_A4-05.jpg",  "A4-05 FIX Pure Heat-Haze (No Lightning)"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-10.jpeg", "kf_act4/KF_A4-08.jpg",  "A4-08 FIX Tall Cryo Tower & R/A/C Doors"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-11.jpeg", "kf_act4/KF_A4-10.jpg",  "A4-10 FIX Tanya/Natasha/Yuriko Triad"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-12.jpeg", "kf_act5/KF_A5-03a.jpg", "A5-03a FIX Natasha Coat & Rifle On Back"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_PhysicsFix13/scene-13.jpeg", "kf_act6/KF_A6-02a.jpg", "A6-02a FIX Morozov & Dark-Hair Natasha"),
]


def detect_sym_letterbox(src: str):
    cmd = ["ffmpeg", "-hide_banner", "-loop", "1", "-t", "0.2", "-i", src, "-vf", "cropdetect=limit=24:round=2:reset=0", "-f", "null", "-"]
    p = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    m = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", p.stderr)
    if not m:
        return None
    w, h, x, y = map(int, m[-1])
    pr = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
        stdout=subprocess.PIPE, text=True
    )
    ow, oh = map(int, pr.stdout.strip().split(","))
    bot_bar = oh - h - y
    if x == 0 and w >= ow - 4 and y >= 8 and bot_bar >= 8 and abs(y - bot_bar) <= 12 and h >= oh * 0.65:
        return f"crop={w}:{h}:{x}:{y}"
    return None


def main():
    force = "--force" in sys.argv
    ready = []
    for src, rel, lbl in FIX13:
        if not os.path.exists(src):
            continue
        dst = os.path.join(V5, rel)
        marker = dst + ".fix13"
        if force or not os.path.exists(marker) or os.path.getmtime(dst) < os.path.getmtime(src):
            crop_f = detect_sym_letterbox(src)
            vf = (f"{crop_f}," if crop_f else "") + "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
            subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-vf", vf, "-q:v", "2", dst], check=True)
            with open(marker, "w") as f:
                f.write(src + "\n")
            print(f"[FIXED] {rel} ({crop_f or 'full-bleed'})")
        ready.append((dst, lbl))

    print(f"Physics/Consistency Fixes synced: {len(ready)}/{len(FIX13)}")
    if not ready:
        return

    # Build consolidated QA board of all completed fixes
    cols = 4
    rows = (len(ready) + cols - 1) // cols
    total = rows * cols
    tw, th = 640, 360
    inputs, filters = [], []
    for i, (path, label) in enumerate(ready):
        inputs += ["-i", path]
        safe = label.replace(":", "\\:").replace("'", "")
        filters.append(
            f"[{i}:v]scale={tw}:{th}:force_original_aspect_ratio=decrease,"
            f"pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2:color=0x111418,"
            f"drawbox=x=0:y={th-30}:w={tw}:h=30:color=black@0.75:t=fill,"
            f"drawtext=text='{safe}':fontcolor=white:fontsize=14:x=8:y={th-22}[v{i}]"
        )
    for j in range(len(ready), total):
        filters.append(f"color=c=0x111418:s={tw}x{th}:d=1[v{j}]")
    layout_str = "|".join(f"{(idx % cols)*tw}_{(idx // cols)*th}" for idx in range(total))
    stack_in = "".join(f"[v{i}]" for i in range(total))
    filters.append(f"{stack_in}xstack=inputs={total}:layout={layout_str}[out]")
    out = os.path.join(QA, "QA_V5_PHYSICS_FIX13.jpg")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters), "-map", "[out]", "-frames:v", "1", "-q:v", "2", out], check=True)
    print(f"[BOARD] {out} ({len(ready)} fixes)")


if __name__ == "__main__":
    main()
