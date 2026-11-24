import csv, re, hashlib, json

BCH='tables/bch_2024_w44_post.csv'
REF='tables/referenda_2026_wide.csv'
TO='tables/turnout_2026_precincts.csv'
E4='verified/stage-2/E4-2024GE-isbe.csv'

def pct(y,n):
    t=y+n
    return (100.0*y/t) if t else None

# --- BCH 2024 ---
bch={}
with open(BCH,newline='') as f:
    for r in csv.DictReader(f):
        wp=int(r['ward_precinct'])
        bch[wp]={'reg':int(r['registered']),'ballots':int(r['ballots']),
                 'yes':int(r['yes']),'no':int(r['no'])}

# --- 2026 referenda (skip comment line) ---
ref={}
with open(REF,newline='') as f:
    lines=[l for l in f if not l.lstrip().startswith('#')]
for r in csv.DictReader(lines):
    wp=int(r['ward_precinct'])
    if not (44001<=wp<=44021): continue
    ref[wp]={'y207':int(r['yes_207']),'n207':int(r['no_207']),
             'y203':int(r['yes_203']),'n203':int(r['no_203'])}

# --- 2026 turnout ---
to={}
with open(TO,newline='') as f:
    lines=[l for l in f if not l.lstrip().startswith('#')]
for r in csv.DictReader(lines):
    wp=int(r['ward_precinct'])
    if not (44001<=wp<=44021): continue
    to[wp]={'reg':int(r['registered']),'ballots':int(r['ballots'])}

# --- 2024 GE ballots from E4 summary rows (EISContestID == 0) ---
pat=re.compile(r'^Ward 44 Precinct (\d+)$')
e4={}
with open(E4,newline='',encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        if r['EISContestID']!='0': continue
        m=pat.match(r['PrecinctName'].strip())
        if not m: continue
        wp=44000+int(m.group(1))
        e4[wp]={'reg':int(r['Registration']),'ballots':int(r['VoteCount'])}

keys=sorted(set(bch)|set(ref)|set(to)|set(e4))
assert keys==list(range(44001,44022)), keys
missing={k:[n for n,d in [('bch',bch),('ref',ref),('to',to),('e4',e4)] if k not in d] for k in keys}
assert not any(missing.values()), missing

rows=[]
for wp in keys:
    b=bch[wp]; r=ref[wp]; t=to[wp]; e=e4[wp]
    bp=pct(b['yes'],b['no']); sp=pct(r['y207'],r['n207']); ap=pct(r['y203'],r['n203'])
    rows.append({
        'ward_precinct':wp,
        'bch_yes_pct_2024':round(bp,2),
        'sur_yes_pct_2026':round(sp,2),
        'amend_yes_pct_2026':round(ap,2),
        'swing_sur_minus_bch':round(sp-bp,2),
        'swing_amend_minus_bch':round(ap-bp,2),
        'ballots_2024':e['ballots'],
        'ballots_2026':t['ballots'],
        'flag':'APPROX (2025 recut)' if wp in (44004,44008) else '',
        # internal
        '_bch_yes':b['yes'],'_bch_no':b['no'],
        '_y207':r['y207'],'_n207':r['n207'],'_y203':r['y203'],'_n203':r['n203'],
        '_e4ballots':e['ballots'],'_bchballots':b['ballots'],
        '_toreg':t['reg'],'_e4reg':e['reg'],'_bchreg':b['reg'],
    })

cols=['ward_precinct','bch_yes_pct_2024','sur_yes_pct_2026','amend_yes_pct_2026',
      'swing_sur_minus_bch','swing_amend_minus_bch','ballots_2024','ballots_2026','flag']
with open('tables/swing_bch_to_surcharge.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore')
    w.writeheader()
    for r in rows: w.writerow(r)

# --- aggregates ---
Y=sum(r['_bch_yes'] for r in rows); N=sum(r['_bch_no'] for r in rows)
s207y=sum(r['_y207'] for r in rows); s207n=sum(r['_n207'] for r in rows)
a203y=sum(r['_y203'] for r in rows); a203n=sum(r['_n203'] for r in rows)
b24=sum(r['ballots_2024'] for r in rows); b26=sum(r['ballots_2026'] for r in rows)
agg_bch=pct(Y,N); agg_sur=pct(s207y,s207n); agg_am=pct(a203y,a203n)

ranked=sorted(rows,key=lambda r:-r['swing_sur_minus_bch'])
sw=[r['swing_sur_minus_bch'] for r in rows]
swa=[r['swing_amend_minus_bch'] for r in rows]

summary={
 'W44_BCH_aggregate_yes_pct':round(agg_bch,2),
 'W44_BCH_yes_no':[Y,N],
 'W44_sur_207_aggregate_yes_pct':round(agg_sur,2),
 'W44_sur_207_yes_no':[s207y,s207n],
 'W44_amend_203_aggregate_yes_pct':round(agg_am,2),
 'W44_amend_203_yes_no':[a203y,a203n],
 'W44_aggregate_swing_sur':round(agg_sur-agg_bch,2),
 'W44_aggregate_swing_amend':round(agg_am-agg_bch,2),
 'precinct_swing_sur_min':min(sw),'precinct_swing_sur_max':max(sw),
 'precinct_swing_sur_mean':round(sum(sw)/len(sw),2),
 'precinct_swing_amend_min':min(swa),'precinct_swing_amend_max':max(swa),
 'precinct_swing_amend_mean':round(sum(swa)/len(swa),2),
 'ballots_2024_total':b24,'ballots_2026_total':b26,
 'turnout_change_pct':round(100.0*(b26-b24)/b24,2),
}
print(json.dumps(summary,indent=1))
print('\nRANKED (sur - bch):')
for r in ranked:
    print(f"{r['ward_precinct']} {r['bch_yes_pct_2024']:6.2f} {r['sur_yes_pct_2026']:6.2f} "
          f"{r['amend_yes_pct_2026']:6.2f} {r['swing_sur_minus_bch']:+7.2f} "
          f"{r['swing_amend_minus_bch']:+7.2f} {r['ballots_2024']:6d} {r['ballots_2026']:6d} {r['flag']}")
print('\nE4 ballots vs BCH table ballots mismatches:',
      [(r['ward_precinct'],r['_e4ballots'],r['_bchballots']) for r in rows if r['_e4ballots']!=r['_bchballots']])
print('E4 registration vs BCH registration mismatches:',
      [(r['ward_precinct'],r['_e4reg'],r['_bchreg']) for r in rows if r['_e4reg']!=r['_bchreg']])
print('2024 ballots > registered:',[(r['ward_precinct'],r['_e4ballots'],r['_e4reg']) for r in rows if r['_e4ballots']>r['_e4reg']])
print('2026 ballots > registered:',[(r['ward_precinct'],r['ballots_2026'],r['_toreg']) for r in rows if r['ballots_2026']>r['_toreg']])

h=hashlib.sha256(open('tables/swing_bch_to_surcharge.csv','rb').read()).hexdigest()
print('\nCSV sha256:',h)
json.dump({'summary':summary,'sha256':h,
           'ranked':[{k:v for k,v in r.items() if not k.startswith('_')} for r in ranked]},
          open('scratch-quarantine-S1S2/swing_results.json','w'),indent=1)
