import csv, json, os, hashlib, collections

BASE = '/home/greenknight/ward44-model/dossier-2e/slices/historical'
F = os.path.join(BASE, 'slice-historical-4f2q-h3b7.csv')
FIELDS = ['pin','document_number','document_type','recorded_date','execution_date',
          'consideration_amount','street','city','state','zip_code','location']

uni = set(json.load(open(os.path.join(BASE, 'work', 'universe.json')))['pin10'])

with open(F, newline='') as f:
    rdr = csv.DictReader(f)
    header = rdr.fieldnames
    rows = list(rdr)

raw = open(F, 'rb').read()
sha = hashlib.sha256(raw).hexdigest()

# DERIVATION first (A2: printed before the subset test)
print('DERIVATION: pin10 = replace(pin,"-","")[:10]')
print('  e.g. pin=17-09-301-010-1088 -> 1709301010')
pin10s = [r['pin'].replace('-', '')[:10] for r in rows]
outside = sorted({p for p in pin10s if p not in uni})
distinct = set(pin10s)
print('ROWS', len(rows))
print('DISTINCT_PIN10', len(distinct))
print('HEADER_MATCH', header == FIELDS)
print('EMPTY', len(rows) == 0)

# SUBSET TEST
print('SUBSET_OF_UNIVERSE', len(outside) == 0, 'outside', len(outside), outside[:10])

dt = collections.Counter(r['document_type'] for r in rows)
dup_doc = len(rows) - len({r['document_number'] for r in rows})
print('DOC_TYPES', dict(sorted(dt.items())))
print('DUPLICATE_DOCUMENT_NUMBER_ROWS', dup_doc)
print('PIN_FORMAT_18_CHAR', sum(1 for r in rows if len(r['pin']) == 18 and r['pin'].count('-') == 4),
      '/', len(rows))
print('SHA256', sha)

json.dump({'rows': len(rows), 'distinct_pin10': len(distinct), 'sha256': sha,
           'outside': len(outside), 'header_match': header == FIELDS,
           'doc_types': dict(dt), 'dup_doc_rows': dup_doc,
           'date_min': min(r['recorded_date'] for r in rows if r['recorded_date']),
           'date_max': max(r['recorded_date'] for r in rows if r['recorded_date'])},
          open(os.path.join(BASE, 'work', 'census.json'), 'w'), indent=1)
