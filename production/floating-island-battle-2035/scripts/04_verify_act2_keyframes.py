#!/usr/bin/env python3
"""Standardize all 26 Act 2 keyframes (M18-M43) to 1920x1080 sRGB PNG and build 3 director review sheets."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path('/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035')
KF = ROOT / 'keyframes/act2'
KF.mkdir(parents=True, exist_ok=True)
PACK = json.loads((ROOT / 'project/act2-production-pack.json').read_text())

ORDERED = [(c['id'], Path(c['keyframe']).name, f"{c['id']} | {','.join(c['cuts'])}") for c in PACK['clips']]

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
    print(f"PROGRESS: {len(ORDERED)-len(missing)}/{len(ORDERED)} ready; MISSING:", missing)
    sys.exit(2)

for cid, fn, _ in ORDERED:
    out = subprocess.check_output(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(KF / fn)]).decode()
    w = int([l.split(':')[1] for l in out.splitlines() if 'pixelWidth' in l][0])
    h = int([l.split(':')[1] for l in out.splitlines() if 'pixelHeight' in l][0])
    assert (w, h) == (1920, 1080), f"{fn} has size {w}x{h}"

def build_3x3(items, out_jpg, info_title=None):
    tw, th = 640, 360
    inputs, filters = [], []
    for i, (cid, fn, lbl) in enumerate(items):
        inputs += ['-i', str(KF / fn)]
        safe = lbl.replace(':', '-').replace("'", "")
        filters.append(
            f"[{i}:v]scale={tw}:{th},"
            f"drawbox=x=0:y=0:w={tw}:h=32:color=black@0.78:t=fill,"
            f"drawbox=x=0:y=30:w={tw}:h=2:color=#f59e0b@0.95:t=fill,"
            f"drawtext=text='{safe}':x=10:y=8:fontsize=16:fontcolor=white[v{i}]"
        )
    if len(items) < 9:
        filters.append(
            f"color=c=#0b121c:s={tw}x{th}:d=1,"
            f"drawtext=text='{info_title or 'ACT 2 KEYFRAMES (26/26 READY)'}':x=28:y=78:fontsize=22:fontcolor=#fbbf24,"
            f"drawtext=text='Resolution - 1920x1080 16-9 PNG':x=28:y=136:fontsize=17:fontcolor=#e2e8f0,"
            f"drawtext=text='Cuts - C027 to C078 (65.0s, 52 Cuts)':x=28:y=174:fontsize=17:fontcolor=#38bdf8,"
            f"drawtext=text='Flow Budget - ~345 Base Credits':x=28:y=212:fontsize=17:fontcolor=#34d399,"
            f"drawtext=text='Kinetic High-Shutter Spec Enabled':x=28:y=252:fontsize=16:fontcolor=#f43f5e[v8]"
        )
    layout = [f"{c*tw}_{r*th}" for r in range(3) for c in range(3)]
    vs = "".join(f"[v{i}]" for i in range(9))
    filters.append(f"{vs}xstack=inputs=9:layout={'|'.join(layout)}[out]")
    subprocess.run(['ffmpeg','-y']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-q:v','2','-frames:v','1',str(out_jpg)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print("BUILT REVIEW SHEET:", out_jpg.name)

build_3x3(ORDERED[0:9],   KF / 'ACT2_KF_REVIEW_A_M18_M26.jpg')
build_3x3(ORDERED[9:18],  KF / 'ACT2_KF_REVIEW_B_M27_M35.jpg')
build_3x3(ORDERED[18:26], KF / 'ACT2_KF_REVIEW_C_M36_M43.jpg')
print("ALL 26 ACT 2 KEYFRAMES VERIFIED 1920x1080!")
