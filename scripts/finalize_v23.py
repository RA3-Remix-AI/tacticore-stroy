#!/usr/bin/env python3
"""Build an evidence-bound LOCAL v2.3 package; never call an external service.

Input: project/v2.3-final-mapping.json (parent-confirmed assets/shot overrides).
Default writes project/staging-v2.3 only. --apply requires an independent
verification receipt whose staged hashes match every promoted document.
"""
import argparse
import copy
import hashlib
import json
import subprocess
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
B = ROOT / 'production/intro-cg-v2'
P = B / 'project'
D = B / 'delivery/oiioii-handoff'
A = P / 'versions/v2.2-before-ra3-provenance-v2.3-20261030'
S = P / 'staging-v2.3'


def read(path, default=None):
    return json.loads(path.read_text()) if path.exists() else default


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + '\n'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def image_metadata(path):
    # macOS' read-only image metadata reader avoids a global Pillow install.
    out = subprocess.run(['/usr/bin/sips', '-g', 'pixelWidth', '-g', 'pixelHeight', '-g', 'format', str(path)],
                         check=True, capture_output=True, text=True).stdout
    fields = {}
    for line in out.splitlines():
        if ':' in line:
            key, value = line.strip().split(':', 1)
            fields[key] = value.strip()
    return {'width': int(fields['pixelWidth']), 'height': int(fields['pixelHeight']),
            'format': fields['format'].upper()}


def timecode(seconds):
    return f'{int(seconds)//60}:{int(seconds)%60:02}'


def review_entries(path):
    doc = read(path, {})
    rows = doc.get('entries', doc.get('assets', []))
    return {x.get('id', x.get('asset_id')): x for x in rows}


def make_prompt(shot):
    roles = '；'.join(f'第{r["order"]}张：{r["role"]}' for r in shot['reference_images'])
    return '\n'.join([
        '红警3电影CG，16:9，单个连续镜头；实体机械有重量，前中后景清楚。',
        roles + '。第一张提供唯一空间；其余只锁指定外观，不复制背景。',
        '起态：' + shot['opening'],
        '动作：' + shot['continuous_action'],
        '镜头：' + shot['camera']['path'],
        '落幅：' + shot['ending'],
        '保持：' + '；'.join(shot['identity_and_weapon_constraints']),
        '声音：' + shot['audio']['generation_intent'],
        '无可读文字、UI、水印、对白或配乐；旁白、无线电及音乐后期分轨。',
    ])


def source_row(path, entity, part, verification):
    path = str(path)
    row = {'path_or_url': path, 'original_entity': entity,
           'visible_part': part, 'verification': verification}
    if path.startswith('/'):
        f = Path(path)
        row['exists'] = f.is_file()
        row['sha256'] = sha(f) if f.is_file() else None
    return row


def build(mapping_path):
    mapping = read(mapping_path)
    assert mapping['status'] == 'parent_confirmed_mapping'
    baseline = read(A / 'seedance-shot-prompts.json')
    frozen = read(A / 'snapshot-manifest.json')
    assert all(sha(A / name) == value for name, value in frozen['files'].items())
    video = read(P / 'seedance-shot-prompts-v2.3-draft.json')
    story = read(A / 'storyboard.json')
    inventory = read(A / 'asset-breakdown.json')
    base_assets = {a['id']: a for a in inventory['assets']}
    new_specs = {a['id']: a for a in read(P / 'asset-detail-plan-v2.3.json')['assets']}
    new_specs.update({a['id']: a for a in mapping.get('assets', [])})
    specs22 = {a['id']: a for a in read(P / 'reference-expansion-v2.2.json')['assets']}
    ledger = {a['id']: a for a in read(D / 'v2.3/generations-v2.3.json')['entries']}
    reviews = review_entries(D / 'review-v2.2.json')
    reviews.update(review_entries(D / 'v2.3/review.json'))
    for filename in mapping.get('additional_review_files', []):
        reviews.update(review_entries(Path(filename)))
    records = copy.deepcopy(base_assets)
    for id, spec in new_specs.items():
        path = spec.get('actual_path', spec.get('path', ledger.get(id, {}).get('path', spec.get('target_path'))))
        records[id] = dict(spec, id=id, path=path,
                           role=spec.get('role', spec.get('title', id)),
                           category=spec.get('category', 'scene_start' if id.endswith(('START', 'ENTRY')) else 'supporting_identity'))
    shot_changes = {x['shot_id']: x for x in mapping.get('shots', [])}
    aliases = mapping.get('replace_asset_ids', {})
    used = {}
    blocking = []
    for shot in video['shots']:
        id = shot['id']
        shot.update(ready_for_submission=False, uploaded=False, submitted=False)
        if shot['plan_type'] != 'generate_video':
            continue
        change = shot_changes.get(id, {})
        old_refs = {r['asset_id']: r for r in shot['reference_images']}
        new_refs = change.get('references', [r['asset_id'] for r in shot['reference_images']])
        refs = []
        for i, item in enumerate(new_refs):
            rid = item if isinstance(item, str) else item['asset_id']
            rid = aliases.get(rid, rid)
            record = records[rid]
            actual = Path(record['path'])
            review_id = record.get('review_id', rid)
            rev = reviews.get(review_id, {})
            inherited = old_refs.get(rid, {})
            # Baseline files retain their historical review; new files always
            # require an explicit independent record, never mere existence.
            verdict = rev.get('status', inherited.get('review_status', inherited.get('status', 'unreviewed')))
            if rid in new_specs:
                verdict = rev.get('status', 'pending_independent_static_review')
            accepted = verdict in ('pass', 'passed', 'static_visual_review_passed', 'existing_visual_reference', 'baseline_static_reference')
            if not actual.is_file() or not accepted:
                blocking.append({'shot_id': id, 'asset_id': rid, 'exists': actual.is_file(), 'review': verdict})
            role = (item.get('role') if isinstance(item, dict) else None) or change.get('reference_roles', {}).get(rid) or inherited.get('role') or record.get('reference_role') or ('唯一完整场景与动作起态' if i == 0 else record['role'])
            refs.append({'order': i + 1, 'asset_id': rid, 'path': str(actual),
                         'role': role, 'exists': actual.is_file(),
                         'sha256': sha(actual) if actual.is_file() else None,
                         'review_status': verdict, 'review_record': review_id,
                         'ready_for_submission': False})
            used.setdefault(rid, []).append(id)
        shot['reference_images'] = refs
        for field in ['opening', 'continuous_action', 'ending', 'depth_layers', 'cut_continuity', 'identity_and_weapon_constraints', 'canon_limits']:
            if field in change:
                shot[field] = change[field]
        if 'camera' in change:
            if isinstance(change['camera'], dict):
                shot['camera'].update(change['camera'])
            else:
                shot['camera']['path'] = change['camera']
        shot['camera'].update(start=shot['opening'], end=shot['ending'])
        if 'sound' in change:
            shot['audio']['generation_intent'] = change['sound']
        if 'audio_updates' in change:
            shot['audio'].update(change['audio_updates'])
        shot['prompt_zh'] = make_prompt(shot)
        shot['execution_prompt_chars'] = len(shot['prompt_zh'])
        shot['missing_asset_ids'] = [r['asset_id'] for r in refs if not r['exists']]
        shot['pending_review_asset_ids'] = [x['asset_id'] for x in blocking if x['shot_id'] == id and x['exists']]
        shot['opening_state_note'] = f'第1张{refs[0]["asset_id"]}是唯一完整场景与动作起态；有序普通参考不是准确首帧承诺。'
        shot['status'] = 'local_static_references_complete_video_not_generated'
        shot['review_note'] = '现行新图具独立静帧审核证据；尚未进行视频动作与跨镜时序验证。'
        shot['production_notes_ref'] = 'production-notes-v2.3.json#' + id
    assert len(video['shots']) == 32
    assert sum(s['cut_duration_seconds'] for s in video['shots']) == 180
    assert sum(s['generation_duration_seconds'] for s in video['shots']) == 165
    assert sum(s['plan_type'] == 'generate_video' for s in video['shots']) == 28
    assert max(len(s.get('reference_images', [])) for s in video['shots']) <= 5
    for before, after in zip(baseline['shots'], video['shots']):
        assert (before['id'], before['edit_start'], before['cut_duration_seconds'], before['generation_duration_seconds']) == (after['id'], after['edit_start'], after['cut_duration_seconds'], after['generation_duration_seconds'])
        assert before.get('voiceover_post') == after.get('voiceover_post')
        assert before.get('audio', {}).get('voiceover_post') == after.get('audio', {}).get('voiceover_post')
        old_radio = copy.deepcopy(before.get('audio', {}).get('radio_post_proposal'))
        if before['id'] == 'V2S19':
            old_radio.update(text='Огонь!', translation_zh='开火！')
        assert old_radio == after.get('audio', {}).get('radio_post_proposal')
    if blocking:
        raise RuntimeError('Unready active references: ' + dump(blocking))
    video.update(version='2.3', status='local_static_assets_and_prompts_complete_video_not_generated',
                 production_notes='production-notes-v2.3.json', provenance='asset-provenance-v2.3.json',
                 based_on=str(A), finalized_at=datetime.now().astimezone().isoformat(),
                 scope='Local files only. No Oii workspace/canvas/remote asset synchronization; no video generation.')
    video['generationThisRound'] = {'uploads': 0, 'submissions': 0, 'outputs': 0, 'actualPoints': 0}
    video['pricing']['quoteStatus'] = 'historical_quote_not_refreshed_this_local_stage'
    video['pricing']['requires_requote_before_submission'] = True
    byshot = {x['id']: x for x in video['shots']}
    for row in story['shots']:
        shot = byshot[row['id']]
        if shot['plan_type'] == 'generate_video':
            row.update(single_action=shot['continuous_action'], camera=copy.deepcopy(shot['camera']),
                       asset_ids=[r['asset_id'] for r in shot['reference_images']],
                       reference_images=copy.deepcopy(shot['reference_images']),
                       opening=shot['opening'], ending=shot['ending'],
                       opening_state_note=shot['opening_state_note'],
                       asset_review_note=shot['review_note'], canon_limits=shot['canon_limits'],
                       status=shot['status'], edit_axis=shot['cut_continuity'])
            row['visual_assertion'] = shot['opening'] + ' ' + shot['continuous_action'] + ' ' + shot['ending']
            row['radio_proposal'] = copy.deepcopy(shot['audio']['radio_post_proposal'])
            row['sound'].update(environment=shot['audio']['generation_intent'],
                                transition=shot['audio'].get('transition_post', row['sound'].get('transition')))
        row['generation_plan']['submit'] = False
    story.update(version='2.3', status=video['status'], video_submitted=False,
                 revision_note='本地v2.3：RA3原作造型纠正、动作起态与电影CG风格场景补全；32镜180秒、旁白不变，V2S19改为单枚V4发射及“开火”无线电。未操作Oii项目，未生成视频。')
    story['continuity_rules'][1] = mapping.get('parade_axis_note', '地面与近空阅兵A轴左向右；V10以海军对侧大景另立朝向，按主图可见舰首方向巡航；V12沿专用赤鳍首图，不强迫反向。远征B轴与距浮岛120千米字幕单独建立。')
    story['continuity_rules'][2] = 'B轴初始苏盟同向向右，升阳威胁来自右远；盟军转向左撤；苏军朝左上发射一枚V4，随后苏升独立攻击汇向左侧撤路，摄影保持同侧。'
    story['version_history'].append({'version': '2.2', 'backup_path': str(A)})
    source_overrides = mapping.get('provenance', {})
    provenance = []
    old_notes = {x['shot_id']: x for x in read(P / 'production-notes-v2.3-draft.json')['shots']}
    notes = []
    # Include non-current identity revisions as well, so an R2 source chain
    # remains traceable through its original generated identity and concept.
    for rid in dict.fromkeys(list(used) + list(new_specs)):
        shots = used.get(rid, [])
        record = records[rid]
        actual = Path(record['path'])
        spec = new_specs.get(rid, specs22.get(rid, {}))
        override = source_overrides.get(rid, {})
        sources = override.get('sources', spec.get('references', spec.get('refs', record.get('image_generation_input_references', []))))
        source_records = []
        for source in sources:
            if isinstance(source, dict):
                source_records.append(source)
                continue
            if source in records:
                source = records[source]['path']
            source_records.append(source_row(source, override.get('entity', record.get('role', rid)),
                                             override.get('visible_part', '图中可见且由当前角色分工限定的结构/服装/材质'),
                                             '本地来源文件与既有制作记录；不将衍生剧情行为当作原作设定'))
        if not source_records:
            source_records = [source_row(actual, record.get('role', rid), '冻结的项目视觉参考',
                                         'v2.2库存中的既有参考；具体版本说明保留于source_description')]
        if 'source_class' in override:
            klass = override['source_class']
        elif rid in ['D23_CONSCRIPT', 'D23_IMPERIAL_WARRIOR', 'D23_ASSAULT_DESTROYER', 'D23_ASSAULT_DESTROYER_R2', 'D23_DREADNOUGHT', 'D23_FUTURE_TANK', 'X_ROTOR_IDENTITY_R2']:
            klass = 'ra3_original'
        elif rid.startswith(('C_', 'U_', 'R_')):
            klass = 'user_approved_remix'
        else:
            klass = 'ra3_structure_based_story_prop'
        rev = reviews.get(record.get('review_id', rid))
        provenance.append({'id': rid, 'source_class': klass, 'sources': source_records,
                           'source_description': override.get('source_description', record.get('source', spec.get('source_class', '剧情场景由明确的主体参考与既有空间派生'))),
                           'actual_path': str(actual), 'sha256': sha(actual),
                           'real_dimensions_and_format': image_metadata(actual),
                           'used_by_shots': shots,
                           'immutable_anchors': override.get('immutable_anchors', [r['role'] for s in video['shots'] for r in s.get('reference_images', []) if r['asset_id'] == rid] or [record.get('role', rid)]),
                           'permitted_extrapolation': override.get('permitted_extrapolation', '只按逐镜动作重建可见结构与材质；不新增武器、功能、命名身份或原作史实。'),
                           'not_original_ra3_unit': klass == 'ra3_structure_based_story_prop',
                           'user_approval_evidence': override.get('user_approval_evidence', '项目v2.2已采纳的Remix视觉参考；承接既有制作范围，不把它改称EA原作，也不视作新增设定批准。') if klass == 'user_approved_remix' else None,
                           'independent_identity_review': rev or {'status': 'baseline_reference_retained', 'record': str(A / 'asset-breakdown.json')},
                           'independent_static_review': rev or {'status': 'baseline_reference_retained', 'record': str(A / 'asset-breakdown.json')}})
    for shot in video['shots']:
        if shot['plan_type'] != 'generate_video':
            continue
        n = copy.deepcopy(old_notes.get(shot['id'], {}))
        n.update(shot_id=shot['id'], source_provenance_ids=[r['asset_id'] for r in shot['reference_images']],
                 current_review_constraints={r['asset_id']: reviews.get(r['asset_id'], {}).get('use_constraints', []) for r in shot['reference_images']},
                 post_voiceover=shot['audio'].get('voiceover_post'), post_radio=shot['audio'].get('radio_post_proposal'),
                 provenance_pending=False, current_decision='本地v2.3现行图与实际审核限制已绑定；远端Oii仍保留历史v2.2交付。')
        n.pop('acceptance_dependency', None)
        n['prior_review_constraints_disposition'] = '历史v2.2身份/旧舰型限制保留为追溯；现行图的动作与结构限制重新筛选入执行提示词。'
        n['constraint_routing'] = '影响本镜动作/结构的限制写入execution；来源、版本与静帧使用边界记录于本notes和provenance。'
        n.update(shot_changes.get(shot['id'], {}).get('notes_updates', {}))
        notes.append(n)
    for rid, record in records.items():
        record.update(used_by_shots=used.get(rid, []), exists=bool(record.get('path') and Path(record['path']).is_file()))
        if rid in new_specs:
            review = reviews.get(record.get('review_id', rid), {})
            record.update(review_status=review.get('status', 'pending'), review_evidence=review,
                          status='static_visual_review_passed' if review.get('status') == 'pass' else 'static_visual_review_failed' if str(review.get('status', '')).startswith('fail') else 'generated_pending_visual_review',
                          sha256=sha(Path(record['path'])) if record['exists'] else None,
                          image_generation_input_references=record.get('references', []))
        if rid not in used:
            record['current_reference'] = False
            record['history_note'] = '未被v2.3现行镜头引用，保留历史和修订追溯。'
        else:
            record['current_reference'] = True
    inventory.update(version='2.3', assets=list(records.values()), storyboardStatus=video['status'],
                     imageGenerationTruth='历史库存与v2.3新增图均保留；current_reference/used_by_shots明确现行引用，历史失败或被替代图不进入现行镜头。静帧审核不代表视频动作验收。')
    inventory['shots'] = [{'shot_id': s['id'], 'type': s['plan_type'], 'asset_ids': [r['asset_id'] for r in s.get('reference_images', [])] or next(x['asset_ids'] for x in story['shots'] if x['id'] == s['id']),
                           'references': s.get('reference_images', []), 'missing_asset_ids': s.get('missing_asset_ids', []),
                           'cut_seconds': s['cut_duration_seconds'], 'generated_seconds': s['generation_duration_seconds'], 'title': s['title']}
                          for s in video['shots']]
    inventory['counts'].update(totalAssets=len(records), existing=sum(x['exists'] for x in records.values()),
                               missing=sum(not x['exists'] for x in records.values()), currentReferencedAssets=len(used),
                               currentReferencedMissing=0, referenceFilesMaximumPerShot=max(len(s.get('reference_images', [])) for s in video['shots']),
                               byCategory=dict(Counter(x.get('category', 'reference') for x in records.values())))
    story['image_plan']['assets'] = [{'id': rid, 'title': row.get('role', rid), 'path': row['path'],
                                     'used_by': used.get(rid, []), 'status': row.get('status'),
                                     'review_status': row.get('review_status'), 'current_reference': rid in used}
                                    for rid, row in records.items()]
    story['image_plan']['reference_expansion_v23'] = {'asset_count': len(new_specs), 'used_new_count': len(set(new_specs) & set(used)), 'motion_review_complete': False, 'remote_synchronized': False}
    # Both references point to production names even in staging; hash is of the
    # staged bytes that will become production bytes after independent review.
    storyboard_text = dump(story)
    storyboard_sha = hashlib.sha256(storyboard_text.encode()).hexdigest()
    for doc in [video, inventory]:
        doc.update(storyboardPath=str(P / 'storyboard.json'), storyboardSha256=storyboard_sha)
    outputs = {'storyboard.json': storyboard_text, 'seedance-shot-prompts.json': dump(video),
               'asset-breakdown.json': dump(inventory),
               'asset-provenance-v2.3.json': dump({'version': '2.3', 'status': 'local_source_mapping_complete', 'classification_scope': '逐项记录可追溯的原作/项目视觉/剧情衍生来源；不把镜像站、Remix截图或AI复原图称为EA直接发布的原始文件。', 'assets': provenance}),
               'production-notes-v2.3.json': dump({'version': '2.3', 'shots': notes})}
    detail_plan = read(P / 'asset-detail-plan-v2.3.json')
    detail_plan.update(status='local_generation_and_current_reference_integration_complete',
                       assets=[dict(spec, actual_path=records[rid]['path'],
                                    actual_sha256=records[rid].get('sha256'),
                                    used_by=used.get(rid, []),
                                    current_reference=rid in used,
                                    review_status=records[rid].get('review_status'),
                                    review_evidence=records[rid].get('review_evidence'))
                               for rid, spec in new_specs.items()],
                       video_generated=False, remote_synchronized=False)
    outputs['asset-detail-plan-v2.3.json'] = dump(detail_plan)
    strategy = read(P / 'integration-strategy-v2.3.json')
    strategy.update(status='implemented_local_package', formal_files_modified=True,
                    implementation={'script': str(ROOT / 'scripts/finalize_v23.py'),
                                    'mapping': str(mapping_path),
                                    'capabilities': ['冻结v2.2校验', '实际格式与SHA256引用', '逐镜执行提示词', '导演全文及storyboard统一', '来源与制作注释', '旁白一致性与授权无线电例外核对', '独立哈希审核后本地提升'],
                                    'not_performed': ['Oii项目操作', '视频生成', '远端画布同步']},
                    next_stage='Only upon separate video-production instruction; no video task submitted by this local artifact workflow.')
    strategy['invariants']['video_uploaded'] = False
    strategy['invariants']['video_submitted'] = False
    strategy['integration_sequence'] = strategy['integration_sequence'][:-1] + ['远端Oii同步取消：用户当前仅要求本地资产、提示词与引用。']
    strategy['deferred_decisions'] = ['视频动作、时序及跨镜连续性需实际生成后核验；本轮不生成视频。']
    outputs['integration-strategy-v2.3.json'] = dump(strategy)
    md = ['# Seedance 2.5｜v2.3 逐镜执行提示词', '',
          '本地制作稿：32镜、180秒；28个生成镜头，计划生成165秒。未操作Oii项目，未生成视频。第一张为唯一场景与动作起态，其余图仅约束指定身份；普通参考不承诺准确首帧。', '']
    for shot in video['shots']:
        md += [f'## {shot["id"]}｜{shot["title"]}', '',
               f'剪辑 {timecode(shot["edit_start"])}—{timecode(shot["edit_start"]+shot["cut_duration_seconds"])}（{shot["cut_duration_seconds"]}秒）；计划生成 {shot["generation_duration_seconds"]}秒。', '']
        for ref in shot.get('reference_images', []):
            md.append(f'- 第{ref["order"]}张 [{ref["asset_id"]}]({ref["path"]})：{ref["role"]}；审核：{ref["review_status"]}。')
        md += ['', '```text', shot.get('prompt_zh') or '原作素材复用／后期镜，不提交AI视频生成。', '```', '',
               '后期旁白：' + shot.get('audio', {}).get('voiceover_post', shot.get('voiceover_post', '')),
               '后期无线电：' + dump(shot.get('audio', {}).get('radio_post_proposal', {})).strip(), '']
    outputs['seedance-shot-prompts.md'] = '\n'.join(md) + '\n'
    director_intro = mapping.get('director_continuous_prose', '')
    if not director_intro:
        raise ValueError('Parent-confirmed director_continuous_prose required: do not retain stale v2.2 prose')
    lines = ['# REMIX-AI｜浮岛之后：180秒导演剧本 v2.3', '',
             '依据故事蓝本v0.9。32镜，1280×720，30fps。此版只交付本地静帧资产、分镜与提示词；不操作Oii项目、不生成视频、不改故事蓝本。', '',
             '## 连续剧本', '', director_intro, '', '## 时间结构', '',
             '| 段落 | 时间 | 时长 |', '|---|---|---:|']
    for section in story['time_structure']:
        lines.append(f'| {section["title"]} | {timecode(section["start"])}—{timecode(section["end"])} | {section["duration"]}秒 |')
    lines += ['', '## 空间与制作边界', '',
              story['continuity_rules'][1] + ' 另一片礁区用B轴另立空间：苏盟初始同向向右接近，升阳威胁在右远；盟军转向左退，苏军与升阳各自向左施压。120公里只说明海域间距离，不是武器射程。', '',
              '人物、舰船、主道具的来源与使用限制见 asset-provenance-v2.3.json；剧情实验、匿名岗位与道具不是原作史实。三位指挥官锁定各自source原图；不新增2035职务或儿童身份。蜂巢中枢仍未实现。', '',
              '声音按VO/RADIO/SFX/MUSIC后期分轨；原作混合音轨默认静音。图中不生成年份、人物名或说明文字，必要字幕后期添加。静帧通过不表示视频动作、时序或跨镜连续性已经通过。', '',
              '## 逐镜拍摄正文', '']
    for row in story['shots']:
        shot = byshot[row['id']]
        lines += [f'### {row["id"]}｜{row["title"]}｜{timecode(row["start"])}—{timecode(row["end"])}', '',
                  '**画面**：' + row['visual_assertion'],
                  '**主动作**：' + row['single_action'],
                  '**运镜**：' + row['camera']['path'],
                  '**旁白**：' + row['voiceover'],
                  '**无线电提案**：' + dump(row.get('radio_proposal', {})).strip(),
                  '**参考资产**：' + (' → '.join(f'[{r["asset_id"]}]({r["path"]})' for r in shot.get('reference_images', [])) or '原作素材复用／后期'),
                  '**事实边界**：' + '；'.join(shot.get('canon_limits', [])), '']
    outputs['director-script.md'] = '\n'.join(lines) + '\n'
    lines = ['# v2.3 本地资产清单', '', '现行引用与历史库存分开记录；只有有序参考里的图片进入镜头。', '',
             '| ID | 用途 | 现行镜头 | 审核 | 文件 |', '|---|---|---|---|---|']
    for rid, record in records.items():
        lines.append(f'| {rid} | {record.get("role", rid)} | {", ".join(record["used_by_shots"]) or "历史保留"} | {record.get("review_status", record.get("status", "baseline"))} | [{Path(record["path"]).name}]({record["path"]}) |')
    outputs['asset-breakdown.md'] = '\n'.join(lines) + '\n'
    voice = [{'shot_id': s['id'], 'start_seconds': s['edit_start'], 'duration_seconds': s['cut_duration_seconds'],
              'voiceover': s.get('audio', {}).get('voiceover_post', s.get('voiceover_post', '')), 'radio_proposal': s.get('audio', {}).get('radio_post_proposal'), 'title': s['title']}
             for s in video['shots']]
    outputs['voiceover-v2.3-snapshot.json'] = dump({'version': '2.3', 'source': 'v2.2 exact VO; only V2S19 radio changed to authorized V4 launch command', 'duration_seconds': 180, 'shots': voice})
    outputs['voiceover-v2.3-snapshot.txt'] = '\n'.join(f'[{s["shot_id"]} {s["start_seconds"]}s—{s["start_seconds"]+s["duration_seconds"]}s] {s["voiceover"]}' for s in voice) + '\n'
    charges = {}
    for row in ledger.values():
        for cost in row.get('cost_response', {}).get('data', {}).get('entries', []):
            if isinstance(cost.get('chargedAmount'), (int, float)):
                charges[cost.get('uri', row['id'])] = abs(cost['chargedAmount'])
    progress = {'version': '2.3', 'status': video['status'], 'shots': 32, 'edit_seconds': 180,
                'generated_shots_planned': 28, 'generation_seconds_planned': 165,
                'v23_total_asset_specs': len(new_specs), 'current_reference_assets': len(used),
                'current_reference_missing': 0, 'current_reference_new_pending_review': 0,
                'v23_cli_actual_charged_points': sum(charges.values()),
                'native_image_cost': 'not_reported_by_builtin_tool',
                'video_uploaded': False, 'video_submitted': False, 'video_generated': False,
                'oii_project_touched_this_stage': False, 'remote_oii_version': '2.2 historical delivery remains unchanged',
                'storyboard_sha256': storyboard_sha,
                'next': 'Separate video production stage: recheck live model/price, generate shots, review motion and continuity, then edit/audio/export 180 seconds.'}
    outputs['production-progress-v2.3.json'] = dump(progress)
    outputs['production-progress.md'] = '\n'.join(['# intro-cg-v2 当前制作进度｜v2.3', '',
        '本地资产和分镜提示词已同步；32镜180秒，28个待生成镜头、计划生成165秒。', '',
        f'- v2.3资产条目：{len(new_specs)}；现行引用资产：{len(used)}，路径缺失0，新增现行图待审0。',
        f'- CLI历史v2.3生图实扣：{sum(charges.values())}积分；内置生图工具未提供费用数据，不合并估价。',
        '- Oii项目本轮未操作，远端仍是历史v2.2交付。',
        '- AI分镜视频未生成，最终180秒CG尚未制作；所有视频提交开关保持false。',
        '- 静帧审核不能替代视频动作与跨镜连续性审核。', '',
        '本地文件、引用、来源和旁白一致性须由独立核验报告确认后提升为正式稿。历史v2.2进度已冻结于 versions/v2.2-before-ra3-provenance-v2.3-20261030/。', ''])
    S.mkdir(exist_ok=True)
    for name, content in outputs.items():
        (S / name).write_text(content)
    receipt = {'version': '2.3', 'status': 'staged_for_independent_review', 'mapping': str(mapping_path),
               'mapping_sha256': sha(mapping_path), 'storyboard_sha256': storyboard_sha,
               'files': {name: sha(S / name) for name in outputs},
               'invariants': {'shots': 32, 'edit_seconds': 180, 'generation_seconds': 165, 'voiceover_unchanged': True,
                              'only_authorized_radio_change': 'V2S19 Огонь!／开火！', 'video_submitted': False,
                              'oii_project_touched': False}}
    (S / 'v2.3-integration-manifest.json').write_text(dump(receipt))
    return receipt


def apply():
    manifest = read(S / 'v2.3-integration-manifest.json')
    verification = read(P / 'verification-v2.3.json')
    assert verification and verification['status'] == 'pass', 'Independent verification required before promotion'
    assert verification['staged_files_sha256'] == manifest['files'], 'Independent receipt must match current staged bytes'
    assert all(sha(S / n) == h for n, h in manifest['files'].items())
    assert sha(Path(manifest['mapping'])) == manifest['mapping_sha256'], 'Mapping changed after staging'
    for shot in read(S / 'seedance-shot-prompts.json')['shots']:
        for ref in shot.get('reference_images', []):
            assert sha(Path(ref['path'])) == ref['sha256'], 'Referenced image changed after staging: ' + ref['asset_id']
    for name in manifest['files']:
        (P / name).write_bytes((S / name).read_bytes())
    manifest.update(status='local_promoted_independently_verified_video_not_generated', independent_verification=str(P / 'verification-v2.3.json'))
    (P / 'v2.3-integration-manifest.json').write_text(dump(manifest))
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mapping', type=Path, default=P / 'v2.3-final-mapping.json')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    result = apply() if args.apply else build(args.mapping)
    print(dump({'status': result['status'], 'files': len(result['files']), 'stage': str(S)}))
