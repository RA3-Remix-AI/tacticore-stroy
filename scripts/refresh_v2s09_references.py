#!/usr/bin/env python3
"""LOCAL V2S09-only reference regeneration, frozen v2.3.1 -> staged v2.3.2.

No generation, external services, Oii, video, payment or git operations.
Build: --baseline PATH --mapping PATH [--stage PATH]
Promote only after independent receipt: --apply --stage PATH --verification PATH
See delivery/local-v2.3.2/v2s09-mapping-schema.json for the input contract.
"""
import argparse
import copy
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

from refresh_unit_references import metadata, require

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'production/intro-cg-v2/project'
VERSION = '2.3.2'
TARGET = 'V2S09'
PAIRS = [('D23_INFANTRY_START_R2', 'V09_INFANTRY_START'),
         ('R_ARCHER', 'V09_ARCHER_REFERENCE'),
         ('D23_IMPERIAL_WARRIOR', 'V09_WARRIOR_REFERENCE')]
ROLES = ['唯一完整场景、光照和动作起态', '仅弓箭少女外观',
         '仅帝国武士露面头盔、胸甲、卡其布衣及裹腿']
MANIFEST = 'v2.3.2-integration-manifest.json'


def read(path):
    return json.loads(Path(path).read_text())


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def digest_text(text):
    return hashlib.sha256(text.encode()).hexdigest()


def freeze_check(baseline):
    snap = read(baseline / 'snapshot-manifest.json')
    require(len(snap['files']) == 14, 'Expected actual 14-file formal baseline')
    for name, digest in snap['files'].items():
        require(sha(baseline / name) == digest, 'Frozen formal bytes changed: ' + name)
    for source in snap['related_source_files']:
        require(sha(source['snapshot_path']) == source['sha256'], 'Frozen source bytes changed')
    return snap


def formal_unchanged(baseline, names):
    for name in names:
        require(sha(PROJECT / name) == sha(baseline / name), 'Formal changed since freeze: ' + name)
    old = read(baseline / 'snapshot-manifest.json')
    record = next(x for x in old['related_source_files'] if x['original_path'] == str(PROJECT / 'v2.3.1-integration-manifest.json'))
    require(sha(record['original_path']) == record['sha256'], 'Current formal manifest changed')


def shot_id(row):
    return row.get('id', row.get('shot_id'))


def target(doc):
    return next(s for s in doc['shots'] if shot_id(s) == TARGET)


def invariant(before, after):
    """Only V09 binding identity/path/review fields and its binding note may differ."""
    require(len(before['shots']) == len(after['shots']), 'Shot count changed')
    for old, new in zip(before['shots'], after['shots']):
        require(shot_id(old) == shot_id(new), 'Shot order changed')
        if shot_id(old) != TARGET:
            require(dump(old) == dump(new), 'Other shot bytes changed: ' + str(shot_id(old)))
            continue
        normal = copy.deepcopy(new)
        if 'asset_ids' in old:
            normal['asset_ids'] = old['asset_ids']
        key = 'reference_images' if 'reference_images' in old else 'references'
        require(len(new[key]) == 3, 'V09 requires exactly three refs')
        for idx, (previous, current) in enumerate(zip(old[key], new[key])):
            require(current['order'] == previous['order'] == idx + 1 and current['role'] == previous['role'] == ROLES[idx],
                    'V09 order or role changed')
            require(current['asset_id'] == PAIRS[idx][1], 'Unexpected V09 reference ID')
            # Additional readiness flags must remain false; no permission transition.
            require(current.get('ready_for_submission') is False, 'Reference readiness must remain false')
        normal[key] = old[key]
        if 'opening_state_note' in normal:
            normal['opening_state_note'] = normal['opening_state_note'].replace(PAIRS[0][1], PAIRS[0][0])
        require(dump(normal) == dump(old), 'V09 action/camera/VO/radio/timing/execution text changed')


def full_invariants(before, docs):
    for name in ['seedance-shot-prompts.json', 'storyboard.json', 'asset-breakdown.json']:
        invariant(before[name], docs[name])
    video = docs['seedance-shot-prompts.json']
    require(len(video['shots']) == 32 and sum(s['cut_duration_seconds'] for s in video['shots']) == 180,
            '32-shot/180-second invariant failed')
    require(sum(s['plan_type'] == 'generate_video' for s in video['shots']) == 28 and
            sum(s['generation_duration_seconds'] for s in video['shots']) == 165, '28-shot/165-second invariant failed')
    require(all(not s.get('uploaded') and not s.get('submitted') and not s.get('ready_for_submission') for s in video['shots']),
            'Video state flags changed')
    for name in ['asset-breakdown.json', 'asset-provenance-v2.3.json', 'asset-detail-plan-v2.3.json']:
        previous = next(a for a in before[name]['assets'] if a['id'] == 'D23_IMPERIAL_WARRIOR')
        current = next(a for a in docs[name]['assets'] if a['id'] == 'D23_IMPERIAL_WARRIOR')
        # Preserve the shared V23 warrior record exactly; history records explain V09 replacement.
        require(dump(previous) == dump(current), 'Shared V23 warrior asset record changed')


def local_record(record, label):
    require(record.get('path') and Path(record['path']).is_file(), label + ' file required')
    require(record.get('sha256') == sha(record['path']), label + ' hash mismatch')


def build(baseline, mapping_path, stage):
    baseline, mapping_path, stage = baseline.resolve(), mapping_path.resolve(), stage.resolve()
    require(stage != PROJECT and stage.name.startswith('staging-v2.3.2'), 'Use a separate staging-v2.3.2 directory')
    snap = freeze_check(baseline)
    names = list(snap['files'])
    formal_unchanged(baseline, names)
    mapping = read(mapping_path)
    require(mapping.get('status') == 'parent_confirmed_mapping', 'Parent-confirmed mapping required')
    specs = {s['id']: s for s in mapping['assets']}
    require(len(mapping['assets']) == 3 and set(specs) == {new for _, new in PAIRS}, 'Exactly three new V09 IDs required')
    docs = {n: read(baseline / n) for n in names if n.endswith('.json')}
    before = copy.deepcopy(docs)
    inventory, provenance = docs['asset-breakdown.json'], docs['asset-provenance-v2.3.json']
    old_assets = {a['id']: a for a in inventory['assets']}
    old_origins = {a['id']: a for a in provenance['assets']}
    changes = []
    for idx, (old_id, new_id) in enumerate(PAIRS):
        spec = copy.deepcopy(specs[new_id])
        require(spec.get('replaces') == old_id, 'Explicit old/new mapping required')
        path = Path(spec['path']).resolve()
        require(path.is_file() and spec.get('sha256') == sha(path), 'New image missing/hash mismatch: ' + new_id)
        require(str(path) != old_assets[old_id]['path'], 'Do not overwrite old image')
        require(spec.get('source_description') and spec.get('sources'), 'Source chain required: ' + new_id)
        require(spec.get('source_class') == old_origins[old_id]['source_class'], 'Source classification drift: ' + new_id)
        local_record(spec['generation_record'], 'Generation record')
        for source in spec['sources']:
            q = source.get('path_or_url', source.get('path', ''))
            require(q, 'Source path or URL required')
            if q.startswith('/'):
                require(Path(q).is_file(), 'Source missing: ' + q)
                require(source.get('sha256') == sha(q), 'Source digest required/mismatch: ' + q)
                source['exists'] = True
        review = spec['review']
        require(review.get('status') == 'pass' and review.get('reviewer') and review.get('record'), 'Independent visual pass required')
        require(review.get('sha256') == spec['sha256'] and review.get('actual_view_completed') is True,
                'Review must bind exact image and actual inspection')
        require(Path(review['record']).is_file(), 'Missing visual review record')
        review['record_sha256'] = sha(review['record'])
        dims = metadata(path)
        history = {'revision': '2.3.1', 'reason': 'V09-only regenerated reference; old bytes and records retained',
                   'snapshot': str(baseline), 'asset_record': copy.deepcopy(old_assets[old_id]),
                   'provenance_record': copy.deepcopy(old_origins[old_id])}
        asset = {'id': new_id, 'title': spec.get('title', new_id), 'path': str(path), 'actual_path': str(path),
                 'category': old_assets[old_id]['category'], 'role': ROLES[idx], 'source': spec['source_description'],
                 'source_class': spec['source_class'], 'used_by_shots': [TARGET], 'exists': True,
                 'sha256': spec['sha256'], 'real_dimensions_and_format': dims, 'current_reference': True,
                 'status': 'static_visual_review_passed', 'review_status': 'pass', 'review_evidence': review,
                 'image_generation_input_references': [s.get('path_or_url', s.get('path')) for s in spec['sources']],
                 'reconstruction_provenance': spec['generation_record'], 'reference_revision': VERSION,
                 'replaces': [old_id], 'reference_history': [history], 'ai_reconstruction_not_recovered_original': True}
        origin = {'id': new_id, 'source_class': spec['source_class'], 'sources': spec['sources'],
                  'source_description': spec['source_description'], 'actual_path': str(path), 'sha256': spec['sha256'],
                  'real_dimensions_and_format': dims, 'used_by_shots': [TARGET], 'immutable_anchors': [ROLES[idx]],
                  'permitted_extrapolation': old_origins[old_id]['permitted_extrapolation'],
                  'independent_identity_review': review, 'independent_static_review': review,
                  'reconstruction_provenance': spec['generation_record'], 'reference_revision': VERSION,
                  'replaces': [old_id], 'reference_history': [history], 'ai_reconstruction_not_recovered_original': True}
        inventory['assets'].append(asset)
        provenance['assets'].append(origin)
        docs['asset-detail-plan-v2.3.json']['assets'].append(copy.deepcopy(asset))
        docs['storyboard.json']['image_plan']['assets'].append(
            {'id': new_id, 'title': asset['title'], 'path': str(path), 'used_by': [TARGET],
             'status': asset['status'], 'review_status': 'pass', 'current_reference': True})
        changes.append({'previous_asset_id': old_id, 'asset_id': new_id, 'order': idx + 1, 'role': ROLES[idx],
                        'previous_path': old_assets[old_id]['path'], 'previous_sha256': old_origins[old_id]['sha256'],
                        'path': str(path), 'sha256': spec['sha256'], 'real_dimensions_and_format': dims,
                        'source_class': spec['source_class'], 'review': review, 'generation_record': spec['generation_record']})
    for name, key in [('seedance-shot-prompts.json', 'reference_images'), ('storyboard.json', 'reference_images'),
                      ('asset-breakdown.json', 'references')]:
        row = target(docs[name])
        for change, ref in zip(changes, row[key]):
            ref.update(asset_id=change['asset_id'], path=change['path'], sha256=change['sha256'],
                       exists=True, review_status='pass', review_record=change['review']['record'], reference_revision=VERSION)
            ref.pop('quality_revision', None)
        if 'asset_ids' in row:
            row['asset_ids'] = [c['asset_id'] for c in changes]
        if 'opening_state_note' in row:
            row['opening_state_note'] = row['opening_state_note'].replace(PAIRS[0][0], PAIRS[0][1])
    summary = {'version': VERSION, 'shot_id': TARGET, 'baseline': str(baseline), 'mapping': str(mapping_path),
               'scope': 'Only V2S09 three reference bindings; other 31 shots exact; old records retained as history',
               'assets': changes, 'video_generated': False, 'oii_project_touched': False, 'paid_cli_calls': 0}
    for name, doc in docs.items():
        if name != 'voiceover-v2.3-snapshot.json':
            doc['version'] = VERSION
            doc['v2s09_reference_revision'] = copy.deepcopy(summary)
    notes = target(docs['production-notes-v2.3.json'])
    notes['source_provenance_ids'] = [c['asset_id'] for c in changes]
    notes['v2s09_previous_review_constraints'] = copy.deepcopy(notes['current_review_constraints'])
    notes['current_review_constraints'] = {c['asset_id']: c['review'].get('use_constraints', []) for c in changes}
    notes['v2s09_reference_revision'] = copy.deepcopy(summary)
    notes['current_decision'] = '本地v2.3.2仅更新V2S09三张参考；原v2.3.1记录保留，V2S23旧帝国武士参考不变。'
    full_invariants(before, docs)
    story_hash = digest_text(dump(docs['storyboard.json']))
    for name in ['seedance-shot-prompts.json', 'asset-breakdown.json']:
        docs[name]['storyboardSha256'] = story_hash
    progress = docs['production-progress-v2.3.json']
    progress.update(storyboard_sha256=story_hash, v2s09_references_refreshed=3, v2s09_reference_pending_review=0,
                    v2s09_cli_actual_charged_points=0)
    # Retained historical records are not all currently bound: report counts from actual shot bindings.
    bound = {r['asset_id'] for s in docs['seedance-shot-prompts.json']['shots'] for r in s.get('reference_images', [])}
    inventory['counts']['totalAssets'] = len(inventory['assets'])
    inventory['counts']['existing'] = sum(bool(a.get('exists')) for a in inventory['assets'])
    inventory['counts']['currentReferencedAssets'] = len(bound)
    for category in [old_assets[old]['category'] for old, _ in PAIRS]:
        inventory['counts']['byCategory'][category] += 1
    progress['current_reference_assets'] = len(bound)
    outputs = {n: dump(d) for n, d in docs.items()}
    for name in names:
        if name.startswith('voiceover-'):
            outputs[name] = (baseline / name).read_text()
        elif name.endswith('.md'):
            content = (baseline / name).read_text()
            if name in ['seedance-shot-prompts.md', 'director-script.md']:
                pattern = r'(^#{2,3} V2S09[^\n]*\n)(.*?)(?=^#{2,3} V2S\d|\Z)'
                match = re.search(pattern, content, flags=re.M | re.S)
                require(match is not None, 'Missing V09 Markdown section')
                section = match.group()
                for change in changes:
                    section = section.replace('[' + change['previous_asset_id'] + '](' + change['previous_path'] + ')',
                                              '[' + change['asset_id'] + '](' + change['path'] + ')')
                    section = section.replace(change['previous_asset_id'], change['asset_id'])
                content = content[:match.start()] + section + content[match.end():]
            content = content.replace('v2.3.1', 'v2.3.2', 1)
            if name == 'asset-breakdown.md':
                content += '\n### V2S09 现行参考 v2.3.2\n\n旧记录和文件保留供历史追溯；V2S23继续使用旧帝国武士。新增图均为AI受约束重建，不是找回的原作高清。\n\n| ID | 顺序/分工 | 现行文件 |\n|---|---|---|\n'
                for c in changes:
                    content += f"| {c['asset_id']} | {c['order']} / {c['role']} | [{Path(c['path']).name}]({c['path']}) |\n"
            elif name == 'production-progress.md':
                content += '\nV2S09参考修订v2.3.2：仅三张参考重做并经独立静帧审核，其他31镜逐镜字段及引用保持v2.3.1；32镜180秒、28镜165秒，V09动作/镜头/A轴向右/VO/无线电/6秒不变。未调用付费CLI、未操作Oii、未生成视频。\n'
            outputs[name] = content
    stage.mkdir(parents=True, exist_ok=True)
    for name, content in outputs.items():
        (stage / name).write_text(content)
    manifest = {'version': VERSION, 'status': 'staged_for_independent_review',
                'created_at': datetime.now().astimezone().isoformat(), 'baseline': str(baseline),
                'baseline_files_sha256': snap['files'], 'mapping': str(mapping_path), 'mapping_sha256': sha(mapping_path),
                'storyboard_sha256': story_hash, 'files': {n: sha(stage / n) for n in names}, 'assets': changes,
                'invariants': {'other_31_shots_exact_match': True, 'v09_execution_semantics_exact_match': True,
                               'v23_warrior_unchanged': True, 'shots': 32, 'edit_seconds': 180, 'generated_shots': 28,
                               'generation_seconds': 165, 'voiceover_unchanged': True, 'radio_unchanged': True,
                               'reference_order_role_unchanged': True, 'video_generated': False,
                               'oii_project_touched': False, 'paid_cli_calls': 0}}
    (stage / MANIFEST).write_text(dump(manifest))
    return manifest


def apply(stage, verification_path):
    stage, verification_path = stage.resolve(), verification_path.resolve()
    manifest = read(stage / MANIFEST)
    baseline = Path(manifest['baseline'])
    freeze_check(baseline)
    formal_unchanged(baseline, manifest['files'])
    receipt = read(verification_path)
    require(receipt.get('status') == 'pass' and receipt.get('reviewer'), 'Independent verifier pass required')
    require(receipt.get('staged_files_sha256') == manifest['files'], 'Receipt staged files mismatch')
    require(receipt.get('mapping_sha256') == manifest['mapping_sha256'] == sha(manifest['mapping']), 'Receipt mapping mismatch')
    require(receipt.get('staged_manifest_sha256') == sha(stage / MANIFEST), 'Receipt manifest mismatch')
    for check in ['other_31_shots_exact_match', 'v09_execution_semantics_exact_match', 'v23_warrior_unchanged',
                  'source_chain_and_old_history_preserved', 'all_three_actual_visual_reviews_pass']:
        require(receipt.get('checks', {}).get(check) is True, 'Independent check missing: ' + check)
    for name, digest in manifest['files'].items():
        require(sha(stage / name) == digest, 'Staged bytes changed: ' + name)
    for change in manifest['assets']:
        require(sha(change['path']) == change['sha256'], 'New image changed after review')
        require(sha(change['review']['record']) == change['review']['record_sha256'], 'Visual receipt changed')
        local_record(change['generation_record'], 'Generation record')
    for shot in read(stage / 'seedance-shot-prompts.json')['shots']:
        for ref in shot.get('reference_images', []):
            require(sha(ref['path']) == ref['sha256'], 'Bound reference changed: ' + ref['asset_id'])
    names = [n for n in manifest['files'] if n.endswith('.json')]
    full_invariants({n: read(baseline / n) for n in names}, {n: read(stage / n) for n in names})
    for name in manifest['files']:
        (PROJECT / name).write_bytes((stage / name).read_bytes())
    manifest.update(status='local_promoted_independently_verified_video_not_generated',
                    independent_verification=str(verification_path), independent_verification_sha256=sha(verification_path))
    (PROJECT / MANIFEST).write_text(dump(manifest))
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path)
    parser.add_argument('--mapping', type=Path)
    parser.add_argument('--stage', type=Path, default=PROJECT / 'staging-v2.3.2')
    parser.add_argument('--verification', type=Path, default=PROJECT / 'verification-v2.3.2.json')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if args.apply:
        result = apply(args.stage, args.verification)
    else:
        if not (args.baseline and args.mapping):
            parser.error('--baseline and --mapping required for staging')
        result = build(args.baseline, args.mapping, args.stage)
    print(dump({'status': result['status'], 'files': len(result['files']), 'stage': str(args.stage.resolve())}))
