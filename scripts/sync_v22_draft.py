#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Refresh v2.2 staging documents from generation/review evidence; never publish main files."""
import json,hashlib,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1];P=R/'production/intro-cg-v2/project';D=R/'production/intro-cg-v2/delivery/oiioii-handoff'
def read(p,default):return json.loads(p.read_text()) if p.exists() else default
def write(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
archive=P/'versions/v2.1-before-reference-expansion-20261030'
archive.mkdir(parents=True,exist_ok=True)
files=['director-script.md','storyboard.json','asset-breakdown.json','asset-breakdown.md','seedance-shot-prompts.json','seedance-shot-prompts.md','production-progress.md','image-prompts-shot-starts-v2.1.json']
for n in files:
 if not (archive/n).exists():shutil.copy2(P/n,archive/n)
if not (archive/'snapshot-manifest.json').exists():write(archive/'snapshot-manifest.json',{'version':'2.1','files':{n:hashlib.sha256((archive/n).read_bytes()).hexdigest() for n in files}})
plan=read(P/'reference-expansion-v2.2.json',{});specs={a['id']:a for a in plan['assets']}
gen={e['id']:e for e in read(D/'generations-v2.2.json',{}).get('entries',[])}
reviewdoc=read(D/'review-v2.2.json',read(P/'review-v2.2.json',{}))
reviewlist=reviewdoc.get('entries',reviewdoc.get('assets',[])) if isinstance(reviewdoc,dict) else reviewdoc
reviews={}
if isinstance(reviewlist,list):reviews={r.get('id',r.get('asset_id')):r for r in reviewlist}
elif isinstance(reviewlist,dict):reviews=reviewlist
# Review schemas can differ; only an explicit independent PASS qualifies.
def reviewed(id,shot_id=None):
 r=reviews.get(id,{})
 if isinstance(r,dict) and shot_id:
  for scope in r.get('role_specific_approvals',[]):
   if scope.get('shot_id')==shot_id and scope.get('status')=='pass':return True
 if isinstance(r,str):return r.lower() in ['pass','static_visual_review_passed']
 return any(str(r.get(k,'')).lower() in ['pass','passed','static_visual_review_passed'] for k in ['verdict','status','review_status'])
def roles_line(refs):return '参考图分工：'+''.join(f'第{r["order"]}张为{r["role"]}。' for r in refs)+'第一张是唯一主空间；其他图只锁指定人物/载具/物件，不继承背景、天气、镜位或文字，不拼贴画面。'
shot_text_fixes={'V2S15':{'与P_MASTER一致':'与第一张X_PARADE_AXIS_MASTER一致','P_FINALE可用P_MASTER同景延展或复用，不必独立生图。':'V2S15复用第一张X_PARADE_AXIS_MASTER的同一A轴场景，不使用旧P_MASTER作为当前首图。'},'V2S16':{'舰队后侧低空广角':'舰队前侧斜角低空广角'},'V2S17':{'水下海形Iron轮廓透见':'海形Iron低伏水线、机械腿部分浸水，不使用剖面或透明海水'},'V2S27':{'握紧试验椅扶手':'握紧黑色控制柄','手部与扶手接触':'手部与黑色控制柄接触','中景真实扶手':'中景黑色控制柄','扶手皮革绷紧':'手掌握柄摩擦'}}
def fix_text(value,shot_id):
 if isinstance(value,str):
  for a,b in {'人手握紧扶手的皮革声':'人手握紧黑色控制柄的摩擦声','手握紧扶手':'手握紧黑色控制柄','成人手握扶手':'成人手握紧黑色控制柄'}.items():value=value.replace(a,b)
  for a,b in shot_text_fixes.get(shot_id,{}).items():value=value.replace(a,b)
  return value
 if isinstance(value,list):return [fix_text(x,shot_id) for x in value]
 if isinstance(value,dict):return {k:fix_text(v,shot_id) for k,v in value.items()}
 return value
base=read(archive/'seedance-shot-prompts.json',{});drafts={s['shot_id']:s for s in plan['shot_reference_drafts']}
for s in base['shots']:
 if s['id'] not in drafts:continue
 z=drafts[s['id']];refs=json.loads(json.dumps(z['references']))
 if s['id']=='V2S22':refs=[r for r in refs if r['asset_id'] in ['B_EVAC_CARGO_START','X_ALLIED_ESCORT_ID']]
 if s['id']=='V2S25':refs=[r for r in refs if r['asset_id'] in ['LAB_BURNT_DOCUMENT_START','X_SOVIET_INVESTIGATOR']]
 for i,r in enumerate(refs):
  r['order']=i+1
  if s['id']=='V2S25' and r['asset_id']=='X_SOVIET_INVESTIGATOR':r['role']='仅黑色手套材质与指部结构；绝不引用全身、面孔、头盔、武器或其背景'
  if s['id']=='V2S22' and r['asset_id']=='X_ALLIED_ESCORT_ID':r['role']='仅同一艘舰的货舱开口、舰尾和起重机身份；不复制海面背景，也不改变第一张舱内镜位'
  if r['asset_id'] in specs or r['asset_id']=='E_PROFIT_V3':
   e=gen.get(r['asset_id'],{});actual=e.get('path',r.get('path'));exists=bool(actual and Path(actual).is_file())
   r['path']=actual if exists else specs.get(r['asset_id'],{}).get('target_path',r['path']);r['exists']=exists
   r['review_status']='static_visual_review_passed' if reviewed(r['asset_id'],s['id']) else 'pending_independent_static_review' if exists else 'not_generated'
   r['status']='existing_visual_reference' if reviewed(r['asset_id'],s['id']) and exists else 'generated_pending_visual_review' if exists else 'planned_not_generated'
 s['reference_images']=refs;s['prompt_zh']='\n'.join(roles_line(refs) if x.startswith('参考图分工：') else x for x in z['prompt_zh_draft'].splitlines())
 s['missing_asset_ids']=[r['asset_id'] for r in refs if not r.get('exists')]
 for ref in refs:
  rev=reviews.get(ref['asset_id'],{})
  if isinstance(rev,dict) and rev.get('status')=='fail':
   ref['global_review_status']='static_visual_review_failed'
   ref['review_status']='static_visual_review_failed'
   ref['status']='revision_required'
  if isinstance(rev,dict) and rev.get('use_constraints'):
   s['prompt_zh']+='\n独立静帧审核使用限制（'+ref['asset_id']+'）：'+rev['use_constraints']
  if isinstance(rev,dict):
   for scope in rev.get('role_specific_approvals',[]):
    if scope.get('shot_id')==s['id'] and scope.get('status')=='pass':
     ref['role_specific_approval']=scope
     ref['global_review_status']='static_visual_review_failed' if rev.get('status')=='fail' else rev.get('status')
     ref['review_status']='role_specific_static_visual_review_passed'
     ref['status']='existing_visual_reference_restricted_role'
     s['prompt_zh']+='\n仅本镜受限用途许可：'+scope.get('role','')+'；'+scope.get('evidence','')
 pending=[r['asset_id'] for r in refs if (r['asset_id'] in specs or r['asset_id']=='E_PROFIT_V3') and not reviewed(r['asset_id'],s['id'])]
 s['pending_review_asset_ids']=pending;s['status']='v22_draft_missing_reference' if s['missing_asset_ids'] else 'v22_draft_pending_static_review' if pending else 'planned_reference_files_exist_not_motion_verified'
 s['opening_state_note']='v2.2以第一张'+refs[0]['asset_id']+'为唯一主空间和起态；其余参考仅限各自role。动作仍待视频验证。'
 s['review_note']='新增参考未全部通过独立静帧审核，不能直接提交。' if pending or s['missing_asset_ids'] else '新增参考静帧通过；视频动作与跨镜连续性尚未验证。'
 s['ready_for_submission']=False;s['uploaded']=False;s['submitted']=False
 if s['id']=='V2S25':s['prompt_zh']+='\n第二张全身身份图仅取手套局部一致性，不在本镜生成脸、躯干、头盔或枪械。'
 s.update(fix_text(s,s['id']))
base.update(version='2.2-reference-expansion-draft',status='draft_not_current_waiting_visual_review',based_on='versions/v2.1-before-reference-expansion-20261030',reference_expansion_plan='reference-expansion-v2.2.json')
base['referenceSemantics']['people']='三位主角锁定各自单人source原图；匿名成年配角使用独立审核身份图。人物辅助图只锁服装、脸或指定手部，不继承背景，不往试验耗材特写塞主角脸；无三视图或多人拼版。'
write(P/'seedance-shot-prompts-v2.2-draft.json',base)
md=['# Seedance 32镜提示词 v2.2 扩充草稿','本稿尚未替换现行v2.1；按实际下载扩展名同步，独立静帧PASS与文件存在分开记录。32镜180秒，最多5参考，不提交视频。']
for s in base['shots']:
 md+=['',f'## {s["id"]}｜{s["title"]}',f'剪辑{s["cut_duration_seconds"]}秒；生成{s["generation_duration_seconds"]}秒；{s["status"]}。']
 for r in s.get('reference_images',[]):md.append(f'- 第{r["order"]}张 `{r["asset_id"]}`：{r["role"]}；`{r["path"]}`；{r.get("review_status",r.get("status","existing"))}')
 if s.get('prompt_zh'):md+=['','```text',s['prompt_zh'],'```']
 else:md.append('原片复用或后期镜，无视频生成提示词。')
 md.append('后期旁白：'+s.get('audio',{}).get('voiceover_post',s.get('voiceover_post','')))
(P/'seedance-shot-prompts-v2.2-draft.md').write_text('\n'.join(md)+'\n')
vo=[]
for s in base['shots']:
 a=s.get('audio',{});vo.append({'shot_id':s['id'],'start_seconds':s['edit_start'],'duration_seconds':s['cut_duration_seconds'],'voiceover':a.get('voiceover_post',s.get('voiceover_post','')),'radio_proposal':a.get('radio_post_proposal',{}),'title':s['title']})
write(P/'voiceover-v2.2-snapshot.json',{'version':'2.2-draft','source':'v2.1 exact narration preserved','duration_seconds':180,'shots':vo})
(P/'voiceover-v2.2-snapshot.txt').write_text('\n'.join(f'[{s["shot_id"]} {s["start_seconds"]}s—{s["start_seconds"]+s["duration_seconds"]}s] {s["voiceover"]}' for s in vo)+'\n')
director=(archive/'director-script.md').read_text().replace('导演剧本 v2.1','导演剧本 v2.2 扩充草稿',1)
director+='\n\n## v2.2逐镜参考扩充（本节覆盖上文旧资产分工，待静帧审核后接入）\n\n第一张为唯一完整场景，其他图只约束指定身份/道具；不改变剧情、旁白或时长。\n\n| 镜头 | 秒数 | 有序参考 | 状态 |\n|---|---:|---|---|\n'
for s in base['shots']:director+=f'| {s["id"]} | {s["cut_duration_seconds"]} | '+', '.join(r['asset_id'] for r in s.get('reference_images',[]))+f' | {s["status"]} |\n'
(P/'director-script-v2.2-draft.md').write_text(director)
assert len(base['shots'])==32 and sum(s['cut_duration_seconds'] for s in base['shots'])==180
assert all(len(s.get('reference_images',[]))<=5 for s in base['shots'])
print(json.dumps({'staged_shots':32,'downloaded':len([e for e in gen.values() if e.get('path') and Path(e['path']).is_file()]),'reviewed_pass':sum(reviewed(k) for k in specs),'main_files_modified':False}))
# Stage coherent storyboard + asset inventory; the production names stay v2.1 until explicit promotion.
story=read(archive/'storyboard.json',{});story['version']='2.2-reference-expansion-draft';story['status']='draft_waiting_reference_review';byshot={s['id']:s for s in base['shots']}
for shot in story['shots']:
 s=byshot[shot['id']]
 if shot['id'] in drafts:
  shot['asset_ids']=[r['asset_id'] for r in s['reference_images']];shot['opening_state_note']=s['opening_state_note'];shot['asset_review_note']=s['review_note']
  shot['generation_plan']['submit']=False
 shot.update(fix_text(shot,shot['id']))
story['reference_expansion_plan']='reference-expansion-v2.2.json';story['video_submitted']=False
for x in specs.values():
 e=gen.get(x['id'],{});path=e.get('path',x['target_path']);exists=Path(path).is_file()
 story['image_plan']['assets'].append({'id':x['id'],'title':x['role'],'status':'existing_visual_reference' if exists and reviewed(x['id']) else 'generated_pending_visual_review' if exists else 'planned_not_generated','used_by':x['used_by_shots'],'reference_or_requirement':x['role'],'path':path,'review_status':'static_visual_review_passed' if reviewed(x['id']) else 'pending_independent_static_review' if exists else 'not_generated'})
for row in story['image_plan']['assets']:
 rev=reviews.get(row['id'],{})
 if isinstance(rev,dict) and rev.get('status')=='fail':
  row['status']='static_visual_review_failed';row['review_status']='static_visual_review_failed';row['role_specific_approvals']=rev.get('role_specific_approvals',[])
profit=R/'production/intro-cg-v2/assets/scenes/e-profit-v3.png'
if profit.is_file():story['image_plan']['assets'].append({'id':'E_PROFIT_V3','title':'军工悬印主场景v3','path':str(profit),'used_by':['V2S28'],'status':'existing_visual_reference' if reviewed('E_PROFIT_V3') else 'generated_pending_visual_review','review_status':'static_visual_review_passed' if reviewed('E_PROFIT_V3') else 'pending_independent_static_review'})
active_usage={}
for shot in base['shots']:
 for ref in shot.get('reference_images',[]):active_usage.setdefault(ref['asset_id'],[]).append(shot['id'])
for row in story['image_plan']['assets']:
 row['used_by']=active_usage.get(row['id'],[])
story['image_plan']['reference_expansion_v22']={'original_purposes':24,'repair_versions':len(specs)-24,'new_asset_specs':len(specs),'review_ledger':str(D/'review-v2.2.json'),'motion_review_complete':False}
story=fix_text(story,None)
write(P/'storyboard-v2.2-draft.json',story);sh=hashlib.sha256((P/'storyboard-v2.2-draft.json').read_bytes()).hexdigest()
base['storyboardPath']=str(P/'storyboard-v2.2-draft.json');base['storyboardSha256']=sh;write(P/'seedance-shot-prompts-v2.2-draft.json',base)
inv=read(archive/'asset-breakdown.json',{});inv['version']='2.2-reference-expansion-draft';inv['storyboardPath']=str(P/'storyboard-v2.2-draft.json');inv['storyboardSha256']=sh
for x in specs.values():
 e=gen.get(x['id'],{});path=e.get('path',x['target_path']);exists=Path(path).is_file();passed=exists and reviewed(x['id'])
 inv['assets'].append({'id':x['id'],'category':x['category'],'path':path,'exists':exists,'status':'existing_visual_reference' if passed else 'generated_pending_visual_review' if exists else 'planned_not_generated','review_status':'static_visual_review_passed' if passed else 'pending_independent_static_review' if exists else 'not_generated','role':x['role'],'used_by_shots':x['used_by_shots'],'source':'oiioii_cli_user_authorized_fallback','not_final_canon':True,'prompt_source':'reference-expansion-v2.2.json','generation_task_id':e.get('task_id'),'resource_uri':e.get('resource_uri'),'sha256':e.get('sha256'),'review_evidence':reviews.get(x['id'])})
# v3 reuse must retain its own review and never inherit the failed v2 verdict.
profit=R/'production/intro-cg-v2/assets/scenes/e-profit-v3.png'
if profit.is_file():inv['assets'].append({'id':'E_PROFIT_V3','category':'scene_reuse','path':str(profit),'exists':True,'status':'existing_visual_reference' if reviewed('E_PROFIT_V3') else 'generated_pending_visual_review','review_status':'static_visual_review_passed' if reviewed('E_PROFIT_V3') else 'pending_independent_static_review','role':'军工悬印主场景v3','used_by_shots':['V2S28'],'not_final_canon':True})
for shot in inv['shots']:
 s=byshot[shot['shot_id']]
 if shot['shot_id'] in drafts:shot.update(asset_ids=[r['asset_id'] for r in s['reference_images']],storyboard_asset_ids=[r['asset_id'] for r in s['reference_images']],references=s['reference_images'],scene_reference=s['reference_images'][0]['asset_id'],missing_asset_ids=s['missing_asset_ids'],opening_state_note=s['opening_state_note'],review_note=s['review_note'])
inv['counts'].update(totalAssets=len(inv['assets']),existing=sum(a.get('exists',False) for a in inv['assets']),missing=sum(not a.get('exists',False) for a in inv['assets']),referenceExpansionAssets=len(specs),referenceFilesMaximumPerShot=max(len(s.get('reference_images',[])) for s in base['shots']))
from collections import Counter
inv['counts']['byCategory']=dict(Counter(a['category'] for a in inv['assets']))
inv['sceneCount']=sum(a['category'].startswith('scene_') for a in inv['assets'])
inv['existingSceneReuseCount']=sum(a['category']=='scene_reuse' and a.get('exists',False) for a in inv['assets'])
inv['imageGenerationTruth']=f'v2.1历史库存48项，v2.2增加{len(specs)}张扩充/修复图并登记复用E_PROFIT_V3，共{len(inv["assets"])}项；实际存在数与审核数分别见counts和逐图review_status。失败旧版保留追溯。新图通过只表示静帧，不表示视频动作已验收；图片参考上传与视频上传分开记录。'
inv['imageGenerationV22']={'provider':'oiioii-cli','model_id':59,'generation_ledger':str(D/'generations-v2.2.json'),'review_ledger':str(D/'review-v2.2.json'),'source_history':'imageGenerationFallbackThisRound保留原v2.1烧损资料7积分来源，未覆盖。'}
for row in inv['assets']:
 row['used_by_shots']=active_usage.get(row['id'],[])
 rev=reviews.get(row['id'],{})
 if isinstance(rev,dict) and rev.get('status')=='fail':
  row['status']='static_visual_review_failed';row['review_status']='static_visual_review_failed';row['role_specific_approvals']=rev.get('role_specific_approvals',[])
write(P/'asset-breakdown-v2.2-draft.json',inv)
lines=['# v2.2资产清单草稿','本表为准备稿，文件存在不代表审核通过，未替换现行清单。','', '| ID | 用途 | 现行镜头 | 状态 | 文件 |','|---|---|---|---|---|']
for a in inv['assets']:lines.append(f'| {a["id"]} | {a.get("role","")} | {", ".join(a.get("used_by_shots",[])) or "未被现行镜头使用"} | {a.get("review_status",a.get("status",""))} | {a["path"]} |')
(P/'asset-breakdown-v2.2-draft.md').write_text('\n'.join(lines)+'\n')
progress={'version':'2.2-draft','planned_new_assets':len(specs),'downloaded_new_assets':sum(bool(e.get('path') and Path(e['path']).is_file()) for e in gen.values()),'independently_passed_new_assets':sum(reviewed(k) for k in specs),'video_submitted':False,'storyboard_sha256':sh,'next':'Wait for completed generation and independent review before promoting v2.2 main files.'}
write(P/'production-progress-v2.2-draft.json',progress)
# Rewrite current director asset table and per-shot references, rather than leaving contradictory old bindings.
import re
f=P/'director-script-v2.2-draft.md';text=f.read_text()
table='## v2.2 场景、身份与起态资产\n\n以下仅列本轮扩充；完整库存见asset-breakdown-v2.2-draft.json。现行首图以各镜有序参考的第一张为准。旧P_MASTER、E_PROFIT和B_BREAK均已被v2.2逐镜引用覆盖，不作为对应镜头现行首图。失败行仅作追溯，旧苏舰只例外保留V2S19炮塔局部受限许可；仅文件存在不代表审核通过。\n\n| ID | 用途 | 对应镜头 | 状态 |\n|---|---|---|---|\n'
for a in inv['assets']:
 if a['id'] in specs or a['id']=='E_PROFIT_V3':table+=f'| {a["id"]} | {a.get("role","")} | '+', '.join(a.get('used_by_shots',[]))+f' | {a.get("review_status",a.get("status",""))} |\n'
text=re.sub(r'## 最少新增关键场景与复用\n.*?(?=## 逐镜拍摄正文)',table+'\n',text,flags=re.S)
for s in base['shots']:
 pattern=r'(### '+re.escape(s['id'])+r'｜.*?)(?=\n### V2S|\n## |\Z)'
 m=re.search(pattern,text,re.S)
 if not m:continue
 section=m.group(1);assetline='**参考资产**：'+('、'.join('`'+r['asset_id']+'`' for r in s.get('reference_images',[])) or '原作素材／后期')+'。'
 section=re.sub(r'\*\*参考资产\*\*：[^\n]*',assetline,section)
 if s['id'] in drafts:section+='\n**v2.2起态与参考约束**：'+s['opening_state_note']+'\n'
 section=fix_text(section,s['id'])
 text=text[:m.start()]+section+text[m.end():]
f.write_text(fix_text(text,None))
print('Director reference table and per-shot bindings refreshed; source voiceover untouched')
