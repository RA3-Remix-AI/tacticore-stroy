#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Read-only live billing and downloaded-video metadata; writes runtime cost-report only."""
from pathlib import Path
import datetime,hashlib,json,shutil,subprocess,os
R=Path(__file__).resolve().parents[1]/'production/intro-cg-v2/video-v2.3.2'
CLI=shutil.which('oiioii') or str(Path.home()/'.local/bin/oiioii')
PROBE=shutil.which('ffprobe') or '/opt/homebrew/bin/ffprobe'
def read(p):return json.loads(Path(p).read_text())
def query(a):
 r=subprocess.run([CLI,'--json']+a,capture_output=True,text=True,timeout=90)
 try:return json.loads(r.stdout)
 except ValueError:return {'ok':False,'error':{'code':'NON_JSON_RESPONSE'}}
def main():
 states=[]
 for p in sorted(list((R/'shots').glob('*.json'))+list((R/'quality-corrections').glob('*/shots/*.json'))):
  state=read(p);state['_generation_stage']='quality_correction' if 'quality-corrections' in p.parts else 'original';states.append(state)
 uris=sorted({u for s in states for u in s.get('downloads',{})})
 batches=[query(['points','cost']+uris[i:i+20]) for i in range(0,len(uris),20)]
 costs={'ok':all(b.get('ok') for b in batches),'data':{'entries':[e for b in batches for e in b.get('data',{}).get('entries',[])]},'batches':batches}
 entries={e['uri']:e for e in costs.get('data',{}).get('entries',[])}
 ledger=query(['points','logs','--days','1','--limit','50']);balance=query(['points','balance'])
 start=read(R/'authorization-and-baseline.json')['recorded_at'];logs=[e for e in ledger.get('data',{}).get('entries',[]) if e.get('createdAt','')>=start]
 rows=[];seen=set();technical=[]
 for state in states:
  row={'shot_id':state['shot_id'],'generation_stage':state['_generation_stage'],'generation_status':state['status'],'task_id':state.get('task_id'),'outputs':[]}
  for u,d in state.get('downloads',{}).items():
   if u in seen:continue
   path=Path(d.get('path',''));expected=d.get('sha256')
   if not path.is_file() or not expected:continue
   digest=hashlib.sha256(path.read_bytes()).hexdigest();assert digest==expected
   p=subprocess.run([PROBE,'-v','error','-show_streams','-show_format','-of','json',str(path)],capture_output=True,text=True,check=True);probe=json.loads(p.stdout)
   vs=[s for s in probe['streams'] if s.get('codec_type')=='video'];a=[s for s in probe['streams'] if s.get('codec_type')=='audio']
   item={'uri':u,'sha256':digest,'bytes':path.stat().st_size,'duration_seconds':float(probe['format']['duration']),'dimensions':[[v.get('width'),v.get('height')] for v in vs],'audio_tracks':len(a),'cost':entries.get(u,{'status':'unavailable'})}
   if not vs or any([v.get('width'),v.get('height')]!=[1280,720] for v in vs):technical.append({'shot':state['shot_id'],'issue':'Missing video or dimensions differ from1280x720'})
   row['outputs'].append(item);seen.add(u)
  rows.append(row)
 archives=[]
 for p in (R/'attempts').glob('*/attempt-*-failed.json'):
  d=read(p);task=d.get('latest_poll',{}).get('response',{}).get('data',{}).get('task',{})
  archives.append({'shot_id':d['shot_id'],'task_id':d.get('task_id'),'error':task.get('error'),'output_uris':task.get('resourceUris',[]),'billing_status':'No output URI for points-cost lookup. No task-ID-matched charge/refund in exposed ledger; exact failed-attempt billing not independently attributable. Do not treat absent output as proof of zero charge.'})
 outputs=[o for r in rows for o in r['outputs']];charged={u:e for u,e in entries.items() if e.get('status')=='charged' and isinstance(e.get('chargedAmount'),(int,float))}
 report={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Original and separately retained quality-correction outputs; no image cost. Successful-output charge uses live points cost chargedAmount; failed-attempt attribution may be unavailable.',
  'downloaded_shots':len({r['shot_id'] for r in rows if r['outputs']}),'original_downloaded_outputs':sum(len(r['outputs']) for r in rows if r['generation_stage']=='original'),'correction_downloaded_outputs':sum(len(r['outputs']) for r in rows if r['generation_stage']=='quality_correction'),'downloaded_outputs':len(outputs),'downloaded_total_seconds':round(sum(o['duration_seconds'] for o in outputs),4),
  'settled_output_count':len(charged),'settled_output_consumed_points':sum(abs(e['chargedAmount']) for e in charged.values()),
  'remaining_unsettled_output_uris':[u for u in uris if u not in charged],'planned_generated_seconds':165,'estimated_generation_points':3630,
  'current_balance':balance,'account_ledger_since_runtime_start':logs,'account_ledger_net_consumed_points':-sum(e.get('amount',0) for e in logs),
  'account_ledger_scope_caveat':'Account-wide entries since runtime start; raw task UUIDs can differ from async task IDs. Refund/freeze-return is not automatically attributable to a shot. Some in-flight or returned entries can settle asynchronously.',
  'ledger_has_more':ledger.get('data',{}).get('hasMore'),'first_attempt_archives':archives,'technical_issues':technical,'shots':rows,'live_cost_response':costs}
 tmp=R/'cost-report.json.tmp';tmp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');os.replace(tmp,R/'cost-report.json')
 print(json.dumps({k:report[k] for k in ['downloaded_shots','downloaded_total_seconds','settled_output_count','settled_output_consumed_points','account_ledger_net_consumed_points','technical_issues']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
