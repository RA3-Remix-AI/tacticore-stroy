#!/usr/bin/env python3
"""Native sound enhancement; immutable original picture/VO/music. Local-only."""
import json,hashlib,subprocess,shutil,re,argparse,concurrent.futures
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];B=ROOT/'production/intro-cg-v2';OLD=B/'edit-180s-v1';E=B/'edit-180s-v2-sound'
FF=shutil.which('ffmpeg');FP=shutil.which('ffprobe')
def read(p):return json.loads(Path(p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,d):p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def run(args,name):
 p=E/'logs'/(name+'.log');p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w') as f:r=subprocess.run([FF,'-hide_banner','-y']+args,stdout=f,stderr=subprocess.STDOUT)
 if r.returncode:raise RuntimeError(str(p))
def measure(src,dur):
 p=subprocess.run([FF,'-hide_banner','-i',str(src),'-t',str(dur),'-af','highpass=f=40,lowpass=f=12000,loudnorm=I=-24:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True)
 assert p.returncode==0
 return json.JSONDecoder().raw_decode(p.stderr[p.stderr.rfind('{'):])[0]
def prepare():
 E.mkdir(exist_ok=True);scan={x['id']:x for x in read(B/'edit-300s-v1/sound/native-speech-scan.json')['entries']}
 oldgain={x['shot_id']:x['gain_db'] for x in read(OLD/'sound/sfx-plan.json')['cues']};shots=[s for s in read(OLD/'prepared-timeline.json')['segments'] if s['type']=='shot' and s['id'] not in ['V2S25','V2S29','V2S30','V2S31']]
 def work(s):
  sid=s['id'];src=Path(s['source_path']);assert sha(src)==s['source_sha256']==scan[sid]['sha256']
  m=measure(src,s['duration']);action=sid in ['V2S08','V2S09','V2S17','V2S19','V2S20','V2S21','V2S22','V2S27','V2S28'];target=-23 if action else -27
  if sid in ['V2S08','V2S19','V2S20','V2S21']:target=-21.5
  if sid in ['V2S03','V2S04','V2S05','V2S24','V2S27']:target=-29
  if sid=='V2S22':target=-27
  gain=round(min(target-float(m['input_i']),-7-float(m['input_tp'])),2)
  return dict(id=sid,path=str(src),sha256=s['source_sha256'],start=s['start'],end=s['end'],duration=s['duration'],source_in=0,kind='action' if action else 'environment',target_unducked_lufs=target,gain_db=gain,old_gain_db=oldgain.get(sid),measured_filtered_source=m,speech_scan=scan[sid],fade_in=.02,fade_out=.12)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:cues=list(pool.map(work,shots))
 save(E/'sound-plan.json',dict(status='proposed_for_root_review',duration=180,cues=cues,policy='24 native scene cues, no archive mix/commander dialogue/uncertainV25. SFX highpass40Hz lowpass12kHz; rawinterval measured gain to target capped at-7dBTP. VO sidechain ducks effects; identical existingvoiceover andmusic-ducked stems. No subjective listening claim.',inputs={name:{'path':str(OLD/'render'/name),'sha256':sha(OLD/'render'/name)} for name in ['voiceover.wav','music-ducked.wav']}))
 print(json.dumps([{'id':c['id'],'gain_db':c['gain_db'],'old_gain_db':c['old_gain_db'],'target':c['target_unducked_lufs'],'raw_i':c['measured_filtered_source']['input_i']} for c in cues],indent=2))
def mix():
 p=read(E/'sound-plan.json');assert p['status']=='approved_for_mix';args=[];fs=[];labels=[]
 for i,c in enumerate(p['cues']):
  assert sha(c['path'])==c['sha256'];args+=['-i',c['path']];dur=c['duration'];fs.append(f'[{i}:a]atrim=duration={dur},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,highpass=f=40,lowpass=f=12000,volume={c["gain_db"]}dB,afade=t=in:st=0:d=0.02,afade=t=out:st={dur-.12}:d=0.12,adelay={c["start"]*1000}:all=1[s{i}]');labels.append(f'[s{i}]')
 fs.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0,apad=whole_len=8640000,atrim=end_sample=8640000,asetpts=N/SR/TB[sfx]')
 (E/'render').mkdir(exist_ok=True)
 run(args+['-filter_complex',';'.join(fs),'-map','[sfx]','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','180',str(E/'render/sfx-unducked.wav')],'sfx')
 for n,d in p['inputs'].items():assert sha(d['path'])==d['sha256']
 graph='[0:a]asplit=2[vo][key];[2:a][key]sidechaincompress=threshold=0.035:ratio=4:attack=20:release=250:makeup=1[s];[s]asplit=2[effects][stem];[vo][1:a][effects]amix=inputs=3:normalize=0,loudnorm=I=-16:TP=-1.8:LRA=11,aresample=48000,atrim=end_sample=8640000,asetpts=N/SR/TB[out]'
 run(['-i',p['inputs']['voiceover.wav']['path'],'-i',p['inputs']['music-ducked.wav']['path'],'-i',str(E/'render/sfx-unducked.wav'),'-filter_complex',graph,'-map','[out]','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','180',str(E/'render/final-mix.wav'),'-map','[stem]','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','180',str(E/'render/sfx-ducked.wav')],'mix')
def export():
 dest=E/'delivery';dest.mkdir(exist_ok=True);outputs=[]
 for old,new,bitrate in [('intro-cg-180s-v1-en-vo-bilingual.mp4','intro-cg-180s-v2-sound.mp4','320k'),('intro-cg-180s-v1-mobile.mp4','intro-cg-180s-v2-sound-mobile.mp4','80k')]:
  out=dest/new;run(['-i',str(OLD/'delivery'/old),'-i',str(E/'render/final-mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a',bitrate,'-ar','48000','-ac','2','-af','volume=-1.2dB' if bitrate=='80k' else 'volume=-0.3dB','-t','180','-movflags','+faststart',str(out)],new)
  outputs.append({'path':str(out),'sha256':sha(out),'bytes':out.stat().st_size,'picture_source':str(OLD/'delivery'/old)})
 save(dest/'render-receipt.json',{'outputs':outputs,'plan_sha256':sha(E/'sound-plan.json'),'status':'pending_independent_review'})
 for name in ['narration-en.srt','narration-zh.srt','narration-bilingual.srt','bilingual.ass']:shutil.copy2(OLD/'delivery'/name,dest/name)
 (dest/'records').mkdir(exist_ok=True);shutil.copy2(E/'sound-plan.json',dest/'records/sound-plan.json')
 (dest/'README.txt').write_text('180秒原剧本音效增强版。画面码流、中英字幕、英文旁白和原声选曲沿用上一版；仅重新混入24镜的视频原声，并在旁白期间自动降低音效。原视频与旧交付文件未覆盖。独立检查结果与局限见records/final-verification.json。\n')
 print(json.dumps(outputs,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['prepare','mix','export']);a=p.parse_args();globals()[a.stage]()
