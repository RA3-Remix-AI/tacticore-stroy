#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Local 300-second first-edit pipeline. No paid generation or network calls.
Stages: --prepare, --render-video, --mix, --export. Original sources are read-only.
Voice manifest: voice/voiceover-manifest.json {blocks:[{id,path,sha256,start,end}]}.
Music plan: music/music-plan.json {cues:[{path,sha256,start,end,source_in,gain_db,fade_in,fade_out}]}.
"""
import argparse,datetime,hashlib,html,importlib.util,json,math,os,shutil,subprocess,textwrap,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];B=ROOT/'production/intro-cg-v2';E=B/'edit-300s-v1';R=B/'video-v2.3.2'
FFMPEG=shutil.which('ffmpeg') or '/opt/homebrew/bin/ffmpeg';FFPROBE=shutil.which('ffprobe') or '/opt/homebrew/bin/ffprobe'
FONT_EN='/System/Library/Fonts/Helvetica.ttc';FONT_ZH='/System/Library/Fonts/STHeiti Medium.ttc'

def read(p):return json.loads(Path(p).read_text())
def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def save(p,d):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_name(p.name+'.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,p)
def probe(p):return json.loads(subprocess.check_output([FFPROBE,'-v','error','-show_format','-show_streams','-of','json',str(p)],text=True))
def run(args,log):
 log=Path(log);log.parent.mkdir(parents=True,exist_ok=True)
 with log.open('w') as f:
  r=subprocess.run([FFMPEG,'-hide_banner','-y']+args,stdout=f,stderr=subprocess.STDOUT)
 if r.returncode:raise RuntimeError('FFmpeg failed; see '+str(log))
def path(value):
 p=Path(value);return p if p.is_absolute() else ROOT/p

def narration():
 d=read(E/'script/narration-bilingual.json')
 if isinstance(d,list):return d
 return d.get('narration',d.get('segments',d.get('voiceover',d.get('blocks',[]))))
def timing(n):return float(n.get('target_start',n.get('start'))),float(n.get('target_end',n.get('end')))
def text(n,lang):return n.get(lang,n.get('text_'+lang,''))
def stamp(s,ass=False):
 if ass:
  cs=int(round(s*100));return f'{cs//360000}:{cs//6000%60:02}:{cs//100%60:02}.{cs%100:02}'
 ms=int(round(s*1000));return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
def ass_escape(s):return s.replace('\\','\\\\').replace('{','\\{').replace('}','\\}').replace('\n','\\N')

def subtitles():
 E.joinpath('subtitles').mkdir(exist_ok=True)
 script=read(E/'script/narration-bilingual.json');blocks=script.get('subtitle_units') or narration();alignment=E/'voice/subtitle-alignment.json'
 if alignment.exists():
  aligned=read(alignment);assert not aligned.get('missing_blocks'),'Incomplete ASR subtitle alignment; finish all blocks before export'
  assert aligned.get('voice_manifest_sha256')==sha(voice_manifest_path()) and aligned.get('narration_sha256')==sha(E/'script/narration-bilingual.json'),'Subtitle alignment input hashes changed'
  blocks=aligned.get('segments',blocks)
 ass=['[Script Info]','ScriptType: v4.00+','PlayResX: 1280','PlayResY: 720','WrapStyle: 0','ScaledBorderAndShadow: yes','','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: English,Helvetica,28,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,2,0.6,2,65,65,90,1','Style: Chinese,Heiti SC,24,&H00E6E6E6,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,2,0.6,2,65,65,36,1','','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
 srts={k:[] for k in ['en','zh','bilingual']}
 for i,n in enumerate(blocks,1):
  start,end=timing(n);assert 0<=start<end<=300
  en=text(n,'en').strip();zh=text(n,'zh').strip();assert en and zh
  for style,value in [('English',en),('Chinese',zh)]:ass.append(f'Dialogue: 0,{stamp(start,True)},{stamp(end,True)},{style},,0,0,0,,{ass_escape(value)}')
  for lang,value in [('en',en),('zh',zh),('bilingual',en+'\n'+zh)]:srts[lang].append(f'{i}\n{stamp(start)} --> {stamp(end)}\n{value}\n')
 (E/'subtitles/bilingual.ass').write_text('\n'.join(ass)+'\n')
 for lang,v in srts.items():(E/'subtitles'/('narration-'+lang+'.srt')).write_text('\n'.join(v))
 return blocks

def prepare():
 E.mkdir(exist_ok=True);proposal=read(E/'script/300s-edit-proposal.json');segments=proposal.get('segments',proposal.get('timeline',[]));assert segments,'No edit timeline segments'
 spec=importlib.util.spec_from_file_location('packager',ROOT/'scripts/package_storyboard_videos_v232.py');pkg=importlib.util.module_from_spec(spec);spec.loader.exec_module(pkg)
 shots={s['id']:s for s in read(B/'project/seedance-shot-prompts.json')['shots']};selection=read(R/'final-selection.json')
 prepared=[];cursor=0;used=[]
 for raw in segments:
  s=dict(raw);start=float(s['start']);duration=float(s.get('duration',s['end']-start));end=float(s.get('end',start+duration));assert abs(start-cursor)<.001 and abs(end-start-duration)<.001,'Timeline gap/overlap'
  assert abs(round(duration*30)-duration*30)<.001,'Duration must align to 30fps frames'
  s.update(start=start,end=end,duration=duration,frames=round(duration*30));kind=s.get('type',s.get('source_type'))
  assert kind in ['shot','archive','still','title'],str(kind)
  if kind=='shot':
   sid=s.get('shot_id') or s.get('shot_ids',[None])[0];assert sid and len(s.get('shot_ids',[sid]))==1
   original=read(R/'shots'/(sid+'.json'));state,selected=pkg.apply_selection(shots[sid],original,selection)
   assert selected is None or selected.get('status')=='approved','Unapproved correction selection'
   candidates=list(state.get('downloads',{}).values());assert len(candidates)==1,'Missing/ambiguous selected shot video'
   src=Path(candidates[0]['path']);assert sha(src)==candidates[0]['sha256']
   s.update(source_path=str(src),shot_id=sid,selection=selected,audio_policy=s.get('audio_policy','mute'));used.append(sid)
  elif kind in ['archive','still']:
   src=path(s['source_path']);assert src.is_file();s.update(source_path=str(src),audio_policy=s.get('audio_policy','mute'))
   if kind=='still' and prepared and prepared[-1]['type']=='shot' and prepared[-1].get('shot_id') in s.get('shot_ids',[]):
    previous=prepared[-1];tail_time=previous.get('source_in',0)+previous['duration']-1/30
    derived=E/'derived-assets'/(s['id']+'-selected-tail.png');derived.parent.mkdir(exist_ok=True)
    receipt=derived.with_suffix('.json');identity={'source_path':previous['source_path'],'source_sha256':previous['source_sha256'],'time':tail_time,'method':'decoded selected prior-shot endframe, no regeneration'}
    if not(derived.exists() and receipt.exists() and read(receipt).get('input')==identity and read(receipt).get('sha256')==sha(derived)):
     run(['-ss',str(tail_time),'-i',previous['source_path'],'-map','0:v:0','-frames:v','1',str(derived)],E/'logs'/('derive-'+s['id']+'.log'));save(receipt,{'input':identity,'sha256':sha(derived)})
    s.update(original_still_path=str(src),original_still_sha256=sha(src),source_path=str(derived),source_derivation=identity);src=derived
  else:s.update(audio_policy='mute');assert s.get('title_en') or s.get('title_zh'),'Title text missing'
  if kind in ['shot','archive','still']:
   s['source_sha256']=sha(src)
   if kind in ['shot','archive']:
    info=probe(src);s['source_duration']=float(info['format']['duration']);s['source_has_audio']=any(x.get('codec_type')=='audio' for x in info['streams']);s['source_in']=float(s.get('source_in',0))
    assert s['source_in']+duration<=s['source_duration']+.10,'Source too short; explicit still/hold segment needed: '+s['id']
  if kind=='archive' and (E/'archive-cleanup/plan.json').is_file():
   cleanup=read(E/'archive-cleanup/plan.json').get('segments',{}).get(s['id'])
   if cleanup:s['archive_cleanup']=cleanup
  s['type']=kind
  if kind in ['still','title']:s['local_visual_treatment']='safe1.025 push within padded frame' if kind=='still' else 'dark navy fine grain,soft fade,abstract distance line forE027'
  prepared.append(s);cursor=end
 assert abs(cursor-300)<.001,'Timeline must be exactly 300 seconds'
 assert len(used)==28 and len(set(used))==28,'All28 selected generation shots must appear once'
 blocks=subtitles()
 plan={'version':'300s-v1','duration':300,'fps':30,'frames':9000,'resolution':[1280,720],'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'proposal_sha256':sha(E/'script/300s-edit-proposal.json'),'narration_sha256':sha(E/'script/narration-bilingual.json'),'selection_sha256':sha(R/'final-selection.json'),'segments':prepared,'narration_blocks':len(narration()),'subtitle_cues':len(blocks),'source_policy':'Original sources/formal files read-only; selected corrections require exact independent receipts. Archive audio muted unless explicitly requested; generated native effects retained quietly.'}
 save(E/'prepared-timeline.json',plan);print(json.dumps({'segments':len(prepared),'duration':cursor,'frames':9000,'generation_shots':len(used),'narration_blocks':len(narration()),'subtitle_cues':len(blocks)},indent=2))
 return plan

def render_video(ids=None):
 plan=read(E/'prepared-timeline.json');outdir=E/'render/segments';outdir.mkdir(parents=True,exist_ok=True)
 for s in plan['segments']:
  if ids and s['id'] not in ids:continue
  out=outdir/(s['id']+'.mp4');receipt=out.with_suffix('.json');fingerprint=hashlib.sha256(json.dumps(dict(s,render_color_fix='all-limited-bt709-v2'),sort_keys=True).encode()).hexdigest()
  if out.exists() and receipt.exists() and read(receipt).get('input_fingerprint')==fingerprint and read(receipt).get('sha256')==sha(out):continue
  dur=s['duration'];kind=s['type'];args=[]
  if kind in ['shot','archive']:
   assert sha(s['source_path'])==s['source_sha256'];args=['-ss',str(s.get('source_in',0)),'-i',s['source_path']]
   native=s['audio_policy']=='native' and s['source_has_audio']
  elif kind=='still':args=['-loop','1','-i',s['source_path']];native=False
  else:args=['-f','lavfi','-i','color=c=0x07101b:s=1280x720:r=30'];native=False
  if not native:args+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
  vf='setpts=PTS-STARTPTS,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1,fps=30'
  if kind=='archive' and s.get('archive_cleanup'):
   c=s['archive_cleanup'];assert 0<c['x']<1280-c['w'] and 0<c['y']<720-c['h']
   vf+=f",delogo=x={c['x']}:y={c['y']}:w={c['w']}:h={c['h']}:show=0"
  if kind=='still':
   vf+=f",scale=1248:702,pad=1280:720:16:9:color=0x07101b,zoompan=z='min(1.025,1+on*0.025/{max(1,s['frames']-1)})':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1280x720:fps=30"
  if kind=='title':
   vf+=',noise=alls=2:allf=t+u,vignette=PI/5'
   if s['id']=='E027':vf+=',drawbox=x=310:y=358:w=660:h=2:color=0xa4b7cb@0.7:t=fill,drawbox=x=300:y=352:w=12:h=14:color=0xe5edf5@0.85:t=fill,drawbox=x=968:y=352:w=12:h=14:color=0xe5edf5@0.85:t=fill'
   for lang,font,size,y in [('en',FONT_EN,48,'h*0.43'),('zh',FONT_ZH,30,'h*0.57')]:
    textfile=outdir/(s['id']+'-'+lang+'.txt');textfile.write_text(('120 KM' if lang=='en' else '距浮岛一百二十公里') if s['id']=='E027' else s.get('title_'+lang,''));vf+=f",drawtext=fontfile='{font}':textfile='{textfile}':fontcolor=white:fontsize={size}:x=(w-tw)/2:y={y}"
   vf+=f',fade=t=in:st=0:d=1.1,fade=t=out:st={max(0,dur-.8)}:d=0.8'
  vf+=',scale=in_range=auto:out_range=tv:out_color_matrix=bt709,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709'
  args+=['-map','0:v:0','-map','0:a:0' if native else '1:a:0','-vf',vf,'-af','aresample=48000,aformat=channel_layouts=stereo,volume=0.25' if native else 'anull','-t',str(dur),'-frames:v',str(s['frames']),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart',str(out)]
  run(args,E/'logs'/('segment-'+s['id']+'.log'));save(receipt,{'input_fingerprint':fingerprint,'sha256':sha(out),'source':s,'probe':probe(out)})
  print('rendered',s['id'],flush=True)
 if ids:return
 concat=E/'render/concat.txt';concat.write_text('\n'.join("file '"+str(outdir/(s['id']+'.mp4')).replace("'","'\\''")+"'" for s in plan['segments'])+'\n')
 run(['-f','concat','-safe','0','-i',str(concat),'-c','copy','-t','300','-movflags','+faststart',str(E/'render/picture-with-sfx.mp4')],E/'logs/concat.log')


def verify_wave(p,duration=300):
 info=probe(p);audio=[s for s in info['streams'] if s.get('codec_type')=='audio']
 assert len(audio)==1 and audio[0].get('sample_rate')=='48000' and audio[0].get('channels')==2
 assert abs(float(info['format']['duration'])-duration)<=1/48000,'Audio duration mismatch: '+str(p)
 assert Path(p).stat().st_size<duration*48000*2*3+10000,'Unexpected PCM data size'
 return info

def render_sfx():
 work=E/'render';work.mkdir(exist_ok=True);source_plan=E/'sound/sfx-plan.json'
 if not source_plan.exists() or not read(source_plan).get('cues'):
  run(['-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t','300','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','300',str(work/'sfx.wav')],E/'logs/sfx-stem.log')
  return
 data=read(source_plan);assert data.get('status')=='approved_for_first_edit','Explicit SFX selection required'
 selected={s['shot_id']:s for s in read(E/'prepared-timeline.json')['segments'] if s['type']=='shot'}
 args=[];filters=[];labels=[]
 for i,c in enumerate(data['cues']):
  shot=selected[c['shot_id']];src=Path(shot['source_path']);assert sha(src)==shot['source_sha256']
  start=float(c.get('start',shot['start']));offset=float(c.get('source_in',0));dur=float(c.get('duration',shot['duration']));gain=float(c.get('gain_db',-12))
  assert 0<=start<300 and start+dur<=300 and offset+dur<=float(probe(src)['format']['duration'])+.1
  assert gain<=-6,'Native SFX must stay below main narration and music'
  args+=['-i',str(src)];filters.append(f'[{i}:a]atrim=start={offset}:duration={dur},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:st=0:d=0.04,afade=t=out:st={max(0,dur-.08)}:d=0.08,volume={gain}dB,adelay={round(start*1000)}:all=1[s{i}]');labels.append(f'[s{i}]')
 filters.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0,aresample=48000,apad=whole_len=14400000,atrim=end_sample=14400000,asetpts=N/SR/TB[sfx]')
 run(args+['-filter_complex',';'.join(filters),'-map','[sfx]','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','300',str(work/'sfx.wav')],E/'logs/sfx-stem.log')

def voice_manifest_path():
 post=E/'voice/voiceover-manifest-post.json'
 return post if post.exists() else E/'voice/voiceover-manifest.json'

def mix():
 plan=read(E/'prepared-timeline.json');voice=read(voice_manifest_path())['blocks'];music=read(E/'music/music-plan.json')['cues'];assert voice and music,'Actual VO and selected OST cues required'
 work=E/'render';work.mkdir(exist_ok=True);args=[];filters=[];labels=[]
 windows={n['id']:n for n in narration()}
 assert {b['id'] for b in voice}==set(windows),'All narration blocks must be present before mix'
 for i,b in enumerate(voice):
  source=path(b['path']);assert sha(source)==b['sha256'];start=float(b.get('start',timing(windows[b['id']])[0]));end=float(b.get('end',timing(windows[b['id']])[1]));duration=float(probe(source)['format']['duration'])
  speed=max(1,duration/(end-start-.15));assert speed<=1.08,'VO block exceeds slot; revise timing rather than excessive speed: '+b['id']
  args+=['-i',str(source)];filters.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=70,atempo={speed},asetpts=PTS-STARTPTS,adelay={round(start*1000)}:all=1[v{i}]');labels.append(f'[v{i}]')
 filters.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0,aresample=48000,apad=whole_len=14400000,atrim=end_sample=14400000,asetpts=N/SR/TB,loudnorm=I=-18:TP=-2:LRA=9,aresample=48000,atrim=end_sample=14400000,asetpts=N/SR/TB[vo]')
 run(args+['-filter_complex',';'.join(filters),'-map','[vo]','-c:a','pcm_s24le','-ar','48000','-t','300',str(work/'voiceover.wav')],E/'logs/voice-mix.log')
 verify_wave(work/'voiceover.wav')
 args=[];filters=[];labels=[]
 for i,c in enumerate(music):
  source=path(c['path']);assert sha(source)==c['sha256'];start=float(c['start']);dur=float(c['end'])-start;offset=float(c.get('source_in',0));assert dur>0 and offset+dur<=float(probe(source)['format']['duration'])+.1
  args+=['-i',str(source)];fadein=float(c.get('fade_in',2));fadeout=float(c.get('fade_out',3));gain=float(c.get('gain_db',-15))
  filters.append(f'[{i}:a]atrim=start={offset}:duration={dur},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:st=0:d={fadein}:curve=qsin,afade=t=out:st={max(0,dur-fadeout)}:d={fadeout}:curve=qsin,volume={gain}dB,adelay={round(start*1000)}:all=1[m{i}]');labels.append(f'[m{i}]')
 filters.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0,aresample=48000,apad=whole_len=14400000,atrim=end_sample=14400000,asetpts=N/SR/TB[music]')
 run(args+['-filter_complex',';'.join(filters),'-map','[music]','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','300',str(work/'music.wav')],E/'logs/music-mix.log')
 verify_wave(work/'music.wav')
 render_sfx()
 verify_wave(work/'sfx.wav')
 graph='[0:a]asplit=2[vo][duck];[1:a][duck]sidechaincompress=threshold=0.035:ratio=5:attack=25:release=350:makeup=1[bed];[bed]asplit=2[bedmix][musicStem];[vo][bedmix][2:a]amix=inputs=3:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,atrim=end_sample=14400000,asetpts=N/SR/TB[out]'
 run(['-i',str(work/'voiceover.wav'),'-i',str(work/'music.wav'),'-i',str(work/'sfx.wav'),'-filter_complex',graph,'-map','[out]','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','300',str(work/'final-mix.wav'),'-map','[musicStem]','-c:a','pcm_s24le','-ar','48000','-ac','2','-t','300',str(work/'music-ducked.wav')],E/'logs/final-mix.log')
 verify_wave(work/'final-mix.wav');verify_wave(work/'music-ducked.wav')
 save(E/'audio-mix-receipt.json',{'voice_manifest_sha256':sha(voice_manifest_path()),'music_plan_sha256':sha(E/'music/music-plan.json'),'output_sha256':sha(work/'final-mix.wav'),'duration':probe(work/'final-mix.wav')['format']['duration'],'post_audio':'English voiceover plus selected two-album music cues, ducked under narration, generated native effects at low level. Archive source sound muted by default.'})

def export():
 subtitles();dest=E/'delivery';dest.mkdir(exist_ok=True)
 out=dest/'intro-cg-300s-v1-en-vo-bilingual.mp4';ass=E/'subtitles/bilingual.ass'
 run(['-reinit_filter','0','-i',str(E/'render/picture-with-sfx.mp4'),'-i',str(E/'render/final-mix.wav'),'-map','0:v:0','-map','1:a:0','-vf',"setpts=N/(30*TB),fps=30,ass='"+str(ass)+"'",'-t','300','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-r','30','-af','volume=-0.2dB','-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-metadata:s:a:0','language=eng','-movflags','+faststart',str(out)],E/'logs/export.log')
 info=probe(out);duration=float(info['format']['duration']);assert abs(duration-300)<.1
 assert len(info['streams'])==2 and not any(x.get('codec_type')=='subtitle' for x in info['streams'])
 assert next(v for v in info['streams'] if v.get('codec_type')=='video').get('nb_frames')=='9000','Final video must have exactly9000 frames'
 save(dest/'render-receipt.json',{'output':str(out),'sha256':sha(out),'bytes':out.stat().st_size,'probe':info,'timeline_sha256':sha(E/'prepared-timeline.json'),'subtitles_ass_sha256':sha(ass),'status':'rendered_pending_independent_audiovisual_review'})
 stems=dest/'stems';stems.mkdir(exist_ok=True)
 for source,name in [('voiceover.wav','voiceover-en.wav'),('music-ducked.wav','music.wav'),('sfx.wav','sfx.wav')]:shutil.copy2(E/'render'/source,stems/name)
 for name in ['narration-en.srt','narration-zh.srt','narration-bilingual.srt','bilingual.ass']:shutil.copy2(E/'subtitles'/name,dest/name)
 records=dest/'records';records.mkdir(exist_ok=True)
 for source in [E/'prepared-timeline.json',E/'audio-mix-receipt.json',E/'script/narration-bilingual.json',E/'script/narration-review.json',E/'music/music-plan.json',E/'music/source-manifest.json',E/'music/cue-loudness-analysis.json',E/'voice/subtitle-alignment.json',E/'voice/narration-cost-report.json',E/'voice/asr-content-review.json',E/'music/music-plan-review.json',E/'sound/sfx-plan.json',E/'sound/native-speech-scan.json',voice_manifest_path()]:
  if source.is_file():shutil.copy2(source,records/source.name)
 (dest/'README.txt').write_text('300秒首版完整剪辑：英文旁白与中英双字幕。\n\nMP4为1280×720/30fps/9000帧、48kHz立体声。中英字幕已烧录，另附独立EN/ZH/bilingual SRT与ASS文件。stems/为300秒旁白、VO侧链后音乐、经明确筛选的SFX母带前分轨。最终合成做总响度与峰值处理，分轨直接相加不保证与母带逐样本相同。\n\nrecords/保留300秒时间线、已选视频/派生尾帧来源、旁白脚本与实际词时序、两张指定RA3原声专辑的选曲及来源/入点。全部原视频和正式制作稿保留，未覆盖。当前交付仍需独立完整视听验收；render-receipt的生成成功不是内容验收。\n')
 print(json.dumps({'output':str(out),'bytes':out.stat().st_size,'duration':duration,'review':'pending'},indent=2))

def package():
 dest=E/'delivery';assert (dest/'intro-cg-300s-v1-en-vo-bilingual.mp4').is_file()
 archive=E/'intro-cg-300s-v1-complete-edit.zip';temporary=archive.with_suffix('.zip.tmp')
 with zipfile.ZipFile(temporary,'w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
  for source in sorted(dest.rglob('*')):
   if source.is_file():z.write(source,str(source.relative_to(dest)))
 with zipfile.ZipFile(temporary) as z:assert z.testzip() is None
 temporary.replace(archive);print(json.dumps({'zip':str(archive),'bytes':archive.stat().st_size,'sha256':sha(archive)},indent=2))

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True)
 for x in ['prepare','render-video','mix','export','package']:g.add_argument('--'+x,action='store_true')
 p.add_argument('--segments',nargs='+',help='Render selected timeline segment IDs for a smoke check; do not concatenate');a=p.parse_args()
 if a.prepare:prepare()
 elif a.render_video:render_video(a.segments)
 elif a.mix:mix()
 elif a.export:export()
 else:package()
