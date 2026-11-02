#!/usr/bin/env python3
"""Stage a LOCAL v2.3.1 unit-reference quality revision from a frozen v2.3.

No external service, image generation, upload, pricing call, or git operation.
Same asset IDs, order, usage roles, story actions, camera, VO/radio and timing.
Build: --baseline PATH --mapping PATH [--stage PATH]
Promote: --apply --stage PATH --verification PATH (independent receipt required).

Mapping shape:
{"status":"parent_confirmed_mapping", "assets":[
 {"id":"R_KING", "path":"/absolute/new.png", "sha256":"...",
  "source_description":"...", "sources":[{"path_or_url":"...", ...}],
  "review":{"status":"pass", "reviewer":"independent reviewer",
            "sha256":"same image digest", "record":"/review.json"}}
]}
An absent review stages pending metadata; promotion is blocked until the
mapping supplies independent pass evidence and the rebuilt stage is verified.
"""
import argparse
import copy
import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'production/intro-cg-v2/project'
IDS = {'R_KING', 'R_RONIN', 'R_TSUNAMI', 'R_ARCHER', 'R_RAZOR', 'R_SEAWING'}
VERSION = '2.3.1'


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read(path):
    return json.loads(Path(path).read_text())


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def text_sha(value):
    return hashlib.sha256(value.encode()).hexdigest()


def metadata(path):
    result = subprocess.run(['/usr/bin/sips', '-g', 'pixelWidth', '-g', 'pixelHeight', '-g', 'format', str(path)],
                            check=True, capture_output=True, text=True)
    fields = dict(line.strip().split(':', 1) for line in result.stdout.splitlines() if ':' in line)
    return {'width': int(fields['pixelWidth']), 'height': int(fields['pixelHeight']),
            'format': fields['format'].strip().upper()}


def freeze_check(baseline):
    snap = read(baseline / 'snapshot-manifest.json')
    require(all(sha(baseline / name) == digest for name, digest in snap['files'].items()),
            'Frozen baseline bytes changed')
    return snap


def formal_unchanged(baseline, names):
    require(all((PROJECT / name).is_file() and sha(PROJECT / name) == sha(baseline / name) for name in names),
            'Current formal documents changed since snapshot; preserve and rebase before proceeding')


def protected_shots(doc):
    """Everything per shot except the actual reference file/review binding."""
    shots = copy.deepcopy(doc['shots'])
    for shot in shots:
        for ref in shot.get('reference_images', shot.get('references', [])):
            for key in ['path', 'sha256', 'exists', 'review_status', 'review_record', 'quality_revision']:
                ref.pop(key, None)
    return shots


def invariants(before_video, video, before_story, story):
    require(protected_shots(before_video) == protected_shots(video),
            'Prompt shot semantic fields changed (including action/camera/VO/radio/order/role)')
    require(protected_shots(before_story) == protected_shots(story),
            'Storyboard shot semantic fields changed')
    shots = video['shots']
    require(len(shots) == 32 and sum(s['cut_duration_seconds'] for s in shots) == 180,
            '32-shot/180-second invariant failed')
    require(sum(s['plan_type'] == 'generate_video' for s in shots) == 28 and
            sum(s['generation_duration_seconds'] for s in shots) == 165, '28-shot/165-second invariant failed')
    require(all(not s.get('uploaded') and not s.get('submitted') and not s.get('ready_for_submission') for s in shots),
            'Video readiness/submission flags must remain false')
    require(all(len(s.get('reference_images', [])) <= 5 for s in shots), 'Reference count exceeded')


def build(baseline, mapping_path, stage):
    baseline, mapping_path, stage = baseline.resolve(), mapping_path.resolve(), stage.resolve()
    require(stage != PROJECT and PROJECT not in stage.parents or stage.name.startswith('staging-v2.3.1'),
            'Stage must be separate from formal project files')
    freeze_check(baseline)
    old_manifest = read(baseline / 'v2.3-integration-manifest.json')
    names = list(old_manifest['files'])
    formal_unchanged(baseline, names)
    mapping = read(mapping_path)
    require(mapping.get('status') == 'parent_confirmed_mapping', 'Parent-confirmed mapping required')
    specs = {row['id']: row for row in mapping['assets']}
    require(len(mapping['assets']) == 6 and set(specs) == IDS, 'Exactly the six agreed identity IDs are required')
    docs = {name: read(baseline / name) for name in names if name.endswith('.json')}
    video, story = docs['seedance-shot-prompts.json'], docs['storyboard.json']
    old_video, old_story = copy.deepcopy(video), copy.deepcopy(story)
    inventory, provenance = docs['asset-breakdown.json'], docs['asset-provenance-v2.3.json']
    assets = {row['id']: row for row in inventory['assets']}
    origins = {row['id']: row for row in provenance['assets']}
    changes, path_changes = {}, {}
    for rid, spec in specs.items():
        path = Path(spec['path']).resolve()
        require(path.is_file(), 'Missing image: ' + str(path))
        digest = sha(path)
        require(spec.get('sha256') == digest, 'Mapping must bind exact image hash: ' + rid)
        require(str(path) != assets[rid]['path'], 'Keep the original low-resolution source file: ' + rid)
        require(spec.get('source_description') and spec.get('sources'), 'Source chain required: ' + rid)
        sources = copy.deepcopy(spec['sources'])
        for source in sources:
            source_path = source.get('path_or_url', source.get('path', ''))
            require(source_path, 'Every source needs a path_or_url or path: ' + rid)
            if source_path.startswith('/'):
                require(Path(source_path).is_file(), 'Missing source: ' + source_path)
                require(source.get('sha256') in [None, sha(source_path)], 'Source hash mismatch: ' + source_path)
                source.update(exists=True, sha256=sha(source_path))
        review = copy.deepcopy(spec.get('review', {'status': 'pending_independent_static_review'}))
        accepted = review.get('status') == 'pass'
        if accepted:
            require(review.get('reviewer') and review.get('sha256') == digest and review.get('record'),
                    'Independent review must name reviewer, record and exact image hash: ' + rid)
            review_path = Path(review['record'])
            require(review_path.is_file(), 'Review record does not exist: ' + str(review_path))
            review['record_sha256'] = sha(review_path)
        dims = metadata(path)
        old_origin, old_asset = copy.deepcopy(origins[rid]), copy.deepcopy(assets[rid])
        path_changes[old_asset['path']] = str(path)
        changes[rid] = {'asset_id': rid, 'previous_path': old_asset['path'],
                        'previous_sha256': old_origin['sha256'], 'path': str(path), 'sha256': digest,
                        'real_dimensions_and_format': dims, 'used_by_shots': old_asset['used_by_shots'],
                        'review': review, 'scope': 'Reference clarity only; identity/order/roles/action unchanged'}
        history = {'revision': '2.3', 'reason': 'Superseded low-clarity reference; retained for provenance',
                   'snapshot': str(baseline), 'asset_record': old_asset, 'provenance_record': old_origin}
        assets[rid].update(path=str(path), sha256=digest, real_dimensions_and_format=dims,
                           source=spec['source_description'], exists=True,
                           image_generation_input_references=[s.get('path_or_url', s.get('path')) for s in sources],
                           reconstruction_provenance=copy.deepcopy(spec.get('generation_record', {})),
                           status='static_visual_review_passed' if accepted else 'generated_pending_visual_review',
                           review_status='pass' if accepted else 'pending_independent_static_review',
                           review_evidence=review, quality_revision=VERSION)
        assets[rid].setdefault('quality_history', []).append(history)
        origins[rid].update(actual_path=str(path), sha256=digest, real_dimensions_and_format=dims,
                            source_description=spec['source_description'], sources=sources,
                            reconstruction_provenance=copy.deepcopy(spec.get('generation_record', {})),
                            independent_identity_review=review, independent_static_review=review,
                            quality_revision=VERSION)
        origins[rid].setdefault('quality_history', []).append(history)
        # The classification is inherited: an AI reconstruction is never recast as EA original art.
        require(spec.get('source_class', old_origin['source_class']) == old_origin['source_class'],
                'Quality refresh cannot silently change source classification: ' + rid)

    for doc, refkey in [(video, 'reference_images'), (story, 'reference_images'), (inventory, 'references')]:
        for shot in doc['shots']:
            for ref in shot.get(refkey, []):
                rid = ref['asset_id']
                if rid in changes:
                    change = changes[rid]
                    ref.update(path=change['path'], sha256=change['sha256'], exists=True,
                               review_status=assets[rid]['review_status'],
                               review_record=change['review'].get('record', rid), quality_revision=VERSION)
    for row in story['image_plan']['assets']:
        if row['id'] in changes:
            row.update(path=changes[row['id']]['path'], status=assets[row['id']]['status'],
                       review_status=assets[row['id']]['review_status'])
    summary = {'version': VERSION, 'baseline': str(baseline), 'mapping': str(mapping_path),
               'asset_ids': list(specs), 'scope': 'Unit-reference image clarity only; story and execution text unchanged',
               'assets': list(changes.values()), 'video_uploaded': False, 'video_submitted': False,
               'oii_project_touched': False, 'paid_cli_calls': 0}
    if mapping.get('source_search'):
        summary['source_search'] = copy.deepcopy(mapping['source_search'])
    for name, doc in docs.items():
        if name != 'voiceover-v2.3-snapshot.json':
            doc.update(version=VERSION, unit_reference_quality_revision=copy.deepcopy(summary))
    for row in docs['production-notes-v2.3.json']['shots']:
        affected = [rid for rid, change in changes.items() if row['shot_id'] in change['used_by_shots']]
        if affected:
            row['unit_reference_quality_revision'] = {rid: changes[rid] for rid in affected}
            constraints = row.setdefault('current_review_constraints', {})
            for rid in affected:
                constraints[rid] = copy.deepcopy(changes[rid]['review'].get('use_constraints', []))
    invariants(old_video, video, old_story, story)
    story_hash = text_sha(dump(story))
    for doc in [video, inventory]:
        doc.update(storyboardPath=str(PROJECT / 'storyboard.json'), storyboardSha256=story_hash)
    progress = docs['production-progress-v2.3.json']
    progress.update(storyboard_sha256=story_hash,
                    unit_references_refreshed=6,
                    unit_reference_refresh_pending_review=sum(a['review'].get('status') != 'pass' for a in changes.values()),
                    unit_reference_refresh_cli_points=0)
    outputs = {name: dump(doc) for name, doc in docs.items()}
    # Retain the frozen VO snapshots byte-for-byte, including their historical version label.
    outputs['voiceover-v2.3-snapshot.json'] = (baseline / 'voiceover-v2.3-snapshot.json').read_text()
    for name in names:
        if name.endswith('.md'):
            content = (baseline / name).read_text()
            for old_path, new_path in path_changes.items():
                content = content.replace('](' + old_path + ')', '](' + new_path + ')')
            content = re.sub(r'v2\.3(?![.\d])', 'v2.3.1', content, count=1)
            if name == 'seedance-shot-prompts.md':
                for rid in specs:
                    content = re.sub(r'(\[' + re.escape(rid) + r'\]\([^\n]*?；审核：)[^。\n]*',
                                     lambda m, rid=rid: m[1] + assets[rid]['review_status'], content)
            if name == 'production-progress.md':
                content += '\n单位参考清晰度修订 v2.3.1：6个身份ID保持不变，原低清来源保留于冻结快照及 quality_history；32镜180秒、28镜165秒、动作/运镜/VO/无线电保持v2.3。该修订未调用付费CLI、未操作Oii、未生成视频。\n'
            outputs[name] = content
        elif name not in outputs:
            outputs[name] = (baseline / name).read_text()
    stage.mkdir(parents=True, exist_ok=True)
    for name, content in outputs.items():
        (stage / name).write_text(content)
    manifest = {'version': VERSION, 'status': 'staged_for_independent_review', 'created_at': datetime.now().astimezone().isoformat(),
                'baseline': str(baseline), 'baseline_files_sha256': {name: sha(baseline / name) for name in names},
                'mapping': str(mapping_path), 'mapping_sha256': sha(mapping_path), 'storyboard_sha256': story_hash,
                'files': {name: sha(stage / name) for name in outputs}, 'assets': list(changes.values()),
                'invariants': {'shots': 32, 'edit_seconds': 180, 'generated_shots': 28, 'generation_seconds': 165,
                               'shot_semantics_unchanged': True, 'voiceover_unchanged': True, 'radio_unchanged': True,
                               'reference_id_order_role_unchanged': True, 'video_submitted': False,
                               'oii_project_touched': False, 'paid_cli_calls': 0}}
    (stage / 'v2.3.1-integration-manifest.json').write_text(dump(manifest))
    return manifest


def apply(stage, verification_path):
    stage, verification_path = stage.resolve(), verification_path.resolve()
    manifest = read(stage / 'v2.3.1-integration-manifest.json')
    baseline = Path(manifest['baseline'])
    freeze_check(baseline)
    formal_unchanged(baseline, manifest['files'])
    verification = read(verification_path)
    require(verification.get('status') == 'pass' and verification.get('reviewer'), 'Independent verifier pass required')
    require(verification.get('staged_files_sha256') == manifest['files'], 'Independent receipt does not match staged bytes')
    require(verification.get('mapping_sha256') == manifest['mapping_sha256'], 'Independent receipt mapping mismatch')
    require(sha(manifest['mapping']) == manifest['mapping_sha256'], 'Mapping changed since staging')
    require(all(sha(stage / name) == digest for name, digest in manifest['files'].items()), 'Staged file changed after review')
    require(verification.get('checks', {}).get('shot_semantics_exact_v23_match') is True,
            'Independent receipt must verify exact v2.3 shot semantics')
    for change in manifest['assets']:
        require(change['review'].get('status') == 'pass', 'Current asset lacks independent pass: ' + change['asset_id'])
        require(sha(change['review']['record']) == change['review']['record_sha256'], 'Asset review record changed')
    for shot in read(stage / 'seedance-shot-prompts.json')['shots']:
        for ref in shot.get('reference_images', []):
            require(sha(ref['path']) == ref['sha256'], 'Reference image changed after staging: ' + ref['asset_id'])
    invariants(read(baseline / 'seedance-shot-prompts.json'), read(stage / 'seedance-shot-prompts.json'),
               read(baseline / 'storyboard.json'), read(stage / 'storyboard.json'))
    for name in manifest['files']:
        (PROJECT / name).write_bytes((stage / name).read_bytes())
    manifest.update(status='local_promoted_independently_verified_video_not_generated',
                    independent_verification=str(verification_path), independent_verification_sha256=sha(verification_path))
    (PROJECT / 'v2.3.1-integration-manifest.json').write_text(dump(manifest))
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path)
    parser.add_argument('--mapping', type=Path)
    parser.add_argument('--stage', type=Path, default=PROJECT / 'staging-v2.3.1')
    parser.add_argument('--verification', type=Path, default=PROJECT / 'verification-v2.3.1.json')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if args.apply:
        result = apply(args.stage, args.verification)
    else:
        parser.error('--baseline and --mapping required for staging') if not (args.baseline and args.mapping) else None
        result = build(args.baseline, args.mapping, args.stage)
    print(dump({'status': result['status'], 'files': len(result['files']), 'stage': str(args.stage.resolve())}))
