from pathlib import Path
import subprocess,json,whisper,torch,hashlib
E=Path(__file__).resolve().parents[1];v=E/'verification';p=E/'delivery/intro-cg-180s-v2-sound.mp4';s=json.loads((E.parent/'edit-180s-v1/script/narration-bilingual.json').read_text());torch.set_num_threads(4);model=whisper.load_model('medium',device='cpu');out=[]
for b in s['segments']:
 wav=v/'mixed-window.wav';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(b['start']),'-i',str(p),'-t',str(b['end']-b['start']),'-vn','-ar','16000','-ac','1',str(wav)],check=True)
 r=model.transcribe(str(wav),language='en',fp16=False,temperature=0,condition_on_previous_text=False,verbose=None)
 out.append({'id':b['id'],'target':b['en'],'transcribed':r['text']});print(b['id'],r['text'],flush=True)
(v/'final-mix-asr.json').write_text(json.dumps({'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'blocks':out,'limitations':'Automated ASR on actual final mixed27windows; no subjective listening.'},indent=2))
