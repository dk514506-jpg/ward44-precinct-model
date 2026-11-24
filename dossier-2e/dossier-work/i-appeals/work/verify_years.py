import json,urllib.parse,urllib.request,time
pins=[l.strip() for l in open('work/universe_pin10.txt') if l.strip()]
def cnt(where):
    p={'$select':'count(*)','$where':where}
    u="https://datacatalog.cookcountyil.gov/resource/y282-6ig3.json?"+urllib.parse.urlencode(p)
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'ward44/1'}),timeout=90)
    time.sleep(2); return int(json.loads(r.read())[0]['count'])
out=open('work/year_zero_verify.txt','w')
for yr in ['2001','2002','2014']:
    tot=0
    for i in range(0,len(pins),500):
        ch=pins[i:i+500]
        w=f"year='{yr}' AND substring(pin,1,10) in ("+",".join(f"'{x}'" for x in ch)+")"
        tot+=cnt(w)
    s=f"y282 ward-slice year {yr}: count={tot}"
    print(s,flush=True); out.write(s+"\n"); out.flush()
out.close()
