from pathlib import Path
import subprocess,json,hashlib,struct
E=Path(__file__).resolve().parents[1];V=E/'verification';R=E.parents[2]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def probe(p):return json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(p)]))
results={}
for name in ['intro-cg-180s-v1-en-vo-bilingual.mp4','intro-cg-180s-v1-mobile.mp4']:
 p=E/'delivery'/name;d=probe(p);video=next(s for s in d['streams'] if s['codec_type']=='video');audio=next(s for s in d['streams'] if s['codec_type']=='audio');assert video['nb_read_frames']=='5400';assert float(d['format']['duration'])==180;assert video['pix_fmt']=='yuv420p';assert len(d['streams'])==2
 atoms=[]
 with p.open('rb') as f:
  while True:
   off=f.tell();h=f.read(8)
   if len(h)<8:break
   n,tag=struct.unpack('>I4s',h)
   if n==1:n=struct.unpack('>Q',f.read(8))[0]
   if n==0:break
   atoms.append((tag.decode(),off,n));f.seek(off+n)
 assert next(a[1] for a in atoms if a[0]=='moov')<next(a[1] for a in atoms if a[0]=='mdat')
 results[name]={'sha256':sha(p),'bytes':p.stat().st_size,'probe':d,'atoms':atoms}
 out=subprocess.run(['ffmpeg','-hide_banner','-i',str(p),'-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
 results[name]['loudness']=json.JSONDecoder().raw_decode(out[out.rfind('{'):])[0]
for t in [2,7,29,85.9,132,138,151.5,154,163,171,178]:
 p=E/'delivery/intro-cg-180s-v1-en-vo-bilingual.mp4';subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',str(p),'-frames:v','1',str(V/f'final-{t}.png')],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-ss','85.9','-i',str(E/'delivery/intro-cg-180s-v1-mobile.mp4'),'-frames:v','1',str(V/'mobile-85.9.png')],check=True)
(V/'final-media-checks.json').write_text(json.dumps(results,indent=2))
print(json.dumps({k:{'bytes':v['bytes'],'frames':v['probe']['streams'][0]['nb_read_frames'],'loudness':v['loudness']} for k,v in results.items()},indent=2))
