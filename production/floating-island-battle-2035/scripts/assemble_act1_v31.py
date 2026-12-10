#!/usr/bin/env python3
"""
Assemble Act I v3.1 Master (《天眼落雾》):
  10-clip cinema sequence with:
    - Real RA3 / Remix 0.37 vehicle silhouettes (Zeus belly, 280m Carrier, 6-legged Iron Fortress, 240m Giga-Fortress)
    - Locked original cast (dark-haired greatcoat Morozov + female Captain Carter + comms officer)
    - v3.0 T0 Allied-North / Soviet-South blocking + X1 Reaction-Before-Spectacle + L05 6-frame static cut + L07 14-frame Light-Before-Sound silence!
    - Continuous low-pass Pacific storm & hull rumble bed to prevent room-tone jumps across cuts
    - Whisper-exact PingFang SC cinema Chinese subtitles + clean unsubtitled master + -14 LUFS loudness!
"""
import os, subprocess, sys

ROOT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
LT   = f"{ROOT}/clips/act1_longtakes"
V3   = f"{ROOT}/clips/act1_v31"
TMP  = f"{V3}/_build_tmp"
os.makedirs(TMP, exist_ok=True)

CLIPS = [
    # (name, path, start, dur, vol, special)
    ("L01",  f"{LT}/L01_space_to_cyclone_10s.mp4",      0.00, 10.00, 1.00, "space"),
    ("L02a", f"{V3}/L02a_zeus_armada_6s.mp4",           0.00,  5.85, 0.95, "sea"),
    ("L02b", f"{V3}/L02b_fortress_to_destroyer_5s.mp4", 0.00,  4.85, 0.95, "sea"),
    ("L03A", f"{LT}/L03A_morozov_russian_6s.mp4",       0.00,  6.00, 1.15, "bridge"),
    ("L03B", f"{LT}/L03B_carter_english_10s.mp4",       0.00, 10.00, 1.15, "bridge"),
    ("L04",  f"{V3}/L04_carrier_catapult_9s.mp4",       0.00,  9.00, 1.00, "sea"),
    ("L05",  f"{V3}/L05_cockpit_giga_10s.mp4",          0.00,  9.62, 1.15, "cockpit"),
    ("STAT", None,                                      0.00,  0.25, 1.00, "static6f"),
    ("L06",  f"{LT}/L06_v2_bridge_ambush_flash_10s.mp4",0.00,  9.65, 1.15, "bridge_ambush"),
    ("X1",   f"{V3}/X1_sailor_glare_3s.mp4",            0.20,  2.55, 0.85, "x1_thin"),
    ("L07",  f"{V3}/L07_ambush_beam_8s.mp4",            0.00,  8.00, 1.10, "l07_silent_hit"),
]

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode != 0:
        print("CMD FAILED:", cmd)
        print(r.stderr[-1200:])
        sys.exit(1)

norm_files = []
timeline = {}
cur_t = 0.0

for idx, (name, src, ss, dur, vol, mode) in enumerate(CLIPS):
    out_mp4 = f"{TMP}/{idx:02d}_{name}.mp4"
    timeline[name] = (cur_t, cur_t + dur)
    cur_t += dur

    if mode == "static6f":
        # 6 frames (0.25s) harsh TV/radio snow static + crisp radio squelch burst!
        run(
            f'ffmpeg -y -f lavfi -i "color=c=0x161a1e:s=1920x1080:r=24:d={dur},noise=alls=75:allf=t+u" '
            f'-f lavfi -i "anoisesrc=color=white:r=48000:a=0.32:d={dur},bandpass=f=2200:w=1800,afade=t=out:st=0.18:d=0.07" '
            f'-c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 -b:a 192k '
            f'-shortest "{out_mp4}"'
        )
    else:
        af = [f"volume={vol}"]
        if mode == "x1_thin":
            # Sound thins rapidly away into eerie silence over the final 0.7s as white glare peaks!
            af.append(f"afade=t=out:st={dur-0.75:.2f}:d=0.70")
        elif mode == "l07_silent_hit":
            # v3.0 §8.3 LIGHT-BEFORE-SOUND:
            # 0.00-1.92s: normal storm rain; 1.92-2.50s (14 frames!): TOTAL CHILLING SILENCE on plasma beam flash/hit!
            # 2.50-8.00s: delayed tearing thunderclap & shockwave slams back in at +2.5dB!
            af.append(
                "volume='if(between(t,1.92,2.50),0.0,if(gte(t,2.50),1.32,0.85))':eval=frame"
            )
        af_str = ",".join(af)
        vf_str = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=24,setsar=1"
        run(
            f'ffmpeg -y -ss {ss:.3f} -t {dur:.3f} -i "{src}" '
            f'-vf "{vf_str}" -af "{af_str},aresample=48000,aformat=channel_layouts=stereo" '
            f'-c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 -b:a 192k '
            f'"{out_mp4}"'
        )
    norm_files.append(out_mp4)
    print(f"[{name:4s}] {timeline[name][0]:6.2f}s -> {timeline[name][1]:6.2f}s ({dur:.2f}s)")

total_dur = cur_t
print(f"Total Act I v3.1 duration: {total_dur:.2f}s")

# Concatenate normalized clips cleanly
concat_list = f"{TMP}/concat.txt"
with open(concat_list, "w") as f:
    for p in norm_files:
        f.write(f"file '{p}'\n")

raw_joined = f"{TMP}/raw_joined.mp4"
run(f'ffmpeg -y -f concat -safe 0 -i "{concat_list}" -c copy "{raw_joined}"')

# Build continuous low-pass Pacific storm & distant ship hull rumble bed (starts at L02a=10s,
# ducks softly during dialogue & static burst, drops to 0.00 during X1 end & L07 14-frame silent hit!)
t_l02a = timeline["L02a"][0]
t_stat0, t_stat1 = timeline["STAT"]
t_x1_thin = timeline["X1"][1] - 0.65
t_l07_s0 = timeline["L07"][0] + 1.92
t_l07_s1 = timeline["L07"][0] + 2.50

storm_vol = (
    f"if(lt(t,{t_l02a:.2f}),0.0,"
    f"if(between(t,{t_stat0:.2f},{t_stat1:.2f}),0.0,"
    f"if(between(t,{t_x1_thin:.2f},{t_l07_s0:.2f}),0.03,"
    f"if(between(t,{t_l07_s0:.2f},{t_l07_s1:.2f}),0.0,"
    f"0.11))))"
)

clean_master = f"{V3}/Act1_v3.1_CleanMaster.mp4"
run(
    f'ffmpeg -y -i "{raw_joined}" '
    f'-f lavfi -i "anoisesrc=color=brown:r=48000:a=0.45:d={total_dur:.2f},lowpass=f=240,highpass=f=32,volume=\'{storm_vol}\':eval=frame" '
    f'-filter_complex "[0:a][1:a]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]" '
    f'-map 0:v -map "[aout]" -c:v copy -c:a aac -ar 48000 -ac 2 -b:a 256k -movflags +faststart "{clean_master}"'
)

# Write Whisper-synced cinema Chinese ASS subtitles (PingFang SC, clean subtle shadow, safe inside 2.39:1 bottom!)
def ts(sec):
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h}:{m:02d}:{s:05.2f}"

t_l03a = timeline["L03A"][0]
t_l03b = timeline["L03B"][0]
t_l05  = timeline["L05"][0]
t_l06  = timeline["L06"][0]

subs = [
    (t_l03a + 0.55, t_l03a + 5.75, "莫罗佐夫：卡特，我们在浪费时间。直接冲过浓雾！"),
    (t_l03b + 2.80, t_l03b + 6.30, "卡特：不行，莫罗佐夫，雷达全盲。"),
    (t_l03b + 6.35, t_l03b + 9.85, "卡特：全舰压速，派一架侦察机进雾。"),
    (t_l05  + 0.15, t_l05  + 4.55, "猎鹰一号：已进入雾墙，能见度零，屏幕干净。"),
    (t_l05  + 7.80, t_l05  + 9.58, "猎鹰一号：等等，那他妈是——"),
    (t_l06  + 0.50, t_l06  + 4.10, "通讯官：猎鹰一号，收到请回答！猎鹰一号，请回答！"),
    (t_l06  + 6.60, t_l06  + 7.75, "卡特：太安静了……"),
    (t_l06  + 8.65, t_l06  + 9.62, "卡特：全体一级战备——"),
]

ass_path = f"{V3}/Act1_v3.1_subtitles.ass"
ass_header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,PingFang SC,40,&H00F2F4F7,&H000000FF,&H000B0F14,&H64000000,0,0,0,0,100,100,1.2,0,1,2.2,1.2,2,120,120,152,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open(ass_path, "w", encoding="utf-8") as f:
    f.write(ass_header)
    for s0, s1, text in subs:
        f.write(f"Dialogue: 0,{ts(s0)},{ts(s1)},Cinema,,0,0,0,,{text}\n")

sub_master = f"{V3}/Act1_SkyEye_Into_Fog_v3.1_Master.mp4"
run(
    f'ffmpeg -y -i "{clean_master}" -vf "ass=\'{ass_path}\'" '
    f'-c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a copy -movflags +faststart "{sub_master}"'
)

# Generate 16-frame full-Act overview + dense climax transition strip (L06 flash -> X1 glare -> L07 beam hit!)
run(
    f'ffmpeg -y -i "{sub_master}" '
    f'-vf "fps={16.0/total_dur:.5f},scale=480:-1,drawtext=text=\'%{{pts\\:hms}}\':x=10:y=10:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=4x4" '
    f'-frames:v 1 "{V3}/overview_Act1_v3.1_16frames.jpg"'
)
run(
    f'ffmpeg -y -ss {t_l06 + 7.2:.2f} -t 8.5 -i "{sub_master}" '
    f'-vf "fps=1.45,scale=480:-1,drawtext=text=\'%{{pts\\:hms}}\':x=8:y=8:fontsize=16:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=4x3" '
    f'-frames:v 1 "{V3}/qa/verify_v31_climax_strip.jpg"'
)
print("SUCCESS:", sub_master)
