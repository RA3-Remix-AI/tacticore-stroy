#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Explicit, independently reviewed, one-correction-per-shot video workflow.
Original shot state, video and charges remain unchanged in the parent runtime.
"""
import argparse,copy,fcntl,hashlib,importlib.util,json,shutil,sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1];B=ROOT/'production/intro-cg-v2';BASE=B/'video-v2.3.2'
spec=importlib.util.spec_from_file_location('generation_runner',ROOT/'scripts/generate_storyboard_v232.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def sha_text(t):return hashlib.sha256(t.encode()).hexdigest()
def revision(s,key):
    f=BASE/'quality-revisions'/(key+'.json');d=m.read(f)
    text=d.get('revised_prompt',d.get('prompt_zh'))
    assert isinstance(text,str) and text and text!=s['prompt_zh'],'A changed, explicit runtime prompt required'
    assert d['original_prompt_sha256']==sha_text(s['prompt_zh']),'Formal prompt differs from revision baseline'
    assert text[text.index('\n声音：'):]==s['prompt_zh'][s['prompt_zh'].index('\n声音：'):],'Original sound/post-audio tail must remain byte-exact'
    old=m.read(BASE/'shots'/(s['id']+'.json'));assert old['status']=='succeeded','Quality correction requires an existing succeeded original'
    original=[x for x in old.get('downloads',{}).values() if x.get('sha256')==d['first_video_sha256']]
    assert len(original)==1 and m.sha(original[0]['path'])==d['first_video_sha256'],'Revision must bind exact first video'
    if key=='V2S21-r2':
        assert d.get('mode')=='firstframe2Video' and d.get('reference_ids')==[s['reference_images'][0]['asset_id']]
        prior=m.read(BASE/'quality-corrections/V2S21/shots/V2S21.json')
        assert prior.get('status')=='succeeded' and any(x.get('sha256')==d.get('previous_correction_video_sha256') and m.sha(x['path'])==x['sha256'] for x in prior.get('downloads',{}).values()),'r2 must bind retained first quality-correction video'
        assert s['generation_duration_seconds']==6
    return f,d,text,old,original[0]

def prepare_firstframe(s,cache):
    d=m.initial(s)
    if d.get('submission_started_at'):m.log(s,d);return
    refs=s['reference_images'];assert len(refs)==1 and refs[0]['asset_id']=='D23_CROSSFIRE_START_R2'
    r=refs[0];uri=m.uploaded(r,cache)
    d['references']=[{'order':1,'asset_id':r['asset_id'],'sha256':r['sha256'],'path':r['path'],
                       'uploaded_sha256':r['sha256'],'uploaded_path':r['path'],'uri':uri,'role':'Complete scene used as explicit first frame'}]
    d['generation_args']=['video','generate','--model-id','52','--mode','firstframe2Video','--duration','6',
                          '--aspect-ratio','16:9','--resolution','720p','--prompt',s['prompt_zh'],'--image',uri]
    dry=m.cli(d['generation_args']+['--dry-run']);d['dry_run']=dry
    if m.okay(dry):
        data=dry['response']['data'];resolved=data['resolved'];a=resolved['arguments']
        assert data.get('valid') is True and resolved['model_id']==52 and a.get('generateMode')=='firstframe2Video'
        assert a.get('imageUrl')==[uri] and a.get('prompt')==s['prompt_zh']
        assert a.get('omni_reference_task_type') in [None,''] and '--task-type' not in d['generation_args']
        assert (a.get('duration'),a.get('resolution'),a.get('aspectRatio'))==(6,'720p','16:9')
    d['prepared_request_fingerprint']=m.fingerprint(d['generation_args']);d['status']='prepared' if m.okay(dry) else 'dry_run_failed'
    m.log(s,d)

def work(s,args):
    key=args.revision_key or s['id']
    f,d,text,old,video=revision(s,key);folder=BASE/'quality-corrections'/key;folder.mkdir(parents=True,exist_ok=True)
    m.RUNTIME=folder
    record={'shot_id':s['id'],'formal_prompt_sha256':sha_text(s['prompt_zh']),'runtime_prompt_sha256':sha_text(text),
            'revision_path':str(f),'revision_sha256':m.sha(f),'first_video_sha256':d['first_video_sha256'],
            'first_video_path':video['path'],'original_task_id':old['task_id'],'original_state_path':str(BASE/'shots'/(s['id']+'.json')),
            'reference_ids':[r['asset_id'] for r in s['reference_images']],
            'policy':'Exactly one explicitly prepared quality correction per shot. Original state/video/charge preserved. New output requires subsequent actual motion review; proposed selection is not an approval.'}
    if key=='V2S21-r2':
        record.update(revision_key=key,mode=d['mode'],reference_ids=d['reference_ids'],
                      previous_correction_video_sha256=d['previous_correction_video_sha256'],
                      policy='Explicitly authorized second V21 quality correction, isolated r2 directory; prior original and r1 artifacts preserved. No automatic retry or selection.')
    fingerprint=folder/'correction-input.json'
    if fingerprint.exists():assert m.read(fingerprint)==record,'Correction revision changed; refusing overwrite or second paid correction'
    else:m.save(fingerprint,record)
    corrected=copy.deepcopy(s);corrected['prompt_zh']=text
    if key=='V2S21-r2':
        corrected['reference_images']=[copy.deepcopy(s['reference_images'][0])]
        corrected['generate_mode']='firstframe2Video';corrected['task_type']=None
    if args.prepare:
        if s['id']=='V2S10':
            # Reuse the independently accepted technical canvases and their upload cache.
            # Quality correction must never regress to the original over-wide images.
            adapter_dir=folder/'input-adapters';adapter_dir.mkdir(exist_ok=True)
            for name in ['reference-overrides.json','independent-review.json']:
                source=BASE/'input-adapters'/name;target=adapter_dir/name
                if target.exists():assert m.sha(target)==m.sha(source),'Adapter evidence changed during correction'
                else:shutil.copy2(source,target)
        cache_path=folder/'uploads-by-sha256.json'
        if not cache_path.exists():m.save(cache_path,m.read(BASE/'uploads-by-sha256.json'))
        cache=m.seed_uploads()
        if key=='V2S21-r2':prepare_firstframe(corrected,cache)
        else:m.prepare(corrected,cache)
    if args.submit:
        review=m.read(folder/'independent-review.json')
        assert review.get('status')=='pass' and review.get('shot_id')==s['id'],'Independent correction review required'
        assert review.get('revision_sha256')==m.sha(f) and review.get('runtime_prompt_sha256')==sha_text(text),'Correction review must bind exact revised prompt/file'
        if key=='V2S21-r2':assert review.get('revision_key')==key and review.get('mode')=='firstframe2Video' and review.get('reference_ids')==d['reference_ids'],'r2 review must bind exact key, frame mode and single scene reference'
        m.submit(corrected)
    if args.poll:m.poll(corrected)
    state_path=folder/'shots'/(s['id']+'.json')
    state=m.read(state_path) if state_path.exists() else {}
    if state.get('status')=='succeeded' and state.get('downloads'):
        m.save(folder/'proposed-selection.json',{
            'shot_id':s['id'],'status':'new_correction_downloaded_pending_actual_motion_review',
            'excluded_first_draft':{'path':video['path'],'sha256':video['sha256'],'task_id':old['task_id'],'reason':d.get('reason',d.get('failed_constraints','Prior independent QA flagged visual failure'))},
            'candidate_downloads':state['downloads'],'candidate_task_id':state.get('task_id'),
            'automatic_final_selection':False,'first_draft_retained':True})
    print(json.dumps({'shot':s['id'],'correction_status':state.get('status'),'runtime':str(folder),'submitted':bool(state.get('submission_started_at'))},ensure_ascii=False),flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True)
    for phase in ['prepare','submit','poll']:g.add_argument('--'+phase,action='store_true')
    p.add_argument('--shots',nargs='+',required=True);p.add_argument('--revision-key',choices=['V2S21-r2']);args=p.parse_args()
    if args.revision_key:assert args.shots==['V2S21'],'V21-r2 is authorized for V21 only'
    assert len(set(args.shots))==len(args.shots) and len(args.shots)<=2,'At most two explicit correction shots per command'
    assert set(args.shots)<={'V2S10','V2S11','V2S21'},'Only independently diagnosed V10/V11/V21 quality corrections currently authorized'
    plan=m.read(B/'project/seedance-shot-prompts.json');shots={s['id']:s for s in plan['shots']}
    baseline={str(f):m.sha(f) for f in (B/'project').glob('*') if f.is_file()}
    with (BASE/'.runner.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise SystemExit('Primary/correction runner lock held; wait before proceeding')
        for sid in args.shots:work(shots[sid],args)
    assert baseline=={str(f):m.sha(f) for f in (B/'project').glob('*') if f.is_file()},'Formal files changed during correction command'

if __name__=='__main__':main()
