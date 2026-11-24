import csv, json, hashlib, os, subprocess, time, sys
from datetime import datetime, timezone

BASE = "/home/greenknight/ward44-model/dossier-2e/dossier-work/h-histval"
RAW = os.path.join(BASE, "raw-chunks")
os.makedirs(RAW, exist_ok=True)
UNIV = set(r["pin10"] for r in csv.DictReader(open(os.path.join(BASE, "universe_pin10.csv"))))

UZYT_FIELDS = ["pin","year","class","township_code","township_name","nbhd",
    "mailed_bldg","mailed_land","mailed_tot","mailed_hie",
    "certified_bldg","certified_land","certified_tot","certified_hie",
    "board_bldg","board_land","board_tot","board_hie","row_id"]
TNES_FIELDS = ["pin","year","class","town","town_name","nbhd","tax_code",
    "first_pass","ccao_certified","bor_result",
    "ccao_appealed","ccao_num_reviewed","ccao_changed","bor_appealed","bor_changed"]

CAP = 50000

def call(url, params, out):
    """curl GET with retry once. Returns (ok, nrows, note)."""
    for attempt in (1, 2):
        cmd = ["curl", "-s", "--max-time", "280", "-w", "\n%{http_code}", "-o", out, "-G", url]
        for k, v in params.items():
            cmd += ["--data-urlencode", f"{k}={v}"]
        p = subprocess.run(cmd, capture_output=True, text=True)
        code = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else "000"
        if p.returncode == 0 and code == "200" and os.path.exists(out):
            try:
                d = json.load(open(out))
            except Exception as e:
                note = f"json-parse-fail:{e}"
            else:
                return True, len(d), ""
        note = f"rc={p.returncode} http={code} err={p.stderr.strip()[:200]}"
        if attempt == 1:
            time.sleep(2)
    return False, 0, note

def run_dataset(name, dataset, years, fields, chunks):
    url = f"https://datacatalog.cookcountyil.gov/resource/{dataset}.json"
    rows_all = []
    log = []
    for y in years:
        for cname, w in chunks:
            f = os.path.join(RAW, f"{name}-{y}-{cname}.json")
            params = {"$select": ",".join(fields), "$where": f"year={y} AND {w}",
                      "$order": "pin", "$limit": str(CAP)}
            ok, n, note = call(url, params, f)
            ts = datetime.now(timezone.utc).strftime("%H:%M:%S")
            if not ok:
                log.append((ts, y, cname, "FAIL", note))
                print(f"[{ts}] {name} {y} {cname} FAIL {note}", flush=True)
                time.sleep(2)
                continue
            if n >= CAP:
                log.append((ts, y, cname, "SATURATED", n))
                print(f"[{ts}] {name} {y} {cname} SATURATED {n}", flush=True)
            d = json.load(open(f))
            inw = 0
            for r in d:
                p10 = r["pin"].replace("-", "")[:10]
                if p10 in UNIV:
                    r["_pin10"] = p10
                    rows_all.append(r)
                    inw += 1
            log.append((ts, y, cname, "OK", f"fetched={n} inward={inw}"))
            print(f"[{ts}] {name} {y} {cname} OK fetched={n} inward={inw}", flush=True)
            time.sleep(2)
    return rows_all, log

def write_csv(path, rows, fields):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["pin10"] + fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)

which = sys.argv[1] if len(sys.argv) > 1 else "both"
all_log = []

if which in ("uzyt", "both"):
    rows, log = run_dataset("uzyt", "uzyt-m557", range(1999, 2022), UZYT_FIELDS, [
        ("C1", "(pin>='14200000000000' AND pin<='14219999999999')"),
        ("C2", "(pin>='14280000000000' AND pin<='14299999999999')"),
    ])
    write_csv(os.path.join(BASE, "histval-uzyt-m557.csv"), rows, UZYT_FIELDS)
    all_log += [("uzyt",) + l for l in log]
    print(f"UZYT total in-ward rows: {len(rows)}", flush=True)

if which in ("tnes", "both"):
    rows, log = run_dataset("tnes", "tnes-dgyi", range(2010, 2021), TNES_FIELDS, [
        ("C1", "(pin>='14-20-000-000-0000' AND pin<='14-21-999-999-9999')"),
        ("C2", "(pin>='14-28-000-000-0000' AND pin<='14-29-999-999-9999')"),
    ])
    write_csv(os.path.join(BASE, "histval-tnes-dgyi.csv"), rows, TNES_FIELDS)
    all_log += [("tnes",) + l for l in log]
    print(f"TNES total in-ward rows: {len(rows)}", flush=True)

with open(os.path.join(BASE, "capture-call-log.tsv"), "a") as fh:
    for l in all_log:
        fh.write("\t".join(str(x) for x in l) + "\n")
print("DONE", flush=True)
