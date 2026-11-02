#!/usr/bin/env python3
"""Conservative sentence pause cuts, 180ms retained, 10ms clip boundary fades."""
import json,subprocess,re,hashlib
from pathlib import Path
E=Path(__file__).resolve().parents[1]/'production/intro-cg-v2/edit-180s-v1'
p=E/'voice/voiceover-manifest-post.json';m=json.loads(p.read_text())
for b in m['blocks']:
 if b['id'] not in ['V2S02','V2S06','V2S25','V2S27','V2S28']:continue
 src=Path(b['path']).with_name('fitted.wav');b['duration']=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(src)],text=True))
 r=subprocess.run(['ffmpeg','-hide_banner','-i',str(src),'-af','silencedetect=noise=-40dB:d=0.25','-f','null','-'],capture_output=True,text=True)
 starts=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',r.stderr)];ends=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',r.stderr)]
 ranges=[];cursor=.06 if b['id']=='V2S28' else 0
 for a,z in zip(starts,ends):
  if a<.1 or z>b['duration']-.1 or z-a<=.3:continue
  handle=(.075 if a<1.5 else .02) if b['id']=='V2S28' else .09
  ranges.append((cursor,a+handle));cursor=z-handle
 ranges.append((cursor,b['duration']-(.06 if b['id']=='V2S28' else 0)))
 if b['id']=='V2S28':b['start']=150.;b['end']=153.
 filters=[];labs=[]
 for i,(a,z) in enumerate(ranges):
  label=f'c{i}';filters.append(f'[0:a]atrim=start={a}:end={z},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,z-a-.01)}:d=0.01[{label}]');labs.append(f'[{label}]')
 filters.append(''.join(labs)+f'concat=n={len(labs)}:v=0:a=1[out]')
 dst=src.with_name('paced.wav');subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-filter_complex',';'.join(filters),'-map','[out]','-c:a','pcm_s24le','-ar','48000','-ac','2',str(dst)],check=True)
 dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(dst)],text=True))
 b.update(pause_source_path=str(src),pause_ranges=ranges,path=str(dst),sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),duration=dur,playback_rate=max(1,dur/(b['end']-b['start']-.15)))
 b['fits_window_within_1_08']=b['playback_rate']<=1.08
m['fit_risks']=[{'id':b['id'],'rate':b['playback_rate']} for b in m['blocks'] if not b['fits_window_within_1_08']]
p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n');print(m['fit_risks'])
