#!/usr/bin/env python3
"""Offline CPU Whisper timestamps on selected normalized narration assets."""
import json,hashlib,sys
from pathlib import Path
import whisper,torch
E=Path(__file__).resolve().parents[1]/'production/intro-cg-v2/edit-180s-v1'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
torch.set_num_threads(4)
m=whisper.load_model('medium',device='cpu')
manifest=E/'voice/voiceover-manifest-post.json'
if not manifest.exists():manifest=E/'voice/voiceover-manifest.json'
for b in json.loads(manifest.read_text())['blocks']:
 if len(sys.argv)>1 and b['id'] not in sys.argv[1:]:continue
 p=E/'voice/blocks'/b['id']/'transcription.json'
 if p.exists() and json.loads(p.read_text()).get('source_sha256')==sha(b['path']):continue
 r=m.transcribe(b['path'],language='en',fp16=False,temperature=0,word_timestamps=True,condition_on_previous_text=False,verbose=None)
 r['source_sha256']=sha(b['path']);p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
 print(b['id'],r['text'],flush=True)
