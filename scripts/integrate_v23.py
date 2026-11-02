#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v2.3 staging scaffold. Snapshot v2.2; never writes current production files."""
import argparse, copy, hashlib, json, shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1]
P=R/'production/intro-cg-v2/project'
A=P/'versions/v2.2-before-ra3-provenance-v2.3-20261030'
D=R/'production/intro-cg-v2/delivery/oiioii-handoff'
def read(p):return json.loads(p.read_text())
def write(p,data):p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def snapshot():
 names=['director-script.md','storyboard.json','seedance-shot-prompts.json','seedance-shot-prompts.md','asset-breakdown.json','asset-breakdown.md','production-progress.md','production-progress-v2.2.json','reference-expansion-v2.2.json','supporting-cast-and-continuity-v2.2.md','voiceover-v2.2-snapshot.json','voiceover-v2.2-snapshot.txt','v2.2-integration-manifest.json']
 A.mkdir(parents=True,exist_ok=True)
 if (A/'snapshot-manifest.json').exists():
  manifest=read(A/'snapshot-manifest.json')
  assert all(sha(A/n)==h for n,h in manifest['files'].items()),'Frozen snapshot changed'
  return manifest
 for name in names:shutil.copy2(P/name,A/name)
 for name in ['generations-v2.2.json','review-v2.2.json','metadata-review-v2.2.json']:
  if (D/name).exists():shutil.copy2(D/name,A/name);names.append(name)
 manifest={'version':'2.2','captured_for':'v2.3 provenance and prompt restructuring','files':{n:sha(A/n) for n in names}}
 write(A/'snapshot-manifest.json',manifest)
 return manifest

def executable(spec,refs):
 required=['reference_roles','opening','action','camera','end','constraints','sound']
 assert all(k in spec for k in required),'Every execution field must be explicitly curated'
 assert len(spec['reference_roles'])==len(refs)
 assert 1<=len(refs)<=5,'1–5 is project policy, not universal official model limit'
 assert len(spec['constraints'])<=4,'Keep only decisive identity/geometry constraints'
 roles='；'.join(f'第{i+1}张：{role}' for i,role in enumerate(spec['reference_roles']))
 return '\n'.join(['红警3电影CG，16:9，单个连续镜头。',roles+'。第一张提供唯一空间，其余只锁指定主体或局部。','起态：'+spec['opening'],'动作：'+spec['action'],'镜头：'+spec['camera'],'落幅：'+spec['end'],'保持：'+'；'.join(spec['constraints']),'声音：'+spec['sound'],'无可读文字、UI、水印、对白或配乐；旁白与无线电留后期。'])

def stage(plan_path):
 plan=read(plan_path)
 assert plan.get('status') in ['parent_confirmed_mapping','parent_approved'], 'Wait for the concrete parent-confirmed image/identity/shot mapping'
 assert plan.get('source_classes')==['ra3_original','user_approved_remix','ra3_structure_based_story_prop']
 baseline=read(A/'seedance-shot-prompts.json');draft=copy.deepcopy(baseline)
 overrides={x['shot_id']:x for x in plan['shots']};assets={x['id']:x for x in plan['assets']}
 for shot in draft['shots']:
  shot.update(ready_for_submission=False,uploaded=False,submitted=False)
  if shot.get('plan_type')!='generate_video':continue
  change=overrides[shot['id']]
  refs=change['references']
  for ref in refs:
   asset=assets[ref['asset_id']]
   assert asset['source_class'] in plan['source_classes']
   assert asset.get('sources') and asset.get('immutable_anchors')
   if asset['source_class']=='user_approved_remix':assert asset.get('user_approval_evidence')
   if asset['source_class']=='ra3_structure_based_story_prop':assert asset.get('permitted_extrapolation') and asset.get('not_original_ra3_unit') is True
  shot['production_notes']={'baseline_prompt':shot.get('prompt_zh'),'canon_limits':shot.get('canon_limits',[]),'identity_constraints':shot.get('identity_and_weapon_constraints',[]),'continuity':shot.get('cut_continuity'),'review_note':shot.get('review_note'),'source_provenance_ids':[r['asset_id'] for r in refs],'reference_semantics':'ordinary semantic image references; no exact first_frame contract','review_notes':change.get('review_notes',[]),'execution_constraint_selection':change.get('constraint_selection_reason')}
  shot['reference_images']=refs
  e=change['execution'];shot.update(opening=e['opening'],continuous_action=e['action'],ending=e['end'])
  shot['camera']['path']=e['camera'];shot['audio']['generation_intent']=e['sound']
  shot['prompt_zh']=executable(e,refs)
  shot['execution_prompt_chars']=len(shot['prompt_zh'])
  shot['execution_prompt_length_note']='consider_editorial_shortening' if len(shot['prompt_zh'])>650 else 'within_project_target'
  shot['status']='v23_staged_pending_independent_image_and_provenance_review'
 assert len(draft['shots'])==32 and sum(s['cut_duration_seconds'] for s in draft['shots'])==180
 assert sum(s['generation_duration_seconds'] for s in draft['shots'])==165
 for before,after in zip(baseline['shots'],draft['shots']):
  assert before.get('voiceover_post')==after.get('voiceover_post')
  for key in ['voiceover_post','radio_post_proposal']:assert before.get('audio',{}).get(key)==after.get('audio',{}).get(key)
 draft.update(version='2.3-draft',status='not_current_pending_independent_review',based_on=str(A),provenance_plan=str(plan_path))
 write(P/'seedance-shot-prompts-v2.3-draft.json',draft)
 return {'staged_shots':32,'edit_seconds':180,'generation_seconds':165,'formal_files_modified':False}

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--snapshot',action='store_true');parser.add_argument('--stage',type=Path);args=parser.parse_args()
 if not args.snapshot and not args.stage:parser.print_help();return
 manifest=snapshot()
 print(json.dumps({'snapshot':str(A),'files':len(manifest['files'])}))
 if args.stage:print(json.dumps(stage(args.stage)))
if __name__=='__main__':main()
