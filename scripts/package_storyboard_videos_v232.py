#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inspect downloaded storyboard clips and build a portable preview package.
Reads runtime/formal inputs only. Does not submit, poll, retry, upload, or alter videos.
--contact-sheets extracts six timed frames per downloaded clip for human inspection.
"""
import argparse, copy, datetime, hashlib, html, json, os, shutil, subprocess, tempfile, zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
B=ROOT/'production/intro-cg-v2'; RUNTIME=B/'video-v2.3.2'; PROJECT=B/'project'
FFPROBE=shutil.which('ffprobe') or '/opt/homebrew/bin/ffprobe'
FFMPEG=shutil.which('ffmpeg') or '/opt/homebrew/bin/ffmpeg'

def read(p):return json.loads(Path(p).read_text())
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def save(p,d):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_name(p.name+'.tmp')
    tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,p)
def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True,timeout=180)
    if r.returncode:raise RuntimeError(r.stderr[-1500:])
    return r.stdout

def probe(path):
    return json.loads(run([FFPROBE,'-v','error','-show_format','-show_streams','-of','json',str(path)]))

def sheet(path,duration,dst):
    times=[round(duration*(.05+.18*i),3) for i in range(6)]
    with tempfile.TemporaryDirectory(prefix='v232-contact-') as t:
        for i,seconds in enumerate(times):
            target=Path(t)/('frame-%02d.png'%i)
            run([FFMPEG,'-hide_banner','-loglevel','error','-y','-ss',str(seconds),'-i',str(path),'-map','0:v:0','-frames:v','1','-vf','scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2:color=0x141922',str(target)])
            if not target.is_file():raise RuntimeError('No decoded frame at '+str(seconds))
        run([FFMPEG,'-hide_banner','-loglevel','error','-y','-framerate','1','-start_number','0','-i',str(Path(t)/'frame-%02d.png'),'-vf','tile=3x2:padding=8:margin=8:color=0x141922','-frames:v','1','-q:v','2',str(dst)])
    return times

def inspect_clip(path,expected):
    p=probe(path);videos=[s for s in p['streams'] if s.get('codec_type')=='video'];audio=[s for s in p['streams'] if s.get('codec_type')=='audio']
    result={'ffprobe':p,'video_streams':[{k:s.get(k) for k in ['index','codec_name','width','height','r_frame_rate','avg_frame_rate','pix_fmt','duration','nb_frames']} for s in videos],
            'audio_streams':[{k:s.get(k) for k in ['index','codec_name','channels','channel_layout','sample_rate','duration']} for s in audio],
            'expected_generation_seconds':expected,'issues':[],'technical_status':'pass'}
    if not videos:
        result.update(technical_status='fail');result['issues'].append('No video stream');return result
    v=videos[0];duration=float(p.get('format',{}).get('duration') or v.get('duration') or 0)
    result['duration_seconds']=duration;result['duration_delta_seconds']=round(duration-expected,4)
    if duration<=0:result['technical_status']='fail';result['issues'].append('Missing or zero duration')
    elif abs(duration-expected)>.25:
        result['technical_status']='warning';result['issues'].append('Duration differs from requested duration by more than 0.25s; inspect/trim in editing')
    if (v.get('width'),v.get('height'))!=(1280,720):
        if result['technical_status']!='fail':result['technical_status']='warning'
        result['issues'].append('Dimensions differ from planned 1280x720')
    result['audio_track_count']=len(audio)
    return result

def apply_selection(shot,state,selection):
    """A selection never mutates primary runtime state; exact independent receipt is mandatory."""
    selected=selection.get('selections',{}).get(shot['id'])
    if not selected:return state,None
    result=copy.deepcopy(state)
    original=selected.get('excluded_original',{})
    if original:
        assert Path(original['path']).is_file() and sha(original['path'])==original['sha256']
        assert any(d.get('sha256')==original['sha256'] for d in state.get('downloads',{}).values()),'Excluded original must match actual primary download'
    if selected.get('status')!='approved':
        result['downloads']={};result['status']='quality_selection_'+selected.get('status','pending')
        return result,selected
    path=Path(selected['path']);digest=selected['sha256']
    assert path.is_file() and sha(path)==digest,'Selected video missing or bytes changed'
    evidence=selected['motion_review'];record=Path(evidence['record'])
    assert sha(record)==evidence['sha256'],'Selection review record changed'
    review=read(record)
    assert review.get('status')=='pass' and review.get('shot_id')==shot['id'] and review.get('video_sha256')==digest and review.get('reviewer'),'Exact independently reviewed artifact receipt required'
    assert digest!=original.get('sha256'),'Correction cannot silently select excluded original'
    result['downloads']={selected.get('uri','selected://'+shot['id']):{'path':str(path),'sha256':digest}}
    result['status']='succeeded_quality_corrected_independently_reviewed'
    result['task_id']=selected.get('task_id',state.get('task_id'))
    return result,selected

def build(args):
    destination=RUNTIME/'delivery';pack=destination/'package';pack.mkdir(parents=True,exist_ok=True)
    plan=read(PROJECT/'seedance-shot-prompts.json');assert plan['version']=='2.3.2'
    baseline_before={n:sha(PROJECT/n) for n in read(PROJECT/'v2.3.2-integration-manifest.json')['files']}
    selection_path=RUNTIME/'final-selection.json'
    selection=read(selection_path) if selection_path.exists() else {}
    rows=[];payload_files=set();seen_paths=set()
    for s in plan['shots']:
        if s['plan_type']!='generate_video':continue
        state_path=RUNTIME/'shots'/(s['id']+'.json');state=read(state_path) if state_path.exists() else {}
        state,selected=apply_selection(s,state,selection)
        row={'shot_id':s['id'],'title':s['title'],'generation_status':state.get('status','unprepared'),
             'edit_start_seconds':s['edit_start'],'cut_duration_seconds':s['cut_duration_seconds'],
             'expected_generation_seconds':s['generation_duration_seconds'],'task_id':state.get('task_id'),
             'execution_prompt_sha256':hashlib.sha256(s['prompt_zh'].encode()).hexdigest(),'clips':[]}
        if selected:row['artifact_selection']=selected
        for uri,download in state.get('downloads',{}).items():
            local=download.get('path');expected_hash=download.get('sha256')
            if not local or not expected_hash:continue
            local=Path(local)
            if not local.is_file():continue
            digest=sha(local)
            if digest!=expected_hash:raise RuntimeError('Runtime download hash changed: '+str(local))
            if str(local.resolve()) in seen_paths:raise RuntimeError('Duplicate downloaded path '+str(local))
            seen_paths.add(str(local.resolve()))
            clip={'source_uri':uri,'source_sha256':digest,'bytes':local.stat().st_size}
            rel=('finalvideos/' if selected and selected.get('status')=='approved' else 'videos/')+s['id']+('-'+str(len(row['clips'])+1) if row['clips'] else '')+'.mp4'
            target=pack/rel;target.parent.mkdir(exist_ok=True)
            if not target.exists() or sha(target)!=digest:shutil.copy2(local,target)
            if sha(target)!=digest or sha(local)!=digest:raise RuntimeError('Clip changed while packaging')
            payload_files.add(rel);clip['package_path']=rel
            try:clip.update(inspect_clip(target,s['generation_duration_seconds']))
            except (RuntimeError,ValueError,subprocess.TimeoutExpired) as e:clip.update(technical_status='fail',issues=[str(e)])
            if args.contact_sheets and clip.get('duration_seconds',0)>0:
                image='contact-sheets/'+Path(rel).stem+'.jpg';out=pack/image;out.parent.mkdir(exist_ok=True)
                try:
                    timestamps=sheet(target,clip['duration_seconds'],out)
                    clip.update(contact_sheet=image,contact_sheet_timestamps_seconds=timestamps);payload_files.add(image)
                except (RuntimeError,subprocess.TimeoutExpired) as e:
                    clip['contact_sheet_error']=str(e)
                    if clip['technical_status']=='pass':clip['technical_status']='warning'
            row['clips'].append(clip)
        rows.append(row)
    clips=[c for r in rows for c in r['clips']]
    downloaded=[r['shot_id'] for r in rows if r['clips']];pending=[r['shot_id'] for r in rows if not r['clips']]
    # Bundle existing evidence as records; these reports retain original hashes/paths.
    evidence=[]
    candidates=list(RUNTIME.glob('motion-review*.json'))+[RUNTIME/'cost-report.json',selection_path]
    for selected in selection.get('selections',{}).values():
        if selected.get('motion_review',{}).get('record'):candidates.append(Path(selected['motion_review']['record']))
    for sub in ['input-adapters','attempts','quality-revisions','quality-corrections']:
        candidates.extend((RUNTIME/sub).rglob('*.json'))
    for source in sorted(set(candidates)):
        if not source.is_file():continue
        rel='records/'+str(source.relative_to(RUNTIME));dest=pack/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(source,dest);payload_files.add(rel)
        evidence.append({'package_path':rel,'sha256':sha(dest)})
    report={'version':'2.3.2','created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'scope':'Downloaded storyboard clips: metadata checks and optional six-frame samples only. No motion, identity, continuity, or audio-content approval is implied.',
            'planned_shots':28,'planned_generation_seconds':165,'planned_final_edit_seconds':180,
            'downloaded_shots':len(downloaded),'downloaded_clips':len(clips),'pending_shots':pending,
            'complete':not pending,'selection_sha256':sha(selection_path) if selection_path.exists() else None,'duration_seconds_total':round(sum(c.get('duration_seconds',0) for c in clips),4),
            'technical_counts':{status:sum(c['technical_status']==status for c in clips) for status in ['pass','warning','fail']},
            'audio_track_counts':{str(n):sum(c.get('audio_track_count')==n for c in clips) for n in sorted({c.get('audio_track_count',0) for c in clips})},
            'formal_files_sha256':baseline_before,'evidence_records':evidence,'shots':rows}
    save(pack/'technical-report.json',report);payload_files.add('technical-report.json')
    esc=lambda t:html.escape(str(t))
    page=['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>v2.3.2 分镜视频</title><style>body{margin:0;background:#141922;color:#eef2f8;font:16px/1.65 system-ui}main{max-width:1280px;margin:auto;padding:28px}section{border-top:1px solid #344050;padding:20px 0 32px}video,img{display:block;width:100%;background:#202936;border-radius:8px;margin:12px 0}a{color:#a6d0ff}small,p{color:#bdc7d5}.badge{padding:3px 9px;border:1px solid #53647a;border-radius:5px}</style><main><h1>v2.3.2 · 分镜视频</h1>',
          '<p>已下载 '+str(len(downloaded))+'/28 镜，共 '+str(report['duration_seconds_total'])+' 秒素材。待下载 '+str(len(pending))+' 镜。镜头按原剪辑顺序排列；这是分镜素材交付，未合成为180秒最终CG。</p>',
          '<p>本页只展示技术元数据与可选六帧抽样，不代表动作、造型、跨镜连续性或声音内容已经审核通过。视频内原生音轨不等于后期配音、无线电或配乐分轨。<a href="technical-report.json">技术报告</a></p>']
    if evidence:
        page.append('<details><summary>审核、费用与技术适配记录</summary><ul>')
        for e in evidence:page.append('<li><a href="'+esc(e['package_path'])+'">'+esc(e['package_path'])+'</a></li>')
        page.append('</ul></details><p>记录含首稿的问题与局部抽样结论；不表示全部镜头动作或声音已通过最终验收。已标记问题镜头须以逐镜后续复核与选片记录为准。</p>')
    for r in rows:
        page.append('<section><h2>'+esc(r['shot_id'])+' · '+esc(r['title'])+'</h2><p>剪辑 '+esc(r['edit_start_seconds'])+'s起 / 保留 '+esc(r['cut_duration_seconds'])+'s；计划生成 '+esc(r['expected_generation_seconds'])+'s。状态：'+esc(r['generation_status'])+'</p>')
        if r.get('artifact_selection'):page.append('<p>选片状态：'+esc(r['artifact_selection'].get('status','pending'))+'。原首稿保留在制作记录中；本预览与ZIP只包含本行明确选定的成片。</p>')
        if not r['clips']:page.append('<p>尚无已下载素材。</p>')
        for c in r['clips']:
            streams=c.get('video_streams',[{}]);v=streams[0] if streams else {}
            page.append('<p><span class="badge">技术检查 '+esc(c['technical_status'])+'</span> '+esc(c.get('duration_seconds','未知'))+'s · '+esc(v.get('width','?'))+'×'+esc(v.get('height','?'))+' · '+esc(v.get('avg_frame_rate','?'))+' fps · '+esc(c.get('audio_track_count',0))+' 条音轨 · <a href="'+esc(c['package_path'])+'">下载原视频</a></p><video controls preload="metadata" src="'+esc(c['package_path'])+'"></video>')
            for issue in c.get('issues',[]):page.append('<p>'+esc(issue)+'</p>')
            if c.get('contact_sheet'):
                page.append('<img loading="lazy" src="'+esc(c['contact_sheet'])+'" alt="六帧时间抽样"><small>从左至右、从上至下：'+esc(' / '.join(str(x)+'s' for x in c['contact_sheet_timestamps_seconds']))+'。抽样不能替代完整播放审查。</small>')
        page.append('</section>')
    page.append('</main></html>');(pack/'index.html').write_text('\n'.join(page));payload_files.add('index.html')
    (pack/'README.txt').write_text('v2.3.2 分镜视频素材\n\n打开index.html按镜头预览；videos/是下载原视频，未转码修改；contact-sheets/是可选六帧时间抽样；technical-report.json含时长、尺寸、帧率、音轨、SHA及待完成镜头。\n\n元数据检查和抽帧不代表动作、造型、时序、跨镜连续性或音频内容已通过人工验收。原生音轨不是独立配音/无线电/配乐分轨。本包未配音、未合成最终180秒CG。后期仍需选片与剪辑、旁白/无线电录制、音效与配乐分轨、字幕及整片连续性检查。\n\nfinal-selection.json若存在，只有精确视频SHA和独立审查回执匹配的approved修订才会进入finalvideos/；pending/fail修订镜不交付旧失败首稿。原首稿只保留排除记录，不混入最终ZIP。\n\nrecords/包含生成时已存在的抽样审图、费用、技术输入适配、失败尝试及局部修订记录。记录可能包含首稿失败或待审结论，不能将有审核记录解读为全部动作通过。\n\n若报告complete=false，本包是阶段交付，仅含当前已下载镜头。待完成镜头见technical-report.json。\n');payload_files.add('README.txt')
    file_hashes={n:sha(pack/n) for n in sorted(payload_files)}
    save(pack/'files-sha256.json',file_hashes);payload_files.add('files-sha256.json')
    result={'report':str(pack/'technical-report.json'),'preview':str(pack/'index.html'),'downloaded_shots':len(downloaded),'pending_shots':len(pending),'technical_counts':report['technical_counts']}
    if args.zip and clips:
        archive=destination/'intro-cg-v2.3.2-storyboard-videos.zip';tmp=archive.with_suffix('.zip.tmp')
        with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
            for n in sorted(payload_files):z.write(pack/n,n)
        with zipfile.ZipFile(tmp) as z:
            bad=z.testzip()
            if bad:raise RuntimeError('ZIP CRC failure '+bad)
        os.replace(tmp,archive);result.update(zip=str(archive),zip_bytes=archive.stat().st_size,zip_sha256=sha(archive))
    assert baseline_before=={n:sha(PROJECT/n) for n in baseline_before},'Formal files changed during packaging'
    save(destination/'latest-delivery.json',result);print(json.dumps(result,ensure_ascii=False,indent=2))
    if args.require_complete and pending:raise SystemExit('Not all 28 shots have downloaded clips')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--contact-sheets',action='store_true');p.add_argument('--zip',action='store_true');p.add_argument('--require-complete',action='store_true');build(p.parse_args())
