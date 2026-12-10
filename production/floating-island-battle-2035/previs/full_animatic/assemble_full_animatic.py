#!/usr/bin/env python3
"""
Synthesizes a temp sound-design rhythm track matching v3.0 §8.3 exact silence points,
concatenates Acts I-VI into FullFilm_6Acts_3D_Animatic_Master.mp4, and builds a 6-Act master summary sheet.
"""
import json, math, os, struct, subprocess, wave
import numpy as np

OUT = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035/previs/full_animatic"
META = json.load(open(f"{OUT}/timeline_meta.json", encoding="utf-8"))
SR = 24000  # fast & crisp for temp animatic audio, resampled to 48kHz AAC on mux

# Probe exact concatenated video duration from the 6 Act MP4s
act_files = [f"{OUT}/acts/Act{i}_Animatic.mp4" for i in range(1, 7)]
concat_txt = f"{OUT}/_concat_acts.txt"
with open(concat_txt, "w") as f:
    for p in act_files:
        f.write(f"file '{p}'\n")

vid_only = f"{OUT}/_full_vid_only.mp4"
subprocess.run(f'ffmpeg -y -f concat -safe 0 -i "{concat_txt}" -c copy "{vid_only}" -loglevel error', shell=True, check=True)
total_dur = float(subprocess.check_output(
    f'ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "{vid_only}"', shell=True
).decode().strip())

N = int(total_dur * SR) + SR
buf = np.zeros(N, dtype=np.float32)
rng = np.random.default_rng(2035)

# Generate smooth brown-ish storm noise via cumulative lowpass filter
white = rng.standard_normal(N).astype(np.float32)
# Simple 2-pole moving average for warm ocean/storm rumble
kernel = np.hanning(121).astype(np.float32)
kernel /= kernel.sum()
storm = np.convolve(white, kernel, mode="same") * 3.2
kernel_deep = np.hanning(481).astype(np.float32)
kernel_deep /= kernel_deep.sum()
deep_rumble = np.convolve(white, kernel_deep, mode="same") * 4.5

shot_map = {s["id"]: s for s in META["shots"]}

def add_seg(t0, t1, arr):
    i0 = max(0, int(t0 * SR))
    i1 = min(N, int(t1 * SR))
    if i1 <= i0: return
    L = i1 - i0
    buf[i0:i1] += arr[:L]

def add_boom(t0, dur=1.2, amp=0.55, freq=58.0):
    i0 = max(0, int(t0 * SR))
    L = min(N - i0, int(dur * SR))
    if L <= 0: return
    tt = np.arange(L, dtype=np.float32) / SR
    env = np.exp(-tt * 3.8)
    sig = (np.sin(2*np.pi*freq*tt*(1.0 - 0.35*tt/dur)) * 0.7 + storm[i0:i0+L]*0.6) * env * amp
    buf[i0:i0+L] += sig

def add_tone(t0, dur, freq, amp=0.18, fade_in=0.05, fade_out=0.2, harmonics=None):
    i0 = max(0, int(t0 * SR))
    L = min(N - i0, int(dur * SR))
    if L <= 0: return
    tt = np.arange(L, dtype=np.float32) / SR
    env = np.ones(L, dtype=np.float32)
    fi = min(L, int(fade_in * SR))
    fo = min(L, int(fade_out * SR))
    if fi > 0: env[:fi] = np.linspace(0, 1, fi)
    if fo > 0: env[-fo:] *= np.linspace(1, 0, fo)
    sig = np.sin(2*np.pi*freq*tt)
    if harmonics:
        for mult, w in harmonics:
            sig += w * np.sin(2*np.pi*freq*mult*tt)
    buf[i0:i0+L] += sig * env * amp

# 1. Base ambient beds per Act + soft cut-beat ticks
for s in META["shots"]:
    t0, t1 = s["start"], s["end"]
    sid, act = s["id"], s["act"]
    i0, i1 = int(t0*SR), min(N, int(t1*SR))
    L = i1 - i0
    if L <= 0: continue

    # Soft subtle editorial cut tick (15ms @ 950Hz, -24dB) except on silence/title shots
    if sid not in ("L01", "S86", "S38B-1"):
        add_tone(t0, 0.018, 920.0, amp=0.045, fade_in=0.002, fade_out=0.012)

    if sid in ("L01", "S85"):
        add_tone(t0, t1 - t0, 62.0, amp=0.08, fade_in=0.5, fade_out=0.5, harmonics=[(2.0, 0.3), (3.0, 0.12)])
    elif act.startswith("ACT I "):
        buf[i0:i1] += storm[i0:i1] * 0.18
    elif act.startswith("ACT II "):
        buf[i0:i1] += storm[i0:i1] * 0.25 + deep_rumble[i0:i1] * 0.14
    elif act.startswith("ACT III "):
        buf[i0:i1] += storm[i0:i1] * 0.23 + deep_rumble[i0:i1] * 0.12
    elif act.startswith("ACT IV "):
        buf[i0:i1] += deep_rumble[i0:i1] * 0.18
    elif act.startswith("ACT V "):
        buf[i0:i1] += deep_rumble[i0:i1] * 0.28 + storm[i0:i1] * 0.14
    elif act.startswith("ACT VI ") and sid != "S86":
        buf[i0:i1] += storm[i0:i1] * 0.07

# 2. v3.0 §8.3 EXACT SILENCE POINTS & SIGNATURE SONIC CUES!
def mute_window(t0, t1):
    i0, i1 = max(0, int(t0*SR)), min(N, int(t1*SR))
    if i1 > i0: buf[i0:i1] *= 0.0

# L05 end: 6-frame sharp radio static burst
if "L05" in shot_map:
    t_st = shot_map["L05"]["end"] - 0.25
    i0, i1 = int(t_st*SR), int((t_st+0.25)*SR)
    buf[i0:i1] = white[i0:i1] * 0.18

# L07: 14-frame LIGHT-BEFORE-SOUND silence (2.00s..2.58s) -> delayed thunderclap boom!
if "L07" in shot_map:
    s0 = shot_map["L07"]["start"]
    mute_window(s0 + 1.95, s0 + 2.55)
    add_boom(s0 + 2.56, dur=2.2, amp=0.65, freq=48.0)

# S24: vaporize silence
if "S24" in shot_map:
    s0 = shot_map["S24"]["start"]
    mute_window(s0 + 3.15, s0 + 3.90)

# S29: 48-frame Zero-Level Order hard battle cutoff!
if "S29" in shot_map:
    s0 = shot_map["S29"]["start"]
    mute_window(s0, s0 + 2.0)

# S38A-2: 60-frame dead silence + 3 oil drips -> S38B-2 ignition whump!
if "S38A-2" in shot_map:
    s0, s1 = shot_map["S38A-2"]["start"], shot_map["S38A-2"]["end"]
    mute_window(s0, s1)
    for dt in (0.6, 1.35, 2.05):
        add_tone(s0 + dt, 0.04, 1400.0, amp=0.07, fade_in=0.002, fade_out=0.03)
if "S38B-2" in shot_map:
    add_boom(shot_map["S38B-2"]["start"], dur=2.0, amp=0.62, freq=45.0)

# S43-2: 43-frame hover silence + frame-12 hollow metallic clang!
if "S43-2" in shot_map:
    s0, s1 = shot_map["S43-2"]["start"], shot_map["S43-2"]["end"]
    mute_window(s0, s1)
    add_tone(s0 + 0.50, 1.1, 295.0, amp=0.22, fade_in=0.005, fade_out=0.95, harmonics=[(1.73, 0.45), (2.82, 0.2)])

# S44: blast -> silence drop
if "S44" in shot_map:
    s0 = shot_map["S44"]["start"]
    add_boom(s0 + 0.4, dur=1.4, amp=0.58, freq=42.0)
    mute_window(s0 + 1.5, s0 + 4.3)

# S54: grenade blast + 36-frame (1.5s) high tinnitus ring!
if "S54" in shot_map:
    s0 = shot_map["S54"]["start"]
    add_boom(s0 + 3.2, dur=0.45, amp=0.55, freq=65.0)
    mute_window(s0 + 3.45, s0 + 4.95)
    add_tone(s0 + 3.45, 1.50, 3650.0, amp=0.075, fade_in=0.02, fade_out=0.8)

# S66: 5s refrigeration compressor hum ONLY
if "S66" in shot_map:
    s0, s1 = shot_map["S66"]["start"], shot_map["S66"]["end"]
    mute_window(s0, s1)
    add_tone(s0, s1 - s0, 118.0, amp=0.09, fade_in=0.2, fade_out=0.2, harmonics=[(2.0, 0.25)])

# S67: 3 slow deep heartbeats!
if "S67" in shot_map:
    s0 = shot_map["S67"]["start"]
    mute_window(s0, s0 + 4.5)
    for dt in (0.3, 1.8, 3.3):
        add_boom(s0 + dt, dur=0.45, amp=0.42, freq=52.0)

# S70 & S73: core detonation + black sea flood roar
if "S70" in shot_map: add_boom(shot_map["S70"]["start"] + 0.1, dur=2.2, amp=0.65, freq=44.0)
if "S73" in shot_map: add_boom(shot_map["S73"]["start"] + 0.5, dur=3.0, amp=0.60, freq=50.0)

# Act VI: Solo warm low cello drone chord from S80 (+3s) through S84, fading out in S85!
if "S80" in shot_map and "S85" in shot_map:
    c_start = shot_map["S80"]["start"] + 3.0
    c_end   = shot_map["S85"]["start"] + 2.5
    cdur = c_end - c_start
    # D2 (73.42Hz) + A2 (110Hz) + F3 (174.61Hz) melancholic anti-war minor cello pad
    add_tone(c_start, cdur, 73.42, amp=0.14, fade_in=2.8, fade_out=4.5, harmonics=[(2.0, 0.42), (3.0, 0.18), (4.0, 0.08)])
    add_tone(c_start + 1.5, cdur - 1.5, 110.0, amp=0.08, fade_in=3.0, fade_out=4.5, harmonics=[(2.0, 0.3)])
    add_tone(c_start + 4.0, cdur - 6.0, 174.61, amp=0.05, fade_in=3.5, fade_out=4.5)

# S86: total silence!
if "S86" in shot_map:
    mute_window(shot_map["S86"]["start"], total_dur)

# Soft clip & write 16-bit WAV
buf = np.tanh(buf * 1.15) * 0.85
wav_path = f"{OUT}/_temp_sound_design.wav"
pcm = (buf * 32767.0).astype(np.int16)
with wave.open(wav_path, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes(pcm.tobytes())

final_mp4 = f"{OUT}/FullFilm_6Acts_3D_Animatic_Master.mp4"
subprocess.run(
    f'ffmpeg -y -i "{vid_only}" -i "{wav_path}" '
    f'-map 0:v -map 1:a -c:v copy -c:a aac -ar 48000 -ac 2 -b:a 192k '
    f'-shortest -movflags +faststart "{final_mp4}" -loglevel error',
    shell=True, check=True
)
os.remove(vid_only)
os.remove(wav_path)
print(f"FINAL FULL-FILM ANIMATIC READY: {final_mp4} ({total_dur:.1f}s / {os.path.getsize(final_mp4)/1048576:.1f} MB)")
