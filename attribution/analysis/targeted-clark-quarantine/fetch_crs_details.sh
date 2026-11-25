#!/bin/bash
set -euo pipefail

cd /home/greenknight/ward44-model/attribution/analysis/targeted-clark

UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36'
rm -f jar

curl -c jar -b jar -A "$UA" -s -o /dev/null 'https://crs.cookcountyclerkil.gov/Search'

curl -c jar -b jar -A "$UA" -s -D - -o /dev/null 'https://crs.cookcountyclerkil.gov/Document/Detail?dId=NDUyNzY4MzA1&hId=NzIyNjk5NjEwMmI0MzdiNWNmODdkZTc3MjlkNWFlMjhhODE5NzRiZTQyNWU0ZmEyYzk5NTRkMDQxZmVhMGIxYw2' | head -1

# Read dId/hId pairs from saved result pages and fetch each detail
python3 - <<'PY'
import base64
import html
import re
from pathlib import Path

session = {}
for f in sorted(Path('.').glob('crs-resultbypin-*.html')):
    text = f.read_text(encoding='utf-8')
    for d, h in re.findall(r'/Document/Detail\?dId=([^&]+)&amp;hId=([^&\s"]+)', text):
        session.setdefault((d, h), True)

seen = {}
for d, h in session:
    try:
        doc_id = base64.b64decode(d).decode('utf-8', errors='replace')
    except Exception:
        doc_id = d
    seen[(d, h, doc_id)] = True

with open('detail_list.txt', 'w') as out:
    for d, h, doc_id in sorted(seen.keys()):
        out.write(f"{doc_id}\t{d}\t{h}\n")

print(f"prepared {len(seen)} detail fetches")
PY

while IFS=$'\t' read -r doc_id d h; do
    out="crs-doc-${doc_id}.html"
    if [ -f "$out" ]; then
        continue
    fi
    curl -c jar -b jar -A "$UA" -s -S "https://crs.cookcountyclerkil.gov/Document/Detail?dId=${d}&hId=${h}" -o "$out"
    # Convert to text
    python3 - <<PY
import html, re, sys
from pathlib import Path
raw = Path('$out').read_text(encoding='utf-8')
text = re.sub(r'<script[^>]*>.*?</script>', '', raw, flags=re.S|re.I)
text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.S|re.I)
text = re.sub(r'<[^>]+>', ' ', text)
text = html.unescape(text)
lines = [l.strip() for l in text.splitlines() if l.strip()]
Path('$out'.replace('.html','.txt')).write_text('\n'.join(lines), encoding='utf-8')
PY
    sleep 1
done < detail_list.txt
