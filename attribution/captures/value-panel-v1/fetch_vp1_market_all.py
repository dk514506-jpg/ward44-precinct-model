#!/usr/bin/env python3
"""VP1 market leg: fetch every csik-bsws source row for axis pin10, 11 chunks.
Allowed host only; one chunk-log row per attempt; 3 bounded retries; 5 MB gate."""
import csv, hashlib, os, subprocess
from datetime import datetime, timezone
ROOT=os.path.dirname(os.path.abspath(__file__)); BULK=os.path.join(ROOT,'bulk')
LOG=os.path.join(ROOT,'chunk-log.csv'); DC='https://datacatalog.cookcountyil.gov'; Q='$'
FIELDS=['fetch_id','host','kind','url','attempt','http_status','bytes','sha256','status','reason_code','recorded_at']
MAX=5*1024*1024
COLS='keypin,pins,year,township,address,finalmarketvalue'
def now(): return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
axis=sorted({r['pin10'] for r in csv.DictReader(l for l in open('/home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv',newline='',encoding='utf-8') if not l.startswith('#'))})
size=(len(axis)+10)//11
cs=[axis[i:i+size] for i in range(0,len(axis),size)]
with open(LOG,'a',newline='') as fh:
 w=csv.DictWriter(fh,fieldnames=FIELDS)
 for i,pins in enumerate(cs):
  ins=','.join("'"+p+"'" for p in pins)
  url=(DC+'/resource/csik-bsws.csv?'+Q+'where=substring(replace(keypin,%27-%27,%27%27),1,10)%20IN%20('+ins+')&'+Q+'select='+COLS+'&'+Q+'order=:id&'+Q+'limit=50000')
  path=os.path.join(BULK,'market-axis-chunk-%02d.csv'%i)
  for a in range(1,4):
   p=subprocess.run(['curl','-4','-sS','-L','-m','90','-o',path,'-w','%{http_code}',url],capture_output=True,text=True)
   code=p.stdout.strip() or '000'
   if p.returncode!=0 or code not in ('200','206'):
    w.writerow(dict(fetch_id='MKT-ALL-C%02d'%i,host='datacatalog.cookcountyil.gov',kind='bulk-market-axis',url=url,attempt=a,http_status=code,bytes=0,sha256='',status='FAILED',reason_code='HTTP_OR_CURL_ERROR',recorded_at=now()));fh.flush();continue
   data=open(path,'rb').read()
   if len(data)>MAX:
    w.writerow(dict(fetch_id='MKT-ALL-C%02d'%i,host='datacatalog.cookcountyil.gov',kind='bulk-market-axis',url=url,attempt=a,http_status=code,bytes=len(data),sha256='',status='FAILED',reason_code='SIZE_GATE_5MB',recorded_at=now()));fh.flush();break
   w.writerow(dict(fetch_id='MKT-ALL-C%02d'%i,host='datacatalog.cookcountyil.gov',kind='bulk-market-axis',url=url,attempt=a,http_status=code,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),status='CAPTURED',reason_code='',recorded_at=now()));fh.flush()
   print('MKT-ALL-C%02d'%i,'rows',max(0,data.count(b'\n')-1),'bytes',len(data));break
