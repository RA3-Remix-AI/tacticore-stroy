#!/usr/bin/env python3
"""
Sync all preserved v3.1 keyframes + all 25 newly generated v5 ACT1_V2-style keyframes
(including NEW A2-01b Giga-Fortress Sea->Sky folding transformation) into animatic_v5/,
auto-strip any symmetric letterbox bars, normalize to 1920x1080, and build per-Act QA boards.
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
V31  = os.path.join(ROOT, "animatic_v31")
V5   = os.path.join(ROOT, "animatic_v5")
QA   = os.path.join(V5, "qa")
os.makedirs(QA, exist_ok=True)
for act in ("kf_act2", "kf_act3", "kf_act4", "kf_act5", "kf_act6"):
    os.makedirs(os.path.join(V5, act), exist_ok=True)

# 1. Seed preserved clean v3.1 keyframes into animatic_v5/
for act in ("kf_act2", "kf_act3", "kf_act4", "kf_act5", "kf_act6"):
    sdir = os.path.join(V31, act)
    ddir = os.path.join(V5, act)
    if not os.path.isdir(sdir):
        continue
    for fn in os.listdir(sdir):
        if not fn.endswith(".jpg"):
            continue
        dst = os.path.join(ddir, fn)
        if not os.path.exists(dst):
            shutil.copy2(os.path.join(sdir, fn), dst)

# 2. Map all 25 newly generated v5 keyframes from Flow output dirs
NEW_KF_MAP = [
    # Batch 1: V5_KF_Act2_Act3 (12)
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-01.jpeg", "kf_act2/KF_A2-01.jpg",  "A2-01 Fog Tears · Giga Sea & Salvo"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-02.jpeg", "kf_act2/KF_A2-01b.jpg", "A2-01b NEW Giga Sea->Sky Transform"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-03.jpeg", "kf_act2/KF_A2-06.jpg",  "A2-06 Rain Stops · Zeus Kodiak Salvo"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-04.jpeg", "kf_act2/KF_A2-07a.jpg", "A2-07a Iron Fortress SAAV4 Broadside"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-05.jpeg", "kf_act2/KF_A2-07b.jpg", "A2-07b Giga Sky Blue Beam Slices Deck"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-06.jpeg", "kf_act2/KF_A2-08.jpg",  "A2-08 Iron Fortress Capsizing 25deg"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-07.jpeg", "kf_act2/KF_A2-10.jpg",  "A2-10 Allied Port Turn & Zeus Retreat"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-08.jpeg", "kf_act3/KF_A3-01.jpg",  "A3-01 Hydrofoil Melee & Burning Zeus"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-09.jpeg", "kf_act3/KF_A3-03.jpg",  "A3-03 Pioneer VTOL Slings Apocalypse"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-10.jpeg", "kf_act3/KF_A3-04.jpg",  "A3-04 Apocalypse Mid-Air Dual Fire"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-11.jpeg", "kf_act3/KF_A3-08a.jpg", "A3-08a Ghost/Rin Canon Cloak Bridge"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act2_Act3/scene-12.jpeg", "kf_act3/KF_A3-10.jpg",  "A3-10 Sea Gate Closing & Escape Craft"),
    # Batch 2: V5_KF_Act4 (9)
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-01.jpeg",      "kf_act4/KF_A4-01a.jpg", "A4-01a Red Hall · Tanya Dog Peacekeepers"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-02.jpeg",      "kf_act4/KF_A4-01b.jpg", "A4-01b Sodium Hall · Natasha & 3 Drones"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-03.jpeg",      "kf_act4/KF_A4-01c.jpg", "A4-01c Cyan Hall · Yuriko & Warriors"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-04.jpeg",      "kf_act4/KF_A4-02.jpg",  "A4-02 Crossroad Firefight & Grenade"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-05.jpeg",      "kf_act4/KF_A4-03.jpg",  "A4-03 4-Leg Drone Grinds Shield · Dog"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-06.jpeg",      "kf_act4/KF_A4-04.jpg",  "A4-04 Natasha Reload & 2.6m War Bear"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-07.jpeg",      "kf_act4/KF_A4-05.jpg",  "A4-05 Yuriko Heat-Wave Deflects Grenade"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-08.jpeg",      "kf_act4/KF_A4-08.jpg",  "A4-08 40m Circular Dome Lab Standoff"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act4/scene-09.jpeg",      "kf_act4/KF_A4-11.jpg",  "A4-11 Dome Lab Self-Destruct Scramble"),
    # Batch 3: V5_KF_Act5_Act6 (4)
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act5_Act6/scene-01.jpeg", "kf_act5/KF_A5-01.jpg",  "A5-01 Core Blast Flings 3 Factions"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act5_Act6/scene-02.jpeg", "kf_act5/KF_A5-02.jpg",  "A5-02 18m Dome Ribs Collapse & Flood"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act5_Act6/scene-03.jpeg", "kf_act5/KF_A5-03b.jpg", "A5-03b Tanya Dog Escape Craft Hatch"),
    ("/Users/kelovp/flow-mcp-out/V5_KF_Act5_Act6/scene-04.jpeg", "kf_act6/KF_A6-02c.jpg", "A6-02c Sunlit Retreat · Rin & Yuriko"),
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


def sync_one(src: str, rel_dst: str, force: bool = False):
    if not os.path.exists(src):
        return False
    dst = os.path.join(V5, rel_dst)
    # Check marker to know if this dst was already upgraded from src
    marker = dst + ".v5src"
    if not force and os.path.exists(marker) and os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return True
    crop_f = detect_sym_letterbox(src)
    vf = (f"{crop_f}," if crop_f else "") + "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080"
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-vf", vf, "-q:v", "2", dst],
        check=True
    )
    with open(marker, "w") as f:
        f.write(src + "\n")
    print(f"[UPGRADED] {rel_dst} ({crop_f or 'full-bleed'})")
    return True


def build_board(entries, out_path: str, cols: int = 3):
    ready = [(os.path.join(V5, rel), lbl) for _, rel, lbl in entries if os.path.exists(os.path.join(V5, rel) + ".v5src")]
    if not ready:
        return
    rows = (len(ready) + cols - 1) // cols
    tw, th = 640, 360
    inputs, filters = [], []
    for i, (path, label) in enumerate(ready):
        inputs += ["-i", path]
        safe = label.replace(":", "\\:").replace("'", "")
        filters.append(
            f"[{i}:v]scale={tw}:{th}:force_original_aspect_ratio=decrease,"
            f"pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2:color=0x111418,"
            f"drawbox=x=0:y={th-30}:w={tw}:h=30:color=black@0.72:t=fill,"
            f"drawtext=text='{safe}':fontcolor=white:fontsize=15:x=10:y={th-22}[v{i}]"
        )
    total = rows * cols
    for j in range(len(ready), total):
        filters.append(f"color=c=0x111418:s={tw}x{th}:d=1[v{j}]")
    layout = [f"{(idx % cols)*tw}_{(idx // cols)*th}" for idx in range(total)]
    filters.append("".join(f"[v{i}]" for i in range(total)) + f"xstack=inputs={total}:layout={'|'.join(layout)}[out]")
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[out]", "-frames:v", "1", "-q:v", "2", out_path],
        check=True
    )
    print(f"[QA BOARD] {out_path} ({len(ready)} new v5 keyframes)")


def main():
    force = "--force" in sys.argv
    done = 0
    for src, rel, _ in NEW_KF_MAP:
        if sync_one(src, rel, force=force):
            done += 1
    print(f"V5 Keyframes synced: {done}/{len(NEW_KF_MAP)}")
    build_board([e for e in NEW_KF_MAP if e[1].startswith("kf_act2/") or e[1].startswith("kf_act3/")],
                os.path.join(QA, "QA_V5_NEW_Act2_Act3.jpg"), cols=3)
    build_board([e for e in NEW_KF_MAP if e[1].startswith("kf_act4/")],
                os.path.join(QA, "QA_V5_NEW_Act4.jpg"), cols=3)
    build_board([e for e in NEW_KF_MAP if e[1].startswith("kf_act5/") or e[1].startswith("kf_act6/")],
                os.path.join(QA, "QA_V5_NEW_Act5_Act6.jpg"), cols=2)


if __name__ == "__main__":
    main()
