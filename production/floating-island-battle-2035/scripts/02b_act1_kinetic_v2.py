#!/usr/bin/env python3
"""
Act 1 V2 Kinetic High-Velocity Cut (0:00.0 - 0:45.0 | 29 Micro-Cuts from M01-M17)
Applies Hollywood Battleship x Midway kinetic velocity engineering:
  - Heavy 1.0x-1.15x tonnage establishing (C001-C014) for contrast
  - Progressive speed ramps (1.4x -> 1.8x) across escalation beats (C015-C024)
  - Rapid whip-zoom + 0.6s pure audio vacuum on C025 Air Giga core collapse
  - Shatters C026 (4.8s) into a 4-beat supersonic firing chain (2.1x M17 ignition + 2-frame shock flash +
    18Hz damped camera tremor + 2.2x M16 salvo intercut + 2.0x M14 core blast + 1.65x M17 sky-storm)
  - Synthesizes crisp transient shockwave crack & 45Hz sub-bass drop on salvo ignition so sound sells speed
"""
import json
import subprocess
from pathlib import Path

ROOT = Path('/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035')
CLIP_DIR = ROOT / 'clips/act1'
OUT_DIR = ROOT / 'edit/act1'
CARD_01 = ROOT / 'assets/cards_4k/card_01_opening_geo.png'

# (cut_id, master_id, src_in, out_dur, speed, zoom_mode, shake_amp, flash_frames, audio_gain)
# Exact sum of out_dur = 45.0s!
EDL_V2 = [
    ("C001",  "M01", 0.00, 3.20, 1.05, "none",      0,  0, 0.85),
    ("C002",  "M02", 0.00, 2.50, 1.30, "none",      4,  0, 1.00),  # faster wave skim + bow spray hit
    ("C003",  "M03", 0.00, 2.20, 1.15, "none",      0,  0, 0.90),
    ("C004",  "M04", 0.00, 1.80, 1.25, "none",      3,  0, 1.00),
    ("C005",  "M05", 0.00, 2.00, 1.00, "none",      0,  0, 0.45),
    ("C006",  "M06", 0.00, 1.80, 1.05, "none",      0,  0, 0.75),
    ("C007",  "M07", 0.00, 1.80, 1.25, "none",      2,  0, 1.00),
    ("C008",  "M08", 0.00, 2.00, 1.10, "none",      0,  0, 0.95),
    ("C009",  "M09", 0.00, 1.70, 1.35, "none",      2,  0, 0.95),  # faster carrier drone catapult launch!
    ("C010",  "M10", 0.00, 1.80, 1.00, "none",      0,  0, 0.45),
    ("C011",  "M11", 0.00, 1.60, 1.35, "none",      3,  0, 1.00),  # sharper dolphin breach
    ("C012",  "M12", 0.00, 2.00, 1.00, "none",      0,  0, 0.45),
    ("C013",  "M13", 0.00, 2.20, 1.05, "none",      0,  0, 0.70),
    ("C014",  "M12", 2.30, 1.60, 1.10, "tight",     0,  0, 0.45),
    # Escalation acceleration zone (0:28.2 - 0:40.2)
    ("C015",  "M11", 1.90, 1.15, 1.45, "tight",     5,  0, 1.05),  # violent vibrating sonar buoy
    ("C016",  "M10", 2.00, 0.95, 1.30, "tight",     3,  0, 0.90),
    ("C017",  "M05", 2.10, 1.05, 1.35, "none",      4,  0, 1.05),  # crimson CIC alarm snap
    ("C018",  "M05", 3.40, 0.85, 1.35, "tight",     5,  0, 1.05),  # Morozov head snap up
    ("C019",  "M10", 3.10, 0.95, 1.30, "tight",     4,  0, 0.95),  # Carter eyes lock
    ("C020",  "M14", 0.00, 1.15, 1.65, "none",      6,  0, 1.10),  # 240m Sea Giga surge
    ("C021",  "M15", 0.00, 0.95, 1.65, "none",      5,  0, 1.10),  # Cloud tear cyan flash
    ("C022",  "M15", 1.50, 1.45, 1.65, "push",      6,  0, 1.15),  # 110m Air Giga lightning descent
    ("C023",  "M16", 0.00, 1.15, 1.85, "none",      7,  0, 1.15),  # Empire battleline fast snap
    ("C024",  "M14", 1.80, 0.95, 1.85, "tight",     8,  0, 1.20),  # Sea Giga core overload surge
    ("C025",  "M15", 3.30, 0.80, 1.75, "whip_in",   4,  0, 0.00),  # 0.6s AUDIO VACUUM + whip zoom to jaw!
    # C026 SHATTERED INTO 4-BEAT SUPERSONIC ARTILLERY / BEAM FIRING CHAIN (total = 5.40s -> 45.00s!)
    ("C026a", "M17", 0.00, 1.15, 2.15, "punch",    22,  2, 1.35),  # IGNITION! 2.15x supersonic blast + 2f flash + 22px shock shake
    ("C026b", "M16", 1.10, 0.65, 2.30, "tight",    16,  1, 1.25),  # Rapid artillery intercut: battleline lightning salvo snap!
    ("C026c", "M14", 2.10, 0.75, 2.10, "punch",    18,  1, 1.30),  # Rapid intercut: Sea Giga core full discharge!
    ("C026d", "M17", 1.55, 2.85, 1.65, "push",     14,  1, 1.35),  # Full supersonic sky-storm beam + hundred rockets ripping across!
]


def probe_clip(path: Path):
    data = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'quiet', '-print_format', 'json', '-show_format', '-show_streams', str(path)
    ]).decode())
    return float(data['format']['duration'])


def atempo_chain(speed: float) -> str:
    """Build valid ffmpeg atempo filter chain for any speed >= 0.5."""
    parts = []
    rem = speed
    while rem > 2.0:
        parts.append("atempo=2.0")
        rem /= 2.0
    parts.append(f"atempo={rem:.4f}")
    return ",".join(parts)


def main():
    total = round(sum(x[3] for x in EDL_V2), 4)
    assert total == 45.0, f"EDL_V2 sum mismatch: {total}"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = OUT_DIR / '_tmp_v2_kinetic'
    tmp.mkdir(parents=True, exist_ok=True)

    segs = []
    for idx, (cid, mid, src_in, out_dur, spd, zmode, shake, flash_f, again) in enumerate(EDL_V2):
        src = CLIP_DIR / f"{mid}.mp4"
        clip_dur = probe_clip(src)
        need_src = out_dur * spd
        eff_in = min(src_in, max(0.0, clip_dur - need_src - 0.02))
        if eff_in + need_src > clip_dur:
            eff_in = 0.0
            spd = max(1.0, (clip_dur - 0.04) / out_dur)

        # Overscan scale for shake / zoom headroom
        pad_scale = 2048 if zmode == "none" else 2240
        pad_h = int(round(pad_scale * 9 / 16))
        if pad_h % 2:
            pad_h += 1

        vf_parts = [
            f"setpts=(PTS-STARTPTS)/{spd:.4f}",
            f"fps=24",
            f"scale={pad_scale}:{pad_h}:flags=lanczos",
        ]

        # Camera crop / zoom / damped high-frequency kinetic shockwave shake
        # Shake decays exponentially: amp * exp(-3.5*t) * sin(95*t)
        if shake > 0:
            sx = f"({shake}*exp(-2.8*t)*sin(88*t))"
            sy = f"({int(shake*0.75)}*exp(-2.8*t)*cos(112*t))"
        else:
            sx, sy = "0", "0"

        if zmode == "tight":
            # Tighter crop (1.16x) centered with optional tremor
            vf_parts.append(f"crop=1920:1080:(iw-1920)/2+{sx}:(ih-1080)/2+{sy}")
        elif zmode == "punch":
            # Instant overpressure kick-in + heavy damped tremor
            vf_parts.append(f"crop=1920:1080:(iw-1920)/2+{sx}:(ih-1080)/2+{sy}")
        elif zmode == "push":
            # Smooth progressive forward energy zoom (1.0 -> 1.12x) + damped shockwave tremor
            vf_parts.append(
                f"scale=w='trunc(2048*(1+0.12*t/{out_dur:.3f})/2)*2':h='trunc(1152*(1+0.12*t/{out_dur:.3f})/2)*2':eval=frame:flags=lanczos,"
                f"crop=1920:1080:max(0\\,min(iw-1920\\,(iw-1920)/2+{sx})):max(0\\,min(ih-1080\\,(ih-1080)/2+{sy}))"
            )
        elif zmode == "whip_in":
            # Rapid aggressive whip-zoom straight into Giga jaw core (1.0 -> 1.38x in 0.8s!)
            vf_parts.append(
                f"scale=w='trunc(2048*(1+0.38*t/{out_dur:.3f})/2)*2':h='trunc(1152*(1+0.38*t/{out_dur:.3f})/2)*2':eval=frame:flags=lanczos,"
                f"crop=1920:1080:max(0\\,min(iw-1920\\,(iw-1920)/2+{sx})):max(0\\,min(ih-1080\\,(ih-1080)/2+{sy}))"
            )
        else:
            vf_parts.append(f"crop=1920:1080:(iw-1920)/2+{sx}:(ih-1080)/2+{sy}")

        # Blinding 1-2 frame ignition flash on firing cuts (Battleship muzzle overexposure kick!)
        if flash_f > 0:
            ft = flash_f / 24.0
            vf_parts.append(f"eq=brightness=0.34:contrast=1.28:saturation=1.18:enable='lt(t,{ft:.4f})'")

        vf_parts.append("setsar=1")
        vf = ",".join(vf_parts)

        # Audio chain matched to exact sped-up timing (pitch stays tight & aggressive!)
        if cid == "C025":
            # 0.15s quick rising cut -> 0.65s ABSOLUTE DEAD SILENCE before total salvo!
            af = f"{atempo_chain(spd)},afade=t=out:st=0.10:d=0.06,volume='if(gte(t,0.16),0.0,1.0)':eval=frame,aresample=48000"
        else:
            af = f"{atempo_chain(spd)},volume={again:.2f},afade=t=in:st=0:d=0.02,afade=t=out:st={max(0.0, out_dur-0.02):.3f}:d=0.02,aresample=48000"

        seg = tmp / f"{idx:02d}_{cid}.mp4"
        subprocess.run([
            'ffmpeg', '-y', '-ss', f'{eff_in:.3f}', '-i', str(src),
            '-t', f'{out_dur:.4f}',
            '-vf', vf, '-af', af,
            '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '24',
            '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-ar', '48000',
            str(seg)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        segs.append((cid, seg))

    concat_txt = tmp / 'concat.txt'
    concat_txt.write_text("\n".join(f"file '{s.resolve()}'" for _, s in segs) + "\n")
    raw_mp4 = tmp / 'v2_concat.mp4'
    subprocess.run([
        'ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', str(concat_txt),
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '24',
        '-c:a', 'aac', '-b:a', '256k', '-ar', '48000',
        str(raw_mp4)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    # Measure EXACT actual segment durations so ignition hits align to frame 0 with 0ms drift!
    cum = 0.0
    starts = {}
    for cid, seg_p in segs:
        starts[cid] = cum
        cum += probe_clip(seg_p)
    t_vac = starts["C025"] + 0.18
    t_salvo = starts["C026a"]
    t_b = starts["C026b"]
    t_c = starts["C026c"]
    t_d = starts["C026d"]
    d1, d2, d3, d4 = int(round(t_salvo*1000)), int(round(t_b*1000)), int(round(t_c*1000)), int(round(t_d*1000))
    print(f"EXACT TIMECODES: vacuum={t_vac:.3f}s..{t_salvo:.3f}s | ignition C026a={t_salvo:.3f}s | b={t_b:.3f}s | c={t_c:.3f}s | d={t_d:.3f}s")

    out_mp4 = OUT_DIR / 'act1_preview_v2_kinetic_45s.mp4'
    # Mix crisp synthesized supersonic crack + 45Hz sub-bass thump onto salvo beats + 4K opening card + -14 LUFS master
    fc = (
        f"[1:v]scale=1920:1080:flags=lanczos,format=rgba,"
        f"fade=t=in:st=0.35:d=0.45:alpha=1,fade=t=out:st=2.55:d=0.45:alpha=1[card];"
        f"[0:v][card]overlay=0:0:enable='between(t,0.3,3.1)'[vout];"
        # Synthesize main ignition transient (0.01s snap crack + 48Hz sub-bass drop decaying over 1.2s)
        f"aevalsrc=exprs='0.85*exp(-3.5*t)*sin(2*PI*(58*exp(-1.1*t)+28)*t) + 0.55*exp(-18*t)*(random(0)-0.5)':s=48000:d=1.6:c=stereo[hit1_raw];"
        f"[hit1_raw]adelay={d1}|{d1},volume=0.85[hit1];"
        # Secondary rapid-fire salvo cracks for C026b / C026c / C026d
        f"aevalsrc=exprs='0.65*exp(-5.0*t)*sin(2*PI*(70*exp(-1.5*t)+34)*t) + 0.50*exp(-24*t)*(random(0)-0.5)':s=48000:d=0.9:c=stereo[hit2_raw];"
        f"[hit2_raw]asplit=3[h2a][h2b][h2c];"
        f"[h2a]adelay={d2}|{d2},volume=0.55[hit2];"
        f"[h2b]adelay={d3}|{d3},volume=0.60[hit3];"
        f"[h2c]adelay={d4}|{d4},volume=0.70[hit4];"
        f"[0:a][hit1][hit2][hit3][hit4]amix=inputs=5:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
    )
    subprocess.run([
        'ffmpeg', '-y', '-i', str(raw_mp4),
        '-loop', '1', '-t', '3.2', '-i', str(CARD_01),
        '-filter_complex', fc,
        '-map', '[vout]', '-map', '[aout]',
        '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '24',
        '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart',
        str(out_mp4)
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print(f"BUILT ACT 1 V2 KINETIC CUT: {out_mp4} (29 cuts, salvo ignition @ {t_salvo:.2f}s)")


if __name__ == '__main__':
    main()
