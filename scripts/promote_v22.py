#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate v2.2 staging, optionally promote with --apply after independent reviews."""
import argparse, hashlib, json, subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]; P=R/'production/intro-cg-v2/project'
parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
subprocess.run(['python3',str(R/'scripts/sync_v22_draft.py')],check=True)
def read(name):return json.loads((P/name).read_text())
def dump(data):return json.dumps(data,ensure_ascii=False,indent=2)+'\n'
video=read('seedance-shot-prompts-v2.2-draft.json');story=read('storyboard-v2.2-draft.json');assets=read('asset-breakdown-v2.2-draft.json')
old=read('versions/v2.1-before-reference-expansion-20261030/seedance-shot-prompts.json')
assert len(video['shots'])==len(story['shots'])==32
assert sum(s['cut_duration_seconds'] for s in video['shots'])==180
assert sum(s['generation_duration_seconds'] for s in video['shots'])==165
assert [s.get('voiceover_post') for s in video['shots']]==[s.get('voiceover_post') for s in old['shots']]
assert [(s['id'],s['edit_start'],s['cut_duration_seconds']) for s in video['shots']]==[(s['id'],s['edit_start'],s['cut_duration_seconds']) for s in old['shots']]
blocking=[]
for shot in video['shots']:
 assert len(shot.get('reference_images',[]))<=5
 assert not shot.get('submitted') and not shot.get('uploaded') and not shot.get('ready_for_submission')
 if shot.get('missing_asset_ids') or shot.get('pending_review_asset_ids'):blocking.append({'shot':shot['id'],'missing':shot.get('missing_asset_ids',[]),'pending_review':shot.get('pending_review_asset_ids',[])})
 for ref in shot.get('reference_images',[]):
  if not Path(ref['path']).is_file():blocking.append({'shot':shot['id'],'missing_file':ref['path']})
 if shot['id']=='V2S22':assert len(shot['reference_images'])<=3
 if shot['id']=='V2S25':assert '手套' in shot['prompt_zh']
print(dump({'validation':'blocked' if blocking else 'passed','blocking':blocking,'shots':32,'edit_seconds':180,'generation_seconds':165,'max_refs':max(len(s.get('reference_images',[])) for s in video['shots']),'will_apply':args.apply and not blocking}))
if blocking:raise SystemExit(1)
if not args.apply:raise SystemExit(0)
# All new references have independent static approval; video flags remain false.
video.update(version='2.2',status='reference_expansion_static_reviewed_video_not_submitted',storyboardPath=str(P/'storyboard.json'))
story.update(version='2.2',status='director_reference_expansion_static_reviewed_video_not_submitted')
for shot in video['shots']:
 shot['ready_for_submission']=False;shot['uploaded']=False;shot['submitted']=False
 if shot.get('status','').startswith('v22_draft'):shot['status']='planned_reference_files_exist_not_motion_verified'
for shot in story['shots']:
 if shot.get('generation_plan'):shot['generation_plan']['submit']=False
story['revision_note']=f'v2.2扩充配角身份、场景轴线与动作起态；24项用途加{len(read("reference-expansion-v2.2.json")["assets"])-24}项修复版本，使用独立静帧审核通过版本。32镜180秒与原旁白不变，视频未提交。'
storytext=dump(story);sha=hashlib.sha256(storytext.encode()).hexdigest();video['storyboardSha256']=sha
assets.update(version='2.2',storyboardPath=str(P/'storyboard.json'),storyboardSha256=sha,storyboardStatus=story['status'])
outputs={'storyboard.json':storytext,'seedance-shot-prompts.json':dump(video),'asset-breakdown.json':dump(assets)}
for stem in ['seedance-shot-prompts','asset-breakdown','director-script']:
 text=(P/(stem+'-v2.2-draft.md')).read_text()
 text=text.replace('v2.2 扩充草稿','v2.2 参考扩充版').replace('v2.2资产清单草稿','v2.2资产清单').replace('v2.2参考扩充草稿','v2.2参考扩充版')
 text=text.replace('本稿尚未替换现行v2.1；按实际下载扩展名同步，独立静帧PASS与文件存在分开记录。32镜180秒，最多5参考，不提交视频。','本稿为现行v2.2；新增被采用图已独立静帧审核通过，失败版本保留记录。32镜180秒，最多5参考；视频未提交，动作与连续性待验证。')
 text=text.replace('本表为准备稿，文件存在不代表审核通过，未替换现行清单。','本表为现行v2.2；文件存在与审核结论分列，失败旧版保留追溯。')
 text=text.replace('（本节覆盖上文旧资产分工，待静帧审核后接入）','（现行参考分工）').replace('-v2.2-draft.json','.json')
 outputs[stem+'.md']=text
progress=read('production-progress-v2.2-draft.json');progress.update(version='2.2',storyboard_sha256=sha,status='static_reference_expansion_complete_video_not_submitted',next='User may generate videos from the uploaded reviewed reference package; motion and temporal continuity still require review.')
ledger=json.loads((R/'production/intro-cg-v2/delivery/oiioii-handoff/generations-v2.2.json').read_text())
review=json.loads((R/'production/intro-cg-v2/delivery/oiioii-handoff/review-v2.2.json').read_text())
bygen={e['id']:e for e in ledger['entries']};byreview={e['id']:e for e in review['entries']}
plan=read('reference-expansion-v2.2.json');plan.update(version='2.2',status='generated_independently_reviewed_and_integrated',approval='parent_approved')
for spec in plan['assets']:
 entry=bygen.get(spec['id'],{});reviewentry=byreview.get(spec['id'],{})
 spec.update(actual_path=entry.get('path'),resource_uri=entry.get('resource_uri'),sha256=entry.get('sha256'),review_status=reviewentry.get('status'),review_evidence=reviewentry,status='static_visual_review_passed' if reviewentry.get('status')=='pass' else 'static_visual_review_failed' if reviewentry.get('status')=='fail' else 'pending_review')
for shot in plan['shot_reference_drafts']:
 current=next(s for s in video['shots'] if s['id']==shot['shot_id'])
 shot['references']=current['reference_images'];shot['ready_for_submission']=False
plan['generation_policy']['current_action']='static_assets_complete_video_not_submitted'
outputs['reference-expansion-v2.2.json']=dump(plan)
charged={}
for entry in ledger['entries']:
 for cost in entry.get('cost_response',{}).get('data',{}).get('entries',[]):
  if cost.get('status')=='charged' and isinstance(cost.get('chargedAmount'),(int,float)):
   charged[cost.get('uri',entry['id'])]={'asset_id':entry['id'],'points':-cost['chargedAmount']}
progress.update(actual_charged_points=sum(x['points'] for x in charged.values()),cost_verified_asset_count=len(charged),cost_basis='Actual chargedAmount entries only; historical burnt-document 7 points excluded.',final_inventory_asset_count=len(assets['assets']),current_reference_asset_count=len({r['asset_id'] for s in video['shots'] for r in s.get('reference_images',[])}))
outputs['production-progress-v2.2.json']=dump(progress)
archive=P/'versions/v2.1-before-reference-expansion-20261030'
history=(archive/'production-progress.md').read_text()
history+='\n\n## 2026-10-30 v2.2 配角、场景与动作起态扩充（现行）\n\n24项制作用途及修复版本均已生成；旧苏舰整舰用途、旧旋翼身份、旧交叉火力撤离方向与旧盟舰转向背景航向审核失败，保留追溯，数量与实扣详见production-progress-v2.2.json。被逐镜采用的新图均已通过独立静帧审核；旧苏舰仅V2S19炮塔局部获受限许可。另复用通过审核的E_PROFIT_V3悬印起态。\n\n32镜、180秒剪辑与165秒计划生成保持不变；完整旁白按v2.1逐字保留。每镜最多5张参考，第1张为唯一主空间，其他参考只约束指定身份或道具；各图审核使用限制已进入视频提示词。视频ready_for_submission/uploaded/submitted全部为false，静帧通过不代表动作或跨镜连续性验收。\n\n来源与审核见 `reference-expansion-v2.2.json`、`../delivery/oiioii-handoff/generations-v2.2.json`、`../delivery/oiioii-handoff/review-v2.2.json`。v2.1完整快照保存在 `versions/v2.1-before-reference-expansion-20261030/`；原Sunburst烧损图实际7积分记录原样保留。\n'
outputs['production-progress.md']=history
voice=read('voiceover-v2.2-snapshot.json');voice['version']='2.2';outputs['voiceover-v2.2-snapshot.json']=dump(voice)
outputs['voiceover-v2.2-snapshot.txt']=(P/'voiceover-v2.2-snapshot.txt').read_text()
outputs['supporting-cast-and-continuity-v2.2.md']=(P/'supporting-cast-and-continuity-v2.2.md').read_text()
for name,content in outputs.items():(P/name).write_text(content)
manifest={'version':'2.2','status':'local_promoted_video_not_submitted','storyboard_sha256':sha,'files':{name:hashlib.sha256((P/name).read_bytes()).hexdigest() for name in outputs},'verification':{'shots':32,'edit_seconds':180,'generation_seconds':165,'voiceover_unchanged':True,'all_used_new_references_independently_reviewed':True,'video_submitted':False}}
(P/'v2.2-integration-manifest.json').write_text(dump(manifest))
print('Promoted v2.2 local main documents; video submission flags remain false.')
