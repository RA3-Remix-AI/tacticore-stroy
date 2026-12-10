#!/usr/bin/env python3
"""
Extract 5-frame temporal motion QA strips (5%, 28%, 50%, 72%, 95%) for every .mp4
in a Flow output folder and stack them into one readable visual QA board so we catch
mid-clip morphs, physics glitches, or aspect/resolution issues before approving a batch.
Usage: python3 qa_video_batch.py <input_dir> <out_jpg>
"""
import glob
import os
import subprocess
import sys


def probe_info(mp4: str):
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height:format=duration",
         "-of", "default=noprint_wrappers=1", mp4],
        stdout=subprocess.PIPE, text=True
    )
    info = {}
    for line in p.stdout.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            info[k.strip()] = v.strip()
    return int(info.get("width", 0)), int(info.get("height", 0)), float(info.get("duration", 0.0))


def main():
    in_dir = sys.argv[1]
    out_jpg = sys.argv[2]
    mp4s = sorted(glob.glob(os.path.join(in_dir, "scene-*.mp4")))
    if not mp4s:
        print("No mp4 files yet in", in_dir)
        return
    os.makedirs(os.path.dirname(out_jpg), exist_ok=True)
    tmp_rows = []
    for idx, mp4 in enumerate(mp4s):
        w, h, dur = probe_info(mp4)
        base = os.path.basename(mp4)
        print(f"  {base}: {w}x{h}  {dur:.2f}s")
        ts = [max(0.05, dur * f) for f in (0.04, 0.27, 0.50, 0.73, 0.94)]
        row_jpg = f"/tmp/qa_row_{os.getpid()}_{idx:02d}.jpg"
        inputs = []
        fparts = []
        for k, t in enumerate(ts):
            inputs += ["-ss", f"{t:.2f}", "-i", mp4]
            lbl = f"{base.replace('.mp4','')}  {t:.1f}s" if k == 0 else f"{t:.1f}s"
            fparts.append(
                f"[{k}:v]scale=384:216:force_original_aspect_ratio=decrease,"
                f"pad=384:216:(ow-iw)/2:(oh-ih)/2:color=0x111418,"
                f"drawbox=x=0:y=0:w=160:h=22:color=black@0.75:t=fill,"
                f"drawtext=text='{lbl}':fontcolor=yellow:fontsize=13:x=6:y=4[v{k}]"
            )
        fparts.append("[v0][v1][v2][v3][v4]hstack=inputs=5[row]")
        subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs,
             "-filter_complex", ";".join(fparts), "-map", "[row]", "-frames:v", "1", "-q:v", "2", row_jpg],
            check=True
        )
        tmp_rows.append(row_jpg)

    if len(tmp_rows) == 1:
        subprocess.run(["cp", tmp_rows[0], out_jpg], check=True)
    else:
        inputs = []
        for r in tmp_rows:
            inputs += ["-i", r]
        stack = "".join(f"[{i}:v]" for i in range(len(tmp_rows))) + f"vstack=inputs={len(tmp_rows)}[out]"
        subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs,
             "-filter_complex", stack, "-map", "[out]", "-frames:v", "1", "-q:v", "2", out_jpg],
            check=True
        )
    for r in tmp_rows:
        os.remove(r)
    print(f"[QA STRIP] {out_jpg} ({len(mp4s)} clips)")


if __name__ == "__main__":
    main()
