#!/usr/bin/env python3
"""Standardize all 17 Act 1 keyframes (M01-M17) to 1920x1080 sRGB PNG and build a director review contact sheet."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path('/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035')
KF = ROOT / 'keyframes/act1'
KF.mkdir(parents=True, exist_ok=True)

ORDERED = [
    ("M01", "M01_empire_fog_start.png",          "M01 | Empire Fleet Into Fog"),
    ("M02", "M02_storm_reef_start.png",          "M02 | 120km Storm Black Reef"),
    ("M03", "M03_dual_armada_start.png",         "M03 | Dual-Lane Armada (PV-01)"),
    ("M04", "M04_iron_fortress_sea_start.png",   "M04 | 155m Iron Fortress Sea"),
    ("M05", "M05_morozov_bridge_start.png",      "M05 | Young Morozov Soviet CIC"),
    ("M06", "M06_natasha_dreadnought_start.png", "M06 | Natasha Dreadnought Deck"),
    ("M07", "M07_pioneer_cruise_start.png",      "M07 | Pioneer Transport Cruise"),
    ("M08", "M08_zeus_air_armada_start.png",     "M08 | 195m Zeus Storm Air Armada"),
    ("M09", "M09_tanya_carrier_deck_start.png",  "M09 | Tanya Bow & Allied Carrier"),
    ("M10", "M10_carter_bridge_start.png",       "M10 | Carter 2035 Storm Bridge"),
    ("M11", "M11_dolphins_sonar_start.png",      "M11 | War Dolphins & Sonar Buoy"),
    ("M12", "M12_rin_recon_deck_start.png",      "M12 | Young Rin Recon Deck"),
    ("M13", "M13_yuriko_shogun_deck_start.png",  "M13 | Yuriko Frozen Rain Shogun"),
    ("M14", "M14_giga_sea_emerge_start.png",     "M14 | 240m Giga Sea Storm Fog"),
    ("M15", "M15_giga_air_charge_start.png",     "M15 | 110m Giga Air Charging"),
    ("M16", "M16_empire_fleet_line_start.png",   "M16 | Empire Ambush Battleline"),
    ("M17", "M17_giga_total_salvo_start.png",    "M17 | Giga-Fortress Total Salvo"),
]

# Optional CLI import map: JSON file mapping output filename -> source path
if len(sys.argv) > 1:
    imap = json.loads(Path(sys.argv[1]).read_text())
    for dst_name, src_path in imap.items():
        sp = Path(src_path)
        assert sp.exists(), f"Missing import source: {sp}"
        subprocess.run([
            'ffmpeg', '-y', '-i', str(sp),
            '-vf', 'scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,format=rgb24',
            '-frames:v', '1', str(KF / dst_name)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        print("IMPORTED 1080p:", dst_name)

missing = [cid for cid, fn, _ in ORDERED if not (KF / fn).exists()]
if missing:
    print("MISSING KEYFRAMES:", missing)
    sys.exit(2)

# Verify exact 1920x1080 on all 17
for cid, fn, _ in ORDERED:
    out = subprocess.check_output(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(KF / fn)]).decode()
    w = int([l.split(':')[1] for l in out.splitlines() if 'pixelWidth' in l][0])
    h = int([l.split(':')[1] for l in out.splitlines() if 'pixelHeight' in l][0])
    assert (w, h) == (1920, 1080), f"{fn} has size {w}x{h}"

# Build 2 crisp contact sheets: Sheet A (M01-M09, 3x3) & Sheet B (M10-M17 + Info Card, 3x3)
def build_3x3(items, out_jpg, info_last=False):
    tw, th = 640, 360
    inputs, filters = [], []
    for i, (cid, fn, lbl) in enumerate(items):
        inputs += ['-i', str(KF / fn)]
        safe = lbl.replace(':', '-').replace("'", "")
        filters.append(
            f"[{i}:v]scale={tw}:{th},"
            f"drawbox=x=0:y=0:w={tw}:h=32:color=black@0.78:t=fill,"
            f"drawbox=x=0:y=30:w={tw}:h=2:color=#38bdf8@0.95:t=fill,"
            f"drawtext=text='{safe}':x=10:y=8:fontsize=16:fontcolor=white[v{i}]"
        )
    if info_last:
        filters.append(
            f"color=c=#0b121c:s={tw}x{th}:d=1,"
            f"drawtext=text='ACT 1 KEYFRAMES (17/17 READY)':x=28:y=72:fontsize=22:fontcolor=#fbbf24,"
            f"drawtext=text='Resolution - 1920x1080 16-9 PNG':x=28:y=130:fontsize=17:fontcolor=#e2e8f0,"
            f"drawtext=text='Cuts - C001 to C026 (45.0s)':x=28:y=168:fontsize=17:fontcolor=#38bdf8,"
            f"drawtext=text='Flow Budget - ~222 Base Credits':x=28:y=206:fontsize=17:fontcolor=#34d399,"
            f"drawtext=text='Ready for Flow Omni 1.2 Flash':x=28:y=266:fontsize=16:fontcolor=#94a3b8[v8]"
        )
    layout = [f"{c*tw}_{r*th}" for r in range(3) for c in range(3)]
    vs = "".join(f"[v{i}]" for i in range(9))
    filters.append(f"{vs}xstack=inputs=9:layout={'|'.join(layout)}[out]")
    subprocess.run(['ffmpeg','-y']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-q:v','2','-frames:v','1',str(out_jpg)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print("BUILT REVIEW SHEET:", out_jpg.name)

build_3x3(ORDERED[:9], KF / 'ACT1_KF_REVIEW_A_M01_M09.jpg', info_last=False)
build_3x3(ORDERED[9:], KF / 'ACT1_KF_REVIEW_B_M10_M17.jpg', info_last=True)
print("ALL 17 ACT 1 KEYFRAMES VERIFIED 1920x1080!")
