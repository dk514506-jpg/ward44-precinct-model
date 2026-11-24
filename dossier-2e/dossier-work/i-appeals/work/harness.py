#!/usr/bin/env python3
"""APPEALS capture harness. Read-only Socrata GETs. Writes ONLY under i-appeals/."""
import urllib.parse, urllib.request, urllib.error, json, time, sys, hashlib, os

BASE = "https://datacatalog.cookcountyil.gov/resource/"
DELAY = 2.0  # courtesy >=2s between endpoint calls (concurrent seat shares host)

def get(url, tries=4, timeout=120):
    last=None
    for i in range(tries):
        try:
            req=urllib.request.Request(url, headers={'User-Agent':'ward44-appeals-scout/1.0'})
            r=urllib.request.urlopen(req, timeout=timeout)
            body=r.read()
            time.sleep(DELAY)
            return r.status, body
        except urllib.error.HTTPError as e:
            last=f"HTTP {e.code}: {e.read()[:300]}"
            time.sleep(DELAY*(i+2))
        except Exception as e:
            last=f"ERR {type(e).__name__}: {e}"
            time.sleep(DELAY*(i+2))
    raise RuntimeError(last)

def chunks(lst,n):
    for i in range(0,len(lst),n):
        yield lst[i:i+n]

def count_q(ds, where):
    params={'$select':'count(*)','$where':where}
    url=BASE+ds+".json?"+urllib.parse.urlencode(params)
    st,body=get(url)
    return int(json.loads(body)[0]['count']), st, len(url)

def fetch_paged(ds, where, select, order=':id', page=50000):
    params={'$select':select,'$where':where,'$order':order,'$limit':str(page),'$offset':'0'}
    url=BASE+ds+".json?"+urllib.parse.urlencode(params)
    st,body=get(url)
    rows=json.loads(body)
    return rows, st, len(url)

if __name__=='__main__':
    pins=[l.strip() for l in open('work/universe_pin10.txt') if l.strip()]
    which=sys.argv[1] if len(sys.argv)>1 else 'count'
    if which=='count':
        # count probes per chunk, both datasets
        out=open('work/ward_counts_%s.csv'%(sys.argv[2] if len(sys.argv)>2 else 'x'),'w')
        ds=sys.argv[2]
        total=0; tot_rows=0
        for i,ch in enumerate(chunks(pins,500)):
            if ds=='7pny-nedm':
                where="pin10 in ("+",".join(f"'{p}'" for p in ch)+")"
            else:
                # y282 pin is 14-char zero-padded; pin10 = first 10 -> substring
                where="substring(pin,1,10) in ("+",".join(f"'{p}'" for p in ch)+")"
            c,st,ln=count_q(ds,where)
            tot_rows+=c
            print(f"{ds} chunk {i:02d} pins={len(ch)} count={c} http={st} urllen={ln} total={tot_rows}")
            out.write(f"{i},{ch[0]},{ch[-1]},{len(ch)},{c},{st},{ln}\n"); out.flush()
        out.close()
        print("TOTAL",ds,tot_rows)
