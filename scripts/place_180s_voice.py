#!/usr/bin/env python3
"""Trim boundary silence, retain 70ms handles, fit within original shots up to 1.08x."""
from pathlib import Path
import json,subprocess,re,hashlib
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'production/intro-cg-v2/edit-180s-v1'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def duration(p):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)],text=True))
manifest=json.loads((E/'voice/voiceover-manifest.json').read_text());assert not manifest['pending_blocks']
rows=[];risks=[]
for b in manifest['blocks']:
 src=Path(b['path']);dur=duration(src)
 r=subprocess.run(['ffmpeg','-hide_banner','-i',str(src),'-af','silencedetect=noise=-40dB:d=0.06','-f','null','-'],capture_output=True,text=True)
 starts=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',r.stderr)];ends=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',r.stderr)]
 left=0;right=dur
 if starts and starts[0]<.08 and ends:left=max(0,ends[0]-.07)
 if starts and (len(starts)>len(ends) or (ends and ends[-1]>=dur-.025)):right=min(dur,starts[-1]+.07)
 dst=src.with_name('fitted.wav')
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-af',f'atrim=start={left}:end={right},asetpts=PTS-STARTPTS','-c:a','pcm_s24le','-ar','48000','-ac','2',str(dst)],check=True)
 length=duration(dst);start=b['start']+.07;end=b['end']-.03;speed=max(1,length/(end-start-.15))
 if speed>1.08:risks.append({'id':b['id'],'speed':speed,'duration':length,'window':end-start})
 rows.append(dict(b,path=str(dst),sha256=sha(dst),duration=length,start=start,end=end,playback_rate=speed,trim_source_path=str(src),trim_source_sha256=sha(src),trim_start=left,trim_end=right,fits_window_within_1_08=speed<=1.08))
result=dict(manifest,blocks=rows,placement='Original shot boundaries with70ms head,30ms tail and150ms mix guard; outer silence cut -40dB,70ms handles',fit_risks=risks)
(E/'voice/voiceover-manifest-post.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'ready':len(rows),'fit_risks':risks,'max_speed':max(b['playback_rate'] for b in rows)},indent=2))
