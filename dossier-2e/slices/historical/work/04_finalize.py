import csv, json, os, datetime

BASE = '/home/greenknight/ward44-model/dossier-2e/slices/historical'
M = os.path.join(BASE, 'source_manifest_historical.csv')
c = json.load(open(os.path.join(BASE, 'work', 'census.json')))

with open(M, newline='') as f:
    rows = list(csv.reader(f))
header, body = rows[0], rows[1:]
for r in body:
    if r[0] == 'SLICE-HISTORICAL':
        r[7] = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        r[8] = 'slice-historical-4f2q-h3b7.csv'
        r[9] = c['sha256']
        r[10] = str(c['rows'])
with open(M, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(body)
print(open(M).read())
