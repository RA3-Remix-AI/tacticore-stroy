#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Resumable oiioii storyboard runner. --prepare uploads/dry-runs; --submit bills once; --poll retrieves.
No automatic generation retry. Formal documents and review receipts are read-only.
"""
import argparse, concurrent.futures, datetime, fcntl, hashlib, json, os, re, shutil, subprocess, threading, time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
B=ROOT/'production/intro-cg-v2'; PROJECT=B/'project'; RUNTIME=B/'video-v2.3.2'
WORKSPACE='1208b938-26a8-4843-8e39-3f06e320f034'
CLI=shutil.which('oiioii') or str(Path.home()/'.local/bin/oiioii')
LOCK=threading.RLock()

def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p): return json.loads(Path(p).read_text())
def save(p,d):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_name(p.name+'.tmp');tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,p)
def fingerprint(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()

def cli(args, timeout=90):
    command=[CLI,'--workspace',WORKSPACE,'--json']+list(map(str,args))
    try:
        r=subprocess.run(command,capture_output=True,text=True,timeout=timeout)
        try:out=json.loads(r.stdout)
        except ValueError:out={'ok':False,'error':{'code':'INVALID_CLI_JSON','message':r.stdout[:500]}}
        return {'at':now(),'exit_code':r.returncode,'response':out}
    except subprocess.TimeoutExpired:
        return {'at':now(),'exit_code':124,'response':{'ok':False,'error':{'code':'LOCAL_TIMEOUT','message':'CLI timed out; generation outcome may be ambiguous'}}}

def okay(r):return r['exit_code']==0 and r['response'].get('ok') is True

def shot_file(s):return RUNTIME/'shots'/(s['id']+'.json')
def log(s,d):
    d['updated_at']=now();save(shot_file(s),d)
    print(json.dumps({'shot':s['id'],'status':d.get('status'),'task_id':d.get('task_id')},ensure_ascii=False),flush=True)

def immutable():
    manifest=read(PROJECT/'v2.3.2-integration-manifest.json')
    files={n:sha(PROJECT/n) for n in manifest['files']}
    assert files==manifest['files'],'Formal file changed after independent review'
    for n in ['verification-v2.3.2.json','v2.3.2-integration-manifest.json']:files[n]=sha(PROJECT/n)
    auth={'scope':'User explicitly authorized generating storyboard videos from formal v2.3.2 in this conversation; parent instructed runner preparation first. --submit is explicit execution by orchestrator.', 'workspace_id':WORKSPACE,'formal_files_sha256':files,'formal_prompt_sha256':sha(PROJECT/'seedance-shot-prompts.json'),'automatic_paid_retries':False,'max_command_concurrency':2}
    old=RUNTIME/'authorization-and-baseline.json'
    if old.exists():assert read(old)['formal_files_sha256']==files,'Baseline fingerprint changed; separate runtime required'
    else:save(old,dict(auth,recorded_at=now()))
    return files

def initial(s):
    signature=fingerprint({'shot':s,'workspace':WORKSPACE})
    p=shot_file(s)
    if p.exists():
        d=read(p);assert d['input_fingerprint']==signature,'Shot input changed; do not overwrite paid state'
    else:d={'shot_id':s['id'],'title':s['title'],'input_fingerprint':signature,'status':'unprepared','created_at':now(),'automatic_paid_retries':False}
    return d

def seed_uploads():
    p=RUNTIME/'uploads-by-sha256.json'
    cache=read(p) if p.exists() else {}
    # Only reuse documented, byte-bound uploads. Never infer identity from name.
    for e in read(B/'delivery/oiioii-handoff/upload-manifest.json')['entries']:
        local=Path(e.get('path','')); digest=e.get('sha256');data=e.get('data',{})
        uri=data.get('file_uri',data.get('uri',''))
        if digest and local.is_file() and sha(local)==digest and uri.startswith('hogi://image/'):
            cache.setdefault(digest,{'uri':uri,'source':'historical_hash_matched_upload','path':str(local),'sha256':digest})
    save(p,cache)
    return cache

def effective_reference(ref):
    assert sha(ref['path'])==ref['sha256'],'Formal reference bytes changed'
    mapping=RUNTIME/'input-adapters/reference-overrides.json'
    override=read(mapping).get('overrides',{}).get(ref['sha256']) if mapping.exists() else None
    if not override:return dict(ref),None
    assert override['original_sha256']==ref['sha256'] and override['original_path']==ref['path']
    assert override['asset_id']==ref['asset_id'] and override.get('pixel_preservation_verified') is True
    assert sha(override['path'])==override['sha256'],'Input adapter bytes changed'
    w,h=override['dimensions'];assert .4<=w/h<=2.5
    return dict(ref,path=override['path'],sha256=override['sha256']),override

def uploaded(ref,cache):
    ref,_=effective_reference(ref)
    digest=ref['sha256'];assert sha(ref['path'])==digest,'Reference bytes changed'
    with LOCK:
        if digest in cache:return cache[digest]['uri']
        r=cli(['upload','resource',ref['path']],timeout=360)
        save(RUNTIME/'uploads'/(digest+'.json'),r)
        if not okay(r):raise RuntimeError('Upload failed: '+ref['asset_id'])
        data=r['response'].get('data',{});uri=data.get('file_uri',data.get('uri',''))
        assert uri.startswith('hogi://image/'),'Upload did not return image URI'
        cache[digest]={'uri':uri,'sha256':digest,'path':ref['path'],'source':'upload_resource','at':now()}
        save(RUNTIME/'uploads-by-sha256.json',cache)
        return uri

def gen_args(s,uris):
    return ['video','generate','--model-id','52','--mode','omni2Video','--task-type','reference','--duration',str(s['generation_duration_seconds']),'--aspect-ratio','16:9','--resolution','720p','--prompt',s['prompt_zh'],'--image']+uris

def begin_manual_repair(s,d):
    assert s['id']=='V2S10','Only the diagnosed V10 aspect-ratio repair is supported'
    assert d.get('status')=='failed' and d.get('submission_started_at'),'Prior server failure required'
    assert d.get('attempt_number',1)==1,'One explicit aspect-ratio repair only; further attempts need investigation'
    previous=d.get('latest_poll',{}).get('response',{}).get('data',{}).get('task',{})
    assert previous.get('status')=='failed' and previous.get('backendTaskId')==d.get('task_id')
    assert previous.get('error',{}).get('code')=='GENAI_SEEDANCE25_REFERENCE_IMAGE_ASPECT_RATIO_OUT_OF_RANGE'
    archive=RUNTIME/'attempts'/s['id']/'attempt-001-failed.json'
    assert not archive.exists(),'Prior attempt already archived; investigate before replacing state'
    save(archive,d)
    replacement={'shot_id':s['id'],'title':s['title'],'input_fingerprint':d['input_fingerprint'],
                 'status':'unprepared','created_at':now(),'automatic_paid_retries':False,'attempt_number':2,
                 'prior_attempt_archive':str(archive),'prior_attempt_sha256':sha(archive),
                 'manual_repair_reason':'Explicit one-time technical canvas repair after confirmed aspect-ratio failure'}
    save(shot_file(s),replacement)
    return replacement

def prepare(s,cache,new_attempt=False):
    d=initial(s)
    if new_attempt:d=begin_manual_repair(s,d)
    if d.get('submission_started_at'):
        log(s,d);return
    refs=sorted(s['reference_images'],key=lambda r:r['order'])
    assert [r['order'] for r in refs]==list(range(1,len(refs)+1))
    uris=[uploaded(r,cache) for r in refs]
    d['references']=[]
    for r,u in zip(refs,uris):
        effective,adapter=effective_reference(r)
        item={'order':r['order'],'asset_id':r['asset_id'],'sha256':r['sha256'],'path':r['path'],'uri':u,'role':r['role'],
              'uploaded_sha256':effective['sha256'],'uploaded_path':effective['path']}
        if adapter:item['technical_input_adapter']=adapter;item['adapter_mapping_sha256']=sha(RUNTIME/'input-adapters/reference-overrides.json')
        d['references'].append(item)
    d['generation_args']=gen_args(s,uris)
    dry=cli(d['generation_args']+['--dry-run'])
    d['dry_run']=dry
    if okay(dry):
        result=dry['response'].get('data',{});resolved=result.get('resolved',{});a=resolved.get('arguments',{})
        assert result.get('valid') is True and resolved.get('model_id')==52
        assert a.get('imageUrl')==uris and a.get('prompt')==s['prompt_zh']
        assert (a.get('generateMode'),a.get('omni_reference_task_type'),a.get('resolution'),a.get('duration'),a.get('aspectRatio'))==('omni2Video','reference','720p',s['generation_duration_seconds'],'16:9')
    d['prepared_request_fingerprint']=fingerprint(d['generation_args'])
    d['status']='prepared' if okay(dry) else 'dry_run_failed'
    log(s,d)


def recover_ambiguous(s,d):
    listing=cli(['task','list','--limit','200']);save(RUNTIME/'recovery'/(s['id']+'-task-list.json'),listing)
    tasks=listing['response'].get('data',{}).get('tasks',[])
    uris=[r['uri'] for r in d.get('references',[])]
    matches=[]
    for t in tasks:
        a=t.get('inputArgs',{});p=t.get('pendingSubmission',{})
        prompt=a.get('prompt',p.get('prompt'))
        actual=[r.get('uri') for r in p.get('references',[]) if r.get('mediaType',r.get('media_type'))=='image']
        if t.get('workspaceId')==WORKSPACE and t.get('mediaType')=='video' and prompt==s['prompt_zh'] and actual==uris:
            matches.append(t)
    d['recovery_matches']=[{'local_task_id':t.get('id'),'task_id':t.get('backendTaskId'),'status':t.get('status')} for t in matches]
    if len(matches)==1:
        t=matches[0];d['local_task_id']=t.get('id');d['task_id']=t.get('backendTaskId')
        if d['task_id']:d['status']=t.get('status','queued')
    d['requires_manual_submission_recovery']=not bool(d.get('task_id'))
    log(s,d)
    return d


def submit(s):
    d=initial(s)
    if d.get('submission_started_at'):
        if d.get('status') in ['submitting','ambiguous_submission'] and not d.get('task_id'):recover_ambiguous(s,d)
        else:log(s,d)
        return
    assert d.get('status')=='prepared','Run --prepare first for '+s['id']
    assert okay(d['dry_run'])
    assert fingerprint(d['generation_args'])==d['prepared_request_fingerprint']
    for r in d['references']:
        assert sha(r['path'])==r['sha256']
        if r.get('technical_input_adapter'):
            assert sha(r['uploaded_path'])==r['uploaded_sha256']
            mapping=RUNTIME/'input-adapters/reference-overrides.json'
            assert sha(mapping)==r['adapter_mapping_sha256']
            review=read(RUNTIME/'input-adapters/independent-review.json')
            assert review.get('status')=='pass' and review.get('mapping_sha256')==sha(mapping),'Independent adapter pass required'
    # Write intent durably BEFORE invoking the billable CLI. A crash then blocks resubmit.
    d.update(status='submitting',submission_started_at=now());log(s,d)
    r=cli(d['generation_args'],timeout=120);d['submission']=r
    data=r['response'].get('data',{});task=data.get('task',{})
    d['task_id']=data.get('task_id') or task.get('task_id') or task.get('backendTaskId')
    d['local_task_id']=data.get('local_task_id') or task.get('local_task_id') or task.get('id')
    if okay(r) and d['task_id']:d['status']=data.get('status',task.get('status','queued'))
    else:d['status']='ambiguous_submission'
    log(s,d)
    if d['status']=='ambiguous_submission':recover_ambiguous(s,d)


def poll(s):
    d=initial(s)
    if d.get('submission_started_at') and not d.get('task_id'):d=recover_ambiguous(s,d)
    tid=d.get('task_id')
    if not tid:log(s,d);return
    r=cli(['task','status',tid]);d['latest_poll']=r
    if not okay(r):log(s,d);return
    task=r['response'].get('data',{}).get('task',{})
    d['status']=task.get('status',d.get('status'));d['progress']=task.get('progress')
    uris=task.get('resource_uris',task.get('resourceUris',task.get('output_uris',[])))
    d['output_uris']=uris
    if d['status']=='succeeded':
        if not uris:d['download_error']='Succeeded without output URIs; inspect task response'
        for i,u in enumerate(uris):
            assert u.startswith('hogi://video/'),'Unexpected nonvideo output'
            suffix='' if len(uris)==1 else '-'+str(i+1)
            out=RUNTIME/'outputs'/(s['id']+suffix+'.mp4');out.parent.mkdir(exist_ok=True)
            existing=d.get('downloads',{}).get(u,{})
            if not (out.is_file() and existing.get('sha256')==sha(out)):
                down=cli(['record','open',u,'--output',str(out),'--no-open'],timeout=360)
                d.setdefault('downloads',{})[u]={'response':down}
                if okay(down) and out.is_file():
                    d['downloads'][u].update(path=str(out),bytes=out.stat().st_size,sha256=sha(out))
                    try:
                        probe=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=width,height,codec_type','-of','json',str(out)],capture_output=True,text=True,timeout=30)
                        d['downloads'][u]['ffprobe']=json.loads(probe.stdout)
                    except (OSError,ValueError,subprocess.TimeoutExpired):pass
            cost=cli(['points','cost',u]);d.setdefault('costs',{})[u]=cost
    log(s,d)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    phase=parser.add_mutually_exclusive_group(required=True)
    for p in ['prepare','submit','poll']:phase.add_argument('--'+p,action='store_true')
    parser.add_argument('--shots',nargs='+');parser.add_argument('--new-attempt',action='store_true',help='Explicit one-time V10 canvas repair after confirmed server aspect-ratio failure; prepare only');parser.add_argument('--concurrency',type=int,default=2,choices=[1,2])
    args=parser.parse_args();
    if args.new_attempt:assert args.prepare and args.shots==['V2S10'],'--new-attempt requires --prepare --shots V2S10'
    RUNTIME.mkdir(parents=True,exist_ok=True)
    with (RUNTIME/'.runner.lock').open('w') as f:
        try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise SystemExit('Another runner owns the runtime lock; wait for it to finish')
        baseline=immutable();doc=read(PROJECT/'seedance-shot-prompts.json')
        allshots=[s for s in doc['shots'] if s['plan_type']=='generate_video']
        assert len(allshots)==28 and sum(s['generation_duration_seconds'] for s in allshots)==165
        wanted=set(args.shots or [s['id'] for s in allshots]);shots=[s for s in allshots if s['id'] in wanted]
        assert len(wanted)==len(shots),'Unknown or nongeneration shot requested'
        for s in shots:
            assert (s['model_id'],s['generate_mode'],s['task_type'],s['resolution'],s['aspect_ratio'])==(52,'omni2Video','reference','720p','16:9')
        cache=seed_uploads() if args.prepare else None
        fn=(lambda s:prepare(s,cache,args.new_attempt)) if args.prepare else submit if args.submit else poll
        errors=[]
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
            jobs={pool.submit(fn,s):s for s in shots}
            for job in concurrent.futures.as_completed(jobs):
                try:job.result()
                except Exception as e:errors.append({'shot':jobs[job]['id'],'error':str(e)})
        assert immutable()==baseline,'Formal files mutated during runner'
        states=[read(shot_file(s)) for s in allshots if shot_file(s).exists()]
        summary={'at':now(),'selected_shots':list(wanted),'runtime_shots':len(states),'statuses':{k:sum(d.get('status')==k for d in states) for k in sorted({d.get('status') for d in states})},'errors':errors,'generation_count_planned':28,'generation_seconds_planned':165,'estimated_points_historical':3630,'automatic_paid_retries':False}
        save(RUNTIME/'summary.json',summary);print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True)
        if errors:raise SystemExit(1)

if __name__=='__main__':main()
