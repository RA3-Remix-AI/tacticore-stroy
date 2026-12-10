#!/usr/bin/env python3
"""
Act 1 Micro-Cut Assembler (0:00.0 - 0:45.0 | 26 Cuts C001-C026 from 17 Master Clips M01-M17)
Supports two modes:
  --mode animatic : Builds a 45.0s 24fps 1920x1080 pacing animatic from keyframes/act1/*.png
  --mode video    : Cuts real Flow AI master clips from clips/act1/M01.mp4..M17.mp4 into the 26-cut rough cut
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path('/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035')
KF_DIR = ROOT / 'keyframes/act1'
CLIP_DIR = ROOT / 'clips/act1'
OUT_DIR = ROOT / 'edit/act1'

# Exact 26-cut EDL matching project/storyboard-act1-act2-v1.md (sum = 45.0s)
EDL_ACT1 = [
    # (cut_id, master_id, src_in, dur, note, audio_duck)
    ("C001", "M01", 0.0, 3.2, "Empire fleet enters black fog", 1.0),
    ("C002", "M02", 0.0, 2.6, "120km storm waves + 600m black reef", 1.0),
    ("C003", "M03", 0.0, 2.2, "Dual-lane Soviet/Allied armada (PV-01)", 1.0),
    ("C004", "M04", 0.0, 1.8, "155m Iron Fortress sea mode bow", 1.0),
    ("C005", "M05", 0.0, 2.0, "Morozov CIC watches Allied lane", 0.35),
    ("C006", "M06", 0.0, 1.8, "Natasha on pitching Dreadnought deck", 0.7),
    ("C007", "M07", 0.0, 1.8, "Pioneer quad-duct sling-carrying Apocalypse (cruise)", 1.0),
    ("C008", "M08", 0.0, 2.0, "195m Zeus Warship + Harbinger/Paladin in storm clouds", 1.0),
    ("C009", "M09", 0.0, 1.6, "Tanya on Destroyer bow + Allied Carrier drone launch", 0.85),
    ("C010", "M10", 0.0, 1.8, "Carter 2035 storm bridge watching intact reef", 0.35),
    ("C011", "M11", 0.0, 1.6, "War Dolphins breach & wheel right on sonar alert", 1.0),
    ("C012", "M12", 0.0, 2.0, "Young Rin 2035 recon deck lowering rangefinder", 0.35),
    ("C013", "M13", 0.0, 2.2, "Yuriko hovering above Shogun deck, frozen rain", 0.65),
    ("C014", "M12", 2.2, 1.6, "Rin deck tight cut — anonymous Empire fire order", 0.35),
    ("C015", "M11", 2.0, 1.2, "Sonar buoy shudders — infrasound water ripples", 1.0),
    ("C016", "M10", 2.0, 1.0, "Allied bridge glass raindrops vibrate violently", 0.9),
    ("C017", "M05", 2.2, 1.1, "Soviet CIC crimson alarm flashes on walls", 0.9),
    ("C018", "M05", 3.3, 0.9, "Morozov snaps head up toward right window", 0.9),
    ("C019", "M10", 3.0, 1.0, "Carter eyes sharpen toward dark storm horizon", 0.9),
    ("C020", "M14", 0.0, 1.2, "240m Sea Giga-Fortress crushes out of storm fog", 1.0),
    ("C021", "M15", 0.0, 1.0, "600m storm cloud tears open with ice-cyan light", 1.0),
    ("C022", "M15", 1.0, 1.6, "110m Air Giga-Fortress oni head descends charging", 1.0),
    ("C023", "M16", 0.0, 1.2, "Shoguns + Naginatas swing turrets & pop hatches", 1.0),
    ("C024", "M14", 2.0, 1.0, "Sea Giga-Fortress outer batteries elevate to max range", 1.0),
    ("C025", "M15", 3.2, 0.8, "Giga mouth core collapses — 0.6s ABSOLUTE AUDIO VACUUM", 0.0),
    ("C026", "M17", 0.0, 4.8, "TOTAL SALVO — cyan mega-beam + hundred-rocket sky storm", 1.0),
]

KF_FILES = {
    "M01": "M01_empire_fog_start.png",
    "M02": "M02_storm_reef_start.png",
    "M03": "M03_dual_armada_start.png",
    "M04": "M04_iron_fortress_sea_start.png",
    "M05": "M05_morozov_bridge_start.png",
    "M06": "M06_natasha_dreadnought_start.png",
    "M07": "M07_pioneer_cruise_start.png",
    "M08": "M08_zeus_air_armada_start.png",
    "M09": "M09_tanya_carrier_deck_start.png",
    "M10": "M10_carter_bridge_start.png",
    "M11": "M11_dolphins_sonar_start.png",
    "M12": "M12_rin_recon_deck_start.png",
    "M13": "M13_yuriko_shogun_deck_start.png",
    "M14": "M14_giga_sea_emerge_start.png",
    "M15": "M15_giga_air_charge_start.png",
    "M16": "M16_empire_fleet_line_start.png",
    "M17": "M17_giga_total_salvo_start.png",
}


def verify_edl():
    total = round(sum(c[3] for c in EDL_ACT1), 4)
    assert total == 45.0, f"EDL duration mismatch: {total} != 45.0"
    assert len(EDL_ACT1) == 26, f"EDL cut count mismatch: {len(EDL_ACT1)} != 26"


def build_animatic():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp_dir = OUT_DIR / '_tmp_animatic'
    tmp_dir.mkdir(parents=True, exist_ok=True)
    seg_list = []
    t_cur = 0.0
    for idx, (cid, mid, src_in, dur, note, _) in enumerate(EDL_ACT1):
        kf = KF_DIR / KF_FILES[mid]
        assert kf.exists(), f"Missing keyframe: {kf}"
        seg = tmp_dir / f"{idx:02d}_{cid}.mp4"
        frames = int(round(dur * 24))
        safe_note = note.replace("'", "").replace(":", "-")
        # Subtle punch-in/zoom differentiating repeated master cuts (e.g. tight CU slices)
        z0 = 1.0 + (0.08 if src_in >= 2.0 else 0.0) + (0.06 if src_in >= 3.0 else 0.0)
        vf = (
            f"scale=2304:1296,"
            f"zoompan=z='{z0}+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1920x1080:fps=24,"
            f"drawbox=x=0:y=1024:w=1920:h=56:color=black@0.68:t=fill,"
            f"drawtext=text='{cid} [{mid} +{src_in:.1f}s] {t_cur:05.1f}s-{t_cur+dur:05.1f}s ({dur:.1f}s) | {safe_note}':"
            f"x=28:y=1040:fontsize=22:fontcolor=white"
        )
        subprocess.run([
            'ffmpeg', '-y', '-loop', '1', '-i', str(kf),
            '-vf', vf, '-t', f'{dur:.3f}', '-r', '24',
            '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p',
            str(seg)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        seg_list.append(seg)
        t_cur += dur

    concat_txt = tmp_dir / 'concat.txt'
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in seg_list) + "\n")
    out_mp4 = OUT_DIR / 'act1_animatic_26cuts_45s.mp4'
    subprocess.run([
        'ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', str(concat_txt),
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '24',
        str(out_mp4)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print(f"BUILT ANIMATIC: {out_mp4} (26 cuts, 45.0s)")


def build_video_roughcut():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp_dir = OUT_DIR / '_tmp_video'
    tmp_dir.mkdir(parents=True, exist_ok=True)
    missing = [mid for mid in KF_FILES if not (CLIP_DIR / f"{mid}.mp4").exists()]
    if missing:
        print("MISSING FLOW VIDEO CLIPS:", missing)
        sys.exit(2)

    seg_list = []
    for idx, (cid, mid, src_in, dur, note, duck) in enumerate(EDL_ACT1):
        src = CLIP_DIR / f"{mid}.mp4"
        seg = tmp_dir / f"{idx:02d}_{cid}.mp4"
        # Check clip duration so we clamp src_in cleanly if Flow returned 4.0s vs 5.0s
        probe = json.loads(subprocess.check_output([
            'ffprobe', '-v', 'quiet', '-print_format', 'json', '-show_format', '-show_streams', str(src)
        ]).decode())
        clip_dur = float(probe['format']['duration'])
        has_audio = any(s.get('codec_type') == 'audio' for s in probe['streams'])
        eff_in = min(src_in, max(0.0, clip_dur - dur))
        # Tight digital punch-in on tight CU intercut slices
        vf = "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=24,setsar=1"
        if src_in >= 3.0 and cid in ("C018", "C019", "C025"):
            vf = "scale=2160:1215:flags=lanczos,crop=1920:1080:120:67,fps=24,setsar=1"

        cmd = ['ffmpeg', '-y', '-ss', f'{eff_in:.3f}', '-i', str(src), '-t', f'{dur:.3f}', '-vf', vf]
        if has_audio:
            if cid == "C025":
                # 0.2s rising whine -> 0.6s ABSOLUTE AUDIO VACUUM before C026 total salvo
                af = "volume='if(lt(t,0.2),1.0,0.0)':eval=frame,aresample=48000"
            else:
                af = f"volume={duck:.2f},afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.0, dur-0.04):.3f}:d=0.04,aresample=48000"
            cmd += ['-af', af, '-ac', '2', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k']
        else:
            cmd += ['-f', 'lavfi', '-t', f'{dur:.3f}', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v:0', '-map', '1:a:0', '-c:a', 'aac', '-b:a', '192k']
        cmd += ['-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', str(seg)]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        seg_list.append(seg)

    concat_txt = tmp_dir / 'concat.txt'
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in seg_list) + "\n")
    out_mp4 = OUT_DIR / 'act1_roughcut_26cuts_45s.mp4'
    subprocess.run([
        'ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', str(concat_txt),
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '24',
        '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
        str(out_mp4)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print(f"BUILT ACT 1 ROUGH CUT: {out_mp4} (26 cuts, 45.0s)")


if __name__ == '__main__':
    verify_edl()
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=['animatic', 'video'], default='video')
    args = ap.parse_args()
    if args.mode == 'animatic':
        build_animatic()
    else:
        build_video_roughcut()
