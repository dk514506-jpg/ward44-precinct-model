import csv, json, os, datetime

BASE = '/home/greenknight/ward44-model/dossier-2e/slices/historical'
STAGE8 = '/home/greenknight/ward44-model/tables/w44_parcels_stage8.csv'
ENDPOINT = 'https://datacatalog.cookcountyil.gov/resource/4f2q-h3b7.csv'
DATASET = '4f2q-h3b7'
FIELDS = 'pin,document_number,document_type,recorded_date,execution_date,consideration_amount,street,city,state,zip_code,location'

rows = list(csv.DictReader(open(STAGE8)))
pin10 = sorted({r['pin10'].strip() for r in rows})
chunks = [pin10[i:i+500] for i in range(0, len(pin10), 500)]
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

json.dump({'pin10': pin10, 'chunks': chunks, 'data_rows': len(rows)},
          open(os.path.join(BASE, 'work', 'universe.json'), 'w'), indent=1)

slices = [pin10[i:i+500] for i in range(0, len(pin10), 250)]
print('data_rows', len(rows))
print('distinct_pin10', len(pin10))
print('chunks_500', len(chunks), 'sizes', [len(c) for c in chunks])

header = ['slice_id','scope','dataset_id','endpoint','query_template','fields',
          'chunk_count','captured_at','file','sha256','row_count','measured_size']
manifest = [
 ['PRE-LOCK-PROBE-H-COUNT','HISTORICAL',DATASET,ENDPOINT,
  '$select=count(*) (county-wide size gate)','',0,now,'','',1,'511173'],
 ['PRE-LOCK-PROBE-H-HEADER','HISTORICAL',DATASET,ENDPOINT,
  '$limit=1 (header probe)','',0,now,'','',1,''],
 ['PRE-LOCK-PROBE-H-COMPOSED','HISTORICAL',DATASET,ENDPOINT,
  "$where=substring(replace(pin,'-',''),1,10) IN ({first-500-pins})&$select=count(*) (composed-form probe)",
  '',0,now,'','',1,'387'],
 ['SLICE-HISTORICAL','HISTORICAL',DATASET,ENDPOINT,
  "$where=substring(replace(pin,'-',''),1,10) IN ({chunk_pins})&$select="+FIELDS+"&$order=:id&$limit=50000&$offset={offset}",
  FIELDS,len(chunks),now,'PENDING','PENDING','PENDING',''],
]
with open(os.path.join(BASE, 'source_manifest_historical.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(manifest)
print('manifest written', now)
