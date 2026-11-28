#!/usr/bin/env python3
"""VP1 market predicate diagnostics round 2 (logged)."""
import csv, hashlib, os, subprocess
from datetime import datetime, timezone
ROOT=os.path.dirname(os.path.abspath(__file__)); BULK=os.path.join(ROOT,'bulk')
LOG=os.path.join(ROOT,'chunk-log.csv'); DC='https://datacatalog.cookcountyil.gov'; Q='$'
FIELDS=['fetch_id','host','kind','url','attempt','http_status','bytes','sha256','status','reason_code','recorded_at']
def now(): return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
axis=[]
with open('/home/greenknight/ward44-model/attribution/analysis/n2-corridor/n2-corridor-axis.csv',newline='',encoding='utf-8') as f:
    axis=sorted({r['pin10'] for r in csv.DictReader(l for l in f if not l.startswith('#'))})
c0=axis[:500]
IN=lambda ps: ','.join("'"+p+"'" for p in ps)
T=[
 ('MKT-D2-MULTI-STR','diagnostic',DC+'/resource/csik-bsws.csv?'+Q+'select=count(*)&'+Q+"where=year%20IN%20('2022','2023','2025')"),
 ('MKT-D2-MULTI-NUM','diagnostic',DC+'/resource/csik-bsws.csv?'+Q+'select=count(*)&'+Q+'where=year%20IN%20(2022,2023,2025)'),
 ('MKT-D2-PIN-Y2022','diagnostic',DC+'/resource/csik-bsws.csv?'+Q+'select=count(*)&'+Q+'where=substring(replace(keypin,%27-%27,%27%27),1,10)%20IN%20('+IN(c0)+')%20AND%20year%3D2022'),
 ('MKT-D2-PIN-ALL','diagnostic',DC+'/resource/csik-bsws.csv?'+Q+'select=count(*)&'+Q+'where=substring(replace(keypin,%27-%27,%27%27),1,10)%20IN%20('+IN(c0)+')'),
 ('MKT-D2-PIN-Y2024','diagnostic',DC+'/resource/csik-bsws.csv?'+Q+'select=count(*)&'+Q+'where=substring(replace(keypin,%27-%27,%27%27),1,10)%20IN%20('+IN(c0)+')%20AND%20year%3D2024'),
]
with open(LOG,'a',newline='') as fh:
 w=csv.DictWriter(fh,fieldnames=FIELDS)
 for fid,kind,url in T:
  path=os.path.join(BULK,fid.lower()+'.bin')
  for a in range(1,4):
   p=subprocess.run(['curl','-4','-sS','-L','-m','60','-o',path,'-w','%{http_code}',url],capture_output=True,text=True)
   code=p.stdout.strip() or '000'
   if p.returncode!=0 or code not in ('200','206'):
    w.writerow(dict(fetch_id=fid,host='datacatalog.cookcountyil.gov',kind=kind,url=url,attempt=a,http_status=code,bytes=0,sha256='',status='FAILED',reason_code='HTTP_OR_CURL_ERROR',recorded_at=now()));fh.flush();continue
   data=open(path,'rb').read()
   w.writerow(dict(fetch_id=fid,host='datacatalog.cookcountyil.gov',kind=kind,url=url,attempt=a,http_status=code,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),status='CAPTURED',reason_code='',recorded_at=now()));fh.flush()
   print(fid,'->',data.decode('utf-8','replace')[:160].replace(chr(10),' '));break
