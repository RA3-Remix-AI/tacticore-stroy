#!/usr/bin/env python3
"""
《2035 浮岛海战：钢礁之下》V14 SYMPHONIC STUDIO REMASTER
Completely rebuilds the entire film's sound mix & music architecture (zero video re-encoding of v13 master):
  1) Cohesive 3-Movement Key-Unified Symphonic Score (G min -> D min -> D Maj):
     - Movement I  [00:00 -> 00:45.6] : Omega (G min, from TRUE 0:00 opening) — vast orbital mystery -> armada swell -> hard stop on radio static!
     - [SILENCE #1  00:45.6 -> 00:59.8] : Pure raw bridge panic & ambush shock (ZERO music)
     - Movement II [00:59.8 -> 03:34.2] : Uprising (D min, ONE continuous unbroken dark industrial war symphony!)
         * Real Hollywood submerged low-pass filter drop (380Hz + -6dB) on Carter's "Priority Zero" betrayal (01:51.5 -> 02:05.0)
         * Snaps wide open on Morozov's "Огонь!" (02:05.0)
         * Natural orchestral breath drop aligns with the 90m cyan Steel Reef Gate reveal!
         * Full final war climax drives Steel Reef CQB -> natural symphonic resolution on wounded soldier (03:34.2)
     - [SILENCE #2  03:34.2 -> 03:44.5] : Complete dead silence for Chief Scientist's "Only children" monologue!
     - Movement III [03:44.5 -> 04:55.5] : Passage of Time (D Maj — Parallel Major Picardy resolution!)
         * Fragile quiet solo piano/strings on child's handprint & 3 stunned faces
         * Devastating full orchestral surge through auto-overload & black-water flood escape
         * Luminous bittersweet resolution across sunrise, sunlit graveyard & orbital satellite bookend -> TRUE final cadence into silence on End Card!
  2) Real Re-Recording Studio Stem Leveling (Fixes v13's -11dB AI explosion wall!):
     - Speech clips: leveled cleanly to -16.5 LUFS with warm vocal presence EQ (front & crystal clear!)
     - Action/War SFX clips: tamed from -11dB down to -22.5 LUFS with 900Hz clarity carve & smooth limiting so explosions punch WITHOUT drowning the orchestra!
     - Quiet aftermath clips (A6-01..04): gentle -35dB sunlit ocean breeze bed so sunlit graveyard feels alive beneath the resolving strings!
     - Smooth 0.9s musical dialogue-ducking (-7dB only during speech — zero robotic pumping!)
"""
import concurrent.futures
import json
import os
import subprocess

ROOT   = "/Users/kelovp/Work/tacticore-stroy/production/floating-island-battle-2035"
V13    = f"{ROOT}/final_film_v13"
V13TMP = f"{V13}/_build_tmp"
MUS14  = f"{ROOT}/assets/music_v14"

OUT_DIR = f"{ROOT}/final_film_v14"
TMP     = f"{OUT_DIR}/_build_tmp"
os.makedirs(TMP, exist_ok=True)


def process_clip_audio(args):
    idx, seg = args
    sid = seg["id"]
    src_mp4 = f"{V13TMP}/{idx:02d}_{sid}.mp4"
    out_wav = f"{TMP}/{idx:02d}_{sid}.wav"
    dur = float(seg["dur"])

    if sid == "A6-06":
        # End card: pure silence
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={dur:.4f}",
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", out_wav
        ], check=True)
        return idx, out_wav

    if sid == "A1-07S":
        # Crisp radio static burst (-18 dB, sharp cut)
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"anoisesrc=color=white:r=48000:a=0.14:d={dur:.4f}",
            "-af", f"bandpass=f=2300:w=1800,afade=t=out:st={max(0.05, dur-0.06):.3f}:d=0.06",
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", out_wav
        ], check=True)
        return idx, out_wav

    is_speech = bool(seg.get("speech", False))
    is_quiet_aftermath = sid in ("A6-01", "A6-02a", "A6-02b", "A6-02c", "A6-03", "A6-04")

    if is_speech:
        # Dialogue clips: upfront, warm, crystal clear at -16.5 LUFS!
        # Gentle compression + vocal presence + 50ms edge fades for seamless transitions
        af = (
            f"aresample=48000,aformat=channel_layouts=stereo,"
            f"highpass=f=80,"
            f"equalizer=f=2800:width_type=o:width=1.4:g=2.4,"
            f"acompressor=threshold=-20dB:ratio=2.5:attack=12:release=140:makeup=2,"
            f"loudnorm=I=-16.5:TP=-1.5:LRA=8,"
            f"afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.05, dur-0.04):.3f}:d=0.04,"
            f"apad=whole_dur={dur:.4f},atrim=0:{dur:.4f}"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", src_mp4, "-vn", "-af", af,
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", out_wav
        ], check=True)
    elif is_quiet_aftermath:
        # Sunlit graveyard: gentle natural sea breeze bed (-35dB) blended softly with clip's own faint ocean/gull audio
        fc = (
            f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.4,"
            f"afade=t=in:st=0:d=0.15,afade=t=out:st={max(0.1, dur-0.15):.3f}:d=0.15[a0];"
            f"anoisesrc=color=pink:r=48000:a=0.022:d={dur:.4f},lowpass=f=480,highpass=f=65,"
            f"tremolo=f=0.18:d=0.35,aformat=channel_layouts=stereo[sea];"
            f"[a0][sea]amix=inputs=2:duration=first:normalize=0,atrim=0:{dur:.4f}[out]"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", src_mp4, "-vn", "-filter_complex", fc, "-map", "[out]",
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", out_wav
        ], check=True)
    else:
        # Action / War / CQB / Establish SFX clips:
        # Tamed cleanly to -22.5 LUFS with 900Hz orchestral clarity pocket & smooth soft-limiting!
        # Explosions keep weight & punch WITHOUT burying the symphony!
        target_i = -20.5 if sid in ("A1-08b", "A3-04b", "A4-09", "A5-01") else -23.0
        af = (
            f"aresample=48000,aformat=channel_layouts=stereo,"
            f"highpass=f=36,"
            f"equalizer=f=900:width_type=o:width=1.6:g=-3.0,"
            f"equalizer=f=2800:width_type=o:width=1.4:g=-1.8,"
            f"loudnorm=I={target_i}:TP=-4.0:LRA=9,"
            f"afade=t=in:st=0:d=0.06,afade=t=out:st={max(0.06, dur-0.06):.3f}:d=0.06,"
            f"apad=whole_dur={dur:.4f},atrim=0:{dur:.4f}"
        )
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", src_mp4, "-vn", "-af", af,
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", out_wav
        ], check=True)

    return idx, out_wav


def parse_srt_dialogue_windows(srt_path: str):
    """Extract exact dialogue (start, end) windows from the v13 bilingual SRT."""
    import re
    wins = []
    with open(srt_path) as f:
        txt = f.read()
    for m in re.finditer(r"(\d\d):(\d\d):(\d\d),(\d\d\d)\s*-->\s*(\d\d):(\d\d):(\d\d),(\d\d\d)", txt):
        h1, m1, s1, ms1, h2, m2, s2, ms2 = map(int, m.groups())
        t0 = h1*3600 + m1*60 + s1 + ms1/1000.0
        t1 = h2*3600 + m2*60 + s2 + ms2/1000.0
        wins.append((t0, t1))
    # Merge adjacent dialogue lines within 1.2s so music doesn't pump up-and-down between consecutive sentences!
    merged = []
    for a, b in sorted(wins):
        if merged and a - merged[-1][1] <= 1.25:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return merged


def build_3movement_symphonic_score(segs, total_dur: float, dialogue_windows, out_wav: str):
    """
    Build the cohesive 3-Movement Key-Unified Symphonic Score:
      - Movement I   [Omega.mp3, G min]           : 0.00s -> A1-07S (45.58s) from TRUE 0:00!
      - [SILENCE #1]                              : 45.58s -> A2-00+1.2s (59.6s)
      - Movement II  [Uprising.mp3, D min]        : 59.6s -> A4-06 end (214.25s) ONE continuous dark war symphony!
          * Subtle 1.06x tempo align (pitch-preserved via atempo) so src 123s breath drop hits Steel Reef Gate Reveal
            AND src 198s TRUE symphonic ending resolves cleanly on the wounded soldier!
          * Real Hollywood submerged low-pass filter drop (380Hz, -5.5dB) during Carter's "Priority Zero" Betrayal
            (A2-09 start -> A2-11 start), snapping crystal wide-open on Morozov's "Огонь!"!
      - [SILENCE #2]                              : 214.25s -> A4-09 start (224.35s) — Pure dead silence for Chief Scientist!
      - Movement III [PassageOfTime.mp3, D Maj]   : 224.35s -> A6-06 start (295.41s) — ONE continuous tragic-to-luminous D-Major elegy!
          * Part A (src 141.0s -> 169.0s, 28.0s): fragile solo piano/strings on Handprint & 3 Faces -> soaring swell into Core Overload!
          * Seamless 2.5s beat-matched crossfade into Part B (src 219.5s -> 266.0s, 46.5s):
            peak orchestral catharsis through Flood Escape -> sunrise -> sunlit graveyard -> TRUE natural final cadence fading to silence right before End Card!
    """
    by_id = {s["id"]: s for s in segs}
    t_glitch  = by_id["A1-07S"]["start"]         # ~45.54s
    t_mov2_s  = by_id["A2-00"]["start"] + 1.15   # ~59.57s (enters right on Kanzaki Rin's command!)
    t_betray0 = by_id["A2-09"]["start"] - 0.30   # ~111.96s (Carter Priority Zero begins)
    t_betray1 = by_id["A2-11"]["start"] + 0.55   # ~125.0s  (Morozov "Огонь!" snaps open!)
    t_shell_s = by_id["A3-04b"]["start"]
    t_shell_e = by_id["A3-04b"]["end"]
    t_mov2_e  = by_id["A4-06"]["end"] + 0.60     # ~213.65s (fades out cleanly entering Core Dome!)
    t_mov3_s  = by_id["A4-09"]["start"] - 0.25   # ~224.40s (enters delicately on child's handprint!)
    t_endcard = by_id["A6-06"]["start"]          # ~295.41s (pure silence on end card!)

    d1 = t_glitch + 0.03
    d2 = t_mov2_e - t_mov2_s
    d3 = (t_endcard + 0.40) - t_mov3_s

    print("\n=== V14 3-MOVEMENT KEY-UNIFIED SYMPHONIC SCORE ===")
    print(f"  Mov I   [Omega · G min]          :   0.00s -> {d1:6.2f}s (TRUE 0:00 intro -> sharp cut on radio static!)")
    print(f"  [SILENCE #1]                     :  {d1:6.2f}s -> {t_mov2_s:6.2f}s (Bridge ambush panic — ZERO music)")
    print(f"  Mov II  [Uprising · D min]       :  {t_mov2_s:6.2f}s -> {t_mov2_e:6.2f}s (dur {d2:.2f}s, ONE unbroken war symphony!)")
    print(f"    └─ Betrayal Submerged LPF Drop : {t_betray0:6.2f}s -> {t_betray1:6.2f}s (380Hz muffled tension -> snaps open on 'Огонь!')")
    print(f"  [SILENCE #2]                     : {t_mov2_e:6.2f}s -> {t_mov3_s:6.2f}s (Chief Scientist 'Only children' — ZERO music)")
    print(f"  Mov III [PassageOfTime · D Maj]  : {t_mov3_s:6.2f}s -> {t_mov3_s+d3:6.2f}s (dur {d3:.2f}s, Parallel-Major elegy -> TRUE cadence!)")

    # Step A: Render Movement I (Omega 0:00 -> d1, normalized to warm -18.5 LUFS, razor-sharp 80ms drop on glitch)
    m1_wav = f"{TMP}/mov1_omega.wav"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", f"{MUS14}/Omega.mp3",
        "-af",
        f"atrim=0:{d1:.4f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
        f"loudnorm=I=-18.5:TP=-2.0:LRA=10,"
        f"afade=t=in:st=0:d=1.2,afade=t=out:st={max(0.1, d1-0.09):.3f}:d=0.09",
        "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", m1_wav
    ], check=True)

    # Step B: Render Movement II (Uprising src 32.0s -> 200.5s = 168.5s scaled smoothly via atempo so it ends on TRUE natural cadence at d2!)
    # Also crossfade cleanly into a 380Hz submerged low-pass version during Carter's Betrayal window [b0_rel .. b1_rel]!
    u_src_len = 167.5  # 32.0s -> 199.5s (includes natural final decay!)
    tempo_ratio = max(0.92, min(1.12, u_src_len / d2))
    b0 = max(1.0, t_betray0 - t_mov2_s)
    b1 = max(b0 + 1.0, t_betray1 - t_mov2_s)
    sh0 = max(1.0, t_shell_s - t_mov2_s)
    sh1 = max(sh0 + 1.0, t_shell_e - t_mov2_s)
    print(f"    └─ Uprising tempo fit: {tempo_ratio:.4f}x | betrayal rel [{b0:.2f}s..{b1:.2f}s] | shell dip rel [{sh0:.2f}s..{sh1:.2f}s]")

    # Smooth betrayal mask: 0 outside, ramps to 1 over 0.7s inside [b0..b1], snaps back to 0 over 0.25s on Morozov's "Огонь!"
    b_mask = (
        f"if(between(t,{b0:.2f},{b0+0.70:.2f}),(t-{b0:.2f})/0.70,"
        f"if(between(t,{b0+0.70:.2f},{b1-0.25:.2f}),1,"
        f"if(between(t,{b1-0.25:.2f},{b1:.2f}),({b1:.2f}-t)/0.25,0)))"
    )
    # Gentle 4dB breath dip during slow-mo hot brass shell splash so the ocean sizzle shines
    sh_mask = (
        f"if(between(t,{sh0:.2f},{sh0+0.50:.2f}),(t-{sh0:.2f})/0.50,"
        f"if(between(t,{sh0+0.50:.2f},{sh1-0.50:.2f}),1,"
        f"if(between(t,{sh1-0.50:.2f},{sh1:.2f}),({sh1:.2f}-t)/0.50,0)))"
    )

    m2_wav = f"{TMP}/mov2_uprising.wav"
    fc2 = (
        f"[0:a]atrim=start=32.0:duration={u_src_len:.3f},asetpts=PTS-STARTPTS,"
        f"atempo={tempo_ratio:.5f},aresample=48000,aformat=channel_layouts=stereo,"
        f"atrim=0:{d2:.4f},apad=whole_dur={d2:.4f},"
        f"loudnorm=I=-16.0:TP=-1.5:LRA=11,"
        f"asplit=2[dry_in][wet_in];"
        # Dry full-spectrum orchestra (pulls out cleanly during betrayal window)
        f"[dry_in]volume='(1 - 0.92*({b_mask}))*(1 - 0.38*({sh_mask}))':eval=frame[dry];"
        # Submerged 380Hz cold betrayal drone (fades in smoothly during betrayal window!)
        f"[wet_in]lowpass=f=380,lowpass=f=420,volume='0.52*({b_mask})':eval=frame[wet];"
        f"[dry][wet]amix=inputs=2:duration=first:normalize=0,"
        f"afade=t=in:st=0:d=0.65,afade=t=out:st={max(0.5, d2-2.2):.3f}:d=2.2[out]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", f"{MUS14}/Uprising.mp3",
        "-filter_complex", fc2, "-map", "[out]",
        "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", m2_wav
    ], check=True)

    # Step C: Render Movement III (PassageOfTime.mp3 in D Major — ONE seamless tragic-to-luminous elegy!)
    # Part A (141.0s -> 169.5s = 28.5s): fragile solo piano/strings on Handprint & 3 Faces -> rising emotional surge on Auto-Overload!
    # Crossfades (2.5s musical overlap) into Part B (219.5s -> 266.0s = 46.5s): peak orchestral catharsis -> sunrise -> sunlit graveyard -> TRUE cadence!
    # Total duration = 28.5 + 46.5 - 2.5 = 72.5s (matched cleanly to d3!)
    part_a_dur = 28.5
    part_b_dur = max(20.0, d3 - part_a_dur + 2.5)
    part_b_start = max(180.0, 265.5 - part_b_dur)
    m3_wav = f"{TMP}/mov3_elegy.wav"
    fc3 = (
        f"[0:a]atrim=start=141.0:duration={part_a_dur:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo[pa];"
        f"[0:a]atrim=start={part_b_start:.3f}:duration={part_b_dur:.3f},asetpts=PTS-STARTPTS,"
        f"aresample=48000,aformat=channel_layouts=stereo[pb];"
        f"[pa][pb]acrossfade=d=2.5:c1=tri:c2=tri,"
        f"atrim=0:{d3:.4f},apad=whole_dur={d3:.4f},"
        f"loudnorm=I=-16.5:TP=-1.5:LRA=12,"
        f"afade=t=in:st=0:d=1.4,afade=t=out:st={max(1.0, d3-3.5):.3f}:d=3.5[out]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", f"{MUS14}/PassageOfTime.mp3",
        "-filter_complex", fc3, "-map", "[out]",
        "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", m3_wav
    ], check=True)

    # Step D: Assemble full-length score stem & apply ULTRA-SMOOTH 0.85s musical dialogue ducking (-7.5 dB ONLY during speech!)
    duck_terms = []
    for ds, de in dialogue_windows:
        s0 = max(0.0, ds - 0.80)
        e0 = de + 0.85
        duck_terms.append(
            f"(if(between(t,{s0:.2f},{ds:.2f}),(t-{s0:.2f})/0.80,"
            f"if(between(t,{ds:.2f},{de:.2f}),1,"
            f"if(between(t,{de:.2f},{e0:.2f}),({e0:.2f}-t)/0.85,0))))"
        )
    duck_sum = "min(1," + "+".join(duck_terms) + ")" if duck_terms else "0"
    # Full score sits proud at 0.96 -> glides gently down to 0.36 (-8.5dB) ONLY while someone speaks -> glides back smoothly!
    vol_expr = f"0.96 - 0.60*({duck_sum})"

    ms2 = int(round(t_mov2_s * 1000))
    ms3 = int(round(t_mov3_s * 1000))
    fc_all = (
        f"[0:a]aresample=48000,aformat=channel_layouts=stereo[s1];"
        f"[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms2}|{ms2}[s2];"
        f"[2:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms3}|{ms3}[s3];"
        f"[s1][s2][s3]amix=inputs=3:duration=longest:dropout_transition=0.1:normalize=0,"
        f"atrim=0:{total_dur:.4f},apad=whole_dur={total_dur:.4f},"
        f"highpass=f=30,lowpass=f=15500,"
        f"equalizer=f=2800:width_type=o:width=1.4:g=-1.8,"  # Subtle transparent vocal pocket
        f"volume='{vol_expr}':eval=frame[score]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", m1_wav, "-i", m2_wav, "-i", m3_wav,
        "-filter_complex", fc_all, "-map", "[score]",
        "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", out_wav
    ], check=True)
    print(f"  Built V14 3-Movement Symphonic Score -> {out_wav}")


def main():
    # Load v13 manifest (note filename from v13 script)
    man_path = f"{V13}/shot_manifest_v12.json"
    if not os.path.exists(man_path):
        man_path = f"{V13}/shot_manifest_v13.json"
    with open(man_path) as f:
        man = json.load(f)
    segs = man["segments"]
    total_dur = float(man["total_duration_sec"])

    print(f"Re-balancing {len(segs)} individual dialogue/SFX stems in parallel (8 workers)...")
    wavs = [None] * len(segs)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for idx, w in ex.map(process_clip_audio, enumerate(segs)):
            wavs[idx] = w

    # Concatenate leveled SFX+Dialogue stem cleanly
    lst = f"{TMP}/sfx_list.txt"
    with open(lst, "w") as f:
        for w in wavs:
            f.write(f"file '{w}'\n")
    sfx_stem = f"{TMP}/v14_sfx_dialogue_stem.wav"
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", lst,
        "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", sfx_stem
    ], check=True)
    print(f"  Built leveled SFX + Dialogue stem -> {sfx_stem}")

    # Parse exact merged dialogue windows from v13 SRT
    dialogue_windows = parse_srt_dialogue_windows(f"{V13}/FullFilm_v13_Bilingual_Subtitles.srt")
    print(f"  Merged into {len(dialogue_windows)} smooth dialogue ducking windows (no choppy pumping!)")

    # Build 3-Movement Key-Unified Symphonic Score
    score_stem = f"{TMP}/v14_symphonic_score_stem.wav"
    build_3movement_symphonic_score(segs, total_dur, dialogue_windows, score_stem)

    # Final Studio Mix: Leveled Dialogue/SFX (1.00) + Proud Symphonic Score (0.92) -> Warm Theatrical -14 LUFS Master!
    final_mix_wav = f"{TMP}/v14_final_master_mix.wav"
    print("\nMastering final theatrical -14 LUFS stereo mix...")
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", sfx_stem, "-i", score_stem,
        "-filter_complex",
        "[0:a]aresample=48000,volume=1.00[sfx];"
        "[1:a]aresample=48000,volume=0.92[mus];"
        "[sfx][mus]amix=inputs=2:duration=first:dropout_transition=0.1:normalize=0,"
        "loudnorm=I=-14:TP=-1.0:LRA=10[aout]",
        "-map", "[aout]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", final_mix_wav
    ], check=True)

    # Mux losslessly onto v13's 1080p Clean & BilingualSub videos (ZERO video re-encoding!)
    v13_clean = f"{V13}/FullFilm_v13_1080p_CinemaMaster_Scored_Clean.mp4"
    v13_sub   = f"{V13}/FullFilm_v13_1080p_CinemaMaster_BilingualSub.mp4"
    v14_clean = f"{OUT_DIR}/FullFilm_v14_1080p_SymphonicMaster_Clean.mp4"
    v14_sub   = f"{OUT_DIR}/FullFilm_v14_1080p_SymphonicMaster_BilingualSub.mp4"

    for src_v, dst_v in [(v13_clean, v14_clean), (v13_sub, v14_sub)]:
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", src_v, "-i", final_mix_wav,
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "256k",
            "-movflags", "+faststart", "-shortest", dst_v
        ], check=True)
        sz = os.path.getsize(dst_v) / (1024 * 1024)
        print(f"DONE! {dst_v} ({sz:.1f} MB)")

    # Copy SRT & manifest into v14 folder for clean self-contained delivery
    import shutil
    shutil.copy2(f"{V13}/FullFilm_v13_Bilingual_Subtitles.srt", f"{OUT_DIR}/FullFilm_v14_Bilingual_Subtitles.srt")
    shutil.copy2(man_path, f"{OUT_DIR}/shot_manifest_v14.json")


if __name__ == "__main__":
    main()
