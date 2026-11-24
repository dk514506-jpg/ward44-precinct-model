import csv, io, json, os, sys, time, hashlib, urllib.parse, urllib.request, urllib.error

BASE = '/home/greenknight/ward44-model/dossier-2e/slices/historical'
ENDPOINT = 'https://datacatalog.cookcountyil.gov/resource/4f2q-h3b7.csv'
FIELDS = ['pin','document_number','document_type','recorded_date','execution_date',
          'consideration_amount','street','city','state','zip_code','location']
FIELDS_STR = ','.join(FIELDS)
OUT = os.path.join(BASE, 'slice-historical-4f2q-h3b7.csv')
LOG = os.path.join(BASE, 'chunk-log-historical.csv')

uni = json.load(open(os.path.join(BASE, 'work', 'universe.json')))


def build_url(pins, select, limit=None, offset=None):
    inlist = ','.join("'" + p + "'" for p in pins)
    where = "substring(replace(pin,'-',''),1,10) IN (" + inlist + ")"
    params = {'$select': select, '$where': where}
    if limit is not None:
        params['$order'] = ':id'
        params['$limit'] = limit
        params['$offset'] = offset
    return ENDPOINT + '?' + urllib.parse.urlencode(params)


def fetch(url, tries=3):
    last = None
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'ward44-model/1.0'})
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read().decode('utf-8')
        except Exception as e:
            last = e
            time.sleep(2 * (t + 1))
    raise last


def count_rows(pins):
    txt = fetch(build_url(pins, 'count(*)'))
    return int(list(csv.DictReader(io.StringIO(txt)))[0]['count'])


def fetch_rows(pins):
    out, offset = [], 0
    while True:
        txt = fetch(build_url(pins, FIELDS_STR, 50000, offset))
        page = list(csv.DictReader(io.StringIO(txt)))
        out.extend(page)
        if len(page) < 50000:
            return out
        offset += 50000


log_rows = []


def handle(idx, pins, retry_parent=None):
    expected = count_rows(pins)
    try:
        got = fetch_rows(pins)
    except Exception as e:
        if retry_parent is None and len(pins) > 1:
            print(f'chunk {idx}: FAILED ({type(e).__name__}) -> retry at <=250', flush=True)
            half = (len(pins) + 1) // 2
            return (handle(f'{idx}a', pins[:half], retry_parent=idx)
                    + handle(f'{idx}b', pins[half:], retry_parent=idx))
        raise
    if len(got) != expected:
        raise RuntimeError(f'chunk {idx}: count(*)={expected} fetched={len(got)}')
    log_rows.append([idx, pins[0], pins[-1], len(pins), 'Y' if retry_parent else 'N',
                     expected, len(got)])
    print(f'chunk {idx}: pins={len(pins)} rows={len(got)} count_match=Y', flush=True)
    return got


total = 0
with open(OUT, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    f.flush()
    os.fsync(f.fileno())
    for i, chunk in enumerate(uni['chunks']):
        got = handle(f'{i+1:02d}', chunk)
        for r in got:
            w.writerow({k: r.get(k, '') for k in FIELDS})
        f.flush()
        os.fsync(f.fileno())
        total += len(got)
        time.sleep(0.3)

if total == 0:
    print('EMPTY CAPTURE — FAIL; query form was:', build_url(uni['chunks'][0], FIELDS_STR, 50000, 0),
          file=sys.stderr)
    sys.exit(2)

with open(LOG, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['chunk_id', 'first_pin10', 'last_pin10', 'chunk_size', 'retry_flag',
                'expected_rows', 'fetched_rows'])
    w.writerows(log_rows)

h = hashlib.sha256(open(OUT, 'rb').read()).hexdigest()
print('TOTAL_ROWS', total)
print('SHA256', h)
print('FILE', OUT)
