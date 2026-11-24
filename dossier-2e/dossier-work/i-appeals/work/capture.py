#!/usr/bin/env python3
"""APPEALS capture pass. Read-only Socrata GETs. Writes ONLY under i-appeals/."""
import urllib.parse, urllib.request, urllib.error, json, time, sys, os

BASE="https://datacatalog.cookcountyil.gov/resource/"
DELAY=2.0

def get(url,tries=5,timeout=180):
    last=None
    for i in range(tries):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'ward44-appeals-scout/1.0'})
            r=urllib.request.urlopen(req,timeout=timeout); body=r.read(); time.sleep(DELAY)
            return r.status,body
        except urllib.error.HTTPError as e:
            last=f"HTTP {e.code}: {e.read()[:200]}"; time.sleep(DELAY*(i+2))
        except Exception as e:
            last=f"ERR {type(e).__name__}: {e}"; time.sleep(DELAY*(i+2))
    raise RuntimeError(last)

def chunks(lst,n):
    for i in range(0,len(lst),n): yield lst[i:i+n]

def cap(ds, select, pinfield_mode, outpath, limit=50000, chunk_n=500):
    pins=[l.strip() for l in open('work/universe_pin10.txt') if l.strip()]
    # Header is the FULL metadata column list (never the sample-row keys: Socrata
    # omits all-null columns from rows). This keeps practitioner fields in header.
    header=[c['fieldName'] for c in json.load(open(f'work/views/{ds}.views.json'))['columns']]
    f=open(outpath,'w')
    f.write(",".join('"'+h+'"' for h in header)+"\n")
    total=0; chunk_log=[]
    for ci,ch in enumerate(chunks(pins,chunk_n)):
        if pinfield_mode=='pin10_in':
            where="pin10 in ("+",".join(f"'{p}'" for p in ch)+")"
        else:
            where="substring(pin,1,10) in ("+",".join(f"'{p}'" for p in ch)+")"
        offset=0; got=0
        while True:
            params={'$select':select,'$where':where,'$order':':id','$limit':str(limit),'$offset':str(offset)}
            url=BASE+ds+".json?"+urllib.parse.urlencode(params)
            st,body=get(url); rows=json.loads(body)
            if not rows: break
            for r in rows:
                vals=[]
                for h in header:
                    v=r.get(h,'')
                    if v is None: v=''
                    v=str(v).replace('"','""')
                    vals.append('"'+v+'"')
                f.write(",".join(vals)+"\n")
            got+=len(rows); total+=len(rows); offset+=limit
            if len(rows)<limit: break
        chunk_log.append((ci,len(ch),got))
        print(f"{ds} chunk {ci:02d} pins={len(ch)} rows={got} running_total={total}",flush=True)
        f.flush()
    f.close()
    return header,total,chunk_log

if __name__=='__main__':
    ds=sys.argv[1]; outpath=sys.argv[2]
    if ds=='7pny-nedm':
        select=",".join(c['fieldName'] for c in json.load(open('work/views/7pny-nedm.views.json'))['columns'])
        h,t,cl=cap(ds,select,'pin10_in',outpath)
    else:
        select=",".join(c['fieldName'] for c in json.load(open('work/views/y282-6ig3.views.json'))['columns'])
        h,t,cl=cap(ds,select,'substr',outpath)
    print("HEADER:",h)
    print("TOTAL",t)
