import csv, json, re
from collections import defaultdict

BASE='/home/greenknight/ward44-model'
STAGE=f'{BASE}/attribution/analysis/top20-reductions-v2'
RED=f'{BASE}/dossier-2e/dossier-work/d-ownership/appeal_reductions.csv'
OWN=f'{BASE}/dossier-2e/dossier-work/d-ownership/owner_year.csv'
RBO=f'{BASE}/dossier-2e/dossier-work/d-ownership/reduction_by_owner.csv'

# ---------- per-pin10-year owner strings ----------
pin_owners=defaultdict(list)
blank_count=0
with open(OWN) as f:
    for row in csv.DictReader(f):
        if row['owner_name_status']=='BLANK':
            blank_count+=1; continue
        pin_owners[(row['pin10'],row['year'])].append(row['owner_name'])

# ---------- per-pin10-year values ----------
pin_info={}
with open(RED) as f:
    for row in csv.DictReader(f):
        k=(row['pin10'],row['year'])
        d=pin_info.setdefault(k,{'mail':0.0,'cert':0.0,'board':0.0,'red':0.0,
                                 'events':0.0,'board_cum':None,'max_stage_ls':0.0,
                                 'red_mailed':0.0,'red_board':0.0,'events_cert':0.0,'src':row['source']})
        d['events']+=float(row['reduction_events'] or 0)
        ls=float(row['largest_single_reduction'] or 0)
        d['max_stage_ls']=max(d['max_stage_ls'],ls)
        if row['stage']=='MAILED':
            d['red_mailed']=float(row['reduction_dollars'] or 0)
        if row['stage']=='BOARD':
            d['red_board']=float(row['reduction_dollars'] or 0)
            d['board_cum']=float(row['cumulative_largest_single_reduction'] or 0)
        if row['stage']=='CERTIFIED':
            d['events_cert']=float(row['reduction_events'] or 0)
            d['mail']=float(row['mailed_value_sum'] or 0)
            d['cert']=float(row['certified_value_sum'] or 0)
            d['board']=float(row['board_value_sum'] or 0)
            d['red']=float(row['reduction_dollars'] or 0)

# ---------- R0 artifact screen (judge Amendment 1 anchor clause) ----------
artifact=set()
for k,d in pin_info.items():
    if d['src']=='HISTVAL': continue
    mx=max(d['cert'],d['board'])
    if mx>0 and d['mail']>10*mx:
        artifact.add(k)

# ---------- R1 sanitized owner aggregation ----------
agg=defaultdict(lambda: {'red':0.0,'mail':0.0,'cert':0.0,'board':0.0,'events':0.0,
                         'largest':0.0,'pin10s':set(),'pairs':set(),'years':set(),
                         'artifact':0})
for k,d in pin_info.items():
    owners=pin_owners.get(k,[])
    if not owners: continue
    is_art = k in artifact
    for o in owners:
        a=agg[o]
        if is_art:
            a['artifact']+=1
            continue
        a['red']+=d['red']; a['mail']+=d['mail']; a['cert']+=d['cert']; a['board']+=d['board']
        a['events']+=d['events']
        ls = d['board_cum'] if d['board_cum'] is not None else d['max_stage_ls']
        a['largest']=max(a['largest'],ls)
        a['pin10s'].add(k[0]); a['pairs'].add(k); a['years'].add(k[1])

# ---------- universe frame ----------
universe=[]
with open(RBO) as f:
    for row in csv.DictReader(f):
        universe.append(row['owner_name'])

def five(o):
    a=agg[o]
    return (len(a['pin10s']), len(a['pairs']), int(a['mail']), int(a['red']), int(a['events']))

groups=defaultdict(list)
for o in universe:
    groups[five(o)].append(o)

# ---------- R2 rank ----------
ranked=sorted(universe, key=lambda o:(-agg[o]['red'], o))
rank_of={o:i+1 for i,o in enumerate(ranked)}
top20=ranked[:20]

# ---------- R5 street-pattern screen (v1 rule: <N> <DIRECTION> <STREET> embedded) ----------
street_re=re.compile(r'\b\d+\s+(?:N|S|E|W|NE|NW|SE|SW|NORTH|SOUTH|EAST|WEST)\s+[A-Z]', re.I)
def street_flag(name):
    return 'ADDRESS-DERIVED-POSSIBLE' if street_re.search(name) else 'NONE'

STAGE_NOTE='certified-stage = mailed-minus-certified; R0-sanitized (artifact pin10-years excluded; NOT board-final)'

def cluster_info(o):
    g=groups[five(o)]
    if len(g)>1:
        sibs=sorted([x for x in g if x!=o])
        return 'CLUSTER-MEMBER', '; '.join(sibs)
    return 'SINGLETON', ''

# ---------- deliverable 1: top20 raw ----------
cols1=['rank','owner_name','reduction_mailed_to_certified_dollars','pin10_count',
       'reduction_events_total','largest_single_reduction_dollars','first_year','last_year',
       'cluster_flag','cluster_siblings','street_pattern_flag','stage_note','artifact_rows_excluded']
with open(f'{STAGE}/top20_certified_stage_by_owner_v2.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(cols1)
    for i,o in enumerate(top20,1):
        a=agg[o]
        cf,cs=cluster_info(o)
        w.writerow([i,o,int(a['red']),len(a['pin10s']),int(a['events']),int(a['largest']),
                    min(a['years']),max(a['years']),cf,cs,street_flag(o),STAGE_NOTE,a['artifact']])

# ---------- deliverable 2: collapsed view ----------
# order clusters by best (lowest) rank of any member
cluster_order=[]
seen=set()
for o in ranked:
    key=five(o)
    if key in seen: continue
    seen.add(key)
    members=sorted(groups[key])
    cluster_order.append((key,members,rank_of[members[0]]))
# take first 20 clusters
cols2=['rank','owner_name','reduction_mailed_to_certified_dollars','pin10_count',
       'reduction_events_total','largest_single_reduction_dollars','first_year','last_year',
       'collapsed_member_count','collapsed_other_members','street_pattern_flag','stage_note']
with open(f'{STAGE}/top20_cluster_collapsed_v2.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(cols2)
    for i,(key,members,bestrank) in enumerate(cluster_order[:20],1):
        rep=members[0]
        a=agg[rep]
        others='; '.join(members[1:])
        w.writerow([i,rep,int(a['red']),len(a['pin10s']),int(a['events']),int(a['largest']),
                    min(a['years']),max(a['years']),len(members),others,street_flag(rep),STAGE_NOTE])

# ---------- deliverable 3: artifact register ----------
cols3=['pin10','year','source','mailed_value_sum','certified_value_sum','board_value_sum',
       'reduction_dollars_mailed','reduction_dollars_certified','reduction_dollars_board',
       'reduction_events_certified','reduction_events_all_stages',
       'mailed_to_max_anchor_ratio','owner_count','owner_names','artifact_class']
with open(f'{STAGE}/artifact-register.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(cols3)
    for k in sorted(artifact):
        d=pin_info[k]; mx=max(d['cert'],d['board'])
        owners=pin_owners.get(k,[])
        w.writerow([k[0],k[1],d['src'],int(d['mail']),int(d['cert']),int(d['board']),
                    int(d['red_mailed']),int(d['red']),int(d['red_board']),
                    int(d['events_cert']),int(d['events']),
                    round(d['mail']/mx,2) if mx else '',
                    len(owners),'; '.join(owners),
                    'R0 mailed-value spike >10x post-review anchor'])

# ---------- print summary for delta/close ----------
print('=== ARTIFACT COUNT ===', len(artifact))
print('=== CLARK ===', agg['CLARK APTS LLC']['red'], 'artifact', agg['CLARK APTS LLC']['artifact'])
print('=== TOP20 RAW ===')
for i,o in enumerate(top20,1):
    a=agg[o]
    print(i,o,int(a['red']),'pins',len(a['pin10s']),'ev',int(a['events']),'ls',int(a['largest']),'art',a['artifact'],'grp',len(groups[five(o)]))
print('=== COLLAPSED 20 ===')
for i,(key,members,bestrank) in enumerate(cluster_order[:20],1):
    rep=members[0]; a=agg[rep]
    print(i,rep,int(a['red']),'members',len(members),'bestrank',bestrank)
print('=== DROPOUTS ===')
drops=[o for o in universe if agg[o]['red']==0 and agg[o]['artifact']>=1]
print(len(drops),drops)
print('=== MAX SANITIZED ===', ranked[0], int(agg[ranked[0]]['red']))
print('=== R0 NAMED 1420104007/2023 present ===', ('1420104007','2023') in artifact)
print('=== BLANK OWNER-YEAR ROWS ===', blank_count)
