#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build local portable full and overlay V2S09 reference packages after promotion."""
from pathlib import Path
import hashlib, html, json, re, shutil, zipfile
R=Path(__file__).resolve().parents[1]
B=R/'production/intro-cg-v2'; P=B/'project'; D=B/'delivery/local-v2.3.2'
read=lambda p:json.loads(Path(p).read_text())
dump=lambda x:json.dumps(x,ensure_ascii=False,indent=2)+'\n'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()

def build():
    manifest=read(P/'v2.3.2-integration-manifest.json')
    assert manifest['status']=='local_promoted_independently_verified_video_not_generated'
    for n,h in manifest['files'].items(): assert sha(P/n)==h
    oldzip=B/'delivery/local-v2.3.1/intro-cg-v2.3.1-local-package.zip'
    pack=D/'package'
    pack.mkdir(exist_ok=True)
    with zipfile.ZipFile(oldzip) as z:z.extractall(pack)
    oldindex=(pack/'index.html').read_text()
    (pack/'unit-reference-comparison-v2.3.1.html').write_text(oldindex)
    mapping=read(D/'v2s09-reference-mapping.json')
    paths=read(B/'delivery/local-v2.3.1/package-reference-map.json')
    for a in mapping['assets']:
        paths[a['path']]=('images/' if a['id']=='V09_INFANTRY_START' else 'references/')+a['id']+'-'+Path(a['path']).name
        for s in a['sources']:
            p=s['path_or_url']
            if p not in paths: paths[p]='source-originals/'+Path(p).name
    # Portable working Markdown retains historical inventory rows too. Include
    # their linked local images so those links survive moving the full package.
    for name in manifest['files']:
        if not name.endswith('.md'):
            continue
        for src in re.findall(r'\]\(([^)]+)\)', (P/name).read_text()):
            if src.startswith('/') and src not in paths:
                source = Path(src)
                if not source.is_file():
                    raise FileNotFoundError('Linked historical asset missing: '+src)
                paths[src] = 'historical-assets/'+sha(source)[:12]+'-'+source.name
    for src,dst in paths.items():
        f=pack/dst;f.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,f)
    def portable(t):
        for src,dst in sorted(paths.items(),key=lambda v:len(v[0]),reverse=True):t=t.replace(src,dst)
        return t
    for name in manifest['files']:
        shutil.copy2(P/name,pack/'verified-project'/name)
        (pack/name).write_text(portable((P/name).read_text()))
    # Portable working copies have their own storyboard digest. The verified-project
    # copies and records retain all original evidence hashes and absolute paths.
    portable_story_sha=sha(pack/'storyboard.json')
    for n in ['seedance-shot-prompts.json','asset-breakdown.json']:
        d=read(pack/n);d['storyboardPath']='storyboard.json';d['storyboardSha256']=portable_story_sha
        (pack/n).write_text(dump(d))
    for name in ['subject-generation.json','scene-generation.json','visual-review.json','v2s09-reference-mapping.json']:
        shutil.copy2(D/name,pack/'records'/name)
    for name in ['verification-v2.3.2.json','v2.3.2-integration-manifest.json']:
        shutil.copy2(P/name,pack/'records'/name)
    (D/'package-reference-map.json').write_text(dump(paths))
    (pack/'records/package-reference-map-v2.3.2.json').write_text(dump(paths))
    (pack/'records/v2s09-completion-note.json').write_text(dump({
        'version':'2.3.2','status':'three_reference_images_independently_reviewed_and_promoted',
        'note':'Original generation records are retained unchanged. Their generating/pending labels describe the time of generation; visual-review.json and verification-v2.3.2.json contain subsequent completed reviews.',
        'historical_asset_records':'Old asset rows and historical used_by/current_reference metadata are preserved for provenance; current shot reference_images/references are authoritative. V2S23 continues using D23_IMPERIAL_WARRIOR.',
        'portable_working_copies':'Root documents replace known image paths with package-relative paths. verified-project contains exact original formal bytes; records retain original hashes and paths for evidence.',
        'video_generated':False,'oii_project_touched':False}))
    css='body{margin:0;background:#141922;color:#eef2f8;font:16px/1.6 system-ui}main{max-width:1400px;margin:auto;padding:28px}h1{font-size:30px}p,small{color:#bdc7d5}section{padding:20px 0 50px;border-top:1px solid #344050}.pair{display:grid;grid-template-columns:1fr 1fr;gap:24px}img{width:100%;max-height:750px;object-fit:contain;background:#202936;border-radius:8px}a{color:#a6d0ff}figcaption{margin:12px 0}figure{margin:0}@media(max-width:700px){.pair{grid-template-columns:1fr}}'
    out=['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>v2.3.2 · V2S09参考重制</title><style>'+css+'</style><main>',
         '<h1>v2.3.2 · V2S09参考重制</h1><p>本镜三张参考已重新生成、经独立静帧审核并接入正式稿。依次使用完整方阵起态、弓箭少女身份、帝国武士身份参考；不再将旧三图绑定到V2S09。</p>',
         '<p>保留向右齐步行进、武器放低、等速侧向运镜及6秒时长。其他31镜、旁白与无线电不变。人物与装备完整入画，旗杆和脚部边距较紧，使用时不要继续裁切或放大。灰底人物图只约束外观，场景与光照以第一张为准。</p>',
         '<p>新图为AI受约束重建，不是原作高清。旧图保留作追溯；V2S23仍用原帝国武士图。静帧通过不代表视频动作已通过；本轮未操作Oii，未生成视频。</p>',
         '<p><a href="seedance-shot-prompts.md">32镜提示词</a> · <a href="director-script.md">导演稿</a> · <a href="scene-gallery.html">v2.3历史场景预览</a> · <a href="unit-reference-comparison-v2.3.1.html">v2.3.1历史单位对照</a></p>']
    for a,c in zip(mapping['assets'],manifest['assets']):
        old=paths[c['previous_path']];new=paths[a['path']]
        out.append('<section><h2>'+html.escape(a['title'])+'</h2><small>'+html.escape(a['id'])+' · 新图 '+str(c['real_dimensions_and_format']['width'])+'×'+str(c['real_dimensions_and_format']['height'])+'</small><div class="pair"><figure><figcaption>旧参考 · 已退出现行V2S09绑定</figcaption><a href="'+old+'"><img src="'+old+'" loading="lazy"></a></figure><figure><figcaption>新参考 · 已审核并绑定V2S09</figcaption><a href="'+new+'"><img src="'+new+'" loading="lazy"></a></figure></div></section>')
    out.append('</main></html>')
    (pack/'index.html').write_text('\n'.join(out))
    (D/'v2s09-reference-comparison.html').write_text('\n'.join(out).replace('src="','src="package/').replace('href="','href="package/'))
    (pack/'README.txt').write_text('弈核 CG v2.3.2 · V2S09三图参考修订\n\n本完整包可独立解压使用。index.html查看三组新旧对照；seedance-shot-prompts.md/.json为32镜提示词。根目录工作副本使用包内相对图片路径。verified-project/保留本机正式文稿逐字备份，records/保留审核、生成及来源记录；其中绝对路径用于历史追溯，无需访问这些路径即可预览和使用现行参考。\n\n本轮仅替换V2S09三图，其他31镜、动作、运镜、旁白、无线电及180秒总时长不变。V2S23继续使用旧帝国武士。旧资产行保留历史元数据，实际现行引用以逐镜reference_images/references为准。所有新图为AI受约束重建，不能称为找回的原作高清。\n\n生成记录中的generating/pending是当时状态，后续完成状态见visual-review.json和verification-v2.3.2.json；未篡改旧日志。\n\n不裁切人物装备、旗尖、脚部；人物灰底只作身份约束。静帧审核不是视频动作验收。未操作Oii，未生成视频。\n\n替换包使用方式：覆盖解压到v2.3.1完整包目录；它只含新增或变更文件，不能独立使用。\n')
    with zipfile.ZipFile(oldzip) as old:
        oldhash={n:hashlib.sha256(old.read(n)).hexdigest() for n in set(old.namelist())}
    full=D/'intro-cg-v2.3.2-local-package.zip'
    delta=D/'intro-cg-v2.3.2-v2s09-reference-replacement.zip'
    entries=sorted(p for p in pack.rglob('*') if p.is_file())
    with zipfile.ZipFile(full,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in entries:z.write(f,str(f.relative_to(pack)))
    with zipfile.ZipFile(delta,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in entries:
            n=str(f.relative_to(pack))
            if oldhash.get(n)!=sha(f):z.write(f,n)
    print(dump({'full':str(full),'full_bytes':full.stat().st_size,'replacement':str(delta),'replacement_bytes':delta.stat().st_size,'files':len(entries)}))

if __name__=='__main__':build()
