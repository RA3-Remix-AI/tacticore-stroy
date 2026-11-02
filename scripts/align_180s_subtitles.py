#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Align frozen bilingual subtitle units to per-block Whisper word timestamps.
Uses post-placement VO windows when present; reports fuzzy/number normalization,
missing transcripts and low-coverage cases instead of claiming transcription approval.
"""
from pathlib import Path
import argparse,difflib,hashlib,json,re
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'production/intro-cg-v2/edit-180s-v1'
def read(p):return json.loads(Path(p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
SMALL={'zero':0,'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,'eleven':11,'twelve':12,'thirteen':13,'fourteen':14,'fifteen':15,'sixteen':16,'seventeen':17,'eighteen':18,'nineteen':19,'twenty':20,'thirty':30,'forty':40,'fifty':50,'sixty':60,'seventy':70,'eighty':80,'ninety':90}

def tokens(text,origin=None):
 out=[]
 for token in re.findall(r"[a-z]+(?:'[a-z]+)?|\d+",text.lower().replace('’',"'")):
  out.append({'text':token,'start':origin.get('start',0) if origin else None,'end':origin.get('end',0) if origin else None})
 return out

def canonical(items):
 result=[];i=0
 while i<len(items):
  values=[v['text'] for v in items[i:i+6]];count=1;value=values[0]
  if len(values)>=2 and values[:2]==['a','i']:value='ai';count=2
  elif len(values)>=3 and values[0]=='twenty' and values[1] in ['twenty','thirty','forty','fifty'] and values[2] in SMALL and SMALL[values[2]]<10:
   value=str(2000+SMALL[values[1]]+SMALL[values[2]]);count=3
  elif len(values)>=2 and values[0]=='twenty' and values[1] in ['twenty','thirty','forty','fifty']:
   value=str(2000+SMALL[values[1]]);count=2
  elif len(values)>=2 and values[:2]==['two','thousand']:
   count=2;number=2000
   if len(values)>count and values[count]=='and':count+=1
   while len(values)>count and values[count] in SMALL:number+=SMALL[values[count]];count+=1
   value=str(number)
  elif len(values)>=2 and values[0] in SMALL and values[1]=='hundred':
   number=SMALL[values[0]]*100;count=2
   if len(values)>count and values[count]=='and':count+=1
   while len(values)>count and values[count] in SMALL:number+=SMALL[values[count]];count+=1
   value=str(number)
  elif value in SMALL:
   number=SMALL[value]
   if number>=20 and len(values)>1 and values[1] in SMALL and SMALL[values[1]]<10:number+=SMALL[values[1]];count=2
   value=str(number)
  result.append({'text':value,'start':items[i]['start'],'end':items[i+count-1]['end']});i+=count
 return result

def whisper_words(data):
 words=data.get('words')
 if words is None:words=[w for s in data.get('segments',[]) for w in s.get('words',[])]
 return canonical([t for w in words for t in tokens(w.get('word',w.get('text','')),w)])

def align(target,spoken):
 a=[t['text'] for t in target];b=[t['text'] for t in spoken];mapping={};exact=0;fuzzy=[]
 for tag,a0,a1,b0,b1 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if tag=='equal':
   for x,y in zip(range(a0,a1),range(b0,b1)):mapping[x]=y;exact+=1
  elif tag=='replace' and b1>b0:
   for x in range(a0,a1):
    y=min(b1-1,b0+int((x-a0)*(b1-b0)/max(1,a1-a0)))
    ratio=difflib.SequenceMatcher(None,a[x],b[y]).ratio()
    mapping[x]=y;fuzzy.append({'target':a[x],'spoken':b[y],'similarity':round(ratio,3)})
 if not mapping:return {},0,fuzzy
 known=sorted(mapping)
 for i in range(len(a)):
  if i in mapping:continue
  left=max([x for x in known if x<i],default=None);right=min([x for x in known if x>i],default=None)
  if left is not None and right is not None:estimate=mapping[left]+(i-left)*(mapping[right]-mapping[left])/(right-left)
  elif left is not None:estimate=mapping[left]+i-left
  else:estimate=mapping[right]-(right-i)
  mapping[i]=min(len(b)-1,max(0,round(estimate)))
 # Preserve temporal ordering even with homophones and repeated short words.
 last=0
 for i in range(len(a)):mapping[i]=max(last,mapping[i]);last=mapping[i]
 return mapping,exact/max(1,len(a)),fuzzy

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--manifest');a=p.parse_args()
 post=E/'voice/voiceover-manifest-post.json';manifest=Path(a.manifest) if a.manifest else post if post.exists() else E/'voice/voiceover-manifest.json'
 voice=read(manifest);script_path=E/'script/narration-bilingual.json';script=read(script_path);parents={x['id']:x for x in script['segments']};units=script.get('subtitle_units') or [dict(u,parent_id=b['id']) for b in script['segments'] for u in b['subtitle_units']];placements={b['id']:b for b in voice['blocks']}
 output=[];report=[];missing=[]
 for pid,parent in parents.items():
  block=placements.get(pid);transcript=E/'voice/blocks'/pid/'transcription.json';group=[u for u in units if u['parent_id']==pid]
  if block is None or not transcript.exists():missing.append(pid);continue
  assert sha(block['path'])==block['sha256'];spoken=whisper_words(read(transcript));assert spoken,'Whisper word timestamps required: '+pid
  duration=float(block['duration']);start=float(block['start']);end=float(block['end']);speed=max(1,duration/(end-start-.15));assert speed<=1.08,'Placement exceeds allowed1.08speed'
  target=[];ranges=[]
  for unit in group:
   t=canonical(tokens(unit['en']));ranges.append((unit,len(target),len(target)+len(t)));target.extend(t)
  mapping,coverage,fuzzy=align(target,spoken);assert mapping,'No usable word alignment for '+pid
  last_end=start
  for unit,first,last in ranges:
   if last<=first:continue
   begin=start+float(spoken[mapping[first]]['start'])/speed;finish=start+float(spoken[mapping[last-1]]['end'])/speed
   begin=max(start,begin,last_end);finish=min(end,max(begin+.15,finish+.07));last_end=finish
   output.append({'id':unit['id'],'parent_id':pid,'start':round(begin,3),'end':round(finish,3),'en':unit['en'],'zh':unit['zh'],'timing_source':'Whisper word timestamps matched to frozen script with canonicalized numbers/hyphens and reported fuzzy tokens','block_exact_token_coverage':round(coverage,3),'speed':round(speed,6)})
  report.append({'id':pid,'exact_token_coverage':round(coverage,3),'fuzzy_pairs':fuzzy,'whisper_transcription_sha256':sha(transcript),'status':'review_needed' if coverage<.72 else 'alignment_candidate','speed':speed,'target_window':[start,end]})
 result={'status':'alignment_candidate_pending_review' if not missing else 'incomplete','voice_manifest':str(manifest),'voice_manifest_sha256':sha(manifest),'narration_sha256':sha(script_path),'segments':output,'blocks':report,'missing_blocks':missing,'limitations':'Timing is based on decoded ASR words; this is not a listening or pronunciation approval. Numeric year normalization and approximate proper-name matches are explicitly reported. Subtitle text remains frozen author wording.'}
 dest=E/'voice/subtitle-alignment.json';tmp=dest.with_suffix('.json.tmp');tmp.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');tmp.replace(dest)
 print(json.dumps({'aligned_units':len(output),'missing_blocks':missing,'review_needed':[b['id'] for b in report if b['status']=='review_needed']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
