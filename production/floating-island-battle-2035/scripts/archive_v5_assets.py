#!/usr/bin/env python3
"""
Auto-crop black letterbox bars, normalize to full-bleed 1920x1080, archive all
V5 ACT1_V2-style live-action asset cards, and render 2x3 QA review boards using ffmpeg.
"""
import os
import re
import subprocess
import sys

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
OUT_DIR = os.path.join(ROOT, "assets", "v5_act1v2_assets")
QA_DIR = os.path.join(OUT_DIR, "qa")
os.makedirs(QA_DIR, exist_ok=True)

CARDS = [
    # (src_path, dst_name, board_group, label)
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Style_Pilot4/scene-01.jpeg", "V5_ALL01a_zeus_kodiak.jpg", 1, "ALL01a Zeus Kodiak (3D Exact)"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-01.jpeg",       "V5_ALL01b_zeus_belly_salvo.jpg", 1, "ALL01b Zeus Belly & VLS Salvo"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Style_Pilot4/scene-02.jpeg", "V5_SOV01a_iron_fortress.jpg", 1, "SOV01a Iron Fortress SAAV4 (6-Leg)"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-02.jpeg",       "V5_SOV01b_iron_fortress_fire.jpg", 1, "SOV01b Iron Fortress Broadside Fire"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-03.jpeg",       "V5_EMP02b_giga_transform.jpg", 1, "EMP02b Giga-Fortress Sea->Sky Fold"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-04.jpeg",       "V5_EMP02c_giga_sky_gods_breath.jpg", 1, "EMP02c Giga Sky Head + Blue Beam"),

    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Style_Pilot4/scene-03.jpeg", "V5_SOV08_terror_drone.jpg", 2, "SOV08 Terror Drone (4-Leg 3D)"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-05.jpeg",       "V5_SOV09_apocalypse_sling.jpg", 2, "SOV09 Apocalypse Tank Air-Sling"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-06.jpeg",       "V5_ALL_INF01_peacekeeper_squad.jpg", 2, "ALL_INF01 Peacekeepers & Javelin"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-07.jpeg",       "V5_ALL_INF02_cryo_legionnaire.jpg", 2, "ALL_INF02 Cryo Legionnaire (3D)"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-08.jpeg",       "V5_ALL_INF03_dog_sailors.jpg", 2, "ALL_INF03 Attack Dog & Navy Crew"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-09.jpeg",       "V5_SOV_INF01_conscript_flak.jpg", 2, "SOV_INF01 Conscripts & Flak"),

    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-10.jpeg",       "V5_SOV_INF02_desolator_tesla.jpg", 3, "SOV_INF02 Desolator (3D) & Tesla"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-11.jpeg",       "V5_SOV_INF03_armored_war_bear.jpg", 3, "SOV_INF03 Armored War Bear 2.6m"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-12.jpeg",       "V5_EMP_INF01_imperial_warrior_tankbuster.jpg", 3, "EMP_INF01 Imperial Warriors & Tankbuster"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Full14/scene-13.jpeg",       "V5_EMP_INF02_archer_maiden.jpg", 3, "EMP_INF02 Archer Maiden (3D Practical)"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Style_Pilot4/scene-04.jpeg", "V5_CHR_ghost_rin_bridge.jpg", 3, "CHR Ghost / Kanzaki Rin (Canon)"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_YurikoFix/scene-01.jpeg",   "V5_CHR_yuriko_corridor.jpg", 3, "CHR Yuriko Battlefield Uniform"),

    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Extra2/scene-01.jpeg",       "V5_ENV01_circular_lab_dome.jpg", 4, "ENV01 40m Circular Subterranean Lab"),
    ("/Users/kelovp/flow-mcp-out/V5_Act1V2_Extra2/scene-02.jpeg",       "V5_VEH01_escape_sub_craft.jpg", 4, "VEH01 Subterranean Escape Craft"),
]


def detect_crop(src: str):
    cmd = ["ffmpeg", "-hide_banner", "-loop", "1", "-t", "0.2", "-i", src, "-vf", "cropdetect=limit=24:round=2:reset=0", "-f", "null", "-"]
    p = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    m = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", p.stderr)
    if not m:
        return None
    w, h, x, y = map(int, m[-1])
    # Probe original dimensions
    pr = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src],
        stdout=subprocess.PIPE, text=True
    )
    ow, oh = map(int, pr.stdout.strip().split(","))
    # Only apply crop for symmetric top/bottom black letterbox bars (never trim dark side shadows)
    bot_bar = oh - h - y
    if x == 0 and w >= ow - 4 and y >= 8 and bot_bar >= 8 and abs(y - bot_bar) <= 12 and h >= oh * 0.65:
        return f"crop={w}:{h}:{x}:{y}"
    return None


def archive_card(src: str, dst: str, force: bool = False):
    if not os.path.exists(src):
        return False
    if os.path.exists(dst) and not force and os.path.getmtime(dst) >= os.path.getmtime(src):
        return True
    crop_f = detect_crop(src)
    vf_parts = []
    if crop_f:
        vf_parts.append(crop_f)
    vf_parts.append("scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080")
    vf = ",".join(vf_parts)
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, "-vf", vf, "-q:v", "2", dst],
        check=True
    )
    print(f"[OK] {os.path.basename(dst)}  ({crop_f or 'full-bleed'})")
    return True


def build_board(items, out_path: str, cols: int = 2):
    ready = [(os.path.join(OUT_DIR, dst), label) for _, dst, _, label in items if os.path.exists(os.path.join(OUT_DIR, dst))]
    if not ready:
        return False
    rows = (len(ready) + cols - 1) // cols
    tw, th = 960, 540
    inputs = []
    filters = []
    for i, (path, label) in enumerate(ready):
        inputs += ["-i", path]
        safe_label = label.replace(":", "\\:").replace("'", "")
        filters.append(
            f"[{i}:v]scale={tw}:{th}:force_original_aspect_ratio=decrease,"
            f"pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2:color=0x111418,"
            f"drawbox=x=0:y={th-36}:w={tw}:h=36:color=black@0.68:t=fill,"
            f"drawtext=text='{safe_label}':fontcolor=white:fontsize=20:x=14:y={th-27}[v{i}]"
        )
    # Pad missing grid cells with dark slate if needed
    total_cells = rows * cols
    for j in range(len(ready), total_cells):
        filters.append(f"color=c=0x111418:s={tw}x{th}:d=1[v{j}]")
    layout = []
    for idx in range(total_cells):
        r, c = divmod(idx, cols)
        layout.append(f"{c*tw}_{r*th}")
    stack_in = "".join(f"[v{i}]" for i in range(total_cells))
    filters.append(f"{stack_in}xstack=inputs={total_cells}:layout={'|'.join(layout)}[out]")
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[out]", "-frames:v", "1", "-q:v", "2", out_path],
        check=True
    )
    print(f"[BOARD] {out_path} ({len(ready)} cards)")
    return True


def main():
    force = "--force" in sys.argv
    done_cnt = 0
    for src, dst, _, _ in CARDS:
        if archive_card(src, os.path.join(OUT_DIR, dst), force=force):
            done_cnt += 1
    print(f"Archived: {done_cnt}/{len(CARDS)} cards")
    board_names = {
        1: "V5_REVIEW_01_T4_HEAVY_UNITS.jpg",
        2: "V5_REVIEW_02_TERROR_APOC_ALLIED_SOV_INF.jpg",
        3: "V5_REVIEW_03_SOV_EMP_INF_COMMANDERS.jpg",
        4: "V5_REVIEW_04_SUBTERRANEAN_ENV_ESCAPE.jpg",
    }
    for grp, bname in board_names.items():
        grp_items = [c for c in CARDS if c[2] == grp]
        build_board(grp_items, os.path.join(QA_DIR, bname), cols=2)


if __name__ == "__main__":
    main()
