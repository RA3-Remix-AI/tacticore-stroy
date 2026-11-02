#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Explicit resumable stock-Adam English narration. --prepare does not bill.
--submit requires exact script/narration-review.json. No automatic paid retries.
Raw and normalized files stay separate; ASR is performed separately by reviewer.
"""
import argparse,concurrent.futures,datetime,fcntl,hashlib,importlib.util,json,os,shutil,subprocess,threading
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'production/intro-cg-v2/edit-180s-v1';V=E/'voice'
CLI=shutil.which('oiioii') or str(Path.home()/'.local/bin/oiioii');FFMPEG=shutil.which('ffmpeg') or '/opt/homebrew/bin/ffmpeg';FFPROBE=shutil.which('ffprobe') or '/opt/homebrew/bin/ffprobe'
WORKSPACE='1208b938-26a8-4843-8e39-3f06e320f034';SPEAKER='IRHApOXLvnW57QJPQH2P'
class Editor:
 @staticmethod
 def narration():return read(E/'script/narration-bilingual.json')['segments']
 @staticmethod
 def timing(b):return float(b['start']),float(b['end'])
 @staticmethod
 def text(b,lang):return b[lang]
editor=Editor()

def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_text())
def save(p,d):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_name(p.name+'.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,p)
def cli(args,timeout=100):
 try:
  p=subprocess.run([CLI,'--json','--workspace',WORKSPACE]+list(map(str,args)),capture_output=True,text=True,timeout=timeout)
  try:d=json.loads(p.stdout)
  except ValueError:d={'ok':False,'error':{'code':'NON_JSON_RESPONSE'}}
  return {'at':now(),'exit_code':p.returncode,'response':d}
 except subprocess.TimeoutExpired:return {'at':now(),'exit_code':124,'response':{'ok':False,'error':{'code':'LOCAL_TIMEOUT','message':'Outcome may be ambiguous; do not resubmit'}}}
def ok(r):return r['exit_code']==0 and r['response'].get('ok') is True
def folder(b):return V/'blocks'/b['id']
def statefile(b):return folder(b)/'state.json'
def signature(b):return hashlib.sha256(json.dumps({'block':b,'speaker':SPEAKER,'model_id':68,'stability':.65,'delivery':'serious'},ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def initial(b):
 f=statefile(b)
 if f.exists():
  d=read(f);assert d['input_fingerprint']==signature(b),'Narration input changed; preserve paid attempt and explicitly create a new version'
 else:d={'id':b['id'],'input_fingerprint':signature(b),'status':'unprepared','created_at':now(),'target_start':editor.timing(b)[0],'target_end':editor.timing(b)[1],'speaker_id':SPEAKER,'automatic_paid_retries':False}
 return d
def update(b,d):save(statefile(b),d);print(json.dumps({'id':b['id'],'status':d['status'],'task_id':d.get('task_id')},ensure_ascii=False),flush=True)
def arguments(b):return ['audio','elevenlabs','--model-id','68','--speaker-id',SPEAKER,'--speaker-language','en','--speaker-accent','american','--stability','0.65','--prompt','[serious] '+editor.text(b,'en')]

def prepare(b):
 d=initial(b)
 if d.get('submission_started_at'):update(b,d);return
 d['generation_args']=arguments(b);r=cli(d['generation_args']+['--dry-run']);d['dry_run']=r
 if ok(r):
  resolved=r['response']['data']['resolved'];assert resolved['model_id']==68 and resolved['arguments']['speaker']['id']==SPEAKER and resolved['arguments']['stability']==.65
 d['status']='prepared' if ok(r) else 'dry_run_failed';update(b,d)

def recover(b,d):
 r=cli(['task','list','--limit','200']);save(folder(b)/'ambiguous-task-list.json',r)
 matches=[]
 for t in r['response'].get('data',{}).get('tasks',[]):
  a=t.get('inputArgs',{});p=t.get('pendingSubmission',{})
  if t.get('workspaceId')==WORKSPACE and t.get('mediaType')=='audio' and a.get('prompt',p.get('prompt'))==arguments(b)[-1]:matches.append(t)
 d['recovery_matches']=[{'task_id':t.get('backendTaskId'),'local_task_id':t.get('id'),'status':t.get('status')} for t in matches]
 if len(matches)==1:d.update(task_id=matches[0].get('backendTaskId'),local_task_id=matches[0].get('id'),status=matches[0].get('status','ambiguous_submission'))
 update(b,d)

def submit(b):
 d=initial(b)
 if d.get('submission_started_at'):
  if not d.get('task_id'):recover(b,d)
  else:update(b,d)
  return
 review=read(E/'script/narration-review.json');assert review.get('status')=='pass' and review.get('narration_sha256')==sha(E/'script/narration-bilingual.json'),'Exact reviewed narration script required'
 assert d['status']=='prepared' and ok(d['dry_run']) and d['generation_args']==arguments(b)
 d.update(status='submitting',submission_started_at=now(),script_review_sha256=sha(E/'script/narration-review.json'));update(b,d)
 r=cli(d['generation_args'],timeout=120);d['submission']=r;data=r['response'].get('data',{})
 if ok(r) and data.get('task_id'):d.update(task_id=data['task_id'],local_task_id=data.get('local_task_id'),status=data.get('status','queued'))
 else:d['status']='ambiguous_submission'
 update(b,d)
 if d['status']=='ambiguous_submission':recover(b,d)

def poll(b):
 d=initial(b)
 if not d.get('task_id'):
  if d.get('submission_started_at'):recover(b,d)
  return
 r=cli(['task','status',d['task_id']]);d['latest_poll']=r
 if not ok(r):update(b,d);return
 task=r['response']['data']['task'];d['status']=task['status'];d['progress']=task.get('progress');d['output_uris']=task.get('resourceUris',[])
 if d['status']=='succeeded':
  assert len(d['output_uris'])==1,'Narration block must produce one exact audio artifact'
  uri=d['output_uris'][0];assert uri.startswith('hogi://audio/')
  raw=folder(b)/'raw.mp3';norm=folder(b)/'normalized.wav';prior=d.get('download',{})
  if not(raw.exists() and prior.get('sha256')==sha(raw)):
   down=cli(['record','open',uri,'--output',str(raw),'--no-open'],timeout=360);d['download']={'response':down}
   if not ok(down):update(b,d);return
   assert raw.is_file();d['download'].update(path=str(raw),sha256=sha(raw),uri=uri)
  if not(norm.exists() and d.get('normalized',{}).get('sha256')==sha(norm)):
   p=subprocess.run([FFMPEG,'-v','error','-y','-i',str(raw),'-af','highpass=f=65,loudnorm=I=-18:TP=-2:LRA=9','-ar','48000','-ac','2','-c:a','pcm_s24le',str(norm)],capture_output=True,text=True,timeout=120)
   assert p.returncode==0,p.stderr[-300:]
   info=json.loads(subprocess.check_output([FFPROBE,'-v','error','-show_format','-of','json',str(norm)],text=True));duration=float(info['format']['duration']);start,end=editor.timing(b);speed=max(1,duration/(end-start-.15))
   d['normalized']={'path':str(norm),'sha256':sha(norm),'duration':duration,'minimum_required_speed':speed,'fits_window_within_1_08':speed<=1.08,'audio_processing':'48k stereo24bit PCM,highpass65Hz,loudnorm-18LUFS; no time stretch'}
  d['cost']=cli(['points','cost',uri])
 update(b,d)

def manifest(blocks):
 ready=[];pending=[]
 for b in blocks:
  p=statefile(b);d=read(p) if p.exists() else {};n=d.get('normalized',{})
  if n and Path(n['path']).is_file() and sha(n['path'])==n['sha256']:
   start,end=editor.timing(b);ready.append({'id':b['id'],'path':n['path'],'sha256':n['sha256'],'start':start,'end':end,'duration':n['duration'],'fits_window_within_1_08':n['fits_window_within_1_08'],'state_path':str(p),'raw_path':d['download']['path']})
  else:pending.append(b['id'])
 save(V/'voiceover-manifest.json',{'speaker_id':SPEAKER,'model_id':68,'blocks':ready,'pending_blocks':pending,'complete':not pending,'script_sha256':sha(E/'script/narration-bilingual.json'),'asr_status':'Word alignment and listening review performed separately; presence here is not a pronunciation approval'})
 print(json.dumps({'ready':len(ready),'pending':len(pending),'oversized':[r['id'] for r in ready if not r['fits_window_within_1_08']]},ensure_ascii=False),flush=True)

def main():
 p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True)
 for stage in ['prepare','submit','poll']:g.add_argument('--'+stage,action='store_true')
 p.add_argument('--blocks',nargs='+');a=p.parse_args();blocks=editor.narration();chosen=[b for b in blocks if not a.blocks or b['id'] in a.blocks];assert not a.blocks or len(chosen)==len(set(a.blocks))
 V.mkdir(exist_ok=True)
 with (V/'.tts-runner.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:raise SystemExit('Another TTS runner is active')
  fn=prepare if a.prepare else submit if a.submit else poll
  with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
   futures=[pool.submit(fn,b) for b in chosen]
   for f in concurrent.futures.as_completed(futures):f.result()
  manifest(blocks)
if __name__=='__main__':main()
